# Decay-equation PINN

Module: `pinn_euv.pinn.decay`. A minimal, tested physics-informed neural network used as the building block for the layered-medium Helmholtz PINN.

## Problem

$$\frac{du}{dt}=-k\,u,\qquad u(0)=1\ \Rightarrow\ u(t)=e^{-kt}.$$

The same equation describes intensity attenuation $I(z)=I_0e^{-\mu z}$ with $\mu=4\pi\beta/\lambda$.

## Method

A network $u_\theta(t)$ (tanh MLP) is trained on collocation points $t_j\in[0,t_{\max}]$ with the loss

$$\mathcal L(\theta)=\frac1N\sum_j\Big(\frac{du_\theta}{dt}(t_j)+k\,u_\theta(t_j)\Big)^2+\big(u_\theta(0)-1\big)^2 .$$

Derivatives are exact (automatic differentiation); no measured data are used.

**Inverse problem.** With $k$ unknown, it becomes a trainable parameter and a data term is added:

$$\mathcal L(\theta,k)=\mathcal L_{\text{physics}}+\big(u_\theta(0)-1\big)^2+\frac1M\sum_i\big(u_\theta(t_i)-u_i^{\text{obs}}\big)^2 .$$

## Usage

```python
from pinn_euv.pinn import DecayConfig, solve_direct, fit_rate, max_error_vs_analytic

cfg = DecayConfig(steps=5000)
result = solve_direct(cfg)
print(max_error_vs_analytic(result.model, cfg))
```

Command line (reads `configs/decay.yaml`):

```bash
python -m pinn_euv.pinn.run_decay --config configs/decay.yaml
```

## Validation

The tests (`tests/test_decay_pinn.py`) check that:

- the residual vanishes for the exact solution and detects a wrong rate;
- the initial-condition loss is correct;
- the trained direct PINN matches $e^{-kt}$ (max error below 5e-2 in the short test configuration);
- the inverse problem recovers the rate from noise-free data.

## Known failure mode

Without the initial-condition term the trivial solution $u\equiv0$ satisfies the equation exactly, so training converges to it. The initial condition selects one member of the family $u=Ce^{-kt}$.
