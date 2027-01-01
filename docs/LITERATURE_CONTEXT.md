# Literature context — checked 2027-01-01

This is the current source map. The earlier audit is preserved in [history](history/2026-09/LITERATURE_CONTEXT.md); its citation counts and statements about what was then cited are superseded.

## Thermal and cosmological sources

| Primary source | Location inspected | What it supports |
|---|---|---|
| [Arnold–Zhai, hep-ph/9410360v1](https://arxiv.org/pdf/hep-ph/9410360v1), PRD 51, 1906 (1995) | Eqs. (2.1)–(2.6), pp. 2–3; Eq. (5.1), p. 14 | Massless gauge-plus-fermion free energy, group conventions, order-g² pressure and explicit order-g⁴ logarithms |
| [Turok–Boyle, 2302.00344v1](https://arxiv.org/pdf/2302.00344v1) | Eq. (4), p. 2; Eqs. (13), (15), (16), p. 4 | Three coefficients, trace sign, numerator 3²5³, and explicitly heuristic strong-channel tilt |
| [Buttazzo et al., 1307.3536v4](https://arxiv.org/pdf/1307.3536v4), JHEP 12 (2013) 089 | Eq. (61a–c), p. 16; Fig. 1 and hypercharge convention | Central Planck values g1=.6154, g2=.5055, g3=.4873, with g1=sqrt(5/3)gY |
| [Gynther–Vepsäläinen, hep-ph/0510375v2](https://arxiv.org/pdf/hep-ph/0510375v2) | Eqs. (10)–(12), p. 3; Eq. (20), p. 5 | Scalar-sector running and full-SM pressure structures omitted in the adopted gauge-plus-fermion model |
| [Mihaila–Salomon–Steinhauser, 1201.5868v2](https://arxiv.org/pdf/1201.5868v2) | Eqs. (1), (3), (5), pp. 1–3 | Hypercharge/derivative conventions, mixed higher-loop running; scalar quartic enters at three loops in this SM calculation |
| [Cline–Hell, PRD 114, 045022 (2026)](https://doi.org/10.1103/63ck-c9rh) | Published abstract and bibliographic record | Refereed criticism of the dimension-zero-field mechanism, not a disproof of the elementary decomposition algebra |

The key Arnold–Zhai, Turok–Boyle and Buttazzo equations were visually checked in page images. AZ's arXiv history lists only v1. The audit uses the stated versions, not an inferred later edition. A current search located the TB preprint but no journal edition; no citation-count argument is used to claim novelty.

The trace convention here is `3p−rho`, opposite to the common thermal interaction measure. `S_F` is a Dirac index sum or half a Weyl sum with spectator dimensions. Hypercharge uses `Q=T3+Y`. The scalar-free coefficients differ from full-SM electroweak beta coefficients by the Higgs contribution; restoring a Higgs also changes pressure. Ordinary-SM running couplings are borrowed numbers, not a demonstrated emergent-Higgs matching.

The two derivations of `P=dA(2CA+5SF)/144` are alternative RG-consistent evaluations of one standard thermal contribution. A beta-coefficient split is not a decomposition of the full thermal pressure into pure gauge and pure matter energies. Leading mixed gauge trace terms must not be inferred merely from their lower-order appearance in pressure.

## Classical mathematical framework

[Higham (1993)](https://doi.org/10.1137/0914050), p. 785 following Eq. (2.6), identifies `sum|c_i|/|sum c_i|` as the condition number of summation under componentwise relative perturbations. [Author-hosted paper](https://nhigham.com/wp-content/uploads/2023/10/high93s.pdf). Thus the nonzero-net cancellation index is exactly `1−1/cond`; it is not new. Signed total variation and Jordan masses are standard measure theory (Bogachev, *Measure Theory*, 2007, [DOI](https://doi.org/10.1007/978-3-540-34514-5)). The norm here is not total variation distance between probability distributions.

[Charles F. Manski, *Partial Identification of Probability Distributions* (2003)](https://doi.org/10.1007/b97478) supplies the established conceptual framework: incomplete identification can yield informative ranges under maintained assumptions. The publisher's title, edition, scope and DOI were checked. No theorem from that book is required for the elementary proof here.

Sharp bounds by optimization over observationally compatible configurations long predate this application; for example [Balke–Pearl (1997)](https://doi.org/10.1080/01621459.1997.10474074), with [primary full text](https://ftp.cs.ucla.edu/pub/stat_ser/r199-jasa.pdf). The present problem is simpler: two one-dimensional linear objectives after splitting the absolute-value constraint. No general linear-fractional method is needed.

Prior physical use of signed-measure cancellation across resolutions also exists, e.g. [Ott et al. (1992)](https://users.ictp.it/~krs/pdf/1992_005.pdf); their cancellation exponent is a different quantity. These precedents prevent broad novelty claims while leaving the specific worked formulas useful. The exact model-specific bound was not located in this bounded search. That is not proof of novelty.

The [independent prior-art report](reviews/PRIOR-ART.md) records search scope, additional examples and limitations. Cross-field analogies are not physical equivalences. The manuscript omits gratuitous Dice, gravitational-collapse and other analogies that add no proof or relevant physical interpretation.
