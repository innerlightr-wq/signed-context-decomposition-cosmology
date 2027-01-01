# Final hostile review of the fourth-revision manuscript

Reviewed the complete rewritten `paper/signed_context_trace_anomaly.tex`, exact-production API definitions, new example, independent exact verifier, and figure-generation formulas. No repository edits. This is a second review after the initial derivation, not a restatement of the first report. Independent additional checks are in `bounds/final_check.py` and passed.

## Verdict

The new mathematical contribution is correct as stated: complete fibers, sharp Level-2 branch and combined ranges, Level-1 ranges, degeneracies, strict positivity, finite caps, and joint-image sign recovery all withstand the reread. All exact fractions and the tested directed decimal inequalities are correct. The physical qualifications substantially improve the earlier text and prevent interpreting the unrestricted feasible set as a cosmological constraint.

One small residual mathematical wording error should be fixed before finalization, and one API notation difference should be made explicit. Neither affects the new theorem or computed bounds.

## Required small wording correction

The refinement section says that `(c+X,−X)` crosses signs only when `X>max(0,−c)` and is homogeneous below that threshold, without specifying `X≥0`. For negative X that is false: c=1,X=−2 gives (−1,2), which crosses signs although X<0. Add “For X≥0” before the claim, and ideally “at or below” for the homogeneous case. With that restriction the statement is correct including equality. Alternatively state the unrestricted criterion X>max(0,−c) or X<min(0,−c), but that generality adds no value here.

## Every new fiber claim checked

- Branch equation x=t+z+sigma*m,y=t follows exactly, with t≥max(0,−z−sigma*m). These are all solutions, disjoint for m>0, coincident at m=0.
- Gross slopes 2 and 22/5 and intercepts in equation (fibregross) are correct.
- B+=m+22z/7; B−=17m/5−44z/35 for z≤m, and 22z/7−m for z≥m, are correct positive endpoint grosses for m>0.
- Their difference is (12m−22z)/5 below z=m and −2m above it. The branch switch 6m/11, equality case with two distinct points, and second transition at z=m are correct.
- All branch intervals are exact and have no holes. Their union is connected because the intervals share their tail toward 1. The minimum/inﬁmum and maximum/supremum distinctions are correct.
- Explicit extremizers and the x=y=0 endpoint at z=m are correct.
- Dimensionless b(r), f(r), and nonmonotonicity are correct. The displayed domain r≥0 is sufficient; r is used only for m>0.
- z=0,m>0 endpoints 0 and 12/17 are correct. m=0,z>0 and m=z=0 are separated correctly; the origin is not assigned a cancellation value.
- Strict positivity of all three couplings means z>0 and t>ell. Every lower endpoint for m>0 is excluded. The zero-net index remains 1 despite strict positivity. An empty strictly-positive fiber at z=0 is correctly identified.
- Level-1 A−=max(m,2z−m), combined minimum, and endpoint rules are correct, including the plus/minus tie at z=0.
- Joint image G2=(11/5)G1−(44/35)z−(6/5)sigma*m is correct. Explicit inverse sign: sigma*m=(5/6)[(11/5)G1−(44/35)z−G2]. This is constrained-pattern sign recovery and does not conflict with global sign-flip invariance.
- Finite caps x≤X,y≤Y produce U=min(Y,X−z−sigma*m). Nonemptiness and finite maximum are correct. Additional restrictions may destroy sharpness of the unrestricted lower bound, as the text acknowledges.
- The invisible direction adds equally to x and y at fixed z; it does not generate a physical RG trajectory.

## Exact arithmetic and decimal audit

All three channel fractions, s,G1,G2,k1,k2,z/m,B−,B+, and both lower-index fractions agree with independent Fraction calculations. The positive branch lower endpoint is exactly 198037224/264603383≈0.7484304310651992.

The directed inequality k2≥0.547507743029740 is safe: its decimal right side is below the exact minimum. The three rounding-box enclosures are all outward rounded:

- 0.195575607657619 ≤ k1 ≤ 0.199405316986629.
- 0.635730938282333 ≤ k2 ≤ 0.637358819306239.
- 0.547062552030574 ≤ f(z/m) ≤ 0.547955023409814.

Each endpoint was compared as a Fraction against exact corner extrema, not through a float. All eight corners satisfy s<0 and 6m/11<z<m. Those inequalities are affine in squared couplings, so the entire box does too. Positive-denominator linear-fractional extrema occur at vertices by coordinatewise monotonicity, validating the enclosure procedure continuously.

Independent amplitude evaluation gives 8.675142658630385e−11 with the corrected prefactor and 5.852829580355966e−11 with the old prefactor; the manuscript rounds both correctly. Prefactor correction 375/253 and inverse-magnitude correction sqrt(253/375) are correct. Strong share 94.66% and cancellation less than 20% are correctly described.

The new figures' source formulas match the theorem and rational nominal inputs. The envelope code includes both breakpoints and the nominal r explicitly; both branch denominators stay positive across its plotting interval. This audit checks figure data/formulas, not the compiled PDF's typography.

## Production/API comparison

`gross_levels`, `fiber_bounds`, `exact_reference`, and `amplitude` agree algebraically with the text. At m=z=0, `fiber_bounds` correctly flags the undefined origin while assigning the minimum and maximum index 1 to the nonzero part. At m=0,z>0 with strict positivity it correctly marks gross infimum unattained while k=1 is attained. Empty z=0 strict domain raises an error, a reasonable API representation.

`fiber_point` deliberately uses a different t: the API requires t_API≥0 and sets y=ell_sigma+t_API, whereas equation (fibre) uses t_paper=y≥ell_sigma. Its docstring describes an invisible-direction offset but should explicitly say `t_paper = ell_sigma + t_API`. At m=1,z=0,sigma=−1,t_API=0, the API returns (0,1,0), while paper t=0 is inadmissible. This is a documentation risk, not a mathematical implementation bug. A sentence in the appendix or docstring is sufficient.

At m=0 the API retains two sign keys although the two rays coincide. This is harmless and can be understood as duplicate bookkeeping; do not describe them as physically or mathematically distinct branches then.

The independent verifier imports no production code. It is an arithmetic consistency certificate and finite grid check; the manuscript correctly says the proof, not the grid, establishes universal sharpness. The new `final_check.py` independently adds joint-image inversion, cap equivalence, table additions, outward-decimal comparisons, and amplitude arithmetic.

## Physical claims and preservation of useful content

The revised beta-only split is explicitly distinguished from pure-gauge/pure-matter thermal energy, eliminating the earlier overinterpretation. The uniform thermal polynomial and beta decomposition reproduce all displayed group coefficients. The hypercharge rescaling now includes P and b, with correct GUT-normalized P1=5/48,b1=−4 and coefficient 5/12. The no-scalar versus full-SM distinction and trace sign convention are explicit.

The adopted map correctly fixes z=pi²(n_s−1)²/6 for nonpositive tilt, has rank two only at interior nonzero-net points, and treats the source tilt prescription as conditional. In particular, rejecting ordinary strong-channel dominance on the positive-net branch (x>z) and recognizing the large-t breakdown prevent a misleading empirical reading of the sharp unrestricted interval. Source thermal derivation/provenance is primarily the thermal referee's responsibility; this reread confirms internal algebra and consistency with the scope caveats.

Useful earlier material is preserved in more concise and more accurate form: signed-measure and condition-number interpretation; net-only/even-observable blindness; corrected sign pattern; no Fisher-simplex identification; refinement/coarsening and algebraic witnesses; two resolutions and comparison; historical provenance; scale and truncation dependence; emergent-Higgs limitation; contested physical status; reproducibility and unrelated-pair witness. The old overlong epistemic-tier enumeration and near-trivial observation proposition have been replaced by focused paragraphs and four clear claim levels. That removes repetition without losing a substantive valid result. The removal of outdated numerical counterexamples and uncited citation-count novelty claims is beneficial.

No new unjustified priority claim is present. The statement that the application supplies a sharp identified set is appropriately qualified as a coefficient-specific elementary calculation.
