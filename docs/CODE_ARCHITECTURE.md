# Code architecture — fourth revision

`signedctx.py` at the root is the only production implementation. Tests import that module; a regression guard checks its path. Python 3.10+ and NumPy are required for production; pytest is a test dependency. Commands in the root README are run **from the repository root**. Examples locate that root explicitly when invoked by file path.

The September account of the removed `src/signedctx.py` duplicate is preserved verbatim in [history](history/2026-09/CODE_ARCHITECTURE.md). Its test counts and output comparisons describe that snapshot, not the current code.

## API

Existing floating APIs remain: `analyze`, `net_gross_kappa`, `sign_masses`, `classify_structure`, `refine`, `coarsen`, `refinement_report`, `kappa_span`, `realize_kappa`, `decomposition_blindness`, `sign_blindness`, `level1`, `level2`, `positive_factors`, `beta_coefficient`, `tilt`, `ensemble`, and `validate`.

Floating diagnostics are numerical evaluations, not exact proofs. Undefined cancellation is `nan`; a comparison of undefined indices is reported as `None`, rather than a failed inequality. `refinement_report` distinguishes gross equality from index equality at zero net, and validates supplied parent/child grouping. Relative refinement tolerances scale to the actual masses, including tiny nonzero inputs. Empty coarsening groups and mismatched labels are rejected. The all-zero vector cannot be normalized to a positive simplex.

The following APIs return exact `Fraction` values where applicable:

| Function | Purpose |
|---|---|
| `group_factor(d_A,C_A,S_F)` | `d_A(2C_A+5S_F)/144`, from invariants, including zero beta |
| `group_beta(C_A,S_F)` | `(11C_A−4S_F)/3` |
| `channel_coefficient(d_A,C_A,S_F)` | coefficient of `alpha²`, namely `−P*b` |
| `exact_descriptors(values)` | dict with values, net, gross, kappa; `None` at zero gross |
| `exact_reference()` | nominal decimal-rational couplings and both level descriptor dictionaries |
| `gross_levels(x,y,z)` | pair `(G1,G2)` for nonnegative magnitudes |
| `fiber_point(m,z,sigma=1,t=0)` | branch point with nonnegative endpoint displacement `t` |
| `fiber_bounds(m,z,level=2,strict_positive=False)` | exact sharp branch/global endpoints and attainment flags |

The new floating function `amplitude(c_beta=None,N_eff=106.25,scale='planck')` uses the corrected `1125/[7(2*pi)^4]` numerator. It is the unextrapolated source relation, not the pivot prediction. `N_eff` must be positive and finite.

Decimal floats passed to exact helpers are interpreted through their printed decimal strings. For unambiguous exact work pass `Fraction`, integers, or decimal strings. This does not recover lost precision from earlier floating arithmetic.

`TB_GROUP` retains its `(C_A,S_F)` pairs; `TB_DIM` adds adjoint dimensions. `TB_COEF` remains an independently tabulated reference, not the source of the new factor. The production levels compute from invariants; a mutation test proves changing the reference coefficient table does not silently change the calculation.

## Fibre conventions and edge cases

**Parameter translation:** the paper uses `t_paper=y>=ell_sigma`, where `ell_sigma=max(0,−z−sigma*m)`. The API uses **endpoint offset** `t_API>=0`: `y=ell_sigma+t_API`. These describe the same ray. Strict positivity of all three couplings requires `z>0` and `t_API>0`.

`fiber_bounds` includes `branch_extremizers`, `branch_gross_min`, `branch_kappa_min` (the endpoint value, `None` if that endpoint is the undefined origin), `branch_kappa_inf` (the infimum on the domain where cancellation is defined), global bounds and attainment flags. At `m=z=0`, gross attains 0 at the origin, but the index is undefined there; at every nonzero point it equals 1. Thus `gross_min=0` and `kappa_min=1` refer to different domains, explicitly flagged by `contains_undefined_origin`. The two signs coincide at zero net.

At positive net magnitude, upper index bound 1 is always a supremum, not a maximum. Nonnegative couplings attain lower endpoints. Strictly positive couplings exclude them; `strict_positive=True` rejects `z=0` because the fibre is then empty. Bounds on a physically restricted subset require additional constraints not silently imposed by this API.

## Independent verification

- `verification/verify_exact.py`: standard-library rational derivation checks, 2,250 rational fibre points, inverse formulas, sign switch, counterexamples and eight rounding-box corners. It imports no production code.
- `verification/verify_thermal.py`: exact source-polynomial identity, RG/logarithmic coefficient agreement, Weyl counting, zero-beta and normalization controls, including 1,053 additional group-input checks. It does not certify the underlying thermal field theory.
- `verification/verify_manuscript_numbers.py`: independent rational table and outward-rounding checks, plus supplementary floating amplitude calculation.
- `tests/test_fourth_revision.py`: independently specified coefficients, rational grids, boundary and strict-positivity cases, invisibility, extremizers, corrected amplitude, invalid groupings and zero-net regressions.
- `verification/make_figures.py`: optional Matplotlib generator using decimal-rational inputs; no production import. Figures are explanatory, not proof certificates.

See [audit and reproduction log](FOURTH_REVISION_AUDIT.md) for actual results. Analytical proofs in the manuscript establish universal claims; neither test counts nor a sampled grid replace them.
