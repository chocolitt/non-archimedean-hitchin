# Adversarial audit of the arithmetic microsheaf construction

September 4, 2026.

## Scope and verdict

This checks `cubic_arithmetic_clean_microsheaf_germ.md` and the underlying
argument of `harmonic_lattice_microsupport.tex`. It assumes the separate
geometric identification of the chosen embedded germ with the twisted-cubic
cone. It does **not** audit the subsequent Chekanov--Eliashberg disk count,
the identification of a local microsheaf with a module over the relevant
global endomorphism algebra, or the local Riemann--Roch calculation.

I found no counterexample or invalid inference in the local arithmetic
construction. The building input is genuinely stronger than mere
first-order approximation, and the cited theorem supplies the strength
used here. The elementary residue-space argument is necessary in addition
to that theorem; it is checked below. The conclusion is a finite
constructible **microsheaf germ**, with the prescribed normalized
coefficient line. It is not by itself a global object on a stopped
Weinstein manifold.

The assumptions must remain explicit:

* An actual locally energy-minimizing pluriharmonic norm map over a
  discretely valued local field with finite residue field is being used.
* The full spectral cycle has generic multiplicity one on the chosen
  component. Normality of the reduced support does not imply this.
* The spectral surface is embedded and finite in the original cotangent
  bundle. The local degree of its projection need not be three.
* The coefficient local system is defined using the transported integral
  spin normalization. An arbitrary new coefficient-dependent spin
  trivialization is a different normalization.

## 1. Exact analytic input

I read the primary statement in Gromov--Schoen, rather than relying on the
description in the notes:

<https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/785.pdf>

Lemma 6.2 and Theorem 6.3(ii), on printed pages 221--224, give a local
totally geodesic product containing the whole nearby image. The flat
projection has full derivative rank, and the other projection has order
greater than one at the selected point. Thus the use of actual product
containment is justified. Theorem 2.4, printed page 196, is a local
energy-to-Lipschitz estimate. Applied to the residual factor and its
order-greater-than-one decay, it makes its Lipschitz constants on shrinking
balls tend to zero. The regular set used to approach a point is dense by
Theorem 6.4.

The enlarged `GL_r` building has a central real factor. That factor is a
smooth harmonic function and can be split off first; it does not introduce
an extra singular-building hypothesis.

One must use the residual factor in the estimate. A Lipschitz estimate on
the original map alone would only give a cone of potential covectors and
would not prove clean microsupport.

## 2. Why the fixed residue decomposition lifts to actual norms

At a lattice vertex, let the central norm be the norm of a lattice
`Lambda` and let `W=Lambda/varpi Lambda`. Choose a generic vector in the
derivative flat: generic means it avoids the finitely many hyperplanes on
which two distinct restricted coordinate weights agree. Its two opposite
directions determine opposite partial flags. Their intersections are the
subspaces `W_beta` for the distinct weight functionals on the entire flat.

A tangent apartment containing the flat contains both opposite flags.
Every filtration represented by that apartment therefore splits under
the same direct sum `W=sum W_beta`. The local parallel set is the union
of these apartments, so every nearby norm filtration in the actual image
has this splitting.

Here is the point about lifts in more detail. Fix compatible direct-sum
lifts `Lambda=sum Lambda_beta`. Suppose
`d_infty(nu,nu_0)<delta<1/2`. After scaling a nonzero vector by a power of
`varpi`, its central valuation is zero. Its norm is determined by its
nonzero residue in `W` and the weighted filtration there: modifying it by
`varpi Lambda` changes the central valuation by at least one, whereas the
two possible norm errors total less than one. It therefore cannot change
the norm. Different residue summands cannot cancel, and a split weighted
filtration assigns a sum the minimum of the values of its nonzero
components. This proves

\[
\nu\!\left(\sum v_\beta\right)=\min_\beta\nu(v_\beta).
\]

Thus the assertion concerns the actual additive norms, not only their
associated graded filtrations.

At a nonvertex, the central norm has finitely many distinct phases modulo
the valuation lattice. Let `gamma>0` be the smallest cyclic gap between
them. In a norm ball of radius less than `gamma/2`, terms in different
central valuation layers remain strictly ordered. Apply the preceding
argument to each graded piece of the central periodic lattice chain and
choose lifts compatible with that chain. This gives fixed vector-space
blocks there too. At a specified height only its one central graded piece
is active. Arbitrary lifts must be understood as **compatible** lifts;
unrelated lifts of separate quotient spaces would not state a meaningful
direct-sum assertion.

The local set of norms split by these vector spaces is the corresponding
Levi product. Restricting the energy-minimizing map to a sufficiently small
ball and varying one factor at a time shows that each block projection is
energy minimizing. The first-order flat contribution in a block is one
scalar height; the remainder is a bounded linear/product projection of
the GS residual factor. Its shrinking Lipschitz constants therefore tend
to zero. There is no requirement that the chosen splitting extend around
global monodromy.

## 3. Phase extension and isolation of the correct spectral germ

On the etale locus the limiting derivative weights are pairwise distinct.
The preceding block decomposition then has one-dimensional blocks. This
does give an apartment description locally, even if that description was
not assumed initially.

The norm heights give a phase modulo `Z` attached to each labeled
covector. This is intrinsic: the jumps of the norm filtration are
intrinsic, and distinct derivatives distinguish their labeled fronts
even at a crossing of heights. Apartment changes alter a height belonging
to the same spectral line only by a valuation-lattice shift.

The symplectic cubic normal form supplies a holomorphic primitive `H` of
the tautological form on the punctured germ. Since the etale part of a
sufficiently small irreducible normal germ is connected,

\[
\theta-\operatorname{Re}H=c\pmod{\mathbf Z}
\]

has one constant value. Consequently all sheets of this germ approach the
same phase at the vertex. This is essential: coincidence of their
covectors alone would not put them in the same active residue block.

Approaching through the regular etale locus, the residual estimate gives
the derivative limit in a fixed block and norm continuity gives its phase
limit. Continuity of the finite spectral cycle identifies their covector
multiset. Since the spectrum is embedded, two different points in a fiber
cannot have the same covector. Combining this with the preceding single
phase excludes both unwanted covector clusters and a division of the
chosen germ among different phases. The resulting block has the degree
of the chosen finite germ in the original projection.

The same-label argument is necessary. Taking an arbitrary phase limit
and an arbitrary covector limit independently would not suffice.

## 4. The finite sheaf and its microsupport estimate

The strict lattice condition has the asserted stalks. If
`nu_x(v)>t`, its strict margin and norm continuity give a neighborhood on
which the constant vector `v` remains a section. This would fail for the
same naive construction with a non-strict inequality.

Near a single central jump choose constant adjacent lattices with

\[
L_+\subset\mathcal P\subset L_-,\qquad
\varpi L_-\subset L_+.
\]

The ordinary quotient `F=P/L_+` is a subsheaf of the finite constant
`k`-space `W=L_-/L_+`. It is not a derived reduction. In particular the
extra Tor term that would appear in a derived coefficient reduction has
not been silently discarded.

For a subspace `S` of `W`, the locus where `S` is contained in a stalk is
the strict subgraph of the minimum of the norms of finitely many lifts
of a basis of `S`. It is independent of the lifts because the constant
lower lattice is already contained in every stalk. If the norm family is
`L`-Lipschitz, this minimum is `L`-Lipschitz. Extension by zero from such
a subgraph has microsupport in

\[
\tau\geq0,\qquad |\xi|\leq L\tau.
\]

The sign is correct: in the constant-height case the sheaf is extension
by zero from `t<0`, whose nonzero conormal points toward positive `dt`.

The finite bar complex in the note really resolves `F`. At a stalk its
terms are the usual simplicial replacement of the covariant diagram
`S -> S` on the poset of subspaces of that stalk. This category has the
terminal object equal to the stalk itself, so its augmented complex has
zero higher homology and colimit the stalk. All inclusions used for the
last face of the differential have the correct direction. The poset is
finite because the residue field is finite. Thus microsupport estimates
pass to `F` by finitely many cones.

This verifies the elementary cone estimate independently of any
constructibility assumption on the original harmonic map. There is no
need for a uniform bound on the number of subspaces as the field varies.

## 5. No extra singular microsupport and constructibility

At any selected base point, apply the block argument and subtract its
smooth flat height. The residual Lipschitz constants tend to zero. The
intersection of the resulting microsupport cones at the fixed point
contains only the positive vertical ray. Undoing the height change gives
precisely the candidate conormal of that block.

The phase-and-derivative comparison in Section 3 places each such
candidate on the full singular Legendrian lift. Inactive heights give
locally constant sheaves and contribute no nonzero covectors. At a vertex
there is only the one covector in the isolated cluster, hence no extra
directions there. Conversely, the ordinary one-dimensional lattice jumps
on the dense etale locus give nonzero rank-one microstalks. Closedness of
microsupport supplies their entire closure.

The resulting microsupport is subanalytic: the spectral surface is
analytic and its phase is the real part of an ambient holomorphic
primitive plus a constant. The sheaf is bounded with finite-dimensional
stalks. The isotropic subanalytic microsupport criterion therefore gives
real constructibility; smooth-locus microlocal propagation gives rank
one everywhere on the punctured smooth lift. Constructibility is a
consequence here, not an assumption smuggled into the cone estimate.

## 6. Contact transport and the normalization

I checked the local quantized-contact-transformation statement as recalled
in Cote--Kuo--Nadler--Shende, Theorem 4.10, and its treatment of canonical
Maslov and secondary spin data in Section 5.2:

<https://arxiv.org/pdf/2209.12998v3>

With `Phi^*lambda_C-lambda=dG`, the contact map is

\[
(z,t)\longmapsto(\Phi(z),t+\operatorname{Re}G(z)).
\]

Direct differentiation checks its sign. It preserves
`dt-Re(lambda)` and carries the spectral phase to a constant. The cited
local theorem supplies an equivalence on a sufficiently small ambient
contact neighborhood of the vertex; analytic quantization preserves
finite constructibility locally. It need not preserve the original
ordinary-sheaf representative or its ordinary stalk bound.

Its contact-distribution differential is the complex symplectic map
`dPhi`, so the canonical stable-quaternionic Maslov data are compatible.
The punctured cubic has the homotopy type of the lens space
`S^3/mu_3`, with `H^1(-,Z/2)=H^2(-,Z/2)=0`. Its integral spin choice
exists and is unique. A quantized contact kernel over a sufficiently
small contractible ambient graph cannot add a nontrivial order-three
local system on the punctured support. Possible constant coefficient
lines and uniform degree shifts do not change character triviality.

This does not assert that arbitrary `k`-spin choices are unique.
Coefficient-dependent changes of secondary data can tensor the
coefficient local system by a `k^*` character. The integral spin choice
must be fixed first and transported, exactly as the note specifies.

Nor does this use the false assertion that every holomorphic line bundle
on a punctured analytic surface is determined by its local divisor class.
Here the classes in question are the finite-flat coefficient line and
the square-root-compatible half-form. Uniqueness of the latter follows
from its square-root condition and the vanishing of `H^1(U,mu_2)`.

## 7. Boundary of the verified conclusion

The construction passes the local audit under its stated hypotheses. It
provides the arithmetic input for a subsequent obstruction theorem, not
the obstruction theorem itself. In particular, applying a computation
for the global Legendrian link or a stopped `C^4` requires a separate
argument identifying the category of germs at the cone vertex with the
relevant global conical microlocal category and its linking-disk modules.
The local contact-transformation theorem alone is not that argument.

Likewise, identifying coefficient transport with the based-loop action,
proving the integral relation `1+T+T^2=0`, and evaluating the coherent
defect after applying a complex multiplicative character remain separate
steps. This audit does not turn those steps into consequences of GS.
