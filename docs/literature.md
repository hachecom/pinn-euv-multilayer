# Literature and reference software

> Phase 1 deliverable. Verification date: 2026-12-04. Every entry below was checked against a primary record (Crossref, arXiv API, GitHub API or a publisher/author page). Items that could not be verified are marked **unverified**. This survey is deliberately focused (about 20 sources), not exhaustive: "not found" means not found in the searches listed in §6, not that the thing does not exist.

## 1. Physics-informed machine learning (PINNs and variants)

| # | Source | Verified record | What we take from it |
|---|---|---|---|
| 1 | M. Raissi, P. Perdikaris, G. E. Karniadakis, *Physics-informed neural networks…*, J. Comput. Phys. 378, 686–707 (2019) | [doi:10.1016/j.jcp.2018.10.045](https://doi.org/10.1016/j.jcp.2018.10.045); preprints [arXiv:1711.10561](https://arxiv.org/abs/1711.10561), [arXiv:1711.10566](https://arxiv.org/abs/1711.10566) | Definition of a PINN: network + PDE residual in the loss; forward and inverse formulations. Basis of notebooks 1–2 |
| 2 | G. E. Karniadakis, I. G. Kevrekidis, L. Lu, P. Perdikaris, *Physics-informed machine learning*, Nat. Rev. Phys. 3, 422–440 (2021) | [doi:10.1038/s42254-021-00314-5](https://doi.org/10.1038/s42254-021-00314-5) | Map of the field; vocabulary to separate PINNs from differentiable physics |
| 3 | S. Wang, Y. Teng, P. Perdikaris, *Understanding and mitigating gradient flow pathologies in PINNs*, SIAM J. Sci. Comput. 43, A3055–A3081 (2021) | [doi:10.1137/20M1318043](https://doi.org/10.1137/20M1318043); [arXiv:2001.04536](https://arxiv.org/abs/2001.04536) | Loss-term balancing (needed for Helmholtz notebook) |
| 4 | A. S. Krishnapriyan et al., *Characterizing possible failure modes in PINNs*, NeurIPS 2021 | [arXiv:2109.01050](https://arxiv.org/abs/2109.01050) (journal ref NeurIPS 2021 per arXiv) | Failure modes to diagnose; honest risk assessment of the genuine PINN |
| 5 | Z. Li et al., *Fourier Neural Operator for Parametric PDEs* | [arXiv:2010.08895](https://arxiv.org/abs/2010.08895) | Neural operators: mention only; not planned (data/compute) |

## 2. Machine learning for reflectometry (the closest prior art)

| # | Source | Verified record | What it does / what we take |
|---|---|---|---|
| 6 | A. Greco et al., *Fast fitting of reflectivity data of growing thin films using neural networks*, J. Appl. Cryst. 52, 1342–1347 (2019) | [doi:10.1107/S1600576719013311](https://doi.org/10.1107/S1600576719013311) | Amortized network trained on simulated XRR; millisecond inference. Template for our amortized approach |
| 7 | A. Greco et al., *… automated analysis using mlreflect, experimental errors and feature engineering*, J. Appl. Cryst. 55, 362–369 (2022) | [doi:10.1107/S1600576722002230](https://doi.org/10.1107/S1600576722002230) | How noise/background in the training data affects robustness |
| 8 | M. Doucet, R. K. Archibald, W. T. Heller, *Machine learning for neutron reflectometry data analysis of two-layer thin films*, Mach. Learn.: Sci. Technol. 2 (2021) | [doi:10.1088/2632-2153/abf257](https://doi.org/10.1088/2632-2153/abf257) | Network as a starting point for classical fits |
| 9 | V. Munteanu et al., *Neural network analysis of neutron and X-ray reflectivity data: incorporating prior knowledge for tackling the phase problem* | [arXiv:2307.05364](https://arxiv.org/abs/2307.05364) (preprint; I did not verify a journal version) | Prior bounds as network inputs to attack the phase problem |
| 10 | V. Starostin et al., *Fast and reliable probabilistic reflectometry inversion with prior-amortized neural posterior estimation*, Sci. Adv. 11 (2025) | [doi:10.1126/sciadv.adr9668](https://doi.org/10.1126/sciadv.adr9668); [arXiv:2407.18648](https://arxiv.org/abs/2407.18648) | Posterior estimation (not point fits); argues maximum likelihood misses other valid solutions |
| 11 | C. Zhang et al., *Extracting thin film structures of energy materials using transformers*, ACS Phys. Chem. Au 5, 30–37 (2024) | [doi:10.1021/acsphyschemau.4c00054](https://doi.org/10.1021/acsphyschemau.4c00054); [arXiv:2406.16741](https://arxiv.org/abs/2406.16741) | Transformer (N-TRACE) for neutron reflectometry |
| 12 | M. D. Champneys et al., *Towards real-time surrogate-free Bayesian inversion for neutron reflectometry* (v1 title: *Neutron Reflectometry by Gradient Descent*) | [arXiv:2509.06924](https://arxiv.org/abs/2509.06924) (preprint) | Differentiable (JAX) reflectivity model with exact gradients, SGD and HMC. The closest to our "differentiable physics" branch, for neutrons |

## 3. Reflectometry software

Facts from the GitHub API on 2026-12-04 (license, archived flag, last push). "Maintained" means a push within the last few months and not archived.

| Software | License | Maintained | Notes |
|---|---|---|---|
| [refnx](https://github.com/refnx/refnx) ([paper, doi:10.1107/S1600576718017296](https://doi.org/10.1107/S1600576718017296)) | BSD-3-Clause | yes (2026-11-28) | Abeles formalism, MCMC. Candidate **reference for validating our forward model**. To check: it works in SLD units; confirm it reproduces EUV cases with large δ before using it as a reference |
| [refl1d](https://github.com/reflectometry/refl1d) | BSD-3-Clause | yes (2026-12-01) | 1-D reflectometry fitting; uses [bumps](https://github.com/bumps/bumps) (license not asserted by the GitHub API; **unverified**) |
| [GenX](https://github.com/aglavic/genx) | GPL-3.0 | yes (2026-11-11) | Differential evolution fitting; GPL means we use it only as an external reference, never copy code |
| [reflectorch](https://github.com/schreiber-lab/reflectorch) | MIT | yes (2026-11-12) | PyTorch package for ML reflectometry with prior knowledge |
| [mlreflect](https://github.com/schreiber-lab/mlreflect) | MIT (LICENSE file read) | **stale** (last push 2022-05-09) | Reference for amortized pipeline |
| IMD (D. L. Windt, Comput. Phys. 12, 360 (1998), [doi:10.1063/1.168689](https://doi.org/10.1063/1.168689)) | **unclear**; IDL application | n/a | The software used for the thesis fits, including its genetic-algorithm fitter. License terms not established; requires IDL (commercial). Not a dependency: the classical baseline in Phase 4 will be our own implementation of the same physics (Parratt + Névot–Croce) with an open optimizer, compared against the values reported in the thesis (which came from IMD) |

## 4. PINN and scientific-ML libraries

| Library | License | Maintained | Verdict for this project |
|---|---|---|---|
| [DeepXDE](https://github.com/lululxvi/deepxde) ([paper, doi:10.1137/19M1274067](https://doi.org/10.1137/19M1274067)) | LGPL-2.1 | yes (2026-11-16) | Good as a **cross-check** of our from-scratch PINN; we implement our own PINN to learn it |
| [NVIDIA PhysicsNeMo](https://github.com/NVIDIA/physicsnemo) | Apache-2.0 | yes (2026-12-04) | Heavy, GPU-oriented; out of scope on a laptop CPU |

## 5. Optical constants

- **Henke tables:** B. L. Henke, E. M. Gullikson, J. C. Davis, At. Data Nucl. Data Tables 54, 181–342 (1993), [doi:10.1006/adnd.1993.1013](https://doi.org/10.1006/adnd.1993.1013). Online access: [CXRO](https://henke.lbl.gov/optical_constants/). **Terms of use: not located** in my searches; the site has a "Notice to users" section that I could not read. Check it before redistributing any tabulated values; citing the paper is safe.
- Tabulated values assume independent atoms; near absorption edges they disagree with experiment (this is exactly the TiO2 L-edge case in the thesis).
- [XrayDB](https://github.com/xraypy/XrayDB) is a possible alternative source of tables; its license was not asserted by the GitHub API (**unverified**).

## 6. Searches performed and what they did **not** find

Searches done on 2026-12-04 (web search, standard mode), reported as-is:

1. A PINN (PDE residual in the loss) for reflectivity or refractive-index-profile recovery from X-ray/neutron reflectometry: **not found**. Related work uses networks and priors, not PDE residuals (items 9, 10, 11).
2. Machine learning specific to **EUV/soft X-ray** multilayer reflectometry (fitting optical constants near absorption edges): **not found** in these searches. Results were for neutrons, hard X-rays, ellipsometry, or lithography patents.
3. A differentiable **Parratt/X-ray** reflectivity implementation in PyTorch or JAX: **not found** as a dedicated package; the nearest are item 12 (neutrons, JAX) and a JAX backend in refnx that does not expose parameter gradients to the user (per the refnx documentation text quoted in the search result; not independently checked).
4. PINNs applied to EUV optics exist for **lithography mask diffraction** (Es'kin and Ivanov, [arXiv:2603.15584](https://arxiv.org/abs/2603.15584), 2026 preprint, with text overlap acknowledged with [arXiv:2507.04153](https://arxiv.org/abs/2507.04153)). Not reflectometry.

## 7. Where the gap is

1. **EUV/soft X-ray reflectometry near an absorption edge** is not covered by the ML-reflectometry literature found, which focuses on neutrons and hard X-rays where the unknowns are SLD profiles. Here δ and β are free per energy and chemically sensitive.
2. **Honest uncertainty with an explicit noise model** (relative plus additive floor) and with the usually "fixed" layers (oxide, contamination) treated as nuisance parameters. The thesis fixed them without propagating their uncertainty.
3. **A PINN for n(z)** from reflectivity: no prior work found. This could be novel, or ill-posed; Phase 4 starts with a feasibility test.

## 8. Candidate publishable angles (for discussion)

| Angle | Contribution | Risk |
|---|---|---|
| **A. Differentiable physics + amortized inference with calibrated uncertainty for EUV/SXR reflectivity**, compared with a classical genetic fit | New regime (EUV near edges), explicit noise model, nuisance layers, public code | Competes with mature neutron/XRR work; our edge is the EUV regime and the thesis data |
| **B. Identifiability study of buried interlayers at an absorption edge** (Fisher information, profile likelihood on the 454.2 eV data) | Says what is recoverable and what is not; practical guidance on energies and samples; a negative result is still publishable | Depends on realistic noise model and on how well we digitize Fig. 5.18 |
| **C. PINN for continuous n(z) via 1-D Helmholtz** | Possibly first of its kind for reflectometry | Phase problem and PINN failure modes (items 3, 4); may not be viable |

Recommendation: **A + B** as the main paper (data in hand, feasible). **C** only as a stretch section behind the feasibility test.
