# GRH and more via exercises

## 2 January 2027.  The kernel over the Weil group and the absolute cover

[ATC 45–49](atc.org) explain why a torus enters the conjugacy test and state weight–monodromy over a local field.  [LGN 13–41 and 146–149](lgn.org) distinguish the quoted inputs from the deductions and give exercises on the Galois group of the closure and the fields fixed by its subgroups.

## 2 January 2027.  A seminar on the arithmetic tensor curve

The [seminar plan](atc-seminar.org) divides ATC 1–31 and 43–47 into talks.  Nine sheets in [Part I](atc.org) now spell out more of the definitions and distinguish what they prove from what they quote.

## 1 January 2027.  The construction of the Langlands group

[LGN 13–41](lgn.org) construct the group of the absolute cover and a large equipped world with a theta family.  LGN 146–149 assemble the datum and verify the eight laws using the cover theorem and other quoted inputs.  The 28 new sheets add 330 problems.  Published filenames and tags are unchanged.

| Former LGN numbers | Current LGN numbers |
| --- | --- |
| 1–12 | 1–12 |
| 13–68 | 42–97 |
| 69 | 31 |
| 70–73 | 21–24 |
| 74–121 | 98–145 |

## 1 January 2027.  The group of motions and weight–monodromy

[ATC 1–15](atc.org) construct the group of motions and relate the positions over a prime to places and ramification.  The six Parts already in the workbook are now Parts II–VII, ATC 16–44.  ATC 45–47 study the Weil quotient, sections and the choice of price.  ATC 48–49 deduce weight–monodromy from estimates in Paper V.  The twenty new sheets add 301 problems.

## 1 January 2027.  Reading the arithmetic tensor curve, Parts V–VII

[ATC 32–44](atc.org) now collect the Frobenius conventions in ATC 32 and mark optional sections.  Three new problems express the sign of the functional equation as a product of local constants, bound the reciprocal roots of the Euler polynomials and prove multiplicativity in exact sequences.

## 1 January 2027.  Reading the arithmetic tensor curve, Parts II–IV

The [ATC map](atc-flowchart.html) now shows which earlier chapters each proof uses.  [ATC 16–31](atc.org) mark optional material and add six problems on the action of time, convergence of the prime power sum and functoriality.

## 1 January 2027.  The arithmetic tensor curve, Parts V–VII

ATC 32–37 deduce Hasse–Weil and geometric reciprocity.  ATC 38–42 identify central orders with Selmer dimensions and recover the rank formula for abelian varieties.  ATC 43–44 treat Fontaine–Mazur for labels zero and one.

## 31 December 2026.  Maps for every area

Each goal page and the landing page now link to a map.  The eight new maps show which Parts cite earlier Parts and which sheets cite earlier sheets.  The Artin map links to each statement, Part and sheet, including the side sheet.

## 16 December 2026.  Artin Part II and abc Part I

ART 6–9 prove Theorem I from four statements deferred to later Parts.  A new goal, abc, following OpenAI's proof: ABC 1–3 deduce abc from a bound on separated lists of exceptional triples and state the two results from which it follows.

## 16 December 2026.  Leaner page headers

The landing page now carries the site-wide text and links; the goal pages keep what is proved and one line of links (Map, PDF, Sources); a sheet's link up reads "contents".  The privacy statement has its own page, and the maps are titled GRH map and ERH map.

## 16 December 2026.  Artin's holomorphy conjecture, Part I

ART 1–5 deduce Artin's conjecture and Dedekind's conjecture from ERH and one sharp prime bound (Theorem I), following the Lean proof of Alpöge et al.; Theorem I itself is in preparation.

## 16 December 2026.  GRH and ERH on one site

GRH and ERH via exercises merged into one site, GRH and more via exercises: a landing page, goal pages, area labels (GRH, W, ERH, TEN, CMP), one tag registry; reader progress from the ERH site is imported automatically.

The entries below use the numbering and links of their respective editions.

## GRH history

**Status, 27 November 2026.**  The collection is being extended to cover the complete proof and is updated continuously.  Parts I–V and the side series are stable apart from small corrections.  Parts VI–IX present the whole proof.  Part VI fixes the data and all the objects, and deduces the theorem from Theorems A, B and C.  Each of Parts VII–IX states its theorem in a chapter that deduces it from its inputs, and each input has a sheet.  A sheet proves a simplest instance or a model and the arithmetic of the constants; it then proves the general statement or states it from the Lean code, and ends with the list of what it took as given.

The site is <https://ultronozm.github.io/grh-workbook/>.  Each update appends an entry below, newest first.

### What is proved where

Proved here in general are the deductions: the theorem from A, B and C; Theorem B from three estimates, and the second moment from the estimates for the terms that survive and for the open cell, the link and cut bounds for the data from estimates for size, gain, count and tail, the sieve recurrence and its frequency sum from local bounds, and the normalization of the real Bessel functions from a lower bound for a period and Schur orthogonality; Theorem A from five inputs, including the spanning by short forms from lattice transference and the basis of products of minors, the good projection from translation compatibility and a class count, and the dimension bound for ramified forms from freeness at the enlarged levels, and the divisibility of the composite lift, with its count of gains, collisions and losses, from the bounds for one lift; Theorem C from four inputs, the auxiliary forms from the forms with short lifts, the factorization of the determinant of a chain from three identities for norms of lifts, the cost of one lift from its inputs, and the comparison operator from the statements about the gluing map; the bound for the denominators of projections from a bound for one clearing operator; the bound for the sum of the local losses over all primes, the existence of small twists from the polynomial input and the lemma on roots of unity; and the twisting theorem from small twists, Selmer data on lattices and the systems for Hecke ratios.  Part VIII works out the normal form and the two-place derivative count at 5 for a product of theta functions of one CM curve.  The general normal form for jet series at a non-split prime follows from the one-curve expansion and the theta-product factorization of a standard datum.  The same factorization gives jet integrality away from the primes dividing the cyclotomic conductor.   Three chapters of Part V state the Galois cohomology, crystalline lattice results and local comparison for attached representations used in Part IX.  The count of cocycles behind the tied primes follows from the Greenberg–Wiles formula.  Part VIII proves the root lemma for binary forms in one letter and in the two-letter field model.  What is stated from the Lean code and not proved is listed under [What is taken on trust](https://ultronozm.github.io/grh-workbook/20261127T100000--overview__workbook.html#sec:trust) in the Overview.

### What changed

#### The arithmetic tensor curve, Parts II–IV (1 Jan)

[ATC 16–31](atc.org) follow OpenAI’s series of 30 December 2026.  We deduce the Riemann hypothesis for Hecke characters, then GRH and Ramanujan for unitary cuspidal representations from quoted results.  We recover a representation of the group of motions from two Hecke equations.  In the converse direction a pole detects the required cusp form.  We deduce functoriality and the strong Artin conjecture.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Parts XXV and XXVI (31 Dec)

[LGN 138–141](lgn.org) attach flags to leading digits, average marks over Frobenius elements and define sliding functions.  [LGN 142–145](lgn.org) quote the box theorem, prove that a sliding exponential has an integer exponent and deduce superrigidity for LGN 119 and 128 from four quoted statements.  They identify the quoted results on rational functionals, weights and unitary representations used in LGN 121–122.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Parts XXIII and XXIV (31 Dec)

[LGN 129–133](lgn.org) pass from agreement at almost all primes to agreement at every prime off the level, prove irreducibility and give the descent and splitting arguments quoted in LGN 56 and 123.  [LGN 134–137](lgn.org) lift classical cusp eigenforms to the adèles and recover the trace at the real place and the weight from a two-step functional equation.  LGN 56, 60 and 123 now link to the proofs.

#### Economy pass on the newer areas (31 Dec)

A review for economy and literal wording, of the kind applied earlier to RCC and to LGN 1–12 and 42–60, was applied to LGN 61–92, Artin Part IV, PCV, RMO and SEC: quoted material no problem uses was cut and several statements were restated literally.  No label cited from another sheet changed.

#### The section conjecture, Part I (31 Dec)

[SEC 1–6](sec.org) deduce the section conjecture for proper curves over number fields from results quoted from the anonymous Lean development `constantterm/gln` at commit `9924a35`.  We attach a marked extension to a section, realize it over almost every completion and apply a local-to-global theorem.  Pulling back a place along a field embedding gives the place fixed by the section.  We quote the comparison with curves and the example of a curve of genus at least two over every number field.

#### Reciprocity and motives, Part III (31 Dec)

[RMO 13–19](rmo.org) prove Theorem M on weights and monodromy from Grothendieck's theorem and a bound quoted from `constantterm/gln`.  We deduce the weight–monodromy theorem for the \(\ell\)-adic cohomology of smooth proper varieties over \(p\)-adic fields with \(p\ne\ell\).  We quote the de Rham theorem for semisimple integral pure representations and outline its proof.  For the Jacobian of \(X_0(23)\) we recover Frobenius traces from point counts at \(3\), \(5\) and \(7\) and compute the Euler factor at \(23\) from the two normalized newforms of weight two, level \(23\) and trivial character.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Parts XXI and XXII (30 Dec)

[LGN 123–128](lgn.org) prove triviality on the central section in every weight, the finite image assertion of LGN 56 and the six exponentials theorem.  A quantitative form of Kronecker's theorem gives the approximation modulo one used in LGN 119.  We deduce the persistence estimate of LGN 116 using two results quoted from `constantterm/gln`, superrigidity over \(\mathbb{R}\) and persistence of a nonzero limit.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Parts XIX and XX (30 Dec)

[LGN 114–122](lgn.org) prove the Weil-number theorem and the companion lemma quoted in LGN 55, including the results on traces used in LGN 57.  We quote rationality from the infinity type, estimates and comparisons of traces, and results on approximation and Galois representations.  The Maass form of level 229 and Laplace eigenvalue 1/4 is a running example.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part XVIII (30 Dec)

[LGN 108–113](lgn.org) examine the geometric estimates used in the cover theorem.  We deduce the pairing in LGN 44 from estimates on level sets and prove a lemma for choosing the vectors in LGN 45.  We quote the geometric constructions and the passage to the tree.  In rank at least three we deduce the criterion for nonpersistence in LGN 99 from a construction and a limit of weighted prime sums quoted from `constantterm/gln`.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part XVII (30 Dec)

[LGN 102–107](lgn.org) deduce the transfers used in the construction of the Langlands group from results quoted from `constantterm/gln`.  We descend a product from a Galois closure to the given number field and quote the passage from results on Galois representations to induction and base change.  The proof uses neither the Langlands group nor the Riemann hypothesis of LGN 76–81.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part XVI (30 Dec)

[LGN 98–101](lgn.org) prove the first assertion of the cover theorem of LGN 7 in every rank from geometric estimates and other results quoted from `constantterm/gln`.  We first represent the Satake systems of cuspidal eigenforms over \(\mathbb{Q}(i)\), descend to \(\mathbb{Q}\) and pass to every number field by averaging over Hecke characters.  We then prove irreducibility on each absolute cover.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Parts III and V (30 Dec)

[LGN 21–24 and 31](lgn.org) deduce both existence assertions of LGN 6 from results quoted from `constantterm/gln`.  We obtain a large equipped world with a theta family.  For any theta family in a large world we prove that the fields of its Lie covers form a countable set and deduce the existence of an absolute cover.  The countability argument uses the Riemann hypothesis for \(\zeta\) from RCC 1–24.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part XV (30 Dec)

[LGN 93–97](lgn.org) deduce from Theorem A and other results quoted from `constantterm/gln` that the spectrum of \(\mathrm{SL}_2\) at a finite place of residue field size \(q\) consists of the unit circle and \(q^{\pm1}\).  For \(\mathrm{GL}_n\) we obtain the absolute values of the parameters from a partition of \(n\).  We quote Theorem F on generic temperedness and examine the estimate for Steinberg vectors in a two-dimensional example.  [RMO 16](rmo.org) now includes selected consequences of `Results.periodRings`.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part XIV (30 Dec)

[LGN 87–92](lgn.org) relate the points of \(y^2=x^3-x\) in a world to zeros of the completed Riemann zeta function.  From a multiplicity bound quoted from `constantterm/gln` we deduce that the dimension of the eigenspace of the flow with exponent \(s\) is at most the multiplicity of the zero at \(s\).  We quote equality in a hard world in characteristic zero and show in an example that the eigenspaces with \(|\operatorname{Im}s|<100\) span a space of dimension \(58\).  We also show that exponents paired nontrivially by the cup product sum to one and compute the mass of each nonzero level for the integral of the crossing measures.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part XIII (30 Dec)

[LGN 82–86](lgn.org) complete the discussion of Laplace eigenvalue \(1/4\) in LGN 60.  We prove that if \(T_nf=\lambda f\) for one \(n\ge1\) and a nonzero Maass form \(f\) of Laplace eigenvalue \(1/4\), then \(\lambda\) is an algebraic integer.  Two theorems quoted from `constantterm/gln` give the correspondence between normal newforms of eigenvalue \(1/4\) and irreducible even two-dimensional Artin representations over \(\mathbb{Q}\) up to conjugation.  For a continuous \(\ell\)-adic Galois representation over a number field unramified outside finitely many places, we deduce finiteness of the image from finiteness of inertia above \(\ell\), using two quoted results and the Chebotarev density theorem.

#### Reciprocity and motives, Parts I and II (30 Dec)

The twelve sheets on [reciprocity and motives](rmo.org) follow the anonymous Lean development `constantterm/gln` at commit `9924a35`.  RMO 1–5 recover local factors from point counts, specialize the Hasse–Weil theorem and compute three Sato–Tate distributions for elliptic curves.  RMO 6–11 prove Theorem R from quoted results.  We induce the trace to the absolute Galois group of the rationals, deduce integrality of the masses in the explicit formula from positivity and compute the order of the pole from a mean over primes.  RMO 12 compares two completions and lists the results proved and quoted in both Parts.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part XII (30 Dec)

[LGN 76–81](lgn.org) deduce that the partial \(L\)-function of a cuspidal eigenform of rank at least two over a number field is entire and has no zeros in \(\operatorname{Re}s>1/2\).  From a hypothetical zero in the strip we obtain two classes whose pairing is nonzero by a calculation with moments and zero by a sign estimate.  We quote the analytic inputs, the construction of the classes, the moment identities, a nonvanishing criterion and the sign estimate from `constantterm/gln`.  The result over the rationals enters the proof of law (vi) of Part I.

#### The p-curvature conjecture, Parts I–III (30 Dec)

The twelve sheets on [the p-curvature conjecture](pcv.org) follow the anonymous Lean development `constantterm/gln` at commit `9924a35`.  PCV 1–6 introduce the test for algebraic solutions on the line and deduce the statements of Grothendieck and Katz in several variables using five quoted implications.  PCV 7–9 reduce the theorem on the line to irreducible systems.  PCV 10–12 use quoted results on monodromy, conjugate systems and Frobenius to bound the orders of ratios of eigenvalues.  A trace relation quoted from the same source then gives algebraicity.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Parts X and XI (30 Dec)

[LGN 67–71](lgn.org) deduce the Ramanujan bound at every unramified place and GRH for partial Euler products of forms and pairs of forms from the laws of a Langlands group.  With additional results quoted from `constantterm/gln` we obtain Selberg's bound and equidistribution of Frobenius conjugacy classes in logarithmic mean.  [LGN 72–75](lgn.org) give two deductions of the Ramanujan bound with Hecke equations at just one finite place, without assuming a Langlands group.  One uses bounded power sums and a quoted transfer, the other a sign theorem for intersection numbers and the Hermite form.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part IX (30 Dec)

[LGN 61–66](lgn.org) attach a cuspidal automorphic representation to a continuous irreducible \(\ell\)-adic Galois representation over a number field, unramified at almost all finite places and de Rham above \(\ell\).  Prescribed splitting and quadratic twists recover a single form over the number field from lists of forms over the rationals.  We deduce the result over the rationals from the case of abelian CM fields.  For these fields we quote from `constantterm/gln` a criterion for cuspidality and the results that verify its hypotheses.

#### Artin Part IV.  Strong Artin (30 Dec)

[ART 29–33](artin.org) attach a cuspidal representation to each irreducible Artin representation over a number field.  A pairing of power sums reduces an integral combination of power sums of cusp forms to the power sums of one form up to sign.  We quote orthogonality, induction in rank one, the local parameters at the remaining places and the entireness of a completed Euler product from `constantterm/gln`.  We deduce Artin's holomorphy conjecture and Dedekind's conjecture.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part VIII (30 Dec)

[LGN 54–60](lgn.org) attach irreducible \(\ell\)-adic Galois representations to L-algebraic cuspidal automorphic representations over number fields.  The sheets describe the proof of the companion lemma in `constantterm/gln` and deduce irreducibility from quoted results on Satake traces and pure representations.  For a Maass cusp eigenform of Laplace eigenvalue \(1/4\) we obtain an Artin representation from a theorem quoted for rank-two eigenforms and prove that complex conjugation has determinant one.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part VII (30 Dec)

[LGN 48–53](lgn.org) deduce functoriality by composing Shapiro's homomorphism with representations of the \(L\)-group.  The sheets treat base change, induction and Asai lifts and show how real twists of the inputs affect the lift.  The construction of a lift with prescribed local parameters at every place uses compatibility with the local correspondence and comparisons of local parameters quoted from `constantterm/gln`.  We also quote uniqueness up to local isomorphism from the same source.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part VI (30 Dec)

[LGN 42–47](lgn.org) attach to a Maass cusp eigenform for \(\mathrm{SL}_2(\mathbb{Z})\) a continuous irreducible representation of the compact kernel of an absolute cover into \(\mathrm{SU}(2)\).  At almost every prime, the normalized Hecke eigenvalue is the trace of every Frobenius element translated into the kernel.  The argument uses geometric and analytic results quoted from `constantterm/gln` and is independent of the cover theorem in LGN 7.

#### Economy pass on RCC 10–24 and LGN 1–12 (29 Dec)

A review for economy and literal wording cut quoted material no problem uses (notably in LGN 4 and RCC 19–20), made several statements conditional where they depend on unstated hypotheses, and replaced predicates by computations where a number was available.  No label cited from another sheet changed.

#### Langlands for GL<sub>n</sub> via the Gaussian model, Part I (29 Dec)

The new [Langlands area](lgn.org) opens with twelve sheets on definitions, following the anonymous Lean development `constantterm/gln` at commit `9924a35`.  LGN 1–5 give the datum and eight laws of a Langlands group, describe local parameters and compare the group of an absolute cover with a Langlands group.  LGN 6–7 build on RCC 17–18 to define covers and state the cover theorem for cusp forms.  LGN 8–12 introduce bands and Gaussian charts and work out examples of Theorem D in rank one.

#### Codes and curves, Parts III–V (29 Dec)

Fifteen new sheets bring the area to 24.  Part V (RCC 24) deduces the crossing obstruction from Theorem O(a) of ZH 13.  Part IV (RCC 17–23) uses it to construct a code by polynomial interpolation for each character of the idele class group.  Part III (RCC 10–16) passes from the code to a curve, obtains exact returns on closed orbits and supplies the spaces of sections used in Part II.  RCC 6 and 7 now identify the sections and the local conditions on them.  The goal page follows the proof through the prime bound to the Riemann hypothesis for \(\zeta\) and lists the inputs quoted from the Lean development and elsewhere.

#### New area: the Riemann hypothesis via codes and curves (29 Dec)

Nine sheets, RCC 1–9, after the anonymous Lean development `constantterm/gln` (commit `9924a35`, Apache 2.0), which has no paper.  Part I (RCC 1–4) deduces the Riemann hypothesis for \(\zeta\), and that no Hecke \(L\)-function of a number field has a zero in \(\operatorname{Re}s>1/2\), from one upper bound for sums over the primes in a short interval, with error \(\sqrt{X}\).  Part II (RCC 5–9) proves the bound from statements about spaces of sections and closed orbits that it quotes from the Lean.  The page of the ERH area points to the new one.

#### BSD Parts VII–IX and the rest of Part IV (29 Dec)

Twenty-three sheets.  Part IV gains six chapters (BSD 22–27): the cohomology on two axes is determined by the sections at divisors with null seam and nonnegative widths, and the inequality for mixed differences, which BSD 21 quoted, is proved from the explicit formula for two seams and rules of the paper that are quoted.  Part VII (BSD 39–43) proves the cancellation of Frobenius traces, statement F of Part I, from a quoted bound for Fourier transforms on bands of frequencies, and a second time over \(\mathbb{Q}_{\ell}\) from the quoted allocation of digits.  Part VIII (BSD 44–49) proves that \(L(A/K,\tau,s)\) vanishes at \(s=1\) to the order of the multiplicity of \(\tau\) in the points, with the leading coefficient when the character of \(\tau\) has rational values; for the other characters it quotes one theorem.  Part IX (BSD 50–55) proves that the Tate–Shafarevich group is finite, from the quoted packing theorem and three quoted statements about one arithmetic construction.  The three statements of Part I are now proved on the sheets from quoted statements; BSD 1, 4 and 5 say where.  The new chapters of Part IV renumber Parts V and VI, from BSD 22–32 to BSD 28–38; tags and links are unchanged.

#### BSD Parts V–VI (27 Dec)

Eleven sheets.  Part V (BSD 22–26) proves the Euler reading, which Part III quoted, and that \(P_A=\log\lvert L(A,1+z)\rvert\) where the Euler product converges, which BSD 11 quoted, from eight quoted theorems.  Part VI (BSD 27–32) proves the central reading and the theorem of BSD 11 on the degree at the center, from three quoted theorems on potentials and quoted statements about an extension of \(A\) by copies of the multiplicative group.  Correction to BSD 16: in the Euler reading and in Theorem C, the common system includes the components of the isogeny \(\phi\), those of a homomorphism \(\phi'\) with \(\phi'\circ\phi\) a multiplication by a positive integer, and their conjugates.

#### BSD Parts II–IV and Artin Part III (27 Dec)

Fifteen sheets.  BSD 11–12 complete Part II: the absolute value of the leading coefficient, which Part I assumed, from three quoted statements about a function \(P_A\).  Part III (BSD 13–16) proves the theorem on the value of a quotient from the section potential, harmonicity and two readings of one function, all quoted, and the Riemann hypothesis for elliptic curves.  Part IV (BSD 17–21) states the Riemann–Roch theorem on two arithmetic axes of Synthetic arithmetic cohomology I and proves that its correction term is the energy, a sum over zeros of Artin \(L\)-functions.  Artin Part III (ART 25–28) proves the positive interpolation that Part IV uses, after OpenAI's paper on Artin holomorphy.

#### New area: the Birch and Swinnerton-Dyer formula (27 Dec)

Ten sheets, BSD 1–10, after OpenAI's papers of 25 December 2026.  Part I (BSD 1–6) deduces the formula for the leading coefficient of \(L(A/K,s)\) at \(s=1\), for every abelian variety over a number field, from three statements that it does not prove: the absolute value of the coefficient, a bound for sums of Frobenius traces, and the finiteness of the Tate–Shafarevich group.  Part II (BSD 7–10, to be continued) gives a second proof for elliptic curves over \(\mathbb{Q}\) from the value of a quotient of \(L\)-functions, and computes every term for curves of conductors 389 and 800.  The \(L\)-function is continued from the right; no functional equation is claimed.

#### ERH Part XXII: the upper bound from the counted primes (26 Dec)

Nine new sheets, ZH 36–44, prove Theorem U, the upper bound that Part XXI quoted.  The proof uses Theorem P, the input M and Theorem D as stated in Part XXI, and one more statement about the table, Lemma 70 of Zhuang's paper (Theorem D′), quoted in ZH 42.  Theorem T now rests on four quoted statements: P, D, D′ and the statements of M that Part IV does not prove.  Part XXI, ZH 12 and the map of Parts XVIII–XXII point to the new Part.

#### ERH Part XXI: Theorem T from two bounds (26 Dec)

Five new sheets, ZH 31–35, deduce Theorem T of Part XVIII from a lower bound (Theorem L) and an upper bound (Theorem U) for the rates of finitely many sectors.  Theorem L is proved from statements quoted from Zhuang's paper: Theorem P (prices over \(\mathbb{Q}\), at primes and over \(\mathbb{F}_2\)), Theorem D (the table) and the input M, part of which is proved in Part IV.  Theorem U is quoted; its proof is not yet on the sheets.  ZH 12 and the map of Parts XVIII–XXI point to the new Part.

#### Second reading round on three ERH targets (26 Dec)

Sensors, pressure and copying (ERH 13, 26, 27): covers now come after pressure in ERH 13, and ERH 27 works one sensor, the tent, with the Bose measure as a density.  The arithmetic black box (ERH 12, 18, 19): ERH 19 evaluates a sector at a place and gives a certified-tag example from \(z^p\equiv z\); its sentence "one active facet" was wrong (every sensor has at least two) and is corrected.  The PNT reproof (ERH 34–37): ERH 35 now copies through ERH 13's cover lemma, without Part IV, and ERH 36 says what the activation inequality is.

#### Reading routes through Zhuang's route (26 Dec)

ERH Parts XVIII–XX were revised for three reading goals: what Theorem T says and why it implies RH (a classical account in ZH 1, a worked model with poles \(2\pm2i\) in ZH 6, the explicit formula in ZH 5); what Zhuang's finite prices are and where the excerpt stops (a dictionary with Parts VIII–XI and the remaining steps, ZH 12); and the architecture of the proof of Theorem O (an overview and a comparison with Parts XII–XVII in ZH 13, the choice of constants in ZH 30, a recurring example in ZH 14–16).

#### Writing pass on Zhuang's route (26 Dec)

ERH Parts XVIII–XX (ZH 1–30) had a writing pass.  ZH 26 §2 bounded the volume of every term of the last list; the bound holds for the terms that pass the earlier tests, and the statements now say so.

#### Zhuang's route joins the ERH sheets (24 Dec)

The area "RH from a test on primes" is now ERH Parts XVIII–XX, an alternative route for \(\zeta\) after Zhuang's paper: Part XVIII (formerly RQ 1–7), Part XIX, the excerpt from the price machinery (formerly RQ 8–12), and Part XX, Theorem O (formerly OB 1–18), numbered ZH 1–30.  The ERH page states the route and carries the credit; the old contents page and map answer their URLs with a pointer, and the map is now zhuang-flowchart.html.  Sheets, labels and tags are unchanged.

#### The RH area on Zhuang's second version (24 Dec)

The RH area now follows the second version of Zhuang's paper (commit 72c2dc6).  Theorem T is its Theorem 2, which bounds the logarithmic length of the exceptional dilations; RQ 1–7 are rewritten for it.  The excerpt has five sheets (RQ 8–12; RQ 9 and RQ 10 are new) and still ends at the margin on four sites, a first step of the proof of Theorem T.  Theorem O (OB 1) has two parts, v2's "no length passes" and the approximation form that TEN 37 recalls; its proof uses two lemmas of RQ 9–10, and the sheet "Precision along a branch" is withdrawn, so the Part has 18 sheets.  Guide, goal page, Map and TEN 37–38 cite v2.

#### Zhuang's second version (24 Dec)

Zhuang's second version (commit 72c2dc6) changes the statements the RH area cites and their numbering.  The area keeps citing the first version (commit f35fdb9), whose statements and Lean links remain valid; the bibliographies, the goal page and the attribution links now say so.

#### Two more reading routes (24 Dec)

ERH 1 now states the chain from S1–S4 to ERH with where each is proved, and why the required excess sits just above \(X^{-1/2}\); ERH 8 gives the correct reason one band must serve all dilations; ERH 9 has a worked case: a hypothetical zero at \(3/4\) producing an excess of inert primes.  TEN 1–5 carry two running examples from ERH 2 (shared labels on a triangle, a matrix on two points), TEN 1's plan lists every rule evaluated on them, and TEN 1 states the definition at a finite place.

#### Every changed statement rechecked (24 Dec)

All 2197 labeled statements reworded since 23 Dec were compared with their earlier text: the mathematics is unchanged or deliberately corrected everywhere except one problem in ERH 27, whose rewording had turned 'there is a linear map' into 'every linear map'; it is restored.

#### Side sheets X7–X8 checked against the Lean (24 Dec)

X7's Lean remark now says the Lean's hypothesis covers prices on \(\mathbb{R}^e\) for arbitrarily large \(e\) over each \(\mathbb{Z}/p\); X8's says the Lean's separation step uses \(6M\) copies where the sheet proves \(5M\).  The Elliptic sheets and the other side sheets match their Lean.

#### Artin, abc and RH areas checked against the Lean (24 Dec)

Every Lean-cited statement in ART 1–24 (Sernau's Lean), ABC 1–34 (OpenAI's) and RQ 1–10, OB 1–19 (Zhuang's) was compared with its declaration; none disagrees.  The openings of ART 19, 20 and 23 now state Theorem Tr with its hypothesis of nondecreasing weights, and eight Lean remarks in the abc area say exactly how the Lean differs (ABC 31 had misstated a constant).

#### ERH area checked against OpenAI's Lean (24 Dec)

Every Lean-cited statement in ERH 1–58 and TEN 1–38 was compared with its declaration; none disagrees.  Three Lean remarks now say exactly where the Lean differs: ERH 1 (the bounds the Lean's regular data omits) and ERH 18, 36 (the Lean's gain law has \(4e^{-r/2}\) where the sheets prove \(e^{-r/2}\)).

#### GRH Parts I–VI checked against the Lean (24 Dec)

Every Lean-cited statement in GRH Parts I–VI was compared with its declaration.  In "The bound is attained" a sentence claimed sparsity limits near pairs at every prime; as in the Lean, near pairs occur only at inert primes and none at \(p=d\), and the sheet now says so.  Two Lean remarks were corrected (the hypotheses of IsPolar; standard fillings versus WeylIndex).  GRH 42's quotations of Theorems A, B and C and its final deduction match the Lean.

#### GRH Parts VII–IX checked against the Lean (24 Dec)

Every statement in GRH Parts VII–IX that cites a Lean declaration was compared with it.  One definition differed: the triangle-cost condition in "The cost of a clearing operator" is now the Lean's condition on a module of cocycles, with the Fitting estimate stated as its consequence.  Theorems A, B and C as quoted in GRH 42 match; statements sharper than the Lean are proved on the sheets.  Three line pointers corrected.

#### Two corrections checked against the Lean (24 Dec)

GRH 112: the release bound now ends \(\le e_{\mathcal{O}}\,\mathrm{bd}(T)\), as in the Lean; GRH 84: the maps \(\iota_i\) are as in the Lean.  GRH 95's pointer is corrected (its identity is exact).  One-sentence clarifications of "modulus", "strict Selmer group" and "wire".

#### Consistency across each Part (24 Dec)

Each Part was read in order to remove inconsistencies left by independent edits: one object under two names, letters whose meaning drifted between neighboring sheets, recalls that no longer matched their source (for example a lost factor \(\log p\) in an ERH 24 recall, a too-wide strip in ERH 52, an ordinary-floor condition in GRH 58), and guide entries that described earlier versions of their sheets.

#### Side sheets and a second check of the writing (24 Dec)

Writing passes on the side sheets X1–X4 and the GRH side series (one false phrasing in X1 corrected); a second sampled check of the overnight writing passes found them better than the first round and fixed fourteen sentences split around a filler verb.

#### Writing passes on GRH Parts VIII–IX (24 Dec)

GRH Parts VIII–IX (Theorems A and C) were rewritten sentence by sentence; every edit touching a statement was checked against the sheets and the Lean formalization (18 corrected), and terms used without definition (packing scale, Frobenius substitution, deep rows, projected data, Kummer chart, tied rows, cone vector, row-fixing level) are now defined from the Lean.

#### Writing passes on GRH Part VII and ABC 5–34 (24 Dec)

GRH Part VII (Theorem B) and ABC 5–34 were rewritten sentence by sentence for clarity and brevity; every edit touching a statement was checked against the sheets and sources (one ABC opening question had the direction of an inequality wrong and now has it right).

#### Loose ends from the writing passes (24 Dec)

Each writing pass left a list of points it could not fix without touching mathematics or structure.  Those that could be settled with certainty from the sources were fixed: loose sentences made literal and true (one false closing claim in TEN 24 now has its missing hypothesis), statements moved before the problems that use them, prose definitions put in definition environments, proof sketches moved out of Facts, letter clashes within sheets resolved, and pinpoints added where a copy could be checked.  The rest are listed in the logs for later.

#### Writing passes on GRH Parts III–VI (24 Dec)

GRH Parts III–VI (divisibility at inert primes, sizes and periods, denominators and congruences, the data) were rewritten sentence by sentence for clarity: openings say what each section does, terms are defined where first used, the black-box sheets state their quoted results with pinpoints, and a few letter clashes within sheets are resolved.  No statement changed.

#### Three applications of the Euclidean geometry of tensors (24 Dec)

New side sheets: X7, One price for many cuts (the grid state sum is in VNP and not in VP, quoting the Euclidean prices in \(\mathbb{R}^e\)); X8, Nine fourths from polynomial multiplication (\(\omega\le9/4\) over \(\mathbb{C}\)); X9, A character table on a rectangle (the price test that tells the Fourier transform from sparse matrices).  The RH area now has a Map.  Writing passes on ART 7–24.

#### Reading routes after a fresh read (24 Dec)

ERH 13 and 27: why a cover frees a power leg, the chain from a pressure bound to a copy, and a new problem deducing the sensor form of the copy lemma.  ERH 34–37: why the trivial bound never contradicts the recovery bound, and what the choice of \(\kappa\) balances.  ERH 12, 18, 19: what replaces the minor for tensors, the activation inequality as a product formula, and fewer restatements.  Five tags for restated results that are now sentences were retired.

#### RH from a test on primes; writing passes (24 Dec)

New area: the Riemann hypothesis for \(\zeta\) from a test on primes (RQ 1–10), after S. Zhuang, with Theorem O (OB 1–19), and TEN 37–38, a second route to the modular plane through Theorem O.  Writing passes on ERH 38–58 and TEN 10–34 (under amended rules: no net growth beyond a few percent), tightening of the sheets revised tonight, and in the Artin area the profile \(\mathbf{1}_{n;(\mathrm{lo},\mathrm{hi}]}\) is now a slab and ART 15's weights are multipliers.

#### New area: the Riemann hypothesis for ζ from a test on primes (23 Dec)

Twenty-nine sheets after Siyuan Zhuang's paper (CC BY 4.0).  Part I (RQ 1–7) deduces the Riemann hypothesis from a finite test on the masses \(\frac{p-1}{p^2}\log p\) of primes in moved cells, Theorem T, which it deduces from Theorem 2 of the paper and does not otherwise prove: averaging over the placements bounds the coefficients of a power series with a pole for each zero of \(\zeta\) to the right of the critical line, and choosing the phase bounds its radius of convergence below.  RQ 8–10 are an excerpt from the proof of Theorem 2 of the paper: prices of tensors, prices on any finite list from a failed comparison, and a margin between the three pairings of four sites from Theorem O.  OB 1–19 prove Theorem O: no short signed sum of side tables approximates the diagonal test.  In ERH Part XI, TEN 37–38 use Theorem O for a second proof of the modular plane.

#### Reductions, reading routes and writing (23 Dec, night)

Each area's reduction was audited and made explicit: target stated once, inputs listed with where they are proved (ERH, abc, Elliptic, plus the GRH and Artin fixes published earlier).  ERH 12, 18, 19 now open the arithmetic black box (the activation inequality and the adelic comparison inside it, with one running matrix example); ERH 13, 26, 27 tie sensors, pressure and copying together (a copy from powers at a point; the tent as running example); ERH 34 has a one-page map of the proof that \(\zeta(1+it)\ne0\).  The abc area no longer assumes a totally imaginary field, and Parts I and III work over \(\mathbb{Q}\).  Writing passes on ERH 1–33, TEN 1–9, GRH Parts I–II, ART 1–6, EC 1–12 and ABC 1–4.  The warm-ups are now the Side sheets X1–X6, with two new function-field sheets after a suggestion of W. Sawin.

#### ERH side sheets (23 Dec)

The ERH warm-ups are now side sheets, X1–X4, listed after the Parts; the proof does not use them.  Two new side sheets follow a suggestion of W. Sawin and give a function-field model of the two errors in TEN 34: X5 proves a sharp lower bound for the rank of a matrix over \(k(t)\) with both errors, and X6 a degeneration theorem for tensors, with prices on a triangle as an application.

#### Clean reductions: GRH and Artin (23 Dec)

GRH Part I now states the theorem and what remains; GRH 1's closing problem is the instance the proof supplies (\(q_0=18480M\)); the Overview's table of Parts is corrected; GRH 42 and 43 say where the sheets and the Lean source differ in exponents.  ART 1 lists the four theorems Part I rests on; the guide entry for ART 2 gives the error term.

#### Artin Part II tidied (23 Dec)

ART 7–24 were tidied against the feedback catalogue, cold-audited, and re-checked line by line against the earlier text.  Proof sketches were kept short; Theorem Tr is cited, and ART 21 states it with both hypotheses; citation pinpoints added in the tidy were checked against the sources.

#### Elliptic RH area tidied (23 Dec)

EC 1–12 were tidied against the feedback catalogue, cold-audited, and re-checked line by line against the earlier text; proof sketches were kept short, and citation pinpoints added in the tidy were checked against the sources (two Deligne and one BSD reference corrected).  The guide's EC 2 entry now says that the function-field sum is bounded after subtracting the contribution of any poles.

#### Artin Part I tidied (23 Dec)

ART 1–6 were tidied against the feedback catalogue, cold-audited, and re-checked line by line against the earlier text.  Openings now state the aim; terms are defined before use; citation pinpoints added in the tidy were checked against the sources (one Neukirch reference corrected, one Washington reference returned to the chapter).

#### ERH 13: computing a pressure (23 Dec)

ERH 13 §3 now has two problems on the example with entries \(2^n,3^n\): the rates of short sectors, and a positive rate at length 3.  Two optional problems after Definition 13.3.1 bound the ranks of its sectors by binomial sums and compute its pressure exactly.

#### 23 December 2026. ERH Parts V–VII tidied

Parts V (the line Re s = 1), VI (the construction) and VII (the high digits) recall their inputs by statement instead of retelling them, give each repeated statement one home (the copy bound, the digit theorem, the mirror bound), and keep their opening questions; audits restored what a first pass had over-edited.  In ERH 35 a high tent near \(S\) is now defined.

#### 23 December 2026. ERH Parts III and IV tidied; ERH 13 revised

Parts III and IV recall their inputs by statement, keep their opening questions, and no longer restate each other's definitions; audits restored statements and hypotheses that a first pass had reduced to pointers.  ERH 13 now introduces an unmarked array before pressure, as a function on a product of index sets with placement and degree scores, works a small example (entries \(2^n,3^n\)), defines the sensor array with every index and score visible, and uses exactly one statement from Part IV, quoted in full.

#### 23 December 2026. ERH Part II tidied

Part II (from a zero to an excess of primes) recalls Part I's objects by reference instead of restating them, removes background a specialist does not need, and keeps its opening questions; an audit reverted the over-edits of a first pass.  ERH 11 now says what a top field is.

#### 23 December 2026. ERH Part I tidied

Part I keeps its structure and the owner's recent wording; the tidy names the fundamental band and the prime excess in definitions, aligns the vocabulary with the TEN sheets (signal, holds), and removes restated recalls.  An audit reverted the over-edits of a first pass (opening questions, split displays, purpose sentences).  ERH 3 Section 3 is unchanged pending the owner's decision on the word label.

#### 23 December 2026. TEN 3, Section 4, reworked from a reader's feedback

Section 4 of TEN 3 now displays the sum the local maps act on before they are defined, isolates the interpolation in one term with the product \(P_x(y)\) of the new vectors, uses the substitution \(y=x+tu\) so that the new points use a fixed map, and does one copy before tensor powers, which enter only where their cost \(O(1/N)\) per copy becomes visible.  CONTRIBUTING has a matching rule.

#### 23 December 2026. Part XI (TEN 34–36) tidied

Part XI brought to the same standard, within the parts that stay on the main path: TEN 34 Section 1, TEN 35 Sections 1–3 and TEN 36.  The Part's notation lives in TEN 34 Section 1, which now has a Plan of Part XI.  TEN 35 and TEN 36 cite it instead of restating it, and their reruns of TEN 31–33 say so and cite the first proofs.  The statements used by the planned bridge from Theorem O to the modular plane are unchanged.

#### 23 December 2026. Part X (TEN 19–33) tidied

Part X brought to the standard of Parts VIII and IX.  Its notation is stated once, in TEN 19, which now opens with a Plan of the Part.  The norm at a place is \(\lVert T\rVert_v\) throughout.  Blocked comparison is repaired at its home in TEN 25, with *blocked terms* defined, and later sheets recall it in one paragraph instead of copying it.  A theorem quoted in one sheet and proved in another has one wording.  Proofs that rerun an earlier argument (TEN 31, 32) say so and cite it.  Openings name the theorem each sheet proves, and the telegraphic instructions of TEN 27–29 are rewritten as statements.  The statements of TEN 29–30 and of the rational plane in TEN 31 are unchanged.  TEN 19's adelic theorem now states the absolute convergence its proof establishes.

#### 22 December 2026. Part IX (TEN 10–18) tidied

Part IX brought to the standard of Part VIII.  Each object has one home, recalled elsewhere in one line: spectral space, width and extension in TEN 10 (new: the rescaled ultralimit and the midpoint), segments in TEN 14, CAT(0) in TEN 15, factorizations in TEN 16.  The shifted crossing theorem and the theorem on one block are stated identically wherever they appear.  TEN 14 §2 now checks that the proof of joint convexity in TEN 2 applies instead of running it again, and TEN 12 states the theorem of TEN 14 that it uses at the start.  The functional is "associated with \((\chi,a)\)" throughout ("scale" is reserved for rescaling).  Proofs are tightened in TEN 10 (width with coincident legs), TEN 13 (block inclusion), TEN 14 (midpoint example), TEN 15 (triangle comparison, admissible representatives) and TEN 18 (operator indexing).  No statement changed.

#### 22 December 2026. Part VIII (TEN 1–9) tidied

The rest of Part VIII brought to the standard of TEN 3.  Recalls of objects defined elsewhere (the conditions (G1)–(G6), width and soft maximum, spectral points, the copy bound, contexts) are one line with a reference instead of a restatement in each sheet.  Vocabulary and notation are uniform across the Part (signal, holds, index set; points \(z\in S\) in the plane).  A result proved twice (TEN 6 and TEN 7) is proved once.  Openings say what each section is for, and problems that were lists of instructions state one task, with the method in the hints.  Small corrections: the Plan in TEN 1 now states the knowledge theorem exactly, and the erasure map in TEN 6 and the ghost-component argument in TEN 9 are corrected.  TEN 6 is renamed *Reading a signal in a finite group*.  Three numbered environments that only pointed to another sheet became prose, and their tags are retired.  References in other sheets now point to the defining sheet.

#### 22 December 2026. TEN 3 tidied

TEN 3 (Copying a common label) brought to the standards of the other sheets.  Its vocabulary now follows ERH 4 (signal, holds, index, index set), and it recalls ERH 4's objects instead of redefining them.  The context and the copy have complete definitions (`def:context`, new `def:context-copy`).  The section openings say what each section is for.  The copy bound is stated with two cleanly separated cases, and long problems are split.  Statements, bounds and labels are unchanged.  Three sheets that cited the old wording (W3, TEN ranks of cuts, the abc test sheet) were updated.

#### 20 December 2026. Elliptic curves, Part II: the rank and the order of vanishing

Six sheets (EC 7–12) after OpenAI's paper on the Birch and Swinnerton-Dyer conjecture.  Part II deduces \(\operatorname{rank}E(\mathbb{Q})=\operatorname{ord}_{s=1}L(E,s)\) from statements it does not prove, one for each inequality: a lower bound by the rank for a sum over prime powers (EC 9, with a strengthening of the saving inequality), and the existence of as many independent rational points as the order of vanishing (EC 12).  It proves that the mean of that sum tends to the order of vanishing (EC 10–11), and works out the model over a function field (EC 8).

#### 20 December 2026. New area: the Riemann hypothesis for elliptic curves, Part I

Six sheets (EC 1–6) after OpenAI's paper of 19 December 2026.  Part I deduces the Riemann hypothesis for an elliptic curve over \(\mathbb{Q}\) from one inequality that it states and does not prove, the saving inequality of EC 4, and from the Riemann hypothesis for \(\zeta\) (Artin and ERH areas).  EC 2 and EC 3 work out the models over finite fields (an elliptic surface; the square of an elliptic curve), and EC 6 reads the order of vanishing at \(s=1\) off a weighted count of prime powers.

#### 19 December 2026. Artin, Part II: the Castelnuovo–Severi inequality

Part II (ART 7–24) proves the Castelnuovo–Severi inequality for primes from one theorem that the sheets do not prove: the existence of a filtration cone, a space of filtrations with heights and local pairings subject to laws K1–K24 and to a few cited statements, which the Map lists.  Its two halves are an index inequality, from the product formula and the action of Frobenius on digit points, and an upper bound for the height of a stack of windows with exact constant one, from the capacity of four quadrant discs, a chain of tents and the entropy of a tree.

#### 19 December 2026. Artin, rebuilt on Sernau's rewriting

The Artin sheets are rebuilt around one inequality, the Castelnuovo–Severi inequality for primes, following L. Sernau's rewriting in Lean of the proofs of Alpöge et al.  Part I (ART 1–6) states the inequality and proves from it the extended Riemann hypothesis for Dedekind zeta functions, Artin's holomorphy conjecture, Dedekind's conjecture and Brauer's question, citing theorems of Hecke, Artin and Brauer.  Part II, which deduces the inequality from the laws of a cone of filtrations, is in preparation.  The earlier sheets (ART 2–68 of December 2026) are withdrawn; their addresses answer, and a frozen snapshot is kept.  Their tags are retired.  The goal pages of ERH and Artin now compare the two proofs of the extended Riemann hypothesis on this site.

#### 18 December 2026. ERH, a new Part V: the line Re s = 1

A new Part V (ERH 34–37), read after Part IV, proves that the Riemann zeta function has no zero on the line Re s = 1 by the method of the arithmetic bound in its smallest case: one bit, tag bound one, the activation inequality, and an irrational rotation where the arithmetic bound uses the prime number theorem.  The only input about the distribution of primes is Mertens's estimate.  The later Parts are renumbered: the former Parts V–XVI are now Parts VI–XVII.  The ERH map shows the new result beside S3.

#### 18 December 2026. Artin holomorphy, Part VI; the Artin sheets end

Part VI (ART 52–68) proves Proposition J, Theorems T and V, part B of Proposition Y, clause (F3) of Proposition F and clauses (X4), (X5), (X8) of Proposition X, from two estimates for heights (Proposition Est) and conditions on the witness: heights, sites, a renaming of the sites, and the witness's own places.  The Artin sheets stop here.  They reduce Theorem I to Theorems S, M, Z and C, Propositions W, G and Est, and the conditions on the witness, which the Lean formalization proves; the Map shows where each enters, and the lists of deferred statements on the sheets are replaced by pointers to it.  One posted problem, the list of deferred statements at the end of ART 51, is retired.

#### 18 December 2026. Artin holomorphy, Part V; an Artin map

Part V (ART 39–51) proves the systems used at the scale primes: Propositions U⁺, N and U, clauses (F1) and (F2) of Proposition F, and the lemma lifting a label to the top modulus, from Theorem S, Proposition Y and one new deferred statement about the witness at the scale primes (Proposition X).  The Artin goal page has a map of the chain of the proof, and the opening sheets of each Part state what the Part proves and from what.

#### 17 December 2026. abc, complete

Parts VI and VII (ABC 22–34) prove the last two inputs: rational transport between lists of masks (Lemma X) and the incompatibility of transport data with the saving (Proposition I).  With them every statement on the way to the abc conjecture is proved on the sheets, from the tensor-geometry sheets of the ERH area and standard background.

#### 17 December 2026. Artin holomorphy, Part IV

Nineteen sheets (ART 20–38) prove the two tests at the places that Part III deferred: Theorem L (the test at a residue map) and Theorem Q (the test at the auxiliary prime).  The test spaces are complete CAT(0) spaces and the tests are Busemann functions; label points are entropy filtrations.  Eight statements about the witness, the shift of a label and independent copies are deferred to later Parts.

#### 17 December 2026. abc, Parts IV and V

Part IV (ABC 11–15) reduces the finite obstruction (Theorem O) to an assembly of transport data and an incompatibility, and proves the assembly from three lemmas.  Part V (ABC 16–21) proves two of them: sign matrices with the moments of independent signs, and decoders from certificates, through a polarization lemma for polynomials in Witt coordinates.  Theorem O(ii) now asks for the saving at the infinite places only.

#### 16 December 2026. abc, Parts II and III

Seven new sheets (ABC 4–10) prove the auxiliary polynomial (Proposition V) and deduce the bound on separated lists (Theorem L) from it and the finite obstruction (Theorem O).  With Part I, the abc conjecture now follows on the site from Theorem O, whose proof is in preparation.  Fixes from independent solver passes on ABC 1–3 and ART 6–9.

#### 16 December 2026. One site for several proofs

The site is now "GRH and more via exercises": a landing page with one row per goal (GRH, ERH, Artin holomorphy, abc), the former ERH workbook moved in (old addresses redirect, reader progress is imported), and sheets labeled by area (GRH, ERH, TEN, CMP, ART, ABC).  New: Artin holomorphy, Parts I–II (ART 1–9), and abc, Part I (ABC 1–3).

#### 11 December 2026. A revised seminar plan

The nine-session plan on the flowchart page now gives each session one idea.  The fourth session explains why the chain has about \(\sqrt{x}\) lifts, and the last two sessions, which used to survey the inputs, now cover where the main amount comes from in Theorem C and how one twist is chosen for all powers.  Math in the plan now renders.

#### 11 December 2026. Citations out of the hints

The text before each affected problem now gives the cited inputs and related references where they are needed.  The hints point to the facts and tools without citations.

#### 11 December 2026. The main inequality as problems

In *Theorem C and the main inequality*, the text before Problems 42.1.1–42.1.5 no longer proves the main inequality itself; it states the plan, and the problems carry the argument.

#### 11 December 2026. One determinant bound for inert primes

*Size against divisibility* proves the jet minor bound over any quadratic field by comparing the divisibility of the norm with its size.  It no longer repeats the bound through index and covolume.  *Stepanov without multiplicity* applies the bound to its weighted monomials.  *A twist for each prime* drops the duplicate Siegel argument and gives its toys lattices whose pairings force the exclusions at \(p\) and \(r\).

#### 11 December 2026. The set of m-fold twists

The set of \(m\)-fold twists is now written \(\mathrm{Tw}_m\).  Chapter 40 introduces it after the definition of \(m\)-fold twists, and Chapters 89 and 95 use it in place of \(\mathrm{Tw}\), which could be read as the set of all twists.  Chapter 7 keeps \(\mathrm{Tw}\) for the abstract set of twists of a twisted lattice.

#### 10 December 2026. The places of the gauge

Chapter 39 (*Spaces, forms and twists*) has a new Problem 39.4.2, after the definition of the gauge, which says which places \(w_{\eta,\tau}\) the definition selects: those above one place of \(K\), each \([E_w:K_{\mathfrak{p}}]\) times.  So all places above \(p\) when \(p\) is inert or ramified in \(K\), and exactly half, none conjugate to another, when it splits.  The example after it now cites it for the distinctness of the places and their conjugates.

#### 9 December 2026. Banks's exposition linked

The guide's sources now list W. D. Banks, *The Alpöge–Claude proof of the Riemann hypothesis* (arXiv:2612.09198).
Ideas taken from it: the Overview now opens Section *Three theorems* with the Euclidean lattice model (covolume, Hadamard, \(\varrho\le0\)), and *What is taken on trust* ends with what the formal proof certifies (`Statements.lean`, `Main.lean`, the axiom check).  *Galois, Fourier and averaging* gets a lead-in to `pr:thick-avg` (long cutoff first, then the partners in \(\Phi_b\)); *The chain and the square root* names the third quadratic cost, the compression of one lift.  Two stale pointers to parts of `pr:PNT` in the Overview now point to `pr:PNT` and `pr:diagonal`.

#### 9 December 2026. The covolume as a number

Section 5.4 now names the covolume of a family (the supremum over \(\sigma\) of the log of the Gram determinant), so Problems `pr:lattice-change` and `pr:fock-datum` say "covolume \(-2\log N\)" instead of "covolume at most \(c\) if and only if \(c\ge-2\log N\)".  Later chapters keep "covolume at most \(c\)".

#### 9 December 2026. Multipliers of finite cost are algebraic

Chapter 5 has a new Problem (`pr:multiplier-algebraic`): a transcendental \(H\) has unbounded conjugates \(\sigma H\), so a multiplier of finite cost is algebraic, and its archimedean cost is the largest log absolute value of its conjugates.
  An unnumbered subsection at the end of Section 5.3, "An aside on the height of an algebraic number", adds Problem `pr:height-algebraic`: \(\hgt(z)=-\tfrac1d\log\lvert N(z)\rvert\) for every nonzero algebraic \(z\) (Dirichlet's unit theorem; not used in the proof).

#### 9 December 2026. Representation theory, recalled where it is used

Chapters 10–99 now say briefly, where they first use them, what Young diagrams and column counts, standard fillings and minor products, Weyl modules and their dual bases, highest weights, discrete series, Harish-Chandra parameters and lowest \(K\)-types, Schur matrices and hook numbers are.  Ch 45 gets a vocabulary paragraph before the discrete-series theorem and an explicit formula for \(\lambda-\rho\); Ch 80 recalls input and output fillings and spells out the proof of the Schur-entries proposition; Ch 83 now cites that proposition (its old pointer named a nonexistent item (III)).  No statements changed.  Each addition was checked line by line against the sheets and the Lean proof.

#### 9 December 2026. Superscript \(c\)

The Galois-representations chapter now defines the superscript \(c\) (transport by complex conjugation) for ideals, automorphic representations and Galois representations, where the notation first appears.  It also says what a regular algebraic representation is (with the rank-one case), and the attachment theorem assumes "\(\pi\) polarized by \(\chi\)" in place of "polarized cuspidal pair".  The weight of a form is now introduced by its highest weight \(\lambda_v\), with the column counts read off from it, and the section on Hecke polynomials opens with what it does instead of a question.

#### 8 December 2026. One definition of the gauge

Five sheets that re-explained the Weyl gauge now recall Chapter 39's definition and cite it: *Divisibility of the composite lift*, *The kernel of one lift*, *Free levels and short bases* (with a dictionary to its notation), *The good part and the ramified forms*, and *Source forms, target forms and twists*.  The December 2 sheets call their family of size sets a *size system*, so that "gauge" has one meaning.

#### 8 December 2026. The gauge, for a first reader

*Places, weights and framed spaces*, Section "The gauge", now opens with the idea.  A value is tested through its coordinates in an integral basis after moving it back by the argument, since rational elements need not be integral.  It introduces minor products with the examples \((a,0,\dots,0)\) and \((1,1,0,\dots,0)\), states the gauge in three steps, says why the place \(w_{\eta,\tau}\) is the right one, and gives the rank-one formula and a split-prime example.  New problems: diagonal matrices on coordinates, and rational invariance of the gauge.  The mathematics is unchanged; checked against the Lean.

#### 8 December 2026. Chapters 40-42 for a first reader; Chapter 8's purpose

- *Source forms, target forms and twists* now opens each section with its question.  It shows the parameter and the signs in a small table, spells out the discrete series type and its lowest \(K\)-type, defines principal and source forms with displays, and corrects the unramifiedness of a twist at a split pair.
- *Theta lifts and the target lattice* starts from the Gaussian-sum model of a definite lift.  It makes the vacuum, the theta functional and the integral vacuum explicit, and adds problems on the interlacing of the weights and the level of a single lift.
- *Theorem C and the main inequality* names its four inputs with their sources and defines the Gram determinant at \(\sigma\).  The deduction is one display, followed by a problem asking for the proof of the GRH theorem.
- *The chain and the square root* states its purpose and replaces passages in later vocabulary by plain pointers.

Chapters 40 and 41 were checked line by line against Chapter 39 and the Lean proof before committing.

#### 8 December 2026. Chapters 5-20 read ahead

Sixteen sheets were edited in the way the owner's feedback this week asks for.
- Short theorems that are instructive to prove are followed by a problem asking for the proof.
- Problems that bundled two facts are split, with the old label on the original part.
- Sections open with their question.
- *Size against divisibility* streamlines the index as it did the height: the cost of a carrier, "index at most \(\delta\)", and the number \(\mathrm{ind}(y)\), with a problem relating them.

#### 8 December 2026. The height of a family as a number

*Size against divisibility* now gives each multiplier \(H\) of a family a cost: an archimedean term plus a sum of nonnegative local terms, with no quantifier over finite sets of primes.  A family has height at most \(c\) if some multiplier costs at most \(c\); this is the Lean `HeightLe`.  The height \(\mathrm{ht}(y)\) is the infimum of the costs.  A new problem relates the two notions, and the product formula, the rational case and the product rule are stated for the number.  *A twist for each prime* recalls heights in this form, and *Theorem C* writes "has height at most" wherever it means the property.

#### 8 December 2026. A first-reader pass on forty sheets

Each cluster of sheets beyond Chapter 8 that the owner had not yet read (CM and theta functions, definite lifts, Theorem B, the seesaw, divisibility, size, Theorem C, sharpness) was read as a first reader would read it, and the writing was revised.
- Opening questions and "why" sentences were added, prerequisites now match use, and notation collisions are resolved.
- The theta function of one curve is \(\theta_{\Lambda}\) (no more "th"), and the constant in \(D^p\equiv\lambda_pD\) is \(\lambda_p\) everywhere.
- Rewritten: *The normal form at a non-split prime*, Section 5 of *Pairings on a formal group*, the outline of *The seesaw identity*, Section 1 of *The cost of one lift*, and Section 3 of *Divisibility of the composite lift*.
- *The cost of one lift* and *Theorem C* now state the single-lift height bound as in the cited Lean declaration.
- New problems: \(D^p\equiv\lambda_pD\), the Fock model and \(\Theta\), the translation operators, Katz's degrees, and two former exercises in *Divisibility along the chain*.

#### 8 December 2026. The product formula for heights as a problem

*Size against divisibility* follows Theorem~5.3.1 (the product formula for heights) with a problem asking for its proof, hinted from the three height problems before it; the lead-in sentence naming those problems is gone.

#### 7 December 2026. One parameter for all source and target spaces

*Places, weights and framed spaces* says that \(Y_0\) and every \(W_j\) use the same parameter \(\varsigma_{\tau}\), with only the signs differing, and states the signs of the \(Y_j\) in a paragraph of their own.  *Source forms, target forms and twists* recalls the signs of \(Y_0\) from that rule.

#### 7 December 2026. Weyl modules defined before the gauge

*Places, weights and framed spaces* now defines fillings, minor products, standard fillings, Weyl modules and Weyl vectors before the gauge, says that the gauge is evaluated at points of \(G_f\), states the absolute value on \(\C_p\) with the other conventions, and has a problem showing that the choice of standard fillings does not change the gauge.

#### 7 December 2026. Spaces before weights

In *Places, weights and framed spaces*, the section on the spaces now comes before the one on the weights, which refers to them.  The text says that entry \(i\) of the parameter \(\varsigma_{\tau}\) goes with frame index \(i\), and no longer suggests that the weights depend on the later ordering of frame indices.  *Source forms, target forms and twists* recalls this pairing where it is first used.

#### 7 December 2026. Integral unitary matrices with prescribed reductions

*Places, weights and framed spaces* has a problem showing that an integral unitary matrix can have any prescribed reductions at the chosen places; the existence of frames now uses it.

#### 7 December 2026. Two problems on the gauge

*Places, weights and framed spaces* has a problem showing that the gauge does not change under integral matrices.  *Source forms, target forms and twists* has one showing that integrality of a source form can be checked at one representative of each class, which later chapters use.

#### 6 December 2026. Spaces, forms and twists split into three sheets

The former chapter *Spaces, forms and twists* is now three sheets.  *Places, weights and framed spaces* (same URL) keeps the chosen places, weights, frames and the gauge.  *Source forms, target forms and twists* has the principal, good, target and source forms and the twists.  *Theta lifts and the target lattice* has the vacuum, the theta lifts, the chain and the target lattice.  Critical pairs moved to *Theorem C*.  Every label is unchanged; saved progress on the fourteen moved problems carries over.  The two new sheets shift later chapter numbers by two.

#### 6 December 2026. Linked Lean details

The Lean remark of *Spaces, forms and twists* is now split into short paragraphs, one per section, and each pointer in the text links straight to the relevant paragraph ("Lean details").  CONTRIBUTING.md asks new sheets to do the same.

#### 6 December 2026. Spaces, forms and twists: the frames of the spaces \(Y_j\)

In *Spaces, forms and twists*, the ideles used to build the frames of the spaces \(Y_j\) are now defined in the text, not only in the Lean remark.  The frame is described as a choice: an orthonormal basis of the lattice spanned by the graded basis, with fixed reductions at the chosen places.  A quoted theorem (a unimodular Hermitian lattice has an orthonormal basis) and two new problems show that such a frame exists and is determined up to the principal level.  A sentence now says what the remaining conventions of the section are for.  A further pass spells out what "reduces to the identity" means, adds a problem with explicit orthonormal bases in the two smallest cases, cites Jacobowitz for the local theory behind the quoted theorem, and states the signs of each \(Y_j\) position by position.  The adelic unitary group is now written \(G_{\varepsilon}\), since it depends only on the signs; a space enters through its rational subgroup \(\Gamma(V)\) and its lattice.

#### 5 December 2026. Every theorem says where it comes from

About seventy-five theorems, propositions and lemmas across the workbook now have a lead-in sentence naming the problems that prove them or the source they are quoted from.  CONTRIBUTING.md now states the rule.

#### 5 December 2026. Spaces, forms and twists: short problems on the definitions

*Spaces, forms and twists* has fifteen new short problems that practice its definitions: rational points and lattice stabilizers in frame coordinates, unitary groups at a split place, the Gram matrix of the graded basis (which is unimodular but not orthonormal), the gap between entries of opposite sign, the action of the finite group on principal forms, good forms as an isotypic projection, the order of the source translation and what makes a form ramified, the additive character and the vacuum, the sign rule along the lower chain, and the class sum and conjugates in the target lattice.  Several replace assertions that the text used to make without proof.  A sentence now says when an adelic frame exists.

#### 5 December 2026. Chapters 6–8 reordered

*Stepanov without multiplicity* now comes directly after *Size against divisibility*, and *A twist for each prime* follows it.  The twist chapter shows two twists at two primes before the general theorem, and ends with the Siegel determinant as an instance of the twisted comparison.  The sections on Bombieri's form of Stepanov's method and on what one determinant gives for the sum over prime powers move to *The chain and the square root*, next to Stepanov's method.  Moved problems keep their labels; their old stable tags are retired in favor of new ones, and saved progress follows them.  In *Size against divisibility*, the size bound for a minor is now a problem, and the theorem on the minor gets its lead-in.

#### 5 December 2026. A twisted comparison for the Siegel determinant

*A twist for each prime* and *Stepanov without multiplicity* have been revised for a first reader.  The Siegel determinant is exhibited as an instance of the twisted comparison, and the Bombieri section now explains how the equality of Frobenius values forces vanishing at the points.

#### 5 December 2026. One seminar plan, read from the top down

The two sample seminar plans are replaced by one nine-session plan that follows how the proof reduces to independent statements: GRH from a one-sided bound, that bound from the main inequality, the main inequality from Theorems A, B and C, each theorem from its inputs, and what is taken on trust.  The *Overview* has a new section listing the inputs of each of the three theorems, and the index page points to the plan.

#### 5 December 2026. The main inequality without Chapter 39

*The main inequality* now opens with the short list of objects from *Spaces, forms and twists* that its argument uses (the finite group, the source and target spaces, lengths, covolume and index), so it can be read before that chapter.  It no longer refers ahead to the normalization of the translates in *Theorem A: short forms*.

#### 4 December 2026. Per-statement Lean links

Statements with a corresponding Lean declaration have a Lean link in the statement toolbar.  Where the statements differ, “≈” opens the chapter’s Lean remark.  A problem’s Lean link appears once the reader marks it done.  Chapters 38–40 clarify antecedents and pronouns.

#### 4 December 2026. The parameter and the diagram

*Spaces, forms and twists* defines the Harish--Chandra parameter \(\varsigma_\tau\) of the rank-\(r\) spaces \(Y_0\) and \(W_j\) entry by entry, and states its extension past entry \(r-1\) where the single-lift weight uses it.  The diagram is now described as a Young-type arrangement of columns, with the highest weights read off its rows, and recalls which quantities of the data determine it.  Weights of \(U(n)\) are now recorded by a determinant exponent and column counts, stated once and used for \(X_j\), \(Y_m\) and \(V_j\); the weight on \(X_j\) has its own definition, and a schematic shows its rows for \(j\ge1\).  The section on the spaces now defines adelic frames, the adelic unitary group, its rational points, the standard lattice and its stabilizer as matrices, and spells out the graded basis of \(Y_j\) and the frame of \(W_j\).  *The data* records the Lean names rows and columns for forms on \(Y_0\) and \(X_0\).

#### 3 December 2026. Data, lifts, and the main inequality

*Existence of the data* records how to impose extra thresholds in the diagonal choice of scales.  *Spaces, forms and twists* adds a reading path and specifies the local frames, lift data, gauge and target Gram determinant.  *The main inequality* uses the same notation as the data and target chapters, and displays the centered identity solved for the first-scale remainder.  The guide now gives the fourth power of \(\log b\) in the main inequality.

#### 3 December 2026. The sparsity window in words

*The data* now defines \(N_0(s)\) as the least power of \(3\) greater than \(27s\) (with \(N_0(0)=81\)), instead of by a formula with \(\lfloor\log_3 s\rfloor\); *Places from a sphere* recalls it the same way.

#### 3 December 2026. Fiber sizes, periods, and head entries

The size of a fiber of reduction modulo \(q_0\) is written \(q_1/q_0\).  *A measure for Hecke values* uses \(\varpi\) for the lemniscate constant, and the link second moment divided by the squared Bessel covolume is written \(\mathcal J(C)\) over a set \(C\) of reductions.  Theorem B uses brackets for head entries, as in \(p[a]\) and \(q[a]\).

#### 3 December 2026. Data notation and sparsity

The near-pair cutoff, the Gaussian growth rate, the sphere modulus, the Frobenius cycle length, the cyclotomic modulus, and the rank in the Frobenius value definition now use symbols distinct from the data.  The real Bessel volume estimate writes \((r+k)^2\) directly.  *Places from a sphere* states the bound \(p\le kt\) in its explanation of sparsity.

#### 3 December 2026. Two small clarifications

*Definite theta lifts and their norms* no longer ends with a one-sentence Questions section; the open question whether the size bound for the moments is sharp is now a sentence after that bound.  In *The isotropic plane*, the problem counting the terms of the exponential formula now gives the exact count, \(a!/(a_0!\,\alpha_1!\dotsm\alpha_k!)\), for terms grouped by their \(T\)-parts.

#### 3 December 2026. Geometric mean of the weights

*The places, the weights and the remainder* defines \(\bar\kappa\) as the geometric mean of the weights over the infinite places.  The Overview records the notation, and the formulas for the main prime sum, the level window and the excess of size over divisibility use \(\log\bar\kappa\).  *The data* states Stirling's formula in the form it is used, \(\log(y!)=y\log(y/e)+\tfrac12\log(2\pi y)+O(1/y)\).

#### 3 December 2026. Quadric slices, descent and the Hecke colength

*Quadric slices and floor orbits* gives Fourier bounds on two norm slices and on the orbits of the frame vectors.  The new chapter *Descent along a common entry* uses those orbit measures to factor Haar measure and show how integration in one common entry passes from one floor to the preceding one.  Saved work follows the twelve moved problems, including completion marks, solutions and feedback.

*A Hecke operator is nearly onto* now counts the deep forms at the two ends, then bounds the generators needed in the middle before combining those costs in the colength theorem.

#### 3 December 2026. The strip estimate

*Which terms survive* gives the strip derivation, and its Looking back problem asks readers to recover the Gram operator bound from the meeting, link and truncation estimates.  *Size, congruence saving and count* cites the earlier theorem for the strip estimate, as does *Good forms and the count of the target*.

#### 3 December 2026. The count of forms for growing weight gaps

*Masses and the count of forms* now proves the fixed-rank asymptotic for level-one forms.  Three problems evaluate the Weyl character formula at repeated eigenvalues and bound the contribution of non-scalar automorphisms.  The four Gaussian units give the main term when the total weight is divisible by four and force vanishing otherwise.

#### 3 December 2026. Cardinalities and residue rings

The Overview and CONTRIBUTING.md now give common notation for finite-set cardinalities, residue rings, and their unit groups.  The sheets use these conventions in their formulas.

#### 3 December 2026. Notation in *Columns from a sphere*

The window \(l_0(s)\) of the data is now \(N_0(s)\), in *The data* and the chapters that use it, so that it is not confused with the prime \(\ell\); the modulus \(o\) of *Columns from a sphere* is now \(M\).  That chapter also explains more directly why sparsity is needed, and its first problem now states the three-place condition positively.  CONTRIBUTING.md now asks to avoid confusable letters and to reserve *fixed* for its asymptotic sense.

#### 3 December 2026. Lean source links

Declaration names and filenames in the Lean formalization remarks now link to the source at commit `72fead1`.

#### 3 December 2026. Steps written out

*The cost of a clearing operator* has two new problems: one integral combination of the diagonal operators clears every admissible input, and a small finite-field example shows why the residue field must be large enough.  *A Bessel function at a real place* now derives the volume comparison behind the lower bound for the period.  Short remarks in *Turns and the auxiliary forms* and *Size, congruence saving and count* explain why the two ends of the grid are onto and why the two orbit sums are paired.  These were suggested by M. Simkin's prose exposition, now listed in the Sources.

#### 3 December 2026. Chapter splits and saved work

- *Existence of the data* now constructs the scales, sparse places and levels after *The data* defines them.
- *The open cell and Siegel's formula* gives the class average and the moment bound.  *The sieve over the entries* now contains the Poisson argument, the local forms and the recurrence with its constants.
- *The kernel of one lift* now gives the gauge bound for one lift.  The preceding chapter compares the stage bound with the gain and accounts for collisions.
- *Stage lattices and ramified forms* gives the support bounds.  *Cuts and the seesaw tensor* uses them to turn the outer integrals into finite sums and obtain the proportionality for the lower chain.
- *Hecke transfer at a split place* states the one-step Hecke polynomial identity and composes it along a chain.
- The collision criterion is now in *Divisibility of the composite lift*.  The compact averaging problem is beside the lattice kernel in *Definite theta lifts and their norms*.
- *Congruences bounded by lengths* keeps the model and the Fitting algebra.  *The cost of a clearing operator* gives the eigenvalue bound, and the deduction of the projection bound is next to its theorem in *Denominators of projections to lifts*.

Saved work follows moved problems, including completion marks, solutions and feedback.

#### 3 December 2026. Results stated as theorems

About seventy results that chapters proved across several problems, used from prose, or imported from a problem are now numbered theorems, propositions or lemmas, usually right after the problems that prove them; the problems are unchanged.  Examples: the Riemann hypothesis for curves in *The sign-only proof for curves*, the Jacobi reciprocity and detection bounds in the Gauss sums chapter, the one-step Hecke identity, and the tower vanishing for false lifts.  Later chapters and Looking back now cite these statements.  A few theorem and equation numbers moved.

#### 3 December 2026. Looking back

Almost every chapter now ends with a section “Looking back”: a line naming the chapter's main results, then two or three problems to attempt from memory, perhaps a few days after finishing the chapter.  One asks you to reconstruct the main argument or construction from a few named inputs; the others ask why the chapter proceeds as it does, or what changes when a hypothesis is dropped.  Their hints give only the order of the steps.  These problems are tracked like the others but are not counted in the chapter totals, so completed chapters stay complete.

#### 2 December 2026. Discussion

Screen readers now announce that Discussion opens GitHub Discussions through giscus.app.  Existing threads still open from the same sheets.

#### 2 December 2026. Reading progress and feedback

Progress, solutions, sync and AI feedback now come from tex-site’s exercises module instead of the workbook’s own code.  Nothing changes for readers: saved progress, solutions and sync codes carry over as they are.  Importing a backup now also restores the backup’s record of entries replaced by sync.

#### 2 December 2026. The existence of data

In *The data*, the construction in the last section is now three problems: the sparse set of places, the principal level, and the level prime.  A sentence before the existence theorem says which problems give which items of the definition.  Part (i) of the prime-window problem now reads \(Q\le W^{O(1)}\).  Two remarks that pointed to later chapters are gone.

#### 2 December 2026. The site's build

The site is now built with version 1 of [tex-site](https://github.com/ultronozm/tex-site).  The chapters and their numbers are unchanged.  Bibliographies keep their labels and anchors with slightly different markup, the table of contents typesets the mathematics in section titles, and proofs fold with the keyboard as well as the mouse.

#### 2 December 2026. Forward references, hints and equation numbers

Statements that a chapter used before the chapter giving them are now stated where they are used, with the pointer kept (about 140 places in 47 chapters); definitions come before their first use.  Hints that still referred to explicit constants from before the asymptotic conventions, or no longer led to their problem, are replaced, and hints that carried out the argument are shortened.  Equations are numbered by section, so a reference to an equation of another chapter shows the chapter.  In *The data*, the problem estimating the direction amount now concludes \(h_{\mathrm{dir}}\asymp bL\,\#\Phi_b\).  Its statements are all about data for \(x\ggg1\); the existence argument checks the one bound it needs before item (7) holds, \(L_-\ge mL\), directly from the definition.

#### 2 December 2026. Shorter local frame chapters

Five chapters of Part VII are split between short lifts and frame moments, fixed-position gains and shell sums, real charts and real floor bounds, finite coordinates and finite estimates, and the last-fiber Gram matrix and rational blocks.  The workbook index and cross-references follow the new chapter order.

#### 2 December 2026. The local frame estimates

Eight new chapters prove the local estimates behind the open-cell bound of Theorem B, which were previously stated as inputs: *A frame through one floor*, *Quadric slices and descent*, *Depth and two frames*, *Gains and shells*, *The real place: from a sphere to the Bessel degree*, *Free integral coordinates at the finite places*, *Congruence mass and the saving from a fixer* and *The last fiber and its Gram matrix*.  The first four give the one-floor quotient, a Fourier inequality on coordinate blocks, common-entry descent and the conditional wave and unequal-head estimates; the next two verify their hypotheses at the real and finite places; the last two give the finite bottom mass with the saving from fixers and the terminal density with its Fourier identity.  The open cell, the sieve over the entries, positive type and the bootstrap, good forms, unfolding twice and the Bessel function at a real place now cite these chapters where they stated the local inputs; the open cell gains four problems (the class average, the split density, the mass telescope and the exact mass identity) and constructs the local sieve forms, so that the sieve chapter depends on it and not conversely.  Later chapters are renumbered; no problem labels were removed.

#### 2 December 2026. Citations of Liu

Nine citations of Liu's paper now point to a section or proposition (Chapters on Hecke operators and theta lifts, the bound is attained, the determinant of a chain, the norm of one lift, exceptional primes, which terms survive, the good part and the ramified forms, a measure for Hecke values), a repeated citation is removed, and a Lean link for the different in the sieve chapter now lands on \texttt{span\_deltaE}.  Four sheets drop a citation of Liu where the Lean declaration they name already gives the statement (A twist for each prime; Theorem A, short forms; The bound is attained at many places; Positive type and the bootstrap).

#### 2 December 2026. Weil's quadratic form; Theorem C

*From zeros to a one-sided bound* ends with a short section on Weil's quadratic form: for two nested intervals the form is computed exactly in terms of the ramp sum, and the one-sided bound \(G(x)\le x^{1/2+o(1)}\) appears as its nonnegativity at one test function for each \(x\) (new Problem 1.4.1).  Theorem C now states the hypothesis it is used with, \(d_T-n=O(d_Tb^{-2})\); the general completion bound stays in the problem before it.  *The main inequality* notes that the admissible filling is supplied for \(x\) sufficiently large.  The one-sided criterion for Dirichlet \(L\)-functions (Theorem 1.3.1 and the problem before it) allows a constant: \(R_{d,q_0}(x)\le Cx^{\beta-1}\).

#### 1 December 2026. Asymptotic interfaces between the theorems

The estimates passed from one theorem to the next now state only what their users need.  Theorem B gives a deficit \(O(Db^{-3})\) and \(\#J\,s_R\ll D\log b\); inside its proof the moment and near-isometry errors are single rates \(1+O(b^{-6})\) and \(O(b^{-4})\), the frequency, frame and sieve constants become \(\exp(O(f))\) and \(b^{O(\cdot)}\) bounds, and the numerical coefficient checks are replaced by comparisons with the moment window.  In the short-form chapters the reserves and local losses become \(o(U)\) and \(O(\cdot)\); in the final part the polynomial endpoints become \(x^{O(1)}\), the cutoff \(r^{16}\) becomes \(\max(q_1d,t)\), and Theorem C reads \(DH\le c+2\delta+O(DF)\).  Exact quantities stay exact: the leading coefficient of the target count, the moment window, the summability gaps, the signed main terms and the precision \(2^{-\ell}\).

#### 1 December 2026. Zeros and the ramp sum

*From zeros to ramp sums* now asks how large the oscillation forced by one pair of zeros is before the problem that answers it, and the problem states the consequence for \(\beta>\tfrac12\).  The sections open with their questions, and remarks that repeated the introduction, the Overview or a neighboring sentence are removed or shortened.  The fixed-prime criterion holds for every odd prime \(d\); the condition \(d\equiv7\pmod 8\) enters only with the choice of auxiliary primes.

#### 1 December 2026. Hankel determinants of the lemniscatic sine

A side sheet proves the upper bound \(c_\chi\le\log(4\pi/\varpi^2)\) proposed in *One CM determinant*.  It compares a Gaussian-factorial denominator with the growth of two entire functions at a sequence of nonzero Hankel determinants.

#### 1 December 2026. Local cocycles and characters in the Selmer datum

*From a representation to a Selmer datum* now cites a stable-lattice theorem and derives the rank over the coefficient ring by counting the restrictions to \(P\) and to \(K\) separately.  Exercises construct the tame character from the class character and its residue characters, identify its inverse avatar, and show that extending coefficients preserves the crystalline cocycles under a locally trivial twist.  The Overview updates its list of inputs accordingly.

#### 1 December 2026. Eichler's commutation relation at two

*Hecke operators and theta lifts* counts the \(2\)-neighbors containing a given vector using the reduction of \(x\cdot x/2\).  This proves the degree-one commutation relation at \(2\) and gives the eigenvalue on constant functions in the rank-sixteen example.

#### 1 December 2026. The square-root error in Bombieri's count

*The chain and the square root* shows that every upper bound supplied by Bombieri's dimension criterion exceeds \(q+1\) by more than \(2g\sqrt q+g^2\).

#### 1 December 2026. Valuations of the single theta function

*The invariant derivation at a supersingular prime* gives the exact valuation of every derivative of order divisible by four at \(p=3\), and of the derivatives of order divisible by \(p+1\) at each inert prime.  The same congruence covers any residue class whose initial Taylor coefficient is a unit.

#### 1 December 2026. The data as functions of the scale

*The data* now treat \(x\to\infty\) as the asymptotic parameter: the choices depend on \(x\), with \(b=\exp(x^{o(1)})\) and \(x=x_1^{o(1)}\), and \((\log x_1)^6\le\log b\) at each \(x\).  The explicit scale gaps are gone, and with them the explicit polynomial endpoints in the later chapters that only served to compare with them; a problem gives the comparisons \(x^A=o(x_1)\), \(x_1^A=o(b)\), \((\log b)^A=o(x)\).  The existence theorem constructs choices at a fixed exponent and then lets the exponent tend to zero slowly; the final deduction in *The main inequality* builds the prime number theorem bound at \(x_1\) into that choice and obtains \((R_{q_0}(x))_+\le x^{-1/2+o(1)}\).  Stirling's formula is stated with remainder \(O(1/y)\).  The same update restores content lost in earlier revisions today: dropped hypotheses, stated inputs, examples and a Sage computation.

#### 1 December 2026. The principal level in The data

*The data* now estimates the principal level \(M\) next to the other scales, \(20\log b\le\log M\le22\log b\), and the problem on \(\Omega\) adds \(\log(M/\Omega)\asymp\log b\), which the Stirling form of \(s_\infty\) uses. The level problem keeps \(\log N\asymp m\log b\) and \(M<N\).

#### 1 December 2026. Citations to the data

The main inequality and the short-form chapters now cite the current scale and level bounds in *The data*. The ramified dimension estimate uses \(N>M\ge b^{20}\), and the composite-lift size estimate uses the exact lower endpoint for \(\log N\) with \(\log(M/\Omega)\asymp\log b\).

#### 1 December 2026. Part IX in asymptotic form

The chapters from Theorem C to the end (Part IX) now state their error terms asymptotically, in the conventions of *The data*, and cite what *The data* now states. Theorem C keeps the exact lower bound \(D(H-3F)\le c+2\delta\) used in the main inequality; the height allowances for one lift total \(O(d_TkB)\) with \(B\log b=o(h_{\mathrm{dir}})\), and the chain determinant keeps its exact products of \(\binom m2t\) and \(m^2t\) factors, with heights \(o(b)\). Audits split exercises that had been merged (in *Turns and the auxiliary forms*, *The comparison operator* and *The local loss and the sparse places*), corrected the stabilizer divisibility in *Hecke values as norms of lifts*, and, after reader tests, the trace comparison, the Kummer precision, the Ribet cocycle and the polynomial evaluations in the small-twists argument. Inputs are stated where they enter.

#### 1 December 2026. Part VIII in asymptotic form

The chapters on short forms (Part VIII, ending with Theorem A) now state their error terms asymptotically, in the conventions of *The data*. Theorem A gives an \(O(U)\) error in the squared-norm exponent after the exact gain cancellation, with \(U=fa(\log b)^3\); the bound \(U\log b\) and the explicit index bound still serve the main inequality. The composite lift costs \(O(fa\log b)\) in size, the total divisibility loss is \(o(U)\), and the level prime, the marked primes and the small non-split primes each have their losses in \(O\)-form, while the exact gain identities, colength exponents and stage bounds stay explicit. A card audit corrected the split-place congruence in *The seesaw tensor*, completed the Schur-entry reduction at a small non-split prime, restricted the exceptional-prime predicate, corrected the target of the Frobenius-cycle maps, and stated the hypotheses of the direct-lift identities at the level prime. Inputs are named where the problems use them, and Lean source locators are collected in the formalization remarks.

#### 1 December 2026. Part VII in asymptotic form

The chapters on enough forms (Part VII, ending with Theorem B) now state their error terms asymptotically, in the conventions of *The data*: the moment excess is \(O(b^{-6})\), the near-isometry error \(O(b^{-4})\), and the restriction loss \(o(d_Tb^{-2})\). The normalizations, the moment window, the factors per real place and the endpoint \(n\ge(1-4b^{-2})d_T\) of Theorem B stay exact. After a reader's pass, each sheet states the inputs it uses where they are used.

#### 1 December 2026. The sizes of the data

*The data* now gives the sizes of the ranks, jets and level prime in asymptotic form. It compares the direction amount with the sum of the actual weights and the main amount with the error. The exact Stirling term, the centering identity and the window for the level prime are retained. The sheet records \(M<N\), checks the sparsity hypotheses in the existence argument and gives the worked parameter example and its least inert prime.

#### 1 December 2026. Selmer classes, local comparison and the data

The exercises on Eisenstein congruences, strict Selmer classes and local Galois comparison now put their conclusions and hints where they are used. *The data* specifies the range for the existence construction and gives the centering identity. *Spaces, forms and twists* states the weight, level and character of the single lift in the text.

#### 1 December 2026. The main inequality and the Overview

*The main inequality* is now asymptotic, in the conventions of *The data*: \((m\,\mathrm{rem})_+\ll fa(\log b)^4\), with the main terms exact and the errors absorbed, and then \(R_{q_0}(y)\le y^{-1/2+\varepsilon}\) for real \(y\ggg1\). It states the determinant and index bounds for the same family, recalls the positivity of the main amount, and gives the explicit bounds for the total remainder and the prime sum at the first scale.  The Overview gives the fraction supplied by the greedy step, counts the Hecke ratios in the period and determinant comparisons, and uses the existence theorem for the data to obtain the bound at integers.

#### 1 December 2026. Odd Tate twists and congruence modules

*Odd classes by Gauss sums* gives the reciprocity calculation, the Chebotarev step for the annihilator, and the detecting-set counts in the text. *Odd Tate twists* states Weibel's étale order formula and leaves the residual local calculation to the exercise. *Congruence modules* gives the weight-24 period norm ratio in the interior-coefficient normalization and places the class-group connection beside the Eisenstein congruence. *Denominators and the Stickelberger element* gives the Euclidean covolume calculation.

#### 1 December 2026. Asymptotic notation in The data

*The data* now treats as **fixed** every quantity that depends only on the parameters \(q_0, d\). It writes \(A \ll B\) for \(|A| \le c|B|\) with \(c\) fixed, and assumes \(x \ggg 1\) (large in terms of the fixed quantities) in place of an explicit constant, stated once per setting rather than in each problem. The relations between the scales stay explicit. Bounds that nothing uses were dropped (\(x^{11}\varphi(q_0)\le f\), the explicit constants in the bound for \(\log(M/\Omega)\)). Several exercises become short comparisons, for instance \(\Omega \ll x^{-11} \le 1\). The Overview's *Notation* section defines the conventions, and each chapter that uses them restates them.

#### 1 December 2026. The four new chapters revised

After a read for economy and coherence, the four new chapters now ask the reader to prove their main steps, which were before stated in the text: the row-weighted lattice average (*Lattices of small discriminant*), the weight rule after the average (*An average on polynomials in a matrix*), the circle mean and the estimate at a peak (*Products span*), and the identities at one auxiliary place (*The operator at one auxiliary place*). Calculations repeated from earlier chapters are recalled instead, and unused numerical examples are cut. *The comparison operator* no longer repeats the peak estimate. *Auxiliary primes* recalls the relative trace from *Galois representations of eigenforms II*.

#### 1 December 2026. Hecke transfer and chain divisibility

*Hecke operators and theta lifts* makes the neighbor counts and the rescaling between lifts explicit. *Divisibility along the chain* gives the change of variable for the split normalization and explains why the divisibility argument uses a full mark.

#### 1 December 2026. Four new chapters

Four chapters turn statements that were taken from the Lean code into exercises: *Lattices of small discriminant: Siegel's lemma and a height zeta function* (Part VII, after the remaining terms), *An average on polynomials in a matrix* (Part VIII, after Pieri's inequalities), *Products span: peaks, isolation and the circle mean* (Part IX, after the comparison operator) and *The operator at one auxiliary place* (Part IX, after the auxiliary primes). Each was audited against the Lean proof. The neighboring chapters point to them. Later chapters are renumbered; labels, tags and file names are unchanged.

#### 30 November 2026. A direct route

The Overview has a short reading route through the deductions: Chapters 1–3, *The data*, the main inequality from Theorems A, B and C, the three theorem statements, then their inputs as needed, with the model chapters for specific questions.

#### 30 November 2026. Chain costs, roots of unity and theta derivatives

Chapter 8 and the Overview account for the archimedean comparison cost at the chosen chain length. *The data* gives the primitive \(5040\)-th root used for Weil data, and *The normal form of theta derivatives at a non-split prime* adds an integrality exercise.

#### 30 November 2026. The theta lift

*Spaces, forms and twists* gives the theta integral used for the lower chain and the single lift, including their test vectors and measure normalizations. A compact-group exercise starts from the lattice kernel of *Definite theta lifts and their norms* and computes the dimension factor in passing from scalar coefficients to the matrix on algebraic forms. *The Siegel–Weil formula in the smallest case*, *The seesaw identity* and *The norm of one lift* refer to the new subsection.

#### 30 November 2026. Chapters 21–23: payoffs and unimodularity

Chapter 21 now says what its count is for: the factorials \(\prod_{j<n} j!\) in the mass and in Weyl's dimension cancel in \(M_rD_r\), and the exact free-level count in *Good forms and the count of the target* gives the bound for \(d_T\). Chapter 22 explains why the lift norm leads to the unitary Siegel–Weil formula (pairs \((x,y)\), their Gram matrix \(T\), and the genus coefficient \(R_{n'}(T)/M_{n'}\)), defines split spaces and the Siegel parabolic, and ends with the doubling used in *The norm of one lift*. Chapter 21 also recalls the classification of unimodular lattices of rank at most \(8\), defines odd and even lattices, states the duality and Gram-determinant criteria for unimodularity, and gives a fuller hint for the \(L\)-values. In Chapter 23 the undefined "Schur bases" are replaced by explicit rational bases. No labels changed.

#### 30 November 2026. Chapters 2, 3 and 20

In Chapter 3, \([k]\) and the partners are defined only for \(k\) prime to \(q_1\), and the prime sums run over \((n,q_1)=1\); the same convention is used in the sheets that repeat it. The main prime sum is spelled out, the total-remainder problem has three parts (the constant \(c_{q_0}\) cancels between the two cutoffs, \(s_{\mathrm{main}}\) is evaluated, the parts are assembled), and an unspecific citation was dropped. Chapter 20 explains why the CM comparison cannot exclude real zeros (the period absorbs \(L'/L(1,\chi)\)), with a new problem. Chapter 2 notes that for real characters the twist count follows from Jutila's Theorem 2. The chapter on Hecke values is now titled *Stickelberger systems for Hecke values*.

#### 30 November 2026. Recalled inputs

Twenty sheets now state, before the problems that need them, outside inputs that were used without being recalled (the Frobenius polynomial, Brauer–Nesbitt, Chow's theorem, \(q\)-binomial identities, Bernoulli values, differents, conductors) and formulas from earlier chapters.

#### 29 November 2026. Notation recalled where it is used

In 87 sheets, symbols that were used before their definition, or in a section far from it, now carry a short reminder at the point of use, with a reference when the definition is in another chapter. In Chapter 1 the Dirichlet characters modulo $q$ are written $\nu$. No statements or labels changed.

#### 29 November 2026. Facts stated before the problems that use them

In twelve sheets, including *Hecke operators and theta lifts*, *The data* and what is now *Stage lattices and ramified forms*, a formula, constant or cited theorem that a problem needs, and that was given only in its hint, is now stated in the text before the problem, with its source. Hints that only repeated the fact were shortened or removed. No labels changed.

#### 28 November 2026. Chapter 1: other weights moved to the end

The section on smoothing and the Cesàro weight is now the last section of Chapter 1 and is marked as not used later, so the Dirichlet $L$-function criterion is §1.3. The paragraph on why the arithmetic gives the ramp moved to the end of §1.1. Dirichlet characters modulo $q$ are now written $\nu$, since $\psi$ is Chebyshev's function. Labels are unchanged; the numbers of the problems in the last two sections changed.

#### 28 November 2026. Landau's theorem for polar transforms in the variable x

Theorem 1.2.2 (`thm:landau-polar`) is now stated for a function on \([1,\infty)\) and its transform \(\int_1^\infty A(x)x^{-s-1}\,dx\), as in the rest of \S1.2, instead of in the Lean variable \(v=\log x\).  The Lean paragraph records the change of variables.

#### 28 November 2026. Chapter 1 states the facts it uses

Chapter 1 now recalls, before the problems that need them, the expansion of \(-\zeta'/\zeta\) at \(s = 1\) (the source of \(\gamma\) in \(G\)), the value \(\zeta'/\zeta(0) = \log 2\pi\), the Hadamard formula with the value of \(B\), and the class number value \(L(1, \chi_7) = \pi/\sqrt 7\).  The problems on \(\sum_\rho 1/(\rho(1-\rho))\) are marked as calibration, not used later.

#### 28 November 2026. Partners defined visibly

Chapter 3 (*The places, the weights and the remainder*) now states the partner notation \([-n]\tau\) as a marked definition, with the label rule displayed; *The data* repeats it, and later sheets point back to it at first use.

#### 28 November 2026. The opening and the Lean sources

The opening of the index is shorter and links the Lean code maintained by the Lean community, whose `main` branch has been based since 25 November on the rewriting that the sheets follow.  The Sources list says so, and describes that rewriting as its repository does.

#### 28 November 2026. Terminology, definitions and Rubinstein's outline

Terms are now defined before use: *adelic frame*, *framed space* and *standard lattice* in *Spaces, forms and twists*, and the spaces $Y_j$ in *The data*.  Several overloaded words were replaced: the Bessel sense of "frame" is now *Bessel tuple* and *Bessel pairings*; "cut" in Part VII is *Bessel truncation*; "gain" in Part VII is *congruence saving*; "cell" in *Turns and the auxiliary forms* is *grid square*; "unit of loss" is *local loss allowance*; "defect" in Part VIII is *exponent defect*.  Part VI is now titled *Data, spaces and the main inequality*.  No labels, tags or file names changed.

Additions suggested by M. O. Rubinstein's outline of the shortened proof: in the Overview, the role of the second cutoff, the factor of two for squared lengths, why class 1 is used, the completion to a basis before the product formula, and a paragraph on how the Parts group; a problem on Frobenius and the partner place in *The places, the weights and the remainder*; a two-row diagram in *The seesaw identity*; a counterexample after the Cauchy–Schwarz problem in *Size against divisibility*; and two remarks in *The data* on where the window for $\log N$ and the bound $p \ge 13$ are used.

Later the same day: the Overview gains a table of the identities between lifts, the passage from the half-plane to the critical line, the two uses of twists and a first-pass reading path; *The main inequality* compares how the readable edition, the compact edition and the code as first released treat the second cutoff; *From zeros to a one-sided bound* has an optional problem on the Taylor-series argument behind Landau's theorem.

On the site, the button for feedback on a whole sheet is now at the end of the sheet, and the sync panel can show the sync code again.

#### 27 November 2026. The main inequality in mean form

Two new problems: the remainder as a tail integral (Chapter 1) and the mean form of the main inequality, which shows the saving $1/m$ and the origin of the sixth logarithm (Chapter 3).  The existence theorem of *The data* now states only the three bounds used later, and its scale problem gives the number of decimal digits of $x$.  *The main inequality* compares the inequality with the one in the Lean code as first released, citing H. Nashida's note, and no longer repeats a deduction of Chapter 3.  *The norm of one lift* and *The exchange identity* each gain a short explanation suggested by K. Jin's translation.  The Overview states Theorem C for all conjugates and explains the role of the term $H$.

#### 27 November 2026. Overview

The optional Overview precedes Part I on the site and in the collected PDF.  It gives a short account of the proof, a table of the Parts, the statements taken on trust, and the notation shared by the sheets.

#### 27 November 2026. The real places (batch 15)

*Black box: discrete series and the comparison of traces* collects the real discrete-series facts and states the trace comparison used in *Equal multiplicities*. *A Bessel function at a real place* derives the transformation law, normalization and correlation from a period bound and Schur orthogonality. *Theorem B* points to the real-place character in the rescaled frame, and *Good forms and the count of the target* cites the formal-degree formula.

#### 27 November 2026. The twisting theorem (batch 13)

*Stickelberger systems for Hecke values* (formerly *A measure for Hecke values*) computes models over \(\mathbb{Q}(i)\) and states the general systems for the Hecke ratios. *From a representation to a Selmer datum* bounds the terms of the datum and combines it with the small-twists theorem and the systems for the ratios. *Twists with few congruences* now cites this deduction.

#### 27 November 2026. The root lemma in small cases (batch 16)

*Least terms and Pieri's inequalities* proves the root lemma for binary forms in one letter and in the two-letter field model. *A Hecke operator is nearly onto* points to these calculations and to the rank computation for deep forms. The general root lemma and the average remain statements read from the proof.

#### 27 November 2026. Galois cohomology, crystalline lattices and local comparison (batch 12)

Three black-box chapters in Part V collect results used in Part IX. The Galois cohomology chapter derives the relation count in *Tied primes* from the Greenberg–Wiles formula. The chapters on crystalline lattices and Galois representations give references for the local inputs to the denominator bound.

#### 27 November 2026. Frames and couplings (batch 10)

*Frames and couplings: the normal form at all places* deduces the normal form for standard data and proves jet integrality away from primes dividing the cyclotomic conductor. The one-lift and formal-group chapters now cite these deductions. *The bound is attained at many places* gives isotropic products at 3 and 5.

#### 26 November 2026. The remaining terms and the sieve (batch 14)

*Size, gain and count: the remaining terms* deduces the bounds for links and the cut for the data. *The sieve over the entries* derives the recurrence, works one step modulo 25 and bounds the sum over frequencies. The corresponding chapters of Part VII and Theorem B now cite these deductions.

#### 26 November 2026. Theorem A’s direct inputs (batch 11)

*Free levels and short bases* proves the short-spanning theorem and the standard-level class count. *The good part and the ramified forms* proves the good-projection bounds and the lower bound for the ramified dimension. Theorems A and B now cite these deductions. *Spaces, forms and twists* points to the free-level pairing and trivial stabilizers, and *The size of the composite lift* cites the standard-level count.

#### 26 November 2026. One curve at a non-split prime (batch 10, first chapter)

*The normal form of theta derivatives at a non-split prime* follows *One lift at a small non-split prime*. It computes the normal form and the derivative count for a product from one CM curve at 5. The one-lift and formal-group chapters point to the general theorem stated there.

#### 26 November 2026: batch 9, instances and references

- **Sixteen new problems.**  The first parts work out a Mellin transform with three poles, the selection of places in a prime sum, and two matrix examples for congruences and traces.  The later parts give instances of the prime window, the main inequality, isotropic vectors over a finite field, the determinant of a chain, local derivatives and norms, the exchange factor and a local Gauss sum, a cyclotomic frame, the cost of a projection, and the local and character calculations for twists.
- **References.**  The sheets give sources for primes in progressions, forms on unitary groups, Poincaré series and theta lifts.  *Which terms survive* explains the factor $z_0^{-k}$ in the bound for a pair of terms.  Sources in the index now includes R. Di’s reconstruction and explains the use of R. Zhang’s note.
- **What is not proved here.**  The index now lists the inputs taken as given by Part, immediately after *How the sheets fit together*.  The status paragraph lists the deductions.
- **Audit corrections.**  *The comparison operator* corrects the determinant modulus and spells out the character and hypotheses used at the bottom of the tower.  *Two lifts at a time* distinguishes the norm-five model from the last pair of the chain and corrects the character in the triple action and the coordinates in the two-period hint.

#### 26 November 2026. Reading progress on the website

- Mark problems as done on the HTML sheets. Chapter counts and the controls for exporting, importing and clearing progress are on the index. Marks are saved in the reader's browser.

#### 26 November 2026: batch 8, seven further sheets; the denominators split; Sources

- **Seven new sheets.**  In Part VIII: *A Hecke operator is nearly onto*.  In Part IX: *Turns and the auxiliary forms*, *The comparison operator*, *Congruences bounded by lengths*, *Auxiliary primes: even classes at no cost*, *Lengths as values of polynomials*, *Tied primes*.  Each takes over a statement that its chapter had read from the Lean code.  It either deduces that statement from narrower statements read from the code, or states it with a model and its accounting (*A Hecke operator is nearly onto*).  The status paragraph names what is still read from the code.
- **Statement chapters.**  *The cost of one lift* cites the comparison operator from its sheet.  *The determinant of a chain* and *Theorem C* cite the auxiliary forms from theirs.  *Divisibility of the composite lift* passes its theorem on elementary divisors to the new sheet.  *Twists with few congruences* takes Selmer data, Stickelberger systems and the polynomial input from *Lengths as values of polynomials*.  *Denominators of projections to lifts* says where its theorem is deduced.
- **Denominators of projections to lifts, split.**  Its first three sections are now the model sheet *Clearing a projection: two classes*.  The statement chapter defines its local terms and the Hecke polynomial operator, and gains a running instance in rank one.
- ***Two lifts at a time*** is rewritten around the last pair, worked out first in a lattice model.
- **Sources.**  A new group, expositions of the proof in its rewritten form, with M. Bolan's manuscript.
- **Checks:** each new sheet went through fidelity audits against the code and solver tests; the batch was read as a whole.

#### 26 November 2026: second coherence pass over Parts VI–IX

- **Status paragraph.**  Rewritten after a reading of Parts VI–IX as a whole.  It now separates what is proved here (the deductions) from what is stated from the Lean code, Part by Part.  The index also corrects one sentence in "How the sheets fit together" and four synopses, and lists Part VIII in the order D1, D2, D3, D5, D6.
- **Wording.**  Sentences in the sheets that said more was proved than is proved were corrected.  The same phrase is now used throughout for a statement taken from the proof: "read from the proof; not proved here".
- **The chain of deductions.**  *The seesaw identity* names the seesaw constant.  *Divisibility of the composite lift* connects the theorem on elementary divisors to the estimate it is used for.  *Theorem A* proves the two inequalities on the data that it uses.  *Theorem C* states its input (b) with a problem.  *The determinant of a chain* now proves the small-ratios statement with two problems; it was stated from the Lean code before.  Several input numbers, signs and references were corrected.
- **Definitions in one place.**  The gauge, the final level and its character, and the Petersson product are now defined in *Spaces, forms and twists*; *Theorem B* gains admissible fillings as a numbered definition.  Duplicated problems and sums were removed.
- **Checks.**  Every chapter whose statements read from the Lean code changed was audited again against the code and the findings were applied.

#### 26 November 2026: where the inputs of the main inequality come from

- ***The main inequality*** now says, for each input, where it comes from: (A1) and (A2) are parts (a) and (b) of Theorem A in the notation of the chapter, (B) is a consequence of Theorem B, and Theorem C is quoted in full.  A new sentence says that the three theorems are proved in Parts VIII, VII and IX and that the chapter uses only their statements.

#### 26 November 2026: batch 7, the second moment (second half); the whole proof

- **Two new sheets in Part VII:** *The open cell: Siegel's formula and Poisson summation* and *Positive type and the bootstrap: the second moment*.
- ***Theorem B: enough forms*** now takes its second moment from the second of these; the theorem *the second moment* leaves the chapter.  *Which terms survive* and *Good forms and the count of the target* point to the new statement.
- **Status.**  Parts VI–IX now present the whole proof.  The paragraph above lists what is stated and not proved here.
- **Checks:** each new sheet passed a fidelity audit and a solver test; the batch was read as a whole, with an extra fidelity pass.

#### 26 November 2026: batch 6, the second moment (first half); the whole collection as one PDF

- **Three new sheets in Part VII:** *Unfolding twice: Gram operators as sums over rational points*, *Which terms survive: characters, minors and the gain at the level*, *Good forms and the count of the target*.
- ***Theorem B: enough forms*** now defines the Poincaré maps, the scaled Poincaré map and the Bessel representation, and says what an admissible filling is.  It keeps the second moment as one statement and takes the near isometry of the good forms and the count of the target from the new sheets.  *The seesaw identity* now uses its Poincaré maps.
- **One file.**  The whole collection is also available as one PDF, in the order of the index, with a contents page and bookmarks.  The link is on the index, below this paragraph.  The file is rebuilt with every update.
- **Checks:** each new sheet passed a fidelity audit and a solver test; the batch was read as a whole, with an extra fidelity pass.

#### 26 November 2026: batch 5, Theorem A closed; the statement-level steps; the flowchart

- **Three new sheets.**  In Part VIII: *The level prime and the ramified forms* and *Exceptional primes: a full mark*.  In Part IX: *The local loss and the sparse places*.
- **Part VIII.**  *Theorem A* now deduces its statement from inputs that are references to sheets, except two bounds stated from the Lean code.  *Divisibility of the composite lift* takes over the theorem on elementary divisors from *Hecke nondegeneracy on the tree*.  *Divisibility along the chain* passes its general theorem to the new sheet on exceptional primes.
- **Part IX, statement-level chapters.**  *Denominators of projections to lifts* and *Twists with few congruences* now state every definition their theorems use.  The odd-class integer is written X_odd throughout.
- **Flowchart.**  The proof (Parts VI–IX) is again a separate section above Parts I–V: one tree per Part, all feeding *The main inequality*.
- **Checks:** each new sheet passed a fidelity audit and a solver test; the batch was read as a whole.  The two repaired chapters were audited again after the repair.

#### 26 November 2026: batch 4, the seesaw

- **Four new sheets in Part VIII:** *Transferring a Bessel period through a theta lift*, *Two lifts at a time*, *Lattices, cuts and the ramified forms*, *The seesaw tensor: translated vacua, gluing and the unit*.
- ***The seesaw identity*** now defines the lower chain, the definite chain, chain data and the composite lift, and deduces the identity from the four sheets.
- **Checks:** final audit rounds by an independent Claude Opus auditor; batch read by Claude Fable.

#### 26 November 2026: batch 3, the cost of one lift

- **Four new sheets in Part IX:** *Compressions and false lifts*, *Hecke values as norms of lifts*, *The bound is attained at many places*, *Test forms and the height of a Hecke ratio*.
- ***The cost of one lift*** is cut to its statement and deduction.  The comparison operator stays stated from the Lean code.
- ***The bound is attained*** passes the twelve-copy theorem to the new sheet.
- **Checks:** final audit rounds by an independent Claude Opus auditor; batch read by Claude Fable.

#### 26 November 2026: batch 2, the determinant of a chain

- **Four new sheets in Part IX:** *The norm of one lift*, *Equal multiplicities*, *The exchange identity*, *Squares and the triangle*.
- ***The determinant of a chain*** keeps the factorization and recalls the four inputs from the new sheets.
- **Checks:** final audit rounds by an independent Claude Opus auditor; batch read by Claude Fable.

#### 26 November 2026: batch 1, divisibility at a small prime and the size

- **Three new sheets in Part VIII:** *The count: congruences, directions and factorials*, *One lift at a small non-split prime*, *The size of the composite lift*.
- ***Divisibility of the composite lift*** now defines the gauge, weak chain data and the restricted chain.  Two of its inputs are now references to the new sheets.
- ***Theorem A*** passes its section on the exponent and the size theorem to *The size of the composite lift*.
- **Checks:** each new sheet passed a fidelity audit against the Lean code and a solver test; the batch was read as a whole.  The final audit rounds were done by an independent Claude Opus auditor and the batch read by Claude Fable.

#### 26 November 2026, later: the frame (batch 0)

- **Four Parts for the proof.**  The former Part VI is now four Parts:
  - VI *The frame*: *The data*, *Spaces, forms and twists*, *The main inequality*;
  - VII *Theorem B: enough forms*;
  - VIII *Theorem A: short forms*, with *The seesaw identity* and *Divisibility of the composite lift*;
  - IX *Theorem C: the lower bound*, with the determinant of a chain, the cost of one lift, the denominators and the twisting theorem.
- **New chapters, made by splitting present ones.**
  - *Spaces, forms and twists* is the last section of *The data*, now the one home of every object the proof attaches to the data.  It gains definitions of the valuation, the diagram of weights, critical pairs and the target lattice.
  - *Theorem C* is the first half of the former *Theorem C and the main inequality*; the rest is *The main inequality*.
  - *Roots of unity for many polynomials* is the first two sections of *Twists with few congruences*, with three new check problems.
- **Flowchart.**  One column per Part; the Parts of the proof are shaded.

#### 26 November 2026

- **Redesign around the rewritten Lean proof.**  The sheets now follow the proof in the form of L. Sernau's rewritten Lean proof (`github.com/lsernau/grh-lean`, commit `72fead1`).
  - 28 sheets that served only the route of the Lean code as first released were withdrawn: windows, slopes, covolumes and the old later parts.  Their URLs show a short notice with a link to the index.
  - Eleven chapters are new: *A twist for each prime*, *The bound is attained*, and Part VI, *The proof* (ten chapters, from *The data* to *Theorem C and the main inequality*).
  - Parts I–V were adapted to the new proof.  Chapter numbers follow the index; tags of removed items are retired.
- **Coherence pass.**  There is now one notation standard for all chapters.  The spaces, forms and twists of Part VI are defined once, in *The data*.  References to a theorem point to the chapter that owns it.  Every chapter went through two further rounds of comparison with the Lean code.
- **Wording.**  Alpöge is credited on the first page.  Elsewhere the sheets say "the proof".  Each chapter has one remark, "In the Lean formalization", that names the Lean declarations.
- **Restored motivation chapters.**
  - *Stepanov without multiplicity* is back in Part II, before *The chain and the square root*.
  - The side series is back: *The sign-only proof of the Riemann hypothesis for curves* and *Deligne's bound by the sign-only method*, a model in the function-field setting that the proof does not use.
- **Snapshot.**  The collection and its flowchart as they stood on 25 November 2026 are kept, frozen and not maintained, at <https://ultronozm.github.io/grh-workbook/original-route/>.  The sources are under the tag `original-route`.
- **Index.**  Added this status paragraph, a link to the flowchart at the start of "How the sheets fit together", and an opening sentence for Notation.
- **Stable tags.**  Tags were assigned to the new items of Parts I–V, *Stepanov without multiplicity* and the side series.  Part VI stays untagged until its chapters stop changing.

## ERH history

- 15 December 2026: Parts XII–XVI (Chapters 95–135), completing the proof of the short approximation theorem of Part X, and with it the whole proof.  Corrections from an independent solving pass over the published sheets (19 sheets).
- 15 December 2026: Warm-ups W2–W4: prices on a triangle, a sunflower bound from prices, and the logic of Parts XI–XVI with the shorter computation as a hypothesis.
- 15 December 2026: Part XI, *The machine model*.
- 15 December 2026: Part X, *The modular spectral plane* (Chapters 88–90): the plane from one statement about low-rank approximations of the identity, which Parts XI–XVI (in preparation) prove.
- 15 December 2026: Part VIII, *Spectral spaces*, and Part IX, *Adelic comparison*.  Part VII: cone lemmas stated generally.
- 15 December 2026: Part V, *The construction*, and Part VI, *The high digits* (S4).
- 15 December 2026: Part III, *The arithmetic bound* (S3), Part IV, *Pressure and probes*, and Part VII, *The calculus of geometric tensor functionals*.  Part II revised for precision.  Flowchart of the chapters; shared solutions on every problem.
- 14 December 2026: A flowchart links the sheets and shows where the Parts in preparation enter the proof.
- 14 December 2026: Part II, *From a zero to an excess of primes* (Chapters 8–11), proving S1.  Part I: explanations of the mechanism of the proof (index) and of several conditions; Part numbering for the whole proof.
- 14 December 2026: Part I, *The reduction* (seven chapters), first public version, with the warm-up W1.  ERH is deduced from four precisely stated results (S1–S4); the Parts proving them are in preparation.
- 14 December 2026: pilot (three sample sheets), not published.
