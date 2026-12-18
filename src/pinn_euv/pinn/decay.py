"""PINN for the decay equation ``du/dt = -k u`` with ``u(0) = u0``.

This is the simplest genuine PINN: a network ``u_theta(t)`` trained to minimise the
residual of the differential equation at collocation points plus the initial
condition. It is used here as a validated building block (direct and inverse
problem) before moving to the layered-medium Helmholtz equation.

Direct problem: the rate ``k`` is known, the network is trained on the equation only.
Inverse problem: ``k`` is unknown and is learned jointly with the network from
noisy observations of ``u``.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import torch
from torch import nn

from pinn_euv.pinn.mlp import MLP


@dataclass(frozen=True)
class DecayConfig:
    """Hyperparameters for the decay-equation PINN."""

    seed: int = 0
    rate: float = 2.0  # true decay rate k (used by the direct problem and for evaluation)
    t_max: float = 2.0  # domain is [0, t_max]
    n_collocation: int = 100
    width: int = 32
    depth: int = 3
    lr: float = 1e-3  # network weights
    rate_lr: float = 1e-2  # learning rate of the trainable rate (inverse problem)
    steps: int = 5000


@dataclass
class DirectResult:
    """Output of :func:`solve_direct`."""

    model: MLP
    loss_history: list[float] = field(default_factory=list)


@dataclass
class InverseResult:
    """Output of :func:`fit_rate`."""

    rate: float
    model: MLP
    loss_history: list[float] = field(default_factory=list)


def ode_residual(model: nn.Module, t: torch.Tensor, rate: float | torch.Tensor) -> torch.Tensor:
    """Residual ``du/dt + rate * u`` of the network at points ``t`` (shape ``(N, 1)``).

    The derivative is computed exactly by automatic differentiation.
    """
    t = t.clone().requires_grad_(True)
    u = model(t)
    # Each u_j depends only on t_j, so d(sum u)/dt_j = du_j/dt_j.
    # create_graph=True keeps the graph so the loss can be differentiated w.r.t.
    # the network weights (a derivative of a derivative).
    du_dt = torch.autograd.grad(u.sum(), t, create_graph=True)[0]
    return du_dt + rate * u


def initial_condition_loss(model: nn.Module, u0: float = 1.0) -> torch.Tensor:
    """Squared error of the initial condition, ``(u(0) - u0)^2``."""
    return ((model(torch.zeros(1, 1)) - u0) ** 2).mean()


def _collocation_points(cfg: DecayConfig) -> torch.Tensor:
    generator = torch.Generator().manual_seed(cfg.seed)
    return torch.rand(cfg.n_collocation, 1, generator=generator) * cfg.t_max


def solve_direct(cfg: DecayConfig) -> DirectResult:
    """Train a PINN on ``du/dt = -rate * u``, ``u(0) = 1`` using only the equation."""
    torch.manual_seed(cfg.seed)
    model = MLP(width=cfg.width, depth=cfg.depth)
    optimizer = torch.optim.Adam(model.parameters(), lr=cfg.lr)
    t_col = _collocation_points(cfg)

    history: list[float] = []
    for _ in range(cfg.steps):
        optimizer.zero_grad()
        loss = (ode_residual(model, t_col, cfg.rate) ** 2).mean() + initial_condition_loss(model)
        loss.backward()
        optimizer.step()
        history.append(loss.item())
    return DirectResult(model=model, loss_history=history)


def fit_rate(
    t_obs: torch.Tensor,
    u_obs: torch.Tensor,
    cfg: DecayConfig,
    rate_init: float = 0.5,
) -> InverseResult:
    """Learn the decay rate from observations ``u_obs`` at times ``t_obs``.

    The loss is the mean squared ODE residual, plus the initial condition, plus the
    mean squared misfit to the observations. The rate is a trainable parameter
    optimised jointly with the network weights.
    """
    torch.manual_seed(cfg.seed)
    model = MLP(width=cfg.width, depth=cfg.depth)
    rate = nn.Parameter(torch.tensor(float(rate_init)))
    # Adam moves a parameter by at most ~lr per step, so a scalar that starts far from
    # its target needs a larger learning rate than the network weights.
    optimizer = torch.optim.Adam(
        [
            {"params": model.parameters(), "lr": cfg.lr},
            {"params": [rate], "lr": cfg.rate_lr},
        ]
    )
    t_col = _collocation_points(cfg)

    history: list[float] = []
    for _ in range(cfg.steps):
        optimizer.zero_grad()
        physics = (ode_residual(model, t_col, rate) ** 2).mean()
        data = ((model(t_obs) - u_obs) ** 2).mean()
        loss = physics + initial_condition_loss(model) + data
        loss.backward()
        optimizer.step()
        history.append(loss.item())
    return InverseResult(rate=rate.item(), model=model, loss_history=history)


def max_error_vs_analytic(model: nn.Module, cfg: DecayConfig, n_points: int = 200) -> float:
    """Maximum absolute error against ``exp(-rate * t)`` on a uniform grid."""
    t = torch.linspace(0.0, cfg.t_max, n_points).reshape(-1, 1)
    with torch.no_grad():
        return (model(t) - torch.exp(-cfg.rate * t)).abs().max().item()
