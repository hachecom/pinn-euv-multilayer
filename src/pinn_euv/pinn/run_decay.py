"""Command line entry point: ``python -m pinn_euv.pinn.run_decay --config configs/decay.yaml``."""

import argparse

import torch

from pinn_euv.config import load_config
from pinn_euv.pinn.decay import DecayConfig, fit_rate, max_error_vs_analytic, solve_direct


def main() -> None:
    """Train the direct PINN, then fit the rate from noisy synthetic observations."""
    parser = argparse.ArgumentParser(description="Decay-equation PINN: direct and inverse problem.")
    parser.add_argument("--config", required=True, help="Path to a YAML config file.")
    parser.add_argument("--noise", type=float, default=0.05, help="Relative noise on observations.")
    parser.add_argument("--n-obs", type=int, default=50, help="Number of synthetic observations.")
    args = parser.parse_args()

    cfg = DecayConfig(**load_config(args.config))

    direct = solve_direct(cfg)
    print(f"direct: max abs error vs analytic = {max_error_vs_analytic(direct.model, cfg):.3e}")

    generator = torch.Generator().manual_seed(cfg.seed)
    t_obs = torch.rand(args.n_obs, 1, generator=generator) * cfg.t_max
    noise = args.noise * torch.randn(args.n_obs, 1, generator=generator)
    u_obs = torch.exp(-cfg.rate * t_obs) * (1.0 + noise)  # synthetic data
    inverse = fit_rate(t_obs, u_obs, cfg)
    print(f"inverse: true rate = {cfg.rate:.3f}, estimated = {inverse.rate:.3f}")


if __name__ == "__main__":
    main()
