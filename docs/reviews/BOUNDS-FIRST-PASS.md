# Independent referee: fixed-amplitude/tilt fibers and cancellation bounds

Read the complete manuscript `paper/signed_context_trace_anomaly.tex`, with focused rereading of definitions, theorem, invariance audit and Level 2. No production implementation was imported and no repository file was changed. This report treats the displayed rational coefficients as input; primary-source thermal interpretation is delegated to the thermal referee.

## Derivation from the six terms

Put x=(125/108)alphaY², y=(95/72)alpha2², z=(49/6)alpha3². Level 1 is (x,−y,−z), with n=x−y−z and G1=x+y+z. The stated gauge/matter beta split gives exactly

(0,x,−11y/5,+6y/5,−11z/7,+4z/7).

For SU(2), the gauge and matter beta pieces 22/3 and 4 divided by net 10/3 are 11/5 and 6/5. For SU(3), they are 11/7 and 4/7. Thus

G2=x+17y/5+15z/7,
G2−G1=12y/5+8z/7≥0.

Both levels have net n. At n≠0 and y+z>0, k2>k1. At n=0 and positive gross, both equal 1, despite any strict gross increase. Equality of gross occurs iff y=z=0. The fixed m=|n| and z setting represents fixed amplitude and heuristic tilt only with all source parameters, normalizations and coefficients fixed. It is an algebraic family of nonnegative couplings, not a collection of physically realized Standard Models.

## Complete fiber and sharp bounds (nonnegative x,y,z)

Assume m,z≥0. For each s∈{+1,−1}, every point of sign branch n=sm is uniquely

 y=t, x=t+z+sm, t≥L_s=max(0,−z−sm).

For m>0 the two rays are disjoint; for m=0 they coincide and should not be counted twice. There are no further solutions: solve the linear equation n=sm for x. Along either ray,

 G1=2t+2z+sm,
 G2=(22/5)t+(22/7)z+sm.

These are strictly increasing affine functions of t and unbounded above. This proves endpoint minimization, continuity of the whole range, and sharpness without any numerical optimization.

For Level 2, write

 B+=m+22z/7,
 B−=22z/7−m if z≥m,
 B−=17m/5−44z/35 if 0≤z≤m.

Each branch has G2 range [B_s,∞). For m>0 every B_s is positive. Its cancellation range is [1−m/B_s,1), with an attained minimum at t=L_s, no maximum, and unattained supremum 1. The union has G2 range [B,∞) and k2 range [1−m/B,1), where

 B=m+22z/7                         if 0≤z≤6m/11,
 B=17m/5−44z/35                    if 6m/11≤z≤m,
 B=22z/7−m                         if z≥m.

At z=6m/11 both sign branches attain the same minimum at distinct points; otherwise the minimizing branch is unique. The minimizing point is (z+m,0,z) on the plus branch, and (max(z−m,0),max(m−z,0),z) on the minus branch. Equality at the other boundary z=m is consistent between formulas.

For Level 1 the branch minima are

 A+=m+2z,
 A−=m if z≤m, and 2z−m if z≥m.

Thus the sharp total minimum is A=max(m,2z−m), the gross range is [A,∞), and k1 ranges over [1−m/A,1). In particular the lower bound is zero when z≤m, and 1−m/(2z−m) when z>m. The plus branch has a larger minimum unless z=0. These results show why an unrestricted decomposition bound k≥0 need not be sharp for the physically specified Level-2 weights at fixed amplitude and tilt.

Full inversion: for a candidate G2=g, the branch exists iff g≥B_s, and its only point has t=(5/22)(g−22z/7−sm), x=t+z+sm. For specified k<1 and m>0, set g=m/(1−k) first. There are zero, one or two branch points, determined by the two thresholds, with at most one per sign. For Level 1 substitute t=(g−2z−sm)/2 and thresholds A_s. If both G1 and G2 are specified, their joint image is two half-lines obeying

 G2=(11/5)G1−(44/35)z−(6/5)sm.

Consequently the pair (G1,G2) with m,z and m>0 recovers the sign: sm=(5/6)[(11/5)G1−(44/35)z−G2]. Gross alone, or k alone, generally does not. This is consistent with the global sign-flip invariance on arbitrary signed families: that flip does not preserve the constrained Level-1 sign pattern (x,−y,−z).

## Degenerate and strict-positivity cases

If m=0,z>0, the fiber is x=y+z, y≥0; G1≥2z, G2≥22z/7, and k1=k2=1 everywhere. Minimum and maximum 1 are both attained, and k does not identify y. If m=z=0 the fiber is x=y=t≥0. At t=0 all six entries vanish, so k is undefined. At every t>0, k1=k2=1; each gross has range (0,∞) on the domain of k, with infimum zero unattained. On the full fiber including the all-zero point gross attains zero. Do not call the all-zero case “total cancellation” with k=1.

If z=0,m>0, Level 1 has minimum 0 on both endpoints. Level 2 has plus-branch B+=m and kmin=0, minus-branch B−=17m/5 and kmin=12/17; the union minimum is 0. Neither has a maximum, and both approach 1.

If x,y,z must all be strictly positive, the fiber is empty when z=0. For z>0 it is the same ray parametrization with t>L_s (both x and y strictly positive). For m>0 every endpoint is excluded: each branch range is (1−m/B_s,1), and the total is (1−m/B,1). Therefore lower values above are infima, not minima, and there is no maximum. For m=0,z>0, k=1 still is both minimum and maximum. If a convention instead means x,y>0 while z may be zero, use the open ray at z=0 as well; it is not strict positivity of all three couplings.

## Exact nominal arithmetic and rounding sensitivity

Nominal decimals are treated as exact rationals, not inferred high-precision physical inputs:

- x=32761/86400000=0.000379178240740741.
- y=782971/1440000000=0.000543729861111111.
- z=583443/200000000=0.002917215.
- n=−66566159/21600000000=−0.00308176662037037.
- G1=82946659/21600000000=0.00384012310185185.
- G2=183147151/21600000000=0.00847903476851852.
- k1=16380500/82946659=0.197482336208382.
- k2=10598272/16649741=0.636542754629036.

The manuscript's reproducibility output G1=0.003840143 and G2=0.008478969 is incorrect for the displayed nominal inputs. The rounded three-digit table remains correct; update the allegedly full-precision example.

Here 6m/11<z<m, so the sharp Level-2 lower bound is on the negative branch at x=0,y=m−z. It equals

 G2min=147110051/21600000000=0.00681065050925926,
 k2min=7322172/13373641=0.547507743029740.

The positive branch has G2min=264603383/21600000000=0.0122501566203704. Level 1 has minimum zero. For strictly positive couplings these lower bounds are approached and not attained. The actual k2≈0.63654 exceeds the sharp bound ≈0.54751.

If the three quoted alphas represent rounding to four decimal places, take each independent closed interval nominal±0.00005; the upper face convention for rounding has no effect on infima/suprema. Exact corner arithmetic gives conservative sharp box bounds:

- k1: [0.195575607657620,0.199405316986628].
- k2: [0.635730938282333,0.637358819306239].
- fixed-(m,z) Level-2 lower-bound function: [0.547062552030574,0.547955023409814].
- m: [0.0030615790625,0.00310199582175926].
- z: [0.00290180041666667,0.00293267041666667].

The entire box retains n<0 and 6m/11<z<m. In squared-coupling coordinates all these ratios are linear-fractional with positive denominator on the box, so an extremum lies at a vertex (fix each coordinate in turn; its derivative has constant sign or vanishes). This proves the corner procedure, not merely a sampling claim. These are rounding-box sensitivities, not physical confidence intervals or propagated experimental uncertainties. Six displayed decimal places in k are computational precision at nominal inputs only.

## Existing claims requiring correction, with counterexamples

1. The monotonicity theorem's (iii) equality iff sign-homogeneous and (v) strict decrease fail at zero net. (1,−1) refines to (2,−1,−1): gross increases from 2 to 4 but k stays 1. Merge the first opposite pair of (1,−1,2,−2) to (0,2,−2): gross drops 6→4, k stays 1. Merge all of (1,−1) to (0): k becomes undefined. Correct version: on positive-gross domains k is nondecreasing; strictness/equality characterization require n≠0. State explicitly when both values are defined.

2. Theorem (vi) does establish universal decomposition-independent infimum/minimum 0 and supremum 1 for fixed nonzero net. Its phrases “no decomposition-free extremum” and the witness remark's “no decomposition-free supremum” are false. Correct: no decomposition-independent value, minimum 0, no maximum, supremum 1. The audit's “increases, unbounded” is false for bounded k; gross is unbounded and k approaches 1.

3. New perturbative-order contributions are not generally refinements because they change the net. Limitation L2's assertion that adding interaction channels can only increase k is false. From (2,−1), k=2/3. Adding +1/10 gives k=20/31<2/3; adding −1/10 gives k=22/31>2/3. Arbitrarily small signed additions can move either way. A genuinely net-preserving split has the established monotonicity. The surrounding truncation paragraph also must not invoke the theorem to imply a direction across different truncated sums.

4. Under global sign flip n→−n, G and k remain fixed. The audit caption saying net is unchanged by the first six operations includes global sign flip and is false. Similarly, the logical-independence remark says all descriptors fail to restore sign, but the defined descriptor tuple contains signed net and therefore explicitly restores its sign. G,k alone are sign-blind. Even (n,G,k) does not restore the detailed decomposition: it restores only n and the two sign masses P=(G+n)/2,N=(G−n)/2; many distinct families have those values. “Restore the information ... about decomposition” is overstated.

5. The abstract's “functions of sign-partition alone” must mean sign-class masses, not merely which entries are positive. (2,−1) and (3,−1) have identical sign labels but different k. Use “functions of positive and negative total masses.”

6. “At least a fifth” is numerically false: k1=0.197482...<0.2. Say “about a fifth” or “at least 19.7% at the quoted nominal inputs.” Under input rounding even 19.7% is not a guaranteed lower bound.

7. Hypercharge normalization explanation is incomplete. Under g→lambda g one has alpha²→lambda⁴alpha² and b→b/lambda², so keeping P fixed would multiply c by lambda². Require P→P/lambda² as well (equivalently the alpha² coefficient transforms by lambda⁻⁴). The scalar c is invariant under consistent normalization, but the printed reason does not demonstrate it.

8. “Sign is entirely −b” requires alpha>0; at alpha=0 the channel is zero. The physical sign narrative needs the stated matter contents: nonabelian alone does not imply negative sign in general, since sufficiently much matter reverses b. For these specified C_A,S_F the assertion is correct.

9. The conclusion's assertion that b “coincides with textbook ... only because no fundamental Higgs ...” reverses the earlier correct distinction: omitting the Higgs makes the electroweak b differ from textbook full-SM values. The SU(3) coefficient coincides because the Higgs is colorless.

10. Functional independence is not a global rank-two statement: for amplitude A proportional to n², its differential vanishes at n=0; at zero couplings additional rank degeneracies occur. On strictly positive couplings with n≠0, amplitude and tilt are locally independent. Their joint fibers above are explicit and establish nonidentifiability without overclaiming global differential independence. Fixing alpha3 fixes z because physical alpha3≥0.

11. “No real alphaY at alpha3=.017” in the functional-independence example implicitly holds alpha2 at its nominal value. If alpha2 is free, it can be increased and compensated by a real alphaY. Add the held-fixed parameter.

## Verification

`verify.py` uses only Python's standard library and Fraction, with no imports of production code. It checks exact Level-2 derivation, 2250 rational fiber points spanning both signs and degenerate cases, endpoint and inverse formulas, branch-switch threshold, both levels' sharp bounds, all explicit algebraic counterexamples, and the eight input-rounding vertices. Output is `verification.json`; all checks pass. Proofs above establish the continuous-domain claims; the finite grid is an independent regression check, not their replacement.
