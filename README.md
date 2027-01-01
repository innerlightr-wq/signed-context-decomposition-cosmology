# Signed Context Decomposition

Reference implementation and manuscript by **Elias De Jesús**:

> **Two Blind Observables on a Signed Gauge Decomposition: Sharp Cancellation Bounds for the Turok–Boyle Observation Map**
> January 2027, fourth revision.

[Manuscript PDF](paper/signed_context_trace_anomaly.pdf) · [LaTeX source](paper/signed_context_trace_anomaly.tex) · [Independent revision audit](docs/FOURTH_REVISION_AUDIT.md)

This revision derives a uniform thermal prefactor from Arnold–Zhai and computes the complete sharp cancellation range for a specified algebraic observation map. It corrects the previous amplitude normalization and several mathematical edge cases. It does **not** establish a new cosmological prediction or validate the Turok–Boyle mechanism.

## Results and scope

For a massless gauge-plus-fermion sector, in the source's trace convention `3p−rho`,

```
P = d_A (2 C_A + 5 S_F)/144
b = (11 C_A − 4 S_F)/3
c = −P b alpha²
```

`S_F` counts Dirac indices, or half the Weyl sum with spectator multiplicities. The common factor follows from the order-g² thermal free energy and one-loop running; explicit order-g⁴ logarithms give the same result by RG consistency. It is established thermal theory, not a newly discovered identity. Scalars are omitted; adding a Higgs changes both pressure and running.

For the stated particle content,

```
x = (125/108) alpha_Y²
y = (95/72) alpha_2²
z = (49/6) alpha_3²
m = |x − y − z|
G1 = x + y + z
G2 = x + (17/5)y + (15/7)z
kappa = 1 − m/G
```

Level 2 resolves the gauge-loop/fermion-loop **beta coefficient at fixed thermal factor**, not separately observable thermal energies. There are five nonzero entries at positive couplings, plus an identically zero Abelian gauge slot.

The adopted amplitude fixes `m`; the strong-channel tilt prescription fixes `z`, with other parameters held fixed. At `m>0`, the sharp sign-independent range is `[1−m/B, 1)`, where

```
B = m + 22z/7            for 0 <= z <= 6m/11
B = 17m/5 − 44z/35       for 6m/11 <= z <= m
B = 22z/7 − m            for z >= m.
```

The entire fibre consists of two rays: `y=t`, `x=t+z+sigma*m`, `t>=max(0,−z−sigma*m)`. Its image in cancellation is connected even though the two sign branches are disjoint when `m>0`. The positive branch minimizes below `z/m=6/11`; the negative branch minimizes above it. Boundary minimizers require a vanishing coupling; strictly positive couplings give an unattained infimum. At zero net and positive gross the index is identically 1; at all-zero gross it is undefined.

At the quoted nominal decimal inputs `(0.0181,0.0203,0.0189)`, treated as exact rationals:

| Quantity | Exact value | Approximation |
|---|---|---|
| net | `−66566159/21600000000` | −0.00308176662037037 |
| Level 1 gross | `82946659/21600000000` | 0.003840123101851852 |
| Level 2 gross | `183147151/21600000000` | 0.008479034768518518 |
| Level 1 cancellation | `16380500/82946659` | 0.19748233620838182 |
| Level 2 cancellation | `10598272/16649741` | 0.636542754629036 |
| Sharp Level 2 lower bound | `7322172/13373641` | 0.5475077430297404 |

The corrected amplitude numerator is **3²·5³=1125**, not **3·253=759**: a factor `375/253` correction. Cancellation values from fixed couplings are unaffected.

## Physical limitations

The unrestricted fibre theorem is about an **algebraic observation map**. It does not say arbitrary points satisfy strong-channel dominance, perturbativity, RG matching, or external coupling measurements. On the positive-net branch `x>z`, so strong-channel dominance fails. Large invisible displacements `(x,y)->(x+t,y+t)` also undermine that approximation. The nominal lower endpoint has `alpha_Y=0` and is not a physical Standard Model state. A physically justified restricted domain retains the lower inequality, but sharpness and attainable ranges need reanalysis.

The thermal inputs are imported from [Arnold–Zhai](https://arxiv.org/abs/hep-ph/9410360) and [Turok–Boyle](https://arxiv.org/abs/2302.00344), with couplings from [Buttazzo et al.](https://arxiv.org/abs/1307.3536). The cosmological mechanism is disputed by [Cline–Hell](https://doi.org/10.1103/63ck-c9rh). This repository does not adjudicate that mechanism.

## Corrected invariance statements

- A net-preserving refinement increases gross magnitude, with equality exactly for sign-homogeneous groups.
- For **nonzero net**, the same strictness/equality applies to cancellation. For zero net and positive gross, cancellation remains 1 even when gross changes.
- At fixed nonzero net, arbitrary finite decompositions attain `[0,1)`: minimum 0, no maximum, supremum 1. Gross and conditioning can be unbounded; cancellation cannot.
- Global sign reversal preserves gross and cancellation but **reverses the net**.
- Higher-order additions can change the net and are not generally refinements. `(2,−1)->(2,−1,1)` lowers cancellation from `2/3` to `1/2`.
- Consistent hypercharge normalization rescales **both** `P` and `b`; the coefficient stays fixed.

The descriptor is total variation bookkeeping and a bounded reparameterization of classical summation conditioning. The sharp-bound method is elementary endpoint optimization, not a new identifiability method. See [novelty and provenance](docs/NOVELTY_AND_PROVENANCE.md).

## Reproduce

From the repository root, with Python 3.10 or newer:

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python signedctx.py --validate
python signedctx.py --levels
python examples/04_sharp_bounds.py
python verification/verify_exact.py
python verification/verify_thermal.py
python verification/verify_manuscript_numbers.py
```

The three independent verification programs use the standard library and do not import production code. Exact fractions establish the certificates; floating output and rational test grids supplement the analytical proofs.

```bash
python -m pip install -r requirements-figures.txt
python verification/make_figures.py
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error signed_context_trace_anomaly.tex
```

[Code architecture and API](docs/CODE_ARCHITECTURE.md) describes parameter conventions, edge cases and exact versus floating functions. `verification/` contains certificates and logs. Tests guard the single canonical `signedctx.py`; no `src/` duplicate is used. Optional Matplotlib is needed only for figures, not exact verification.

## Historical records

This repository revision has **no new Zenodo DOI** and has not been deposited as a new release. The historical archived revision is [10.5281/zenodo.21780964](https://doi.org/10.5281/zenodo.21780964); the earlier version is [10.5281/zenodo.20701311](https://doi.org/10.5281/zenodo.20701311). Neither DOI identifies the fourth revision. The existing concept DOI is [10.5281/zenodo.20681973](https://doi.org/10.5281/zenodo.20681973).

Historical September documentation is preserved under `docs/history/2026-09/`; its assessments are not current validation. [Changelog](paper/REVISION_CHANGELOG.md) and [historical Zenodo report](ZENODO_REVISION_REPORT.md) distinguish corrections from past depositions. Author identity, original references and historical DOIs are retained. AI-assisted verification is disclosed in the manuscript; no AI system is an author.
