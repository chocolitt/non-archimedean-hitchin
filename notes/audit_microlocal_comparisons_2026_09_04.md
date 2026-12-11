# Audit of the cubic microlocal comparisons

September 4, 2026. This is an independent audit of the comparison and
normalization steps in `cubic_chiang_short_chord_audit.md`, Section 6 of
`cubic_arithmetic_clean_microsheaf_germ.md`, and the relevant parts of
`cubic_real_complex_microlocal_comparison.md`.

## Verdict and precise conditional statement

I found no fatal mismatch in these comparison steps. This verdict is
conditional on two inputs which this audit does **not** prove:

1. the arithmetic construction really gives a microsheaf germ with full
   microsupport contained in the cubic Legendrian lift, including at
   its vertex;
2. the norm element `1+r+r^2` is zero in degree-zero homology of the
   **ordinary based-loop** CE algebra of the smooth cubic link, with
   its specified integral brane data.

Given those inputs, the cited geometric comparisons do imply that
`1+T+T^2=0` on the cohomology of the microstalk of the arithmetic
microsheaf. An abstract equivalence of algebras would not suffice. The
argument must retain the coefficient maps and local continuation maps,
as explained below.

This audit establishes neither the disk count giving input 2 nor the
normal-Lagrangian-surface classification. It also does not turn a
multiplicative character of a finite field into a field extension.

## 1. From a vertex germ to the full cone

Let `C` be the standard cubic cone in `W=C^4`, endowed with the radial
Liouville form. Its real contactification has contact form

`dt-Re(lambda_rad)`.

The radial Liouville flow lifts to a contact flow which preserves
`C x {0}` and fixes the vertex. A microsheaf supported on this set need
not be *assumed* radially equivariant: equivariance follows from the
microsupport condition.

The exact reference is Nadler--Shende, *Sheaf quantization in Weinstein
symplectic manifolds*, [arXiv:2007.10154v4](https://arxiv.org/pdf/2007.10154v4),
Remark 9.23, printed pp.48--49. Its assertion concerns objects with
conic microsupport, including singular microsupport. It is stronger
than the preceding Corollary 9.22, whose smoothness qualification must
not be imported into, or confused with, this remark. Quantization of
the flow yields a family with zero cotangent coordinate in the flow
parameter, hence local constancy in that parameter.

Here is the local-to-global application explicitly. Represent the germ
on a sufficiently small radial ball `B`. For each `a>=0`, transport it
to the dilated ball `B_a`. For `a<=b`, the flow argument on the finite
interval `[a,b]` gives an identification between the restriction of the
transported object on `B_b` and the object on `B_a`. The isotopy
quantization supplies the composition coherences. Descent on the
increasing cover `{B_a}` produces an object on all of `W`, supported on
`C`. One retains the original object on `B`; there is no extension
across the vertex, no extension by zero across a sphere, and no
artificial boundary conormal. Each point is treated on a finite flow
interval, so completeness of the original small neighborhood is not
required.

Equivalently, apply the zero-time-covector argument to the contracting
flow on `B`: all contracted points remain in the domain of the
original object. This gives the overlap identifications just used.
The radial parameter is contractible, so this passage creates no
monodromy character. Microstalk transport around an outer link is
identified with transport around a smaller link already in `B`.

## 2. The actual stopped category is available

Take the stopped Weinstein pair

`(W,Lambda)=(C^4, link(C))`.

The relative core is the entire cone `C`, including zero: the ordinary
core of `C^4` is zero and the inward Liouville trajectories from the
stop fill the punctured cone. The pair is real analytic, its relative
core is subanalytic isotropic, and the ambient tangent bundle has a
constant stable polarization. These are the relevant hypotheses of
Ganatra--Pardon--Shende, [*Microlocal Morse theory of wrapped Fukaya
categories*](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf),
Theorem 1.4 and Corollary 7.22. Their coefficient convention permits
any commutative ring. The linking disk gives a compact corepresentative
of the microstalk.

The theorem concerns compact objects on its Fukaya-category side. This
does **not** require the arithmetic object to be compact. Once the
linking disk has image `D_x`, the complex `RHom(D_x,F)` is defined for
every object `F` of the full microsheaf category, and has the required
endomorphism-algebra action.

The embedding in Theorem 1.4 is made using a choice of Liouville
hypersurface embedding; its independence of all such choices is not a
theorem claimed in that paper. Independence is unnecessary here: fix
one embedding, and use its actual compatibility diagram in Proposition
7.24. This is an important limitation on what can be claimed from the
reference, but is not an obstruction to this application.

## 3. The AE coefficient map, not merely its algebra isomorphism

Asplund--Ekholm,
[*Chekanov--Eliashberg dg-algebras for singular Legendrians*](https://arxiv.org/pdf/2102.04858),
Theorems 1.1 and 1.2, identify the linking-disk endomorphism algebra
with the based-loop CE algebra of a smooth connected Legendrian. The
lens-space link is allowed: there is no simply-connectedness condition
in Theorem 1.2. Choose a Morse handle decomposition with one top
handle, as required there. The ribbon is a cotangent disk neighborhood
of the link. Both ambient first Chern classes in their setup vanish.

Lemma 4.2 is the essential extra information. In its notation the
restriction of the comparison to the coefficient algebra satisfies

`alpha = psi o beta`,

where `alpha` is the usual cotangent-fiber-to-based-loop map, and
`beta` is the surgery map for the cotangent ribbon. Thus the coefficient
map is retained by the comparison. Their replacement of a contractible
top-cell disk by a point is a homotopy-equivalent based-loop model and
does not eliminate the order-three fundamental group.

The CE algebra here is the ordinary algebra on chains and chord words.
No passage through a completed BCSW algebra is justified or needed by
these theorems. A relation known only in such a completion would be
insufficient without a further argument.

AE frequently writes `C` in examples and does not restate a global
coefficient convention with a quantifier over fields. The coefficient
extension requires a chain-level check, which gives the following.

* Ekholm--Lekili explicitly permits arbitrary characteristic in its
  coefficient convention, Section 2, printed p.15, and uses cubical
  based-loop chains over the chosen field in Section 3.1. In Section
  3.2 its CE differential is obtained from oriented fundamental chains
  by boundary-path evaluation and the Alexander--Whitney construction.
  There is no averaging over the fundamental group.
* The possible denominator issue from multiply covered anchoring
  planes is addressed by the actual analytic input: Ekholm,
  [*Holomorphic curves for Legendrian surgery*](https://arxiv.org/pdf/1906.07228),
  printed p.2 and Section 2.1. Distinguished boundary punctures give
  asymptotic markers on anchoring planes. These remove their finite
  symmetries, so the relevant perturbed spaces are manifolds, rather
  than orbifolds with rational weights. Theorem 1.1 supplies compact
  orientable manifolds with corners. The paper explicitly states that
  this construction allows integer counts.
* The disks for the coefficient and surgery maps have a distinguished
  boundary puncture or monotone parallel-copy labels. EL Appendix A,
  Theorems 74--75 and its subsequent orientation paragraph, supplies
  their regularity, compactification, and relative-spin orientations.
  These are oriented chains, not characteristic-zero virtual counts.
* AE Remark 3.3 invokes Ekholm's Theorem 1.3(1): the diagonal disks
  have algebraic count `+/-1`. Its surgery quasi-isomorphism is
  triangular for the action filtration with precisely these units on
  the diagonal. AE Theorem 1.2 has the same triangular proof after the
  coefficient quasi-isomorphism in Lemma 4.2.
* In the coefficient part of Lemma 4.2, the cotangent-fiber-to-loop
  comparison works over the chosen field, including for this
  non-simply-connected base. Tensor products of coefficient
  quasi-isomorphisms preserve quasi-isomorphisms over a field. The
  action filtration is exhaustive; a chain involves finitely many
  chord words, and below a fixed action there are finitely many Reeb
  chords in the chord-generic model. This is an ordinary filtered
  chain argument, not an assertion about a completed algebra.

Ekholm's analytic paper initially assumes `pi_1(X)=0` to simplify the
ambient grading discussion and explicitly notes the extension beyond
that assumption. It imposes no simply-connectedness requirement on
the Legendrian link in the AE application: AE itself assumes `c_1=0`
and states Theorem 1.2 for every smooth connected Legendrian.
Anchoring planes are attached only at orbits contractible in the
filling; noncontractible orbits have no such plane. The local marker,
transversality, and orientation constructions do not take a quotient
by a covering group. Thus this simplifying ambient assumption does
not turn the lens-space coefficient algebra into its trivial-character
quotient, and does not introduce a division by three.

These checks give the comparison over every field with the chosen
brane orientations. It should be presented as this deduction from the
oriented chain construction, rather than a quotation that AE's theorem
statement itself explicitly contains an all-fields quantifier. No
Whitehead lemma, semisimplicity, group-order inversion, or factorial
denominator occurs in this comparison.

## 4. Why the coefficient loop is the microstalk loop

There is an actual path version of the surgery construction, not just
an anticipated one. Ekholm--Lekili,
[*Duality between Lagrangian and Legendrian invariants*](https://arxiv.org/pdf/1701.01284),
Appendix B.3, Theorem 86 and the paragraph containing equations
(41)--(42), uses distinct cotangent fibers at points of the collar.
Its output has chains of paths at the two ends of a CE word; equation
(42) is compatibility with path concatenation on cohomology. The later
AE theorem provides the quasi-isomorphism, without relying on the
earlier comparison's then-conjectural status.

At a smooth point of the cone, linking disks have a local cotangent
fiber model times a fixed normal factor. On a small contractible chart,
the continuation along a short path is the local integral generator.
The coefficient part of the surgery construction evaluates that
generator to the same path. Under the GPS sheaf comparison, the local
generator induces the ordinary continuation of a microstalk.

This last identification uses the construction of the equivalence:
GPS Theorem 3.6 identifies the local system of Morse characters;
Theorems 4.28 and 5.36 realize it by microstalk corepresentatives and
linking disks. The pseudo-continuation construction and its
composition law are in Proposition 5.14 and Corollary 5.30. Proposition
7.24 retains this description after the hypersurface embedding.
Subdivide a loop into such charts and compose. This proves the needed
degree-zero loop compatibility, up to the harmless inversion arising
from opposite-category conventions.

This local path argument is important. Merely saying that an
equivalence sends each linking disk to *some* microstalk
corepresentative would leave a possible local-system twist. The
integral local continuation maps, together with the specified brane
data, remove that freedom.

Consequently the image of `r` in the endomorphism algebra acts on
`RHom(D_x,F)` by microstalk transport around `r` (or its inverse).
The unit acts as the identity. The image of the norm element acts as
`1+T+T^2`; inversion preserves this element. A boundary in the algebra
acts trivially on the cohomology of every module. No augmentation or
one-dimensional ordinary stalk is being substituted for that module.

## 5. Integral spin, finite-field spin, and the half-form

The punctured cubic retracts onto the lens space `S^3/mu_3`. In
particular

`H^1(U,Z/2)=H^2(U,Z/2)=0`.

There is therefore a unique ordinary spin structure. The complex
symplectic canonical Maslov datum and its secondary data are described
by Cote--Kuo--Nadler--Shende,
[*Perverse microsheaves*](https://arxiv.org/pdf/2209.12998v3),
Theorem 1.1 and Corollary 1.2. Their `k`-spin structures are more
numerous than ordinary spin structures: after the obstruction
vanishes, they form a torsor for `H^1(U,k^*)`. The proof under audit
must use the ordinary integral spin structure and extend its
coefficients; it cannot choose an arbitrary new `k`-spin structure.

For the quotient-character modules, `omega_U=M_1|U` and
`S=M_2|U` satisfies `S^2=omega_U`. Square roots **with their square
identifications** form a torsor for `H^1(U,mu_2)`, which vanishes.
This is the appropriate uniqueness statement. It is not a claim that
the unrestricted holomorphic Picard group of the punctured analytic
space is cyclic of order three.

The identification with the positive half-canonical symbol, rather
than its inverse, is supported by D'Agnolo--Schapira,
[*Quantization of complex Lagrangian submanifolds*](https://arxiv.org/pdf/math/0506064),
the proof of Theorem 6.1 and equation (6.1): the symbol transitions of
the simple generators are the square-root transitions of canonical
forms. Their WKB analogue is Theorem 9.1 and Corollary 9.2. Thus the
trivial normalized coefficient line corresponds to the coherent
half-form `M_2|U` in the convention of the defect calculation.

A holomorphic symplectic germ isomorphism lifts by its exact primitive
change to a real contact isomorphism. On contact distributions it
induces a complex symplectic linear map and hence preserves the
canonical Maslov datum. The ordinary spin structure transports to the
unique one on the punctured cubic. A local contact kernel is defined
on an ambient neighborhood containing the vertex; its graph is
contractible after shrinking. Its line ambiguity is therefore
constant on that graph, not an order-three local system on the
punctured support. The normalized character is consequently preserved.

## 6. The older real-to-complex comparison

This comparison is not needed to deduce the finite-field monodromy
relation once the CE inputs hold. Its specific steps also survive the
audit:

* The mixed action `(a,b,c,d)->(r^2 a,r b,c,r^-1 d)` has symplectic
  weight one and preserves the cubic. It is not a positive action.
* Its primitive differs from the radial primitive by the differential
  of `(3/2)(ad-bc)`, which vanishes on the cubic. The contact
  translation therefore identifies the supported categories.
* CKNS Theorem 5.16 is stated on invariant open sets. Globalization by
  the positive radial flow must occur first; applying that theorem
  directly on a small ball would be invalid.
* In the proof of Theorem 5.16, equations (23)--(24) identify the
  relevant symplectization with a product. Tensoring with the constant
  local system on `C^*` gives the desired lift, with no character added
  on `U`.
* A single generic microstalk degree can be uniformly shifted to the
  perverse degree because the smooth locus is connected. Definition
  6.12 and Theorem 6.13 use precisely microstalks on that locus to
  test the condition. The complex contact Riemann--Hilbert theorem
  then applies to the lifted object.

The general real/complex contactification comparison remains a
different question. None of the above permits identifying arbitrary
real microsheaves with regular microdifferential modules without the
cubic-specific action and globalization construction.

## Final logical boundary

The comparisons checked here justify the implication

`clean singular arithmetic germ + ordinary CE norm boundary`

`=> 1+T+T^2=0 for its integrally normalized microline`.

They do not prove either premise. In particular, even a completely
correct AE/GPS comparison cannot repair an erroneous disk count or a
microsupport estimate that omits extra directions at the vertex.
