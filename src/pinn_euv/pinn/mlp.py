"""Fully connected network used by the PINNs in this package."""

import torch
from torch import nn


class MLP(nn.Module):
    """Multilayer perceptron with tanh activations.

    tanh is smooth and infinitely differentiable, which matters because the PINN
    loss contains derivatives of the network output (ReLU networks have a zero
    second derivative almost everywhere).

    Args:
        in_dim: Number of inputs (e.g. 1 for a function of time).
        out_dim: Number of outputs.
        width: Neurons per hidden layer.
        depth: Number of hidden layers (at least 1).
    """

    def __init__(self, in_dim: int = 1, out_dim: int = 1, width: int = 32, depth: int = 3) -> None:
        super().__init__()
        if depth < 1:
            raise ValueError("depth must be at least 1")
        layers: list[nn.Module] = [nn.Linear(in_dim, width), nn.Tanh()]
        for _ in range(depth - 1):
            layers += [nn.Linear(width, width), nn.Tanh()]
        layers.append(nn.Linear(width, out_dim))
        self.net = nn.Sequential(*layers)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)
