# An arithmetic microsheaf at an arbitrary embedded cubic spectral germ

September 4, 2026.

The [independent arithmetic audit](audit_arithmetic_microsheaf_2026_09_04.md)
checks the building, lattice, phase, and microsupport steps below.
Its output is a germ near the contactified vertex. The subsequent
extension to the full radial cone and the action of the ordinary
based-loop CE algebra are justified separately in
[the comparison audit](audit_microlocal_comparisons_2026_09_04.md).

This note separates existence of the finite-field microlocal object from
the bounded characteristic-transfer argument in
`cubic_bounded_stalk_characteristic_transfer.md`. The latter assumes a
fixed finite projection and a uniform ordinary-stalk bound. Neither is
needed for the existence statement proved here. In particular, the
local degree of the original cotangent projection can exceed three.

The assertion below is a deduction from the local building splitting
theorem and elementary sheaf estimates, not a theorem about singular
spectra quoted from Gromov--Schoen.

## 1. Precise statement

Let `B` be a sufficiently small complex surface ball and let

\[
u:B\longrightarrow\mathcal B(\mathrm{GL}_r(K))
\]

be the pluriharmonic additive-norm map obtained locally from an actual
`K`-local system. Here `K` is a discretely valued locally compact field,
`O` its valuation ring, `varpi` a uniformizer with valuation one, and
`k` its finite residue field. Locally the underlying vector space is
constant, and we write the norms as `nu_x`.

Suppose the full spectral cycle is reduced, with generic multiplicity
one, and is realized as an embedded finite Lagrangian surface in
`T*B`. Let `y_0` be one point above `x_0`, and suppose the embedded germ
`(Y,y_0)` is holomorphically symplectomorphic to the normal twisted-cubic
cone

\[
C=\{(a,b,c,d)=(s^3,s^2t,st^2,t^3)\}\subset\mathbf C^4,
\qquad \Omega_C=da\wedge dd-3\,db\wedge dc.
\tag{1}
\]

Only the chosen germ is required to be cubic. Other spectral points may
lie above `x_0`. After shrinking, denote by `d` the degree of the finite
cover represented by the chosen germ in the **original** polarization.
There is no assertion that `d=3`, or that `r=3`.

**Theorem.** The norm filtration determines, near the contact lift of
`y_0`, a finite constructible real `k`-microsheaf whose support is exactly
the full singular Legendrian lift of `(Y,y_0)` and whose microstalk on
its smooth locus is one copy of `k` in the normalized degree. There is
no additional microsupport at the vertex. In the original polarization
this object has an ordinary sheaf representative obtained from a local
norm block of rank `d`.

Every chosen holomorphic symplectomorphism from `(Y,y_0)` to (1) lifts
to a local real contact transformation. It transports the preceding
object to a finite constructible real `k`-microsheaf germ supported on
the standard cubic lift. Using the transported integral spin
normalization, its rank-one coefficient local system is the original
one. In particular, triviality of its normalized character is
preserved.

The coefficient field is `k`, which can be `F_(p^f)`. An object of rank
one over `k` need not have rank one over `F_p` after restriction of
scalars. The existence statement has no lower bound on `p`. A separate
obstruction stated over every field of characteristic `p` can be
applied directly over `k`.

## 2. Phase and the isolated spectral cluster

Use the tautological form `lambda` on `T*B` and the convention
`Omega=d lambda`. Put

\[
\lambda_C=\iota_{E/2}\Omega_C,
\qquad E=a\partial_a+b\partial_b+c\partial_c+d\partial_d.
\]

The restriction of `lambda_C` to `C_reg` is zero. Let `Phi` be the
given symplectomorphism. On an ambient contractible neighborhood there
is a holomorphic function `G` such that

\[
\Phi^*\lambda_C-\lambda=dG.
\tag{2}
\]

Consequently `H=-G|Y` is a holomorphic primitive of `lambda|Y_reg`.
This argument uses the given cubic normal form; no general primitive
theorem for singular Lagrangians is needed here.

On the etale spectral locus the norm map is locally in an apartment in
the relevant weight directions. A norm basis writes its heights as
`a_i(x)`, with `lambda_i=2 partial a_i`. The corresponding front phase
is `a_i mod Z`. This defines an intrinsic labeled map `theta` on the
etale part of the chosen spectral germ, with

\[
d\theta=\operatorname{Re}\lambda.
\]

The etale part of a sufficiently small irreducible normal germ is
connected: removing a proper complex analytic subset does not
disconnect it. Hence

\[
\theta=\operatorname{Re}H+c\pmod{\mathbf Z}
\tag{3}
\]

for one constant `c`. It extends across the vertex by this formula.
Let `t_0` be its value there. In a small height interval we choose the
real lift `Theta=Re H+c`.

The local apartment assertion used here does not assume away building
singularities. At an arbitrary point, Gromov--Schoen's derivative-flat
splitting and the residual gradient estimate identify the limiting
multiset of apartment derivatives with the intrinsic derivative
weights. At a point where the relevant spectral covectors are
distinct, their weight blocks have dimension one, so their norm
directions have no residual building factor. This gives the required
apartment description. The argument is detailed in the next section
and in `harmonic_lattice_microsupport.tex`.

## 3. A local norm block, without a rank-three hypothesis

At `x_0`, the local Gromov--Schoen theorem gives a derivative flat
`F_0`, a product neighborhood containing the **entire** nearby image
of `u`, and a residual harmonic map of order greater than one. The
residual Lipschitz constants on shrinking balls tend to zero. If the
intrinsic derivative vanishes, the residual assertion applies to the
whole map.

The inputs are [Gromov--Schoen, Lemma 6.2 and Theorem 6.3(ii),
pp.221--224, and Theorem 2.4, p.196](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/785.pdf).
These results give local product containment and analytic estimates;
the following interpretation for norm filtrations is linear algebra
in the `GL_r` building.

First take a lattice vertex. Opposite generic directions in `F_0`
define opposite partial flags in the residue space
`W=Lambda/varpi Lambda`. Their intersections give a fixed direct sum

\[
W=\bigoplus_\beta W_\beta
\tag{4}
\]

by the distinct weight functionals on `F_0`. Every local apartment
containing `F_0` respects both flags and hence (4). All nearby norm
filtrations in the product germ therefore split according to (4).

Any compatible lifts `Lambda=direct_sum Lambda_beta` split the nearby
norms themselves. Indeed, in a norm ball of radius less than one half,
a vector's norm is determined by its leading valuation layer and the
weighted filtration on its residue. Different blocks cannot cancel
in that layer, and higher valuation layers cannot alter it. Thus the
norm of a sum is the minimum of the norms of its block components.

At a nonvertex use the periodic lattice chain of the central facet.
Take a radius less than half the smallest positive cyclic gap between
its distinct jump heights. The same argument in each graded residue
piece splits the local filtration. A chosen height interval meets only
its active residue piece. This additionally labels the blocks by their
central phase.

These decompositions define a local Levi product of norm buildings.
The norm maps in its factors are harmonic: the energy of a map into
this metric product is the sum of the factor energies, and variation
in a single factor is an allowed local variation. Its flat coordinate
in block `beta` is a smooth height `a_beta`; after subtracting it, the
block norm map has residual Lipschitz constants tending to zero.
Compatible lifts and the resulting vector-space decomposition are
not asserted to be canonical or globally monodromy invariant.

Approach `x_0` through apartment-regular points. Within a fixed block,
the spectral derivatives tend to `d a_beta(x_0)`, since the residual
derivatives tend to zero. Their phases tend to the central jump
label of that same block. Continuity of the finite spectral cycle
identifies these derivative limits with its fiber covectors, with
multiplicity. Distinct points of that fiber are distinct covectors,
because the spectral variety is embedded. The real-part map on
complex covectors is injective.

It follows that the block with covector `y_0` and phase `t_0` contains
exactly the sheets of the chosen germ. There cannot be another phase
block of those same sheets: (3) makes their limiting phase unique.
Shrink the neighborhood so that the different fiber-covector clusters
remain disjoint. The selected block then has rank `d` and spectral
support exactly the chosen finite germ. Call its norm family `nu^Y`.

This is the necessary isolation argument. The existence of a cubic
component alone is not a splitting theorem for the original local
system. The splitting here comes from the actual local image of its
harmonic norm map and need only exist on the base ball.

## 4. A finite residue-field sheaf and its cone estimate

For the selected block define the ordinary strict lattice sheaf

\[
\mathcal P^Y_{(x,t)}=\{v:\nu^Y_x(v)>t\}.
\]

Choose the adjacent constant lattices `L_+ subset L_-` at the central
jump `t_0`. Continuity and the gaps to the other jumps give, on a
sufficiently small open neighborhood,

\[
L_+\subset\mathcal P^Y\subset L_-,\qquad
\varpi L_-\subset L_+.
\]

Therefore

\[
F=\mathcal P^Y/L_+\subset (L_-/L_+)_B
\tag{5}
\]

is an ordinary sheaf of finite-dimensional `k`-spaces. Its stalk
dimensions are at most `d`. The quotient by the constant `L_+` does
not change microlocalization away from the zero section. This is not
derived reduction modulo `varpi`.

For completeness, the estimate used to control the singular points is

\[
\operatorname{SS}(F)\subset
\{(x,t;\xi,\tau):\tau\geq0,\ |\xi|\leq L\tau\}
\tag{6}
\]

whenever the norms are `L`-Lipschitz for
`d_infty(nu,nu')=sup_(v neq 0)|nu(v)-nu'(v)|`.
Here is a coefficient-independent proof. For every subspace
`S subset W=L_-/L_+`, let `U_S` be the locus where `S subset F_(x,t)`.
Choose lifts of a basis of `S`. Then `U_S` is the strict subgraph of
the `L`-Lipschitz function `min nu_x(v)` over these lifts. Extension
by zero from such a subgraph satisfies (6), by the usual cone criterion.

Resolve `F` by the finite bar complex

\[
C_q=\bigoplus_{S_0\subsetneq\cdots\subsetneq S_q}
       k_{U_{S_q},!}\otimes_k S_0.
\tag{7}
\]

The first face is induced by `S_0 subset S_1`, the last face by
extension by zero for `U_(S_q) subset U_(S_(q-1))`, and the other
faces delete an intermediate subspace. At a stalk the indexing
category is the poset of subspaces of `F_(x,t)`, with terminal object
`F_(x,t)`. The augmented complex is exact. The finite field makes
the poset finite. All terms satisfy (6), so the same is true of `F`.

The number of terms in (7) may depend on `k` and `d`. We need only its
finiteness for the current norm map. This argument imposes no uniform
front, coefficient, presentation-size, or stalk bound across different
arithmetic examples.

## 5. Microsupport at all points, including the vertex

Apply the local block argument at any base point of the selected norm
map, including ramification points. After replacing `t` by
`t-a_beta(x)`, the residual Lipschitz constants tend to zero. Intersect
(6) over shrinking neighborhoods. At an active phase the only possible
nonzero covectors are therefore

\[
\tau\bigl(dt-d a_\beta(x)\bigr),\qquad \tau>0.
\tag{8}
\]

If the height is not a norm jump, the sheaf is locally constant.

The phase and derivative in (8) must be compared with the same labeled
spectral sheet. Choose apartment-regular etale points approaching the
base point and a sheet in that fixed block. The residual estimate
gives convergence of its covector to `d a_beta(x)`; norm continuity
in the same periodic-chain block gives convergence of its phase to
the active height. Properness of the finite local spectral cover and
(3) identify this paired limit with a point of its Legendrian lift.
It follows that

\[
\operatorname{SS}(F)\setminus0
\subset
\Lambda_Y^+
:=\{(x,\Theta(y);-\tau\operatorname{Re}\ell(y),\tau):
       y\in Y,\ \tau>0\}.
\tag{9}
\]

At the chosen vertex all covectors in this isolated block converge to
the one covector `ell(y_0)`. Subtracting its flat height reduces (8)
to the positive vertical ray. This ray belongs to `Lambda_Y^+` at
the vertex; there is no extra family of directions there. Other
spectral points over `x_0` have been removed by the block construction,
so their derivatives cannot spoil this conclusion.

At every etale labeled front, the lattice jumps by one dimension and
its nonzero microstalk is `k`, up to the fixed Morse degree. These
fronts are dense in the lift. Closedness of microsupport supplies the
reverse inclusion in (9). Thus equality holds at the vertex as well.

The graph in (9) is a subanalytic conic Lagrangian: `Y` is analytic and
`Theta` is the restriction of the real part of an ambient holomorphic
function plus a constant. The subanalytic isotropic-microsupport
criterion, together with the finite stalks in (5), proves that `F` is
real constructible. See [Kashiwara--Schapira, *Sheaves on Manifolds*,
Section 8.4](https://doi.org/10.1007/978-3-662-02661-8). Local constancy
of the microlocal category on a smooth Lagrangian propagates the
generic rank-one microstalk over the entire smooth lift.

This proof controls the singular microsupport directly. Neither
generic rank one nor the analytic description of the spectral cycle
alone would imply (9).

## 6. Arbitrary analytic symplectic change and the coefficient line

In the conventions of Section 2, the contact form on the original
contactification is `dt-Re lambda`. Equation (2) gives the contact
map

\[
T(z,t)=(\Phi(z),t+\operatorname{Re}G(z)),\qquad
T^*(dt-\operatorname{Re}\lambda_C)=dt-\operatorname{Re}\lambda.
\tag{10}
\]

By (3), it takes the spectral lift to the constant-height cubic lift;
a constant height translation makes that height zero. No condition on
the differential of the original projection is used here.

The local quantized-contact-transformation theorem transports the
finite constructible microlocal object through (10). One convenient
reference is [Cote--Kuo--Nadler--Shende, *Perverse microsheaves*,
arXiv:2209.12998v3, Theorem 4.10](https://arxiv.org/pdf/2209.12998v3),
which recalls Kashiwara--Schapira, Corollary 7.2.2. The analytic local
kernel construction preserves finite constructibility and microstalk
rank. It need not preserve an ordinary sheaf representative or its
ordinary stalk dimensions. The result required here is a germ in the
finite constructible real microsheaf category.

For the normalization, use the canonical Maslov datum of the complex
symplectic ambient manifold and transport the integral spin choice on
the smooth support. These data and their relation to normalized
microstalks are described in the same source, Theorem 1.1 and
Corollary 1.2. The contact distribution in (10) identifies by projection
with the symplectic tangent bundle; its induced map is `d Phi`, a
complex symplectic map. Thus (10) preserves the canonical datum.

The punctured cubic retracts onto the lens space `S^3/mu_3`.
Its groups `H^1(-,Z/2)` and `H^2(-,Z/2)` vanish, so the ordinary spin
structure exists and is unique. Equivalently, its half-canonical
holomorphic class is the unique square root `M_2` of `M_1=omega` in
the local class group `Z/3`. Hence the transported integral spin
normalization is the standard one on the cubic. Changing a contact
kernel within the ambient germ can only supply a constant line and
a degree normalization, not an order-three character on the punctured
support. The resulting rank-one character is therefore preserved
under the induced identification of fundamental groups. If a generator
is replaced by its inverse, character triviality is still unchanged.

There is an important distinction here. In CKNS's coefficient-dependent
terminology, **`k`-spin** trivializations may differ by a `k^*` local
system. They need not be unique on the punctured cubic. Arbitrarily
changing that trivialization could change the order-three character.
The statement uses the ordinary integral spin structure and then
extends coefficients to `k`; it does not make an arbitrary new choice
of `k`-spin trivialization.

## 7. What is, and is not, supplied

An actual harmonic norm map with a generically reduced cubic spectral
germ supplies the full finite-field singular microlocal object needed
by a characteristic-`p` theorem about that category. The construction
works one germ and one residue field at a time, in arbitrary original
rank and finite cotangent degree. Thus an obstruction proved directly
over `k` does not require the old fixed-front characteristic-transfer
theorem.

The following remain separate hypotheses or arguments:

* Generic multiplicity one is necessary for a rank-one microstalk;
  normality of the reduced support alone does not imply it.
* The norm-building argument here uses a discrete valuation and a
  finite residue field. It is not asserted for an arbitrary norm map
  over a nondiscretely valued coefficient field.
* A chosen group character `k^* -> C^*` is not a scalar extension of
  fields. No characteristic-zero sheaf or quantization is constructed
  in this note.
* The integral or characteristic-`p` obstruction on the standard cubic
  is a different theorem. Its proof must apply to the finite
  constructible **microsheaf** just obtained, without an unstated
  ordinary-stalk bound.
