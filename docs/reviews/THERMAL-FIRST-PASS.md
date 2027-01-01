# Independent thermal audit for Elias De Jesús, revision four

Date: 2027-01-01. Scope: entire supplied manuscript read; repository left unchanged. This is an independent check of the thermal derivation and its use in the observation argument, not an assessment of the cosmological mechanism.

## Verdict

The leading gauge-plus-fermion coefficient is correct, and has a straightforward uniform thermal derivation. The manuscript's statement that no simple invariant formula for its prefactors could be found must be removed. There is also a definite amplitude transcription error. Several scope claims require correction before the note is reliable: a beta-function split is not a separation of the whole thermal calculation into pure gauge and matter contributions; arbitrary free-coupling fibers cannot inherit a strong-dominance approximation globally; higher perturbative orders are not refinements preserving the old net. The result is a useful worked diagnostic example, not new thermal physics or new mathematics.

## Primary sources actually checked

* Arnold–Zhai, **hep-ph/9410360v1**, 24 October 1994, downloaded from https://arxiv.org/pdf/hep-ph/9410360v1. Printed/PDF p.14 Eq. (5.1) visually inspected (`az-eq51.png`). Conventions: pp.2–3 Eqs. (2.1)–(2.6). This is a single-group, massless gauge-plus-Dirac-fermion free energy, not a full SM pressure computation.
* Turok–Boyle, **2302.00344v1**, 1 February 2023, downloaded from https://arxiv.org/pdf/2302.00344v1. Printed/PDF p.2 Eq. (4) and surrounding thermodynamic definition visually inspected (`tb-page2.png`); p.4 Eqs. (13), (15), (16) visually inspected (`tb-page4.png`). These are the versions audited, not an assumed later journal edition.
* Gynther–Vepsäläinen, **hep-ph/0510375v2**, 15 December 2005, https://arxiv.org/pdf/hep-ph/0510375v2. Printed p.3 Eqs. (10)–(12) check the scalar contribution to one-loop running; Eq. (20), printed p.5, displays the full pressure's coupling structure. The PDF and extracted text are retained here.
* Mihaila–Salomon–Steinhauser, **1201.5868v2**, 29 May 2012, https://arxiv.org/pdf/1201.5868v2. Eqs. (1), (3), p.1 establish SU(5) hypercharge normalization and the derivative convention; Eq. (5), pp.2–3 exhibits mixed gauge terms and Yukawa terms at two loops and quartic contributions at three loops. Their beta is d(alpha/pi)/d log(mu²), not our d alpha/d log(mu).

## Independent derivation A: two-loop free energy and one-loop running

Let f be the free-energy density, p=−f, rho=f−T df/dT. TB use signature (−+++), so their trace is tau=3p−rho=T df/dT−4f=T^4 d(f/T^4)/d log T. It is the negative of the frequently used interaction measure rho−3p. This convention accounts for the negative QCD coefficient; no negative interaction measure is implied.

AZ Eq. (5.1) gives f/T^4=f0+A g²+O(g³), A=d_A(2 C_A+5 S_F)/288. With mu proportional to T, beta_g=−b g³/(16 pi²)+O(g^5), b=(11 C_A−4 S_F)/3. Hence tau/T^4=2 A g beta_g+O(g^5)=−d_A(2 C_A+5 S_F)b alpha²/144+O(g^5), where alpha=g²/(4 pi). Therefore

    c = −d_A(2 C_A+5 S_F)(11 C_A−4 S_F) alpha²/432,
    P = d_A(2 C_A+5 S_F)/144,       c = −P b alpha².

The g³ plasmon free energy starts contributing to the running trace at g^5, not g³. Thus the displayed trace is leading O(g^4), while its thermal prefactor already comes from O(g²) free energy. Calling its derivation intrinsically a three-loop discovery overstates what is needed.

## Independent derivation B: explicit three-loop logarithms

At fixed renormalized g(mu), combine only the log(mu/(4 pi T)) terms in AZ Eq. (5.1). Their group polynomial is

    L = (22 C_A²+47 C_A S_F−20 S_F²)/3
      = (2 C_A+5 S_F)(11 C_A−4 S_F)/3.

The corresponding term in f/T^4 is d_A g^4 L/(2304 pi²) log(mu/(4 pi T)). Its temperature derivative is its negative coefficient, which after g^4=16 pi² alpha² gives precisely the formula above. The separate g^4 log g term contains no explicit T at fixed g(mu); its running contribution begins at g^6 log g. These are alternative evaluations of the same trace. One must not add the explicit fixed-mu logarithmic derivative to the mu∝T running result and double count.

RG consistency independently gives L=2b(C_A+5S_F/2). No missing S_2F logarithm exists in Eq. (5.1).

## Conventions and limits

1. **Dirac versus Weyl.** AZ use a total Dirac representation: S_F=sum_Dirac T(R), with spectator representation multiplicities included. For a chiral gauge theory at this order use S_F=(1/2)sum_Weyl T(R). A Weyl loop contributes half a Dirac loop. This applies to the parity-even two-loop pressure and one-loop gauge beta coefficient; it does not import every higher-order result for a vectorlike theory unchanged.

2. **SM counts without a fundamental Higgs.** For SU(3), each generation gives a Weyl index 2(1/2)+1/2+1/2=2, hence S_F=3. For SU(2), each generation gives 3(1/2)+1/2=2, hence S_F=3. With Q=T3+Y, one generation's Weyl hypercharge sum is 6(1/6)²+3(2/3)²+3(1/3)²+2(1/2)²+1=10/3; three generations and the Weyl half give S_F=5. RH neutrinos have Y=0. Thus (d_A,C_A,S_F)=(1,0,5),(3,2,3),(8,3,3), producing P=(25/144,19/48,7/6), b=(−20/3,10/3,7), and c/alpha²=(125/108,−95/72,−49/6).

3. **Hypercharge normalization.** If g'=lambda g and Y'=Y/lambda, then alpha'=lambda² alpha, S_F'=S_F/lambda², b'=b/lambda², AND P'=P/lambda². Both prefactors must transform: the manuscript's explanation mentioning only b is incomplete. In GUT normalization lambda²=5/3, S_F'=3, b'=−4, P'=5/48, and c=(5/12)alpha_1²=(125/108)alpha_Y². The thermal coefficient and descriptors are unchanged.

4. **Scalars.** The complex Higgs doublet contributes −(1/3)T(R)=−1/6 to b_2, and −(1/3)sum_complex Y²=−1/6 to b_Y. Thus full SM b_Y=−41/6 and b_2=19/6. But adding a Higgs also changes the O(g²) pressure and adds Yukawa and quartic contributions; it is incorrect to repair the full SM trace merely by changing b while keeping the no-scalar P. Calling the absence of the Higgs 'exactly what the hypothesis requires' is conditional modeling, not a proof of UV matching. Planck-scale couplings imported from ordinary SM running are borrowed inputs, not a self-consistent emergent-Higgs matching calculation supplied by this note. The conclusion's claim that these b values 'coincide with the textbook ... Standard Model' is false for Y and SU(2).

5. **Product groups and mixed orders.** At O(g²) the interacting pressure is additive over factors, with spectator multiplicities inside S_F; at one loop beta_a involves only g_a. Thus the leading pure gauge-plus-fermion trace is additive at O(g^4). Bifundamental fermions do not generate leading mixed alpha_a alpha_b trace terms. Mixed g_a²g_b² pressure terms can first occur at O(g^4); with no scalar/Yukawa sector their trace begins at total O(g^6), together with mixed two-loop running acting on O(g²) pressure. The first correction to a nonabelian leading trace can already be O(g^5) from the plasmon term. In the full SM, running of leading Yukawa/quartic pressure terms produces other leading-order structures. Do not conflate pressure order with trace order. Gauge beta functions acquire mixed gauge and Yukawa dependence at two loops; scalar quartic dependence starts at three loops in the cited SM example. A generic 'beyond one loop' statement must not imply all appear at two loops.

6. **Zero beta.** The derived P remains defined at b=0; there is no 0/0. For a populated factor P>0. At b=0 the O(g^4) trace vanishes although its screening and antiscreening beta pieces can remain nonzero and cancel. This does not establish conformality to all orders. The empty free Abelian theory has P=0 and is the trivial exception to strict positivity. Defining P solely by −c/(alpha² b) needlessly loses the zero-beta case.

7. **What the refinement means.** With TB's operator normalization tau=(beta_alpha/(4 alpha))<F²>_T, the formula implies <F²>_T=8 pi P alpha T^4 at leading order, matching their QCD expression. This is an ordinary thermal consequence, not a new physical identification. Splitting b into gauge and fermion pieces is a motivated one-loop beta-function bookkeeping convention. P itself contains both gauge and fermion thermal interactions. Therefore the six entries are not a decomposition into the complete pure-gauge versus complete matter portions of the free energy or trace, nor separately measurable plasma energies. Prefer 'gauge-loop/fermion-loop beta-coefficient refinement, at fixed thermal factor.'

## Amplitude and tilt checks

TB Eq. (13), p.4 visibly has numerator 3²5³=1125, not 3·253=759. The manuscript's coefficient is low by 759/1125; correcting it multiplies the amplitude by 375/253≈1.48221. The qualitative evenness/blindness arguments and cancellation descriptors are unaffected. N_eff=106 1/4 is conditional on TB's particle content and decoupled stable RH neutrino. Eq. (4) matches the manuscript's three channel coefficients. Eqs. (15) and (16) give the strong-dominance tilt −7 alpha_3/pi and n_s≈0.958. Their use requires both the fixed-temperature spatial-running premise and the separate extrapolation premise described on p.4.

Crucial distinction: taking a temperature/RG derivative of the full c proportional to alpha_3 squared does not derive TB's tilt. Their heuristic holds one plasma factor at background T while only the other factor runs with spatial wavelength. Blindly running both alpha factors would give 4 beta_alpha/alpha in a single-channel squared amplitude, twice their expression.

Exact-rational group checks and a direct numerical check are in `checks.txt`. At the quoted couplings, c=−0.00308176662037 and the corrected Eq. (13) amplitude is 8.67514265863×10^−11, versus 5.85282958036×10^−11 with the manuscript's prefactor. These are the unextrapolated amplitudes; they are not the pivot-scale amplitude in TB Eq. (17).

The formal map (alpha_Y,alpha_2,alpha_3) ↦ (K c²,−7 alpha_3/pi) is mathematically definable on positive coupling space. Its fibers are algebraic fibers of an adopted approximation. They are not established physical observational degeneracies everywhere: changing couplings can invalidate SU(3) dominance, and near net cancellation it is especially untenable to ignore other channels in a logarithmic derivative. Even the manuscript's fixed-c witness alpha_3=0.021 compensates by increasing hypercharge substantially and is not automatically in a quantified validity regime. State the family as a toy extension of the strong-channel prescription, or restrict to a neighborhood with an explicit dominance/error condition. No source derives an exact all-channel tilt for that free family. Do not silently replace TB's tilt by an independently invented running law.

## Additional mandatory claim corrections

* The nonabelian negative sign follows b>0 for the stated fermion content, not nonabelianity alone. Matter-rich nonabelian theories can have b<0. Abelianity alone gives zero for an empty free factor; charged matter gives the positive channel here.
* Higher-order additions change the net, and therefore are not automatically refinements under the manuscript's definition. Limitation L2's claim that adding interaction channels can only raise kappa is unsupported and false in general.
* 'Scale dependence' of a leading evaluation should distinguish changing the physical thermal scale from changing the arbitrary renormalization scale at fixed physical T; exact observables are RG invariant, while truncated expressions have residual dependence.
* Mathematical issues noticed outside this thermal assignment: monotonicity equality/strictness fails at zero net unless restricted, since kappa=1 for every nonzero-gross zero-net family; bounded kappa cannot grow 'unbounded'; at fixed nonzero net there is a minimum 0 and supremum 1, so 'no decomposition-free extremum/supremum' is literally incorrect. These should be addressed by the mathematical audit.

The strongest defensible revision is a transparent worked example using established finite-temperature and signed-sum facts, with a corrected amplitude, explicit conventions and approximation domain, and no unsupported priority claim. The generic P formula strengthens correctness while reducing any claim of novel physics.
