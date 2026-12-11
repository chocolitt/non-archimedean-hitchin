# Exactness and reduced tangent cones of normal Lagrangian surfaces

## Scope

This note proves two geometric reductions for an isolated normal
Lagrangian surface germ. Neither assumes that the germ is produced by
a p-adic local system, and neither alone proves the arithmetic local
index criterion. The second result strengthens the linearization step
in `link_acyclicity_spectral_defect_test.md`: vanishing of the untwisted
first cohomology of the link is not required for that step.

Throughout, `(Y,0)` is a normal surface germ in a smooth holomorphic
symplectic fourfold, with its unique singular point at `0`.

## 1. The ambient Liouville form is exact on the germ

Take Darboux coordinates `z_1,...,z_4`, with constant symplectic form
`omega`, and put

\[
E=\frac12\sum z_i\partial_{z_i},\qquad
\lambda=\iota_E\omega,\qquad d\lambda=\omega.
\]

**Lemma.** There is a holomorphic function `F_Y` on the normal germ,
vanishing at `0`, with `dF_Y=lambda` on `Y_reg`.

**Proof.** Take a good resolution `mu:Z -> Y`, and let `D` be its
exceptional divisor. The form `beta=(i mu)^*lambda` is holomorphic
on `Z`. It is closed because it is closed away from `D`, where the
map is Lagrangian, and holomorphic equality extends across `D`.
Its pullback to each exceptional component is identically zero,
since that component maps to the point `0`.

A sufficiently small plumbing neighborhood `N` of the SNC divisor
`D` deformation retracts onto `D`. Every one-cycle of `D` is represented
by piecewise smooth paths in its components, including paths around
cycles of the incidence graph. All periods of `beta` on these paths
vanish. Thus the de Rham class of `beta` on `N` is zero. Path integration
gives a single-valued holomorphic primitive `F_N`; the primitive is
constant on the connected exceptional fiber.

Properness lets us shrink the target neighborhood `B` so that
`mu^{-1}(B)` is contained in `N`. Normality gives `mu_*O_Z=O_Y`, so
`F_N` descends to `F_Y` on `B`. Subtract its value at `0`. This proves
the lemma. In particular, no assumption on `H^1(link,C)` was used.

## 2. Reduced ordinary tangent cones imply symplectic linearization

**Proposition.** Suppose the ordinary tangent-cone scheme
`Spec gr_m O_{Y,0}` is reduced. Then `(Y,0)` is analytically
symplectomorphic to its ordinary tangent cone.

**Proof.** Lift the primitive in Section 1 to an ambient holomorphic
function `F` with `F(0)=0`. Define `X_F` by
`i_{X_F}omega=dF`, and put `V=E-X_F`.
On the smooth Lagrangian locus, `V` is tangent to `Y`. It therefore
preserves the radical ideal of `Y`, so its holomorphic flow preserves
`Y` and its unique singular point. Consequently `V(0)=0`, which gives
`dF(0)=0`. Thus `F` has order at least two.

Write `F_2` for its quadratic term. In the flat deformation to the
tangent cone, use the fibers `Y_s=s^{-1}Y` and the ambient functions

\[
F_s(z)=s^{-2}F(sz),\qquad F_0=F_2.
\]

For `s != 0`, the equality `dF=lambda` on `Y_reg` scales to
`d_z F_s=lambda` on the smooth part of `Y_s`. Near a smooth point of
the reduced central fiber, the flat family is smooth. The equality
therefore specializes to `dF_2=lambda` on the smooth locus of the
tangent cone. Its radial field `E` is tangent, and contraction gives

\[
F_2=E(F_2)=\lambda(E)=0.
\]

Since the tangent-cone scheme is reduced, `F_2` lies in the initial
ideal of `Y`. Lift this degree-two relation to an equation `G` of `Y`
with quadratic term `F_2`. Replacing `F` by `F-G` preserves its
restriction to `Y` and gives `F=O(|z|^3)`. Hence

\[
V=E+O(|z|^2),\qquad \mathcal L_V\omega=\omega.
\]

Let `Phi_t` be its local flow. On a sufficiently small ball, its
negative real-time flow exists for every `s>=0` and satisfies
`|Phi_{-s}(z)| <= 2|z| exp(-s/2)`. The differential equation then gives

\[
\frac{d}{ds}\bigl(e^{s/2}\Phi_{-s}(z)\bigr)
 =O(|z|^2e^{-s/2}).
\]

Consequently the maps `e^{s/2}Phi_{-s}` converge uniformly on a smaller
ball to a holomorphic local biholomorphism `phi`, tangent to the
identity. Cauchy estimates also give convergence of derivatives.
Since `Phi_{-s}^*omega=e^{-s}omega`, every map in this limit is
symplectic. Thus `phi` is symplectic. The flow identity gives
`phi_*V=E`, so `phi(Y)` is an ordinary cone. Because `phi` is tangent
to the identity, this cone is the original tangent cone. This proves
the proposition.

## 3. Classification and the local index consequence

The cone in Section 2 is normal and smooth away from its vertex. Its
projectivization is therefore a smooth projectively normal Legendrian
curve in `P^3`. The assertion about projective normality follows also
from depth at least two for the normal standard graded coordinate
ring: its degree-`n` part equals the global sections of `O(n)` on Proj.

The independent proof in
`normal_legendrian_cone_classification.md` shows that this curve is
a line or twisted cubic. It uses the full projective normality
provided by normality of the affine cone. Since our germ is singular,
the line case is excluded. We therefore obtain:

**Theorem.** Every isolated normal Lagrangian surface germ whose
ordinary tangent-cone scheme is reduced is analytically
symplectomorphic to the twisted-cubic cone. No assumption on the
first cohomology of the link is needed.

The classification is the projectively normal statement of
Levcovitz--McCune (2002), with a self-contained proof in the cited
companion note. It does not use Serge Lvovski's proposed stronger
theorem about **linearly** normal Legendrian curves, arXiv:2008.01418:
that preprint was withdrawn for an error in Theorem 1.1, as recorded
at <https://arxiv.org/abs/2008.01418>.

For a rank-one reflexive sheaf `M` on any germ covered by the theorem,
the local divisor class group is `Z/3`. In the notation of
`finite_order_spectral_local_defects.tex`, its three types have

\[
d_y(M_0)=d_y(M_1)=0,\qquad d_y(M_2)=\frac13.
\]

The derivative-complex definition of `d_y` is invariant under
ambient holomorphic symplectomorphisms: the symplectic derivative
complex is carried to an isomorphic complex, while the resolution
intersection and finite-length terms are intrinsic to the module.
The numerical formula is therefore unchanged by the linearization.

**Conditional local vanishing.** Suppose, in addition, that `M` is
the actual classical specialization of a flat module over a
first-order holomorphic Weyl quantization of the ambient germ. Then
`d_y(M)=0`.

Indeed, first-order Weyl quantization is symplectically invariant:
in symmetric ordering it has product
`f star g = fg + epsilon {f,g}/2` modulo `epsilon^2`; change of
holomorphic symplectic coordinates preserves this product. Thus we
can use the cubic normal form. The explicit matrix calculation in
`twisted_cubic_first_order_quantization_obstruction.md` excludes
`M_2` as an integrable first-order specialization. The other two
module types have defect zero.

This assertion concerns a flat first-order coherent module with
precisely the specified reflexive specialization. An object only
defined after inverting the quantization parameter, or a lattice
with a nonreflexive specialization, does not meet that hypothesis.

The arithmetic task still requires a condition on the actual
singular object that forces the appropriate coherent module type.
Local exactness of `lambda` does not supply such a condition.

## 4. A full complex regular microlocal extension is sufficient here

There is now a stronger conclusion for the same class of germs.
Suppose an actual complex regular holonomic microdifferential module
is defined on a neighborhood of the Legendrian lift of `Y`, with
support precisely that lift and generic multiplicity one. Let `F`
be the symbol of its canonical regular lattice. Then

\[
d_y(F^{**})=0.
\]

Indeed, the symplectic linearization lifts to a local holomorphic
contact transformation. Quantized contact transformations transport
the regular module and its canonical lattice. Apply the theorem in
`cubic_regular_microlocal_vanishing.md`, which excludes the `M2` hull
even when `F` is a proper finite-colength submodule of that hull.
The two remaining hull types have zero defect.

The hypothesis here is an actual complex regular holonomic object.
It does not automatically follow from a real microsheaf or a
finite-field character on the smooth locus. The arithmetic comparison
and the case of a nonreduced tangent-cone scheme remain separate.
