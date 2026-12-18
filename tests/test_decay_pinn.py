import pytest
import torch
from torch import nn

from pinn_euv.pinn import (
    MLP,
    DecayConfig,
    fit_rate,
    initial_condition_loss,
    max_error_vs_analytic,
    ode_residual,
    solve_direct,
)


class ExpDecay(nn.Module):
    """Exact solution exp(-k t), used to test the residual independently of training."""

    def __init__(self, k: float) -> None:
        super().__init__()
        self.k = k

    def forward(self, t: torch.Tensor) -> torch.Tensor:
        return torch.exp(-self.k * t)


class Constant(nn.Module):
    def __init__(self, value: float) -> None:
        super().__init__()
        self.value = value

    def forward(self, t: torch.Tensor) -> torch.Tensor:
        return torch.full_like(t, self.value)


def test_residual_is_zero_for_exact_solution() -> None:
    t = torch.linspace(0.0, 2.0, 50).reshape(-1, 1)
    residual = ode_residual(ExpDecay(2.0), t, rate=2.0)
    assert residual.abs().max().item() < 1e-6


def test_residual_detects_wrong_rate() -> None:
    t = torch.linspace(0.0, 2.0, 50).reshape(-1, 1)
    residual = ode_residual(ExpDecay(3.0), t, rate=2.0)
    # du/dt + 2u = -3u + 2u = -u, so the residual equals -exp(-3t)
    assert torch.allclose(residual, -torch.exp(-3.0 * t), atol=1e-5)


def test_initial_condition_loss() -> None:
    assert initial_condition_loss(Constant(1.0)).item() == pytest.approx(0.0)
    assert initial_condition_loss(Constant(0.0)).item() == pytest.approx(1.0)


def test_mlp_rejects_zero_depth() -> None:
    with pytest.raises(ValueError):
        MLP(depth=0)


def test_direct_problem_matches_analytic_solution() -> None:
    cfg = DecayConfig(steps=1500)
    result = solve_direct(cfg)
    assert result.loss_history[-1] < result.loss_history[0]
    assert max_error_vs_analytic(result.model, cfg) < 5e-2


def test_inverse_problem_recovers_rate() -> None:
    cfg = DecayConfig(steps=2000)
    t_obs = torch.linspace(0.0, cfg.t_max, 20).reshape(-1, 1)
    u_obs = torch.exp(-cfg.rate * t_obs)  # noise-free synthetic data
    result = fit_rate(t_obs, u_obs, cfg, rate_init=0.5)
    assert result.rate == pytest.approx(cfg.rate, rel=0.05)
