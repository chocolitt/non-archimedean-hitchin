# Finite microsupport tests for a fixed triangulation

Research memorandum, 5 September 2026. This makes one part of the
coefficient-transfer argument finite and explicit. It does not construct
a common triangulation for all arithmetic fronts, transfer an arbitrary
specified characteristic-p object, or produce a complex quantization.

## 1. The geometric statement

Let M be a compact real analytic manifold and let S be a finite subanalytic
Whitney triangulation. Put

\[
 \Sigma=N^*_{\infty}S\subset S^*M,
\]

the union of the unit conormals of the open simplices. It is a closed
subanalytic Legendrian subset. Write C_1,...,C_m for the connected
components of its smooth Legendrian locus, and choose a point q_a in each
C_a. There are finitely many such components by subanalytic finiteness.
We consider the nonzero microsupport throughout; locally constant summands
are allowed.

For a field k and an S-constructible complex F with bounded finite-rank
stalks, write mu_a(F) for its microstalk at q_a, with any fixed local
grading and orientation convention. Only its vanishing will matter, so
neither a global grading nor a global orientation on C_a is required.

**Proposition.** Let Lambda be any closed subanalytic isotropic subset of
Sigma. Then

\[
 SS^{\infty}(F)\subset\Lambda
 \quad\Longleftrightarrow\quad
 \mu_a(F)=0\quad\text{for every }a\text{ such that }
 C_a\not\subset\Lambda.
 \tag{1}
\]

The points q_a can be fixed before Lambda is chosen. In particular, q_a
itself is allowed to lie in Lambda even when some other point of C_a does
not.

**Proof.** Constructibility implies SS^infinity(F) is contained in Sigma.
Along each C_a, the microstalks of F form a locally constant object, with
the usual possible grading/orientation twisting. Consequently vanishing
at one point is equivalent to vanishing everywhere on C_a.

If the microsupport is contained in Lambda and C_a is not contained in
Lambda, take a point of C_a outside Lambda. Its microstalk is zero; local
constancy gives mu_a(F)=0.

Conversely, (1) implies vanishing at every smooth point of Sigma outside
Lambda. The smooth-point detection theorem for nested subanalytic
isotropics then gives SS^infinity(F) contained in Lambda. This last theorem
is essential: one may not simply ignore the singular part of Sigma.
It says that an object with support in Sigma cannot have an additional
microlocal component supported only on that lower-dimensional part.
See Ganatra--Pardon--Shende, Proposition 4.10 and Corollary 4.22, cited
below. This proves (1). QED.

Equivalently, the nonzero microsupport is determined by the subset

\[
 J(F)=\{a:\mu_a(F)\ne0\},\qquad
 SS^{\infty}(F)=\bigcup_{a\in J(F)}\overline{C_a}.
 \tag{2}
\]

Indeed, the nonvanishing smooth locus is contained in the microsupport,
and closedness gives one inclusion in (2). Apply smooth-point detection
to the closed union on the right to get the other. Formula (2) is a
statement for this fixed triangulation; moving the front generally
requires moving the triangulation.

## 2. Integral tests and bounded matrix presentations

Let P be the finite face poset of S. The category of S-constructible
sheaves is the category of P-diagrams. Its standard projective generators
are the extensions by zero of the constant sheaves on open stars.

Each mu_a is corepresented by a perfect object Q_a in this integral
diagram category. These objects can be constructed before choosing the
field. One first takes the ordinary local Morse cone for a real analytic
test function, refines the triangulation to make that cone constructible,
and applies the left adjoint back to the original diagram category.
The refinement preserves compactness; hence the result is perfect. This
is the construction in Ganatra--Pardon--Shende, Proposition 4.20. Thus

\[
 \mu_a(F)\simeq
 R\operatorname{Hom}_{kP}(Q_a\otimes^{\mathbf L}_{\mathbf Z}k,F).
 \tag{3}
\]

Here kP denotes the incidence algebra, with the variance chosen to match
the diagram convention. Finite Morse cochain complexes and their
incidence maps commute with scalar extension. This is the reason (3)
uses the same integral test for all fields.

Fix an integer B, and restrict now to ordinary sheaves with stalk
dimensions at most B. There are finitely many dimension vectors, at most
(B+1)^{|P|}. After choosing bases, a diagram consists of finitely many
matrices satisfying polynomial composition relations over Z.
Evaluating each perfect test Q_a produces a bounded finite complex of
these vector spaces. Its differential entries are polynomial expressions
in the diagram matrices and the fixed integral incidence maps. Acyclicity
is a finite union of locally closed rank conditions. A chosen idempotent
in a perfect representative is handled by its induced idempotent on the
finite vector-space complex, with its rank included among these
conditions.

It follows that each of the following bounded existence problems is
represented, after choosing bases and a finite union of dimension/rank
vectors, by a scheme of finite type over Z:

* vanishing of any selected subset of the tests mu_a;
* prescribed bounded cohomology dimensions of all the tests mu_a;
* constructibility for a specified coarser stratification, encoded by
  invertibility of the relevant generization maps;
* being a subsheaf of a fixed constant B-dimensional sheaf, encoded by
  compatible injective maps.

The scheme of based data suffices for existence. No quotient by change of
basis, construction of a coarse moduli space, or assertion that every
object lifts is required.

## 3. A uniform prime bound within the fixed diagram category

Fix S, B, and finitely many additional integral test conditions as above.
For every closed subanalytic isotropic Lambda contained in Sigma, the
condition SS^infinity(F) contained in Lambda is obtained by choosing a
subset of the same m vanishing tests. There are at most 2^m choices.

**Corollary.** There is a finite set of primes P_bad, depending only on
these fixed data, such that existence of the required bounded sheaf over
a field of characteristic p outside P_bad implies existence over C. The
same exceptional set works for every Lambda contained in Sigma.

**Proof.** Each test pattern has a finite-type scheme over Z. If its
complex fiber is empty, its rational fiber is empty. On a finite affine
cover, localization at Q kills the unit, so a nonzero integer annihilates
the coordinate ring. Hence that pattern has points in only finitely many
positive characteristics. Take the union of these finite sets over the
finitely many test patterns. QED.

For exact support, rather than support containment, require mu_a to be
nonzero on the selected components and use (2). The same argument works.
For fixed microranks one also fixes the corresponding cohomology
dimensions and degrees in the finite tests. A bound on ordinary stalks,
or a separately established bound on representatives, remains necessary.

## 4. Consequence and remaining geometric problem

This strengthens the fixed-front ultraproduct argument in
[the earlier transfer note](cubic_bounded_stalk_characteristic_transfer.md):
within a fixed finite triangulation there really is a finite list of
microsupport tests, and the prime bound can be chosen uniformly over its
possible support conditions. No contact isotopy between different
supports is used.

For the spectral-realization goal, a quotient from one adjacent lattice
interval has ordinary stalk dimension at most the representation rank.
The corollary therefore applies whenever that quotient has a representative
in one of finitely many specified integral diagram/Morse models.

The remaining family problem is to produce such models for the actual
fronts and their descent data. A topological trivialization of the
spectral surfaces alone does not identify their conormal strata or Morse
tests. A promising precise target is a relative construction of the
finitely many integral Morse kernels for a family of ambient fronts,
with verified specialization to every fiber. That relative construction,
its bounds, and the treatment of the periodic height coordinate are not
proved here.

Even a uniform finite-model theorem would give an existence transfer
outside a finite exceptional set. It would not address every prime, lift
a prescribed multiplicative character through additive equations, or
supply the global untwisted complex quantization needed in
[the arbitrary-cycle DQ criterion](dq_semistable_reduction_arbitrary_cycles.md).

## Sources

The sheaf-theoretic inputs are [Ganatra--Pardon--Shende, *Microlocal Morse
theory of wrapped Fukaya categories*, Section 4](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf):
Lemma 4.7 identifies the finite diagram category; Proposition 4.8 identifies
constructibility with the conormal support condition; Proposition 4.10
and Corollary 4.22 give smooth-point detection; Proposition 4.20 constructs
integral perfect microstalk representatives. The finite test reduction,
matrix presentation, and prime-bound corollary above are deductions from
these results.
