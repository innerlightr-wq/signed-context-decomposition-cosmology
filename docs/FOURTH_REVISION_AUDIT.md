# Fourth-revision independent audit

**Author:** Elias De Jesús. **Audit date:** 2027-01-01.

**Baseline:** fetched `origin/main` commit `457ecd1c387d3a72c92a59b596553b3292f2fc77`, containing the September 2026 third revision. The pre-existing original worktree was clean at `e5f26f3ca6677c0cf455af21763b3b76ebbaf485`; that worktree and its local main were not changed. Work proceeded in a separate worktree on `revision/fourth-2027-01-01`. No historical deposition, DOI or Git history was rewritten.

## Verdicts

| Question | Verdict | Finding |
|---|---|---|
| Common gauge factorization | **VERIFIED** | `P=d_A(2C_A+5S_F)/144`, `c=−Pb alpha²`; no division by b, valid at b=0 |
| Thermal interpretation | **VERIFIED WITH QUALIFICATIONS** | Standard leading massless gauge-plus-fermion trace in the `3p−rho` convention; not separately observable beta-piece energies |
| Sharp Level 2 lower bound | **VERIFIED** | Full piecewise formula and extremizers; nominal `7322172/13373641` |
| General observation-fibre theorem | **VERIFIED** | Complete two-ray parametrization, connected index ranges, all boundaries, strict-positive infima, Level 1 and joint image |
| Physical admissibility of extremizers | **DISPROVED** as realized SM states | Mathematical extrema require zero couplings; unrestricted rays also fail strong dominance/perturbativity |
| Amplitude normalization correction | **VERIFIED** | Source numerator1125, not759; amplitude correction375/253 |
| Original monotonicity theorem | **DISPROVED** as universally stated | Zero-net strictness/equality and higher-order extension fail; corrected theorem proved |
| Numerical reproducibility | **VERIFIED** | Exact rational certificates and independent checks reproduce corrected values |
| Original contribution | **VERIFIED WITH QUALIFICATIONS** | Explicit model-specific partial-identification application, not new thermal physics or a new general method; priority unresolved |

## Source examination and independent derivations

See [literature map](LITERATURE_CONTEXT.md) for versioned links and [thermal first pass](reviews/THERMAL-FIRST-PASS.md) for derivations. Source page images were examined, not merely OCR:

- Arnold–Zhai hep-ph/9410360v1, definitions Eqs. (2.1)–(2.6), pp.2–3, and Eq.(5.1), p.14. The arXiv history lists only v1.
- Turok–Boyle 2302.00344v1, Eq.(4), p.2, and Eqs.(13),(15),(16), p.4.
- Buttazzo et al. 1307.3536v4, Fig.1 and Eq.(61a–c), p.16; hypercharge conversion checked visually and numerically.
- Gynther–Vepsäläinen hep-ph/0510375v2 and Mihaila et al.1201.5868v2 checked for scalar, mixed-order and normalization qualifications.
- Higham's primary summation paper, p.785, and primary-source/publisher records for partial-identification background. Cline–Hell's published abstract/record confirms the existing mechanism critique.

For free-energy density `f`, `T_beta=T df/dT−4f`. With `A=d_A(2C_A+5S_F)/288`, the order-g² pressure term is `A g² T⁴`; running at scale proportional to temperature gives `2A g beta_g=−2Ab alpha²`. The source's explicit logarithm has coefficient `d_A g⁴/(2304 pi²)` times `(22CA²+47CA SF−20SF²)/3`; its fixed-renormalized-coupling temperature derivative gives the same trace. Its numerator factors exactly into `(2CA+5SF)(11CA−4SF)`. Agreement is RG consistency, not two effects to add.

All sign, pi, Weyl/Dirac, spectator multiplicity, hypercharge and scalar conventions are stated in the paper. A zero one-loop beta kills this leading coefficient, not all higher orders. Empty free U(1) has P=0. Mixed gauge pressure and trace orders are distinguished. The one-loop beta split holds P fixed even though P itself contains fermion interactions.

## Sharp theorem and proof status

The independently derived six-slot expression is `(0,x,−11y/5,6y/5,−11z/7,4z/7)`, hence `G2=x+17y/5+15z/7`. At fixed `m,z`, every branch has `y=t`, `x=t+z+sigma*m`, `t>=ell_sigma=max(0,−z−sigma*m)`. Then

```
G1 = 2t + 2z + sigma*m
G2 = (22/5)t + (22/7)z + sigma*m.
```

The positive-branch endpoint is `B+=m+22z/7`. The negative one is `B−=17m/5−44z/35` when `z<=m`, and `B−=22z/7−m` when `z>=m`. At nonzero m, cancellation strictly increases along each ray, giving exact branch range `[1−m/Bsigma,1)`. Comparing endpoints gives the switch `z=6m/11`. Every intermediate gross has an explicit inverse, proving both sharpness and absence of holes. The fibre has two components, but the image intervals overlap.

Extremizers are `(x,y)=(z+m,0)` and `(max(z−m,0),max(m−z,0))`. Strictly positive couplings exclude both endpoints and change minima to infima; if z=0 that strict domain is empty. At m=0 and positive gross all indices equal1; the all-zero decomposition is undefined. Level1's sign-independent minimum gross is `max(m,2z−m)`. The joint relation `G2=(11/5)G1−44z/35−(6/5)sigma*m` recovers sign if both grosses and m,z are additionally known. Capped fibres also have explicit endpoints; no phenomenological cap is assumed.

These are complete elementary analytical proofs, not finite-search conclusions. The production API uses an endpoint-offset `t_API`, so `t_paper=ell_sigma+t_API`; this distinction is documented.

## Exact nominal results

| Quantity | Fraction | Approximation |
|---|---|---|
| x | 32761/86400000 | 0.000379178240740741 |
| y | 782971/1440000000 | 0.000543729861111111 |
| z | 583443/200000000 | 0.002917215 |
| net | −66566159/21600000000 | −0.00308176662037037 |
| G1 | 82946659/21600000000 | 0.003840123101851852 |
| G2 | 183147151/21600000000 | 0.008479034768518518 |
| k1 | 16380500/82946659 | 0.19748233620838182 |
| k2 | 10598272/16649741 | 0.636542754629036 |
| z/m | 63011844/66566159 | 0.9466047755587039 |
| Bminus | 147110051/21600000000 | 0.006810650509259259 |
| Bplus | 264603383/21600000000 | 0.01225015662037037 |
| negative/sign-independent lower k2 | 7322172/13373641 | 0.5475077430297404 |
| positive lower k2 | 198037224/264603383 | 0.7484304310651992 |

The directed inequality `k2>=0.547507743029740` is certified by exact comparison. If inputs are independently rounded within ±.00005, the exact eight-corner certificates give the outward intervals:

- k1: `[0.195575607657619,0.199405316986629]`.
- k2: `[0.635730938282333,0.637358819306239]`.
- lower-bound function: `[0.547062552030574,0.547955023409814]`.

The whole box remains on the same branch regime. Linear-fractional dependence in squared couplings with positive denominators proves corner extremality. This is input-rounding sensitivity, not physical uncertainty.

For the stated degree count, amplitude coefficient `K=9/(10115*pi⁴)` exactly. The supplementary floating evaluation is `8.675142658630385e−11`, versus `5.852829580355966e−11` from the old numerator. This is unextrapolated; fixed-coupling cancellation numbers do not depend on that correction. Inferring m from a fixed amplitude instead changes it by `sqrt(253/375)`.

## Errors and counterexamples

1. `(1,−1)->(2,−1,−1)` increases gross2→4 but leaves kappa1: zero-net strictness/equality was false.
2. `(2,−1)->(2,−1,1)` changes net1→2 and lowers kappa2/3→1/2: higher-order additions are not necessarily refinements.
3. Nonzero-net arbitrary decompositions attain `[0,1)`: minimum0 and supremum1 exist, while a maximum does not. Only gross/conditioning can be unbounded.
4. Global sign flip reverses net; a descriptor tuple containing net does retain sign. Gross and kappa do not recover the detailed decomposition.
5. Hypercharge invariance needs `P->P/lambda²` as well as `b->b/lambda²`.
6. “At least a fifth” contradicted exact k1≈.19748. Two appendix gross values were transcribed incorrectly.
7. Nonabelianity does not guarantee the negative sign independent of matter content; omitting the Higgs makes electroweak b differ from full-SM values.
8. The final reviewers found an additional unqualified threshold statement: `(c+X,−X)` crosses signs above `max(0,−c)` only after specifying `X>=0`. Negative X supplies counterexamples. This qualification was added. The production sign-crossing flag now checks actual piece signs even for negative displacements, with a regression test.
9. Code review found tolerances with an absolute floor1 accepted invalid tiny-net refinements. Scaling to actual masses fixes the regression; zero-context undefined comparisons are now explicit.
10. Root review noticed the fully rewritten draft had named Arnold–Zhai without a citation command, omitting the bibliography entry. The citation was restored and the compiled bibliography visually checked.

## Physical and novelty limitations

On a positive-net ray `x=m+y+z>z`; this cannot satisfy ordinary strong-channel dominance. Large displacements undermine strong dominance and eventually perturbativity on either ray. The nominal negative endpoint requires alphaY=0; it is not a realized SM state. External coupling information can remove the free-parameter degeneracy. At zero amplitude a logarithmic spectral tilt is undefined; the boundary map is explicitly a formal extension. No quantified all-channel error law or ultraviolet matching is supplied here.

The lower inequality remains valid on a restricted admissible subset, but sharpness and the upper range may not. A physically calibrated domain would be necessary before interpreting the result as a cosmological bound. The current theorem is conditional only in its physical interpretation; its algebraic proof is unconditional under its stated domain.

The [prior-art review](reviews/PRIOR-ART.md) found the descriptors, refinement logic and partial-identification method classical. No exact prior calculation of these particular weighted TB bounds was located in the limited search; that is not evidence of priority. The application and careful corrections strengthen a technical note, not a new fundamental theory. No OpenAI/gravitational-collapse analogy or claim of external validation was introduced.

## Independent review and reconciliation

Separate initial agents derived the thermal expression and the optimization before synthesis. Their [first-pass reports](reviews/BOUNDS-FIRST-PASS.md) and [thermal report](reviews/THERMAL-FIRST-PASS.md) are retained. Both then reviewed the rewritten manuscript independently: [bounds final](reviews/BOUNDS-FINAL.md), [thermal final](reviews/THERMAL-FINAL.md). They found no substantive counterexample to the new theorems; the two minor wording flags (X>=0 and “numerator polynomial”) were repaired. A separate implementation review covered exact APIs and regressions. These are AI-assisted adversarial checks, not human peer review or proof-assistant certification. No Lean/formal verification is claimed.

## Validation and reproduction

Baseline: **62 tests passed**, CLI validation passed, before edits. System Python initially lacked pytest; dependencies were installed into an isolated investigation virtual environment.

Fourth revision: **88 tests passed**, production CLI and all four examples passed; independent exact certificates matched the committed JSON outputs. The rational-grid verifier checked2,250 points; thermal arithmetic checked1,053 additional group inputs plus exact polynomial coefficient identity. The final number checker verifies all displayed rational endpoints, directed rounding and capped/joint fibres. Sampling is supplementary to proofs.

Run from repository root:

```bash
python -m pip install -r requirements.txt
python verification/run_checks.py
python -m pip install -r requirements-figures.txt
python verification/make_figures.py
cd paper
latexmk -pdf -interaction=nonstopmode -halt-on-error signed_context_trace_anomaly.tex
```

A clean checkout is used for the final repetition of these checks and PDF/text comparison. The final PDF is **12 pages**, with converged contents and bibliography, no undefined references/citations, no overfull/underfull boxes in the final log. All pages were rendered and layout-inspected; formula, figure and bibliography pages received detailed inspection. Source includes author/title PDF metadata. Figures are regenerated from code, and exact decimals are distinguished from physical precision. Primary-source PDFs remain outside the repository; source links and version hashes are recorded rather than redistributing them.

`verification/logs/` preserves baseline and revision outputs, including environment/build summaries. `docs/history/2026-09/` preserves old documentation verbatim; its assertions are explicitly superseded. The historical Zenodo report remains intact below a new status notice. No new DOI or release is created.

## Referee-style recommendation and open questions

**Scientifically stronger and suitable as a corrected technical-note revision after author approval.** The main improvement is replacing qualitative non-identification with a complete sharp identified set, while repairing genuine errors and narrowing physical claims. A new Zenodo version could transparently archive these corrections and the modest application; this audit does not authorize or perform that deposition. The result should not be presented as a major mathematical novelty, a new thermal identity, or an empirical bound on realized cosmological states.

The principal open physical task is a controlled all-channel observation law and a quantified validity domain for the strong-channel approximation. Additional RG matching, external coupling constraints and observational uncertainty would be needed for physical inference. The elementary fibre problem itself has no remaining mathematical gap.
