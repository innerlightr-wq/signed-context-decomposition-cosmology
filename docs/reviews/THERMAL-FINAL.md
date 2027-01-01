# Independent final adversarial review — fourth revision

Reviewed the rewritten `paper/signed_context_trace_anomaly.tex` in full on 2027-01-01. Snapshot SHA-256: `230c2feafe71210ccf55f7687f2697aaf6493d4dcda0f8483258b5624520d016`. Repository files were not edited by this reviewer. The source bibliography was changing during review; the initially missing Manski entry was present on the final check.

## Verdict

**No substantive thermal-physics, sharp-bound, or numerical error found in this rewritten manuscript.** The earlier major objections are now handled explicitly. The central result is an elementary but valid exact identified-set calculation for the adopted algebraic map. It is appropriately distinguished from an empirical cosmological constraint. The thermal derivation is correct and appropriately credited as established theory.

Two small wording corrections are advisable before the final build. They do not change the derivation or bound:

1. Near line 182, write “The numerator polynomial equals …” or display the full identity with the `/3` on both sides. As written, “The polynomial equals …” immediately follows a displayed polynomial divided by three, and can be read as dropping that factor. The displayed logarithmic coefficient itself is correct; the intended numerator identity is correct.
2. Near lines 329–332, explicitly restrict the splitting parameter to `X>=0` before saying that below `max(0,-c)` the split is sign-homogeneous. For arbitrary negative X that statement is false: c=1, X=−2 gives (−1,2) and crosses signs despite being below the threshold. For X>=0 the claimed threshold and equality endpoint are correct. This sentence is outside the proof of the valid refinement theorem.

An optional editorial clarification: the historical assertion that the “two readings are nested” should refer to factors in the coefficient, not nested information or a functional dependence of one observable on the other. The actual observation-map section correctly has rank two in the interior and the subsequent proof is not affected.

## Thermal derivation checked independently

From AZ Eq. (5.1), A=d_A(2C_A+5S_F)/288 in f/T^4=f0+A g²+O(g³). With the source trace convention 3p−rho and beta_g=−b g³/(16 pi²),

    T_beta/T^4 = 2 A g beta_g = −2 A b alpha²,
    P=2A=d_A(2C_A+5S_F)/144,
    c=−d_A(2C_A+5S_F)(11C_A−4S_F)alpha²/432.

All signs, factors of pi, and factors of two in the rewritten proof are correct. The explicit logarithmic coefficient is d_A g^4/(2304 pi²) times (22 C_A²+47 C_A S_F−20 S_F²)/3. The numerator factorizes as (2C_A+5S_F)(11C_A−4S_F). Fixed-mu temperature differentiation supplies the minus sign and the result agrees with the running derivation. No S_2F log is missing. The remainder beginning generically at g^5 correctly includes the plasmon contribution. The one-loop-zero case is explicitly distinguished from all-order conformality.

The trace convention is explicitly stated and differs from rho−3p. Dirac/Weyl multiplicities, spectator dimensions, U(1) normalization, scalar omission, and the group table are all correct. The hypercharge normalization discussion now transforms both P and b. The Higgs discussion correctly warns that changing b alone does not restore the full scalar-inclusive thermal result. Mixed pressure at g^4 versus mixed gauge-plus-fermion trace at g^6 is correctly distinguished. Gauge/Yukawa and later quartic mixing are not misleadingly assigned to the same loop order.

The beta-function refinement is now accurately identified as a split at fixed thermal factor; P already includes matter, so the entries are not complete gauge/matter thermal energies. The prose correctly declines to infer monotonicity when changing perturbative order and hence changing the net. No physics issue from the first report survives as an unqualified claim in the revised text.

## Primary version and image checks

* [Arnold–Zhai arXiv record](https://arxiv.org/abs/hep-ph/9410360) lists **only v1**, submitted 24 October 1994. Thus `hep-ph/9410360v1` is the latest arXiv version, not an obsolete version requiring comparison with a v2. The local v1 Eq. (5.1) image on printed p.14 was checked in the first review. The journal is Phys. Rev. D 51, 1906–1918 (1995). This review does not claim a page-by-page comparison with a separate publisher PDF.
* TB `2302.00344v1` Eq. (4), p.2 and Eqs. (13), (15), (16), p.4 were checked visually in the earlier pass. The revised amplitude has the correct 3²5³ numerator. Its correction factor and inverse-inferred-magnitude correction are correct. The unextrapolated-versus-pivot distinction and the special fixed-background spatial running prescription are now explicit.
* Downloaded [Buttazzo et al. v4](https://arxiv.org/pdf/1307.3536v4) into this audit directory and visually inspected printed/PDF p.16 (`buttazzo-page16.png`), including Eq. (61a–c) and the figure caption defining g1=sqrt(5/3)gY. Central values 0.6154, 0.5055, 0.4873 convert respectively to alphaY=0.0180824124143, alpha2=0.0203344511985, alpha3=0.0188965690482. These round to the three stated inputs. The manuscript's source version, equation, page and normalization are accurate. Its warning that ordinary-SM running is not an emergent-Higgs matching calculation is necessary and present.
* The restrained statement that Cline–Hell challenge the dimension-zero mechanism is supported by their [primary APS article](https://journals.aps.org/prd/abstract/10.1103/63ck-c9rh), Phys. Rev. D 114, 045022, published 24 August 2026. The review does not adjudicate that dispute.

## Independent attack on the bound

Solving the observation constraint gives x=y+z+sigma m, with y>=max(0,−z−sigma m). Substituting independently into the actual six-slot gross gives G2=(22/5)y+(22/7)z+sigma m. The slope is positive, so the optimization really is exhausted by the two endpoints. Their values are

    B+ = m+22z/7,
    B− = 17m/5−44z/35 for z<=m,
         22z/7−m for z>=m.

For z<=m the difference is (12m−22z)/5, yielding the claimed 6/11 crossing. For z>=m it is −2m. Hence the stated sign-independent piecewise bound is correct, including the local nonmonotonicity of its envelope. Each ray covers every gross above its endpoint, giving the complete index interval rather than just an inequality. The positive and negative rays are disjoint for m>0, coincide at m=0, and their index intervals overlap near 1. No overlooked interior or disconnected-range extremum exists.

The m=0, z=0, gross=0 and strict-positivity cases are correct. Requiring all three couplings positive removes the boundary endpoints and preserves their infima when z>0; the fibre is empty when z=0. The Level 1 bound and the joint-image identity were independently eliminated from the ray parameter and agree. The latter determines sigma for m>0 and does not contradict arbitrary-family sign reversal. Finite upper caps produce the stated closed interval when nonempty.

The physical-scope qualification is unusually important here and is now adequate: the positive-net branch has x>z, and far along either ray x,y exceed fixed z. The manuscript explicitly says that the unrestricted fibre is not an all-channel physical inverse problem, that arbitrary endpoints are not SM states, and that physical restrictions need new sharpness checks. No empirical error bound or physical degeneracy has been smuggled into the theorem.

## Independent numerical checks

I used a separate short standard-library Fraction calculation, importing no repository code. Output is in `final-independent-numerics.txt`. It reproduces every exact nominal fraction in the table (one displayed positive-branch fraction is unreduced but exactly equal), every displayed nominal decimal, and all eight-corner outward-rounded intervals. In particular:

    kappa2 actual = 10598272/16649741
                  = 0.63654275462903597119018247791362040,
    sharp bound   = 7322172/13373641
                  = 0.54750774302974036763810244345575001.

The rigorous downward-truncated decimal lower bound is safe. The independently calculated box remains s<0 and 0.94486536<z/m<0.94833266, so it never crosses the formula regimes. The manuscript's corner-extremum argument is valid: in squared-coupling coordinates the applicable ratios have affine numerator and positive affine denominator, and coordinatewise monotonicity puts extrema at corners. Independent closed rounding intervals are a mathematical sensitivity box, not an uncertainty model, exactly as the manuscript now says.

The corrected unextrapolated amplitude is 8.67514265863e−11. The illustrative low-scale evaluation is 0.00205759867951, consistent with 0.00206. The historical injected-pair witnesses round to 0.4723, 0.8707 and 0.9849. The nominal strong fraction is 0.9466047756 and the Level 1 fraction is less than one fifth, correctly stated.

## Scholarly scope and remaining limits

The revised note describes itself as a worked application, credits established thermal perturbation theory and classical signed-sum conditioning, and makes no priority claim. That is the appropriate evidentiary level. The mathematics is elementary; correctness alone does not establish broad mathematical or physical novelty. No claim of a comprehensive novelty search is warranted from this audit. The self-citation provenance and wider repository architecture were not independently re-audited in this final thermal pass.

Subject to the two small wording edits above and a clean final bibliography/build, I find the thermal and bound claims defensible at their explicitly stated conditional level.
