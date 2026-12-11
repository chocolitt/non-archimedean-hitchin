# The local spectral criterion: established results and remaining work

September 4, 2026.

**Subsequent geometric audit.** The original finite-jet certificate had
a quotient-reduction bug and two false first-order exclusions. These
have been corrected, and the geometric classification survives after
the explicit repairs documented in
[the correctness audit](normal_lagrangian_classification_correctness_audit.md).
The separate [remaining-proof audit](normal_spectral_remaining_proof_audit.md)
now checks the arithmetic comparison as well, with an explicit expansion
of the minimum-chord perturbation argument and coefficient conventions.

**Current result.** The local surface criterion is now proved for
normal reduced spectral surfaces, residue characteristic `p>3`,
rank-one microstalks, and a faithful complex multiplicative character
in the integral spin/half-form normalization. The complete statement
and proof structure are in `normal_spectral_defect_vanishing.md`.
At any singular point the local monodromy `T` has order three, and
the exact formula for an arbitrary character is

\[
d_y(M_\chi)=0\quad\text{if }\chi(T)\ne1,
\qquad d_y(M_\chi)=1/3\quad\text{if }\chi(T)=1.
\]

The geometric input now proves that every singular normal Lagrangian
surface germ is symplectomorphic to the twisted-cubic cone. The older
special cases and transfer arguments below record parts of the proof;
their former geometric restrictions have been removed. No actual
projective arithmetic example with a singular spectral surface is
constructed here. In higher dimensions the scalar point defect needs
a separate formulation. The invariant here is the surface invariant
of `finite_order_spectral_local_defects.tex`.

## The module and its normalization

For an embedded normal Lagrangian surface germ `i:Y -> T*X`, the defect
belongs to a rank-one reflexive coherent module `M`, not just to its
support. The normalized microlocal coefficient line and the coherent
spectral line differ by the half-canonical factor. On the twisted-cubic
germ the local class group is `Z/3`, the canonical module is `M1`, and
its unique square root is `M2`. Thus a trivial normalized coefficient
line corresponds to `M2`; the two nontrivial characters give `M0,M1`.

A multiplicative character of a finite field is not a change-of-scalars
functor for sheaves over that field. A faithful character preserves the
order of a local monodromy character. An arbitrary character need not:
it can kill a nontrivial character of order three. This distinction is
material for the defect, even though it is invisible to the square-root
gerbe alone.

## The cubic computation and its complex microlocal obstruction

In symplectic affine four-space take

\[
Y=\{(a,b,c,d)=(u^3,u^2v,uv^2,v^3)\},\qquad
\Omega=da\wedge dd-3\,db\wedge dc.
\]

Write `Mj` for the semi-invariants of total degree `j mod 3`. The local
resolution calculation is

\[
(d_0(M_0),d_0(M_1),d_0(M_2))=(0,0,1/3).
\]

This is an abstract nonzero-defect example, not an arithmetic
counterexample.

The complete proof in `cubic_regular_microlocal_vanishing.md` establishes:

**Complex local theorem.** A regular holonomic complex microdifferential
module supported precisely on the Legendrian lift of this cone, of
generic multiplicity one, cannot have canonical-lattice symbol with
reflexive hull `M2`. No reflexivity of the initial symbol is assumed.

The proof uses the three quadratic moment maps. Their quantizations
preserve the canonical regular lattice and act as `sl2`. If its symbol
hull were `M2`, completion and finite-dimensional semisimplicity would
produce a highest-weight vector `v` of weight `3N+2`, with
`e^(3N+3)v=0`. Exact Weyl-algebra identities instead give

\[
e^{3N+3}v=
(-1)^{N+1}\frac{((3N+2)!)^2}{3^{3N+1}(N!)^2}
h^{N+1}a^{-2N-2}v\ne0.
\]

The required real/complex comparison is proved in
`cubic_real_complex_microlocal_comparison.md`. Radial continuation
globalizes a real microsheaf germ. The action
`(a,b,c,d) -> (r^2 a,r b,c,r^(-1)d)` has symplectic weight one;
its primitive differs from the radial primitive by
`d(3(ad-bc)/2)`, which vanishes on the cone. The supported contact
categories are therefore identified. The product description in
Cote--Kuo--Nadler--Shende, *Perverse microsheaves*, Theorem 5.16,
then supplies a complex-contact lift, to which microlocal
Riemann--Hilbert applies.

Consequently the same exclusion holds for a finite constructible
complex **real** microsheaf germ supported on the cubic, with generic
rank-one microstalk. It also holds after a holomorphic symplectic
change of coordinates. This proves `d_0=0` for the half-form module
determined by such an object.

## Arithmetic transfer at a fixed front

**Historical scope.** The bounded transfer argument below remains
valid, but is superseded for the cubic by the integral relation in
the next section. Its fixed-front restriction is no longer an
obstacle for cubic germs in varying analytic coordinates.

`cubic_bounded_stalk_characteristic_transfer.md` isolates the relevant
boundedness statement. Near a jump of an actual norm filtration,
trap the lattice sheaf `P` between two fixed adjacent lattices and use

\[
F=P/L_+\ \subset\ (L_-/L_+)_B.
\]

This is an ordinary residue-field sheaf with stalk dimension at most
the rank of the block. For a full cubic block that bound is three.
It has the same nonzero microlocalization as `P`. This construction
does not use a derived tensor product with the residue field.

On a fixed finite polynomial cubic front, the cone estimate for the
norm filtration and the Gromov--Schoen local gradient/product results
give clean microsupport, including at the vertex. A common finite
front triangulation encodes these sheaves by finitely many matrices
of uniformly bounded size. If they existed in infinitely many residue
characteristics with trivial normalized monodromy, an ultraproduct
would give a characteristic-zero diagram. Every fixed local Morse
test is a finite cellular complex, so its rank and vanishing conditions
pass to the ultraproduct. Embedding its coefficient field into `C`
would give the forbidden complex microsheaf.

This argument is for the **fixed front and fixed stalk bound**. It
does not give an explicit exceptional set of primes or a uniform
bound for field-dependent analytic changes of polarization. It tests
literal finite-field monodromy; it does not implement an arbitrary
multiplicative character by coefficient extension.

**Fixed-front arithmetic theorem.** Fix the finite homogeneous cubic
projection and its real front. There is a finite set of primes such
that, outside that set, a full rank-three pluriharmonic norm block with
this spectral germ has nontrivial normalized monodromy on
`pi_1(Y_reg)=mu_3`. For a complex character faithful on this order-three
subgroup, its half-form module has type `M0` or `M1`, hence `d_0=0`.
The ordinary-sheaf transfer, coefficient bound, and homogeneous
normalization in this argument have been independently audited.

## Integral cubic relation and the rational arithmetic theorem

The shortest-chord calculation in
`cubic_chiang_short_chord_candidate.md`, checked in
`cubic_chiang_short_chord_audit.md`, establishes directly over a
field `k` that the monodromy `T` on every microstalk of a full
supported cubic microsheaf satisfies

\[
1+T+T^2=0.
\]

The real symplectic cubic link is the fourfold Legendrian cover of
the Chiang Lagrangian. Its three shortest disk contributions have
equal integral signs and based-loop labels `1,r,r^2` in
`pi_1(link)=mu_3`. Their sum is a boundary in based-loop CE. The
Asplund--Ekholm and Ganatra--Pardon--Shende geometric comparison
maps identify that algebra with linking-disk endomorphisms and its
coefficient action with microlocal transport. A boundary acts
nullhomotopically on every module, giving the displayed relation.
In rank one it excludes `T=1` for residue characteristic `p>3`.

`cubic_arithmetic_clean_microsheaf_germ.md` supplies the necessary
arithmetic object for any cubic spectral germ, including arbitrary
original rank and finite local projection degree. The GS block and
cone argument isolates the covector and phase and excludes extra
microsupport at the vertex. A single analytic contact transformation
transports the object to the cubic normal form. No transformed
ordinary-stalk bound or characteristic-zero transfer is needed.
Normalization uses the integral spin/half-form choice, not an
arbitrary coefficient-dependent `k`-spin trivialization.

Combining this with the geometric classification below gives the
result recorded in `rational_spectral_defect_vanishing.md`:

**Rational arithmetic theorem.** For an actual pluriharmonic norm
map with normal reduced spectral surface, a rational singularity
has `d_y=0` for the corresponding half-form module when `p>3` and
the chosen complex character is faithful on local monodromy. The
same holds for a germ with reduced ordinary tangent-cone scheme,
or with positive conformal symplectic weights.

An arbitrary character can kill the required order-three monodromy
and produce `M2`, with defect `1/3`. This is a conditional failure
of arbitrary character conversion at such a point, not an actual
global arithmetic counterexample. No projective local system with
such a singular point has been constructed here.

## Geometry beyond the cubic

`normal_lagrangian_exactness_and_tangent_cones.md` proves that the
ambient Liouville form has a holomorphic primitive on every isolated
normal Lagrangian surface germ. If its ordinary tangent-cone scheme
is reduced, a symplectic linearization identifies the germ with that
cone. The projectively normal Legendrian-curve classification, proved
in `normal_legendrian_cone_classification.md`, then identifies a
singular germ with the twisted cubic.

The argument in
`normal_lagrangian_complete_intersection_exclusion.md` separately
excludes isolated normal Lagrangian complete intersections: their
torsion-free Kahler differentials promote the Liouville primitive to
an ambient conformally symplectic vector field vanishing on the
germ, forcing its tangent space to be isotropic of dimension two.
This is an argument supplied in the note, not a theorem attributed
to the older literature, which explicitly left the surface case open.

`normal_rational_lagrangian_surfaces.md` proves that every singular
normal rational Lagrangian surface germ is symplectomorphic to the
cubic. The complete-intersection exclusion and Artin's formula
reduce to Tyurina's rational triple points. Exact finite jets of
closed two-forms exclude most families; uniform weighted calculations
exclude the remaining non-A families. The A family has reduced
ordinary tangent cone and is handled by the linearization theorem.
The finite certificate `rational_triple_two_form_jet_check.py` checks
all 30 truncated parameter patterns and a cubic positive control.

`weighted_normal_lagrangian_rationality.md` further proves that a
normal isolated Lagrangian surface with positive weights making the
constant ambient symplectic form homogeneous is rational. The proof
combines the Hilbert--Burch resolution with the nondegenerate
contraction pairing

\[
I_s\times(\omega_R)_{-a}\longrightarrow R_{s-k-a}.
\]

Normality, the Hopf dimension bound, and smoothness along the
maximal-weight coordinate subspace force `a(R)<0`. The
Flenner--Watanabe criterion then gives rationality. The full algebraic
argument and its source hypotheses have been independently audited.

The remaining geometric reduction is now complete in
`normal_lagrangian_conformal_grading.md`. The exact Liouville field
induces a derivation of trace two on the intrinsic cotangent space.
Its nontrivial formal torus and Hauser--Muller's analytic realization
theorem give an abstract good action by normal-surface automorphism
theory. Equivalently this is the Scheja--Wiebe nonnilpotent-derivation
criterion. The companion
`positive_grading_symplectic_homogenization.md` makes that action
conformally symplectic, using the exclusion of a closed rank-two
ambient form annihilating a minimally embedded normal surface, the
middle-weight Pfaffian, and relative Moser transport.

An independent route in the conformal-grading note uses Muller's
maximal reductive group to prove positivity of the original
Liouville-field spectrum outside cyclic quotients, then convergent
Poincare--Dulac and equivariant Darboux. Both routes have been
independently audited against the stated primary results. Thus all
normal surface germs are rational and the cubic classification
applies. The choice of complex character, and any formulation in
higher dimension, remain distinct from this proved surface result.
