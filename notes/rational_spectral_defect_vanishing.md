# Local defect vanishing at rational spectral surface singularities

September 4, 2026.

## Precise statement

Let `X` be a smooth complex surface and let `V` be a local system over
a nonarchimedean local field with finite residue field `k` of
characteristic `p>3`. Suppose the associated pluriharmonic norm map
has an embedded normal reduced spectral surface `Y -> T*X`, with
generic multiplicity one on the component under consideration.
Let `y` be a rational singular point of `Y`.

Use the integral spin, or equivalently square-root-compatible
half-form, normalization for the rank-one microlocal coefficient line
`L_k` on the punctured germ `U=Y_reg`. Choose a character
`chi:k* -> C*` which is faithful on the image of the local monodromy
of this line. A faithful character of `k*` suffices. Let `L_chi` be
the corresponding complex flat line.

**Theorem.** With `S` the local half-canonical line, the reflexive
half-form spectral module

\[
M=j_*(S\otimes L_\chi),\qquad j:U\hookrightarrow Y,
\]

satisfies `d_y(M)=0`.

Here `d_y` is the scalar local surface defect defined in
`finite_order_spectral_local_defects.tex`. Locally the canonical line
of the smooth base is trivial, so a root of the relative canonical
line has the same local class as a root of `omega_U`. The distinction
between the coefficient line and the coherent spectral line is
essential in the theorem.

The theorem also applies whenever the embedded germ has reduced
ordinary tangent-cone scheme, or whenever it admits positive weights
for which the ambient constant symplectic form is homogeneous. The
geometric arguments cited below reduce both conditions to the rational
case. No uniform bound on the original rank or on stalk dimensions
after a change of polarization is required.

**Subsequent extension.** The normal-to-positive-grading reduction
has now been proved. The theorem therefore applies to every normal
spectral surface singularity; see
[the full surface statement](normal_spectral_defect_vanishing.md).

## 1. The geometric and numerical reduction

The [rational surface classification](normal_rational_lagrangian_surfaces.md)
identifies the germ symplectically with the twisted-cubic cone

\[
Y_0=\{(a,b,c,d)=(u^3,u^2v,uv^2,v^3)\},\qquad
\Omega=da\wedge dd-3db\wedge dc.
\]

Its punctured germ has fundamental group `mu_3`. Let `M_j` denote
the semi-invariant module of polynomials in `u,v` whose total degree
is `j` modulo three. The canonical module is `M_1`, and its unique
square root is `M_2`. The resolution calculation gives

\[
\bigl(d_0(M_0),d_0(M_1),d_0(M_2)\bigr)
       =\left(0,0,\frac13\right).
\tag{1}
\]

Consequently it is enough to exclude trivial normalized coefficient
monodromy. Indeed, tensoring `M_2` with either nontrivial order-three
flat character gives `M_0` or `M_1`.

The [reduced-tangent-cone argument](normal_lagrangian_exactness_and_tangent_cones.md)
and the [positive-weight rationality argument](weighted_normal_lagrangian_rationality.md)
give the two additional geometric cases in the statement.

## 2. The integral microlocal obstruction on the cubic

For any field `k`, the actual monodromy operator `T` on the cohomology
of a microstalk of an object supported on this cone satisfies

\[
\boxed{1+T+T^2=0.}
\tag{2}
\]

Here the smooth-locus normalization is the integral spin normalization
transported from the ambient complex Lagrangian geometry. The
calculation, including the orientation and coefficient comparisons,
is recorded in the [shortest-chord calculation](cubic_chiang_short_chord_candidate.md)
and its [independent audit](cubic_chiang_short_chord_audit.md). The
following explains the argument and the role of the singular object.

View `(C^4,Re Omega)` as real symplectic eight-space. A quaternionic
rotation identifies the Legendrian link of the cubic with the
fourfold Legendrian cover of the Chiang Lagrangian in `CP^3`. The
link is `SU(2)/mu_3`. Its shortest Hopf chords have action `1/4`
when a full Hopf orbit has action one. A minimum in this chord family
has homological degree one.

There are exactly three Maslov-two disks through a point of the
Chiang Lagrangian, with equal signs. This is the disk calculation of
[Evans--Lekili, Example 6.1.1, Lemma 6.1.2, and Theorem A(a)](https://homepages.math.uic.edu/~lekili/chiang.pdf).
Each disk lifts to a rigid disk with one shortest positive chord.
The lifting and regularity statements are
[Blakey--Chanda--Sun--Woodward, Theorem 2.9 and Proposition 2.11](https://arxiv.org/html/2401.13021v3).
Their hypotheses allow a finite cover of an embedded base Lagrangian.
Fixing the asymptotic chord removes the finite phase ambiguity; the
remaining radial translation has its canonical positive orientation.
Thus the three signed contributions are integral units with the
same relative sign.

For clarity, the loop labels must be computed upstairs. Write the
base stabilizer as

\[
\Gamma=\langle r,q\mid r^3=1, q^4=1, qrq^{-1}=r^{-1}\rangle,
\qquad \mu_3=\langle r\rangle.
\]

The three lifted boundary paths have endpoints `q,qr,qr^2` in
`SU(2)`. Closing them using one reference path gives loop labels
`1,r,r^2` in the Legendrian link. A simultaneous reversal or a common
unit does not alter the vanishing conclusion.

A small Morse--Bott perturbation can make the chosen minimum the
least-action chord. Its differential then has no negative chord
terms. At this action there are no sphere or closed-orbit bubbles;
the three regular constrained lifts persist. Equivalently, all Reeb
generators have positive homological degree and based-loop chains
have nonnegative degree, so this degree-one differential contributes
only degree-zero loop coefficients. It follows that

\[
1+r+r^2=0\quad\hbox{in }H_0\bigl(CE(\Lambda;C_*(\Omega\Lambda))\bigr).
\tag{3}
\]

This is the norm element in the fundamental-group algebra, not the
abelian disk potential of the Chiang Lagrangian. The latter loses
the order-three labels.

To apply (3) to an arbitrary microsheaf, use
[Asplund--Ekholm, Theorems 1.1--1.2 and Lemma 4.2](https://arxiv.org/pdf/2102.04858)
and [Ganatra--Pardon--Shende, Theorem 1.4 and the local continuation constructions](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf).
The based-loop CE algebra is the endomorphism algebra of a linking
disk; that disk corepresents the microstalk. The geometric comparison
maps identify the based-loop coefficient action with microlocal
transport. Thus the microstalk of every supported object is a module
over this algebra. A boundary acts nullhomotopically, giving (2) on
its cohomology. One does not need a scalar augmentation or a bound
on the ordinary stalks of the object.

Radial continuation applies the link calculation to a germ through
the vertex. Holomorphic symplectic coordinate changes lift locally
to real contact transformations and preserve this conclusion with
the transported integral normalization.

## 3. Why the arithmetic object meets the support condition

One must use the full local norm-lattice sheaf, rather than only a
finite-field line on the smooth support. Near a jump, trap the strict
lattice sheaf `P` between adjacent constant lattices
`L_plus subset P subset L_minus`. Then

\[
F=P/L_{\rm plus}\subset(L_{\rm minus}/L_{\rm plus})_B
\]

is an ordinary finite-dimensional `k`-sheaf with the same nonzero
microlocalization.

The clean-support proof uses the local derivative-flat product
containment for the harmonic map, and its residual gradient estimate:
[Gromov--Schoen, Lemma 6.2, Theorem 6.3(ii), and Theorem 2.4](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/785.pdf).
The opposite residue flags split the local norm filtration into
blocks indexed by distinct derivative covectors. Subtracting a block's
smooth flat height makes its Lipschitz constants tend to zero on
shrinking balls. The sheaf cone estimate

\[
SS(F)\subset\{\tau\ge0,\ |\xi|\le L\tau\}
\]

then leaves only that block's derivative conormal at the given phase.
At the singular point all covectors of the chosen normal germ
converge to the same covector; the same argument excludes extra
microsupport there. Local exactness of the cotangent one-form on a
normal Lagrangian surface supplies the single limiting phase.
Generic microstalks have dimension one, and closedness of microsupport
supplies the entire spectral lift. The detailed argument for arbitrary
rank and original polarization is in
[the clean arithmetic germ theorem](cubic_arithmetic_clean_microsheaf_germ.md),
using the block and cone arguments of
`harmonic_lattice_microsupport.tex`.

The block's rank can exceed three: the original finite projection of
a cubic germ need not be a generic linear projection. This affects
ordinary stalk bounds, but does not affect existence of the clean
microlocal object. A single analytic contact transformation then
transports that object to the cubic normal form. The present argument
uses (2) directly over `k`, so no uniform bound after this transform
and no characteristic-zero transfer are needed.

## 4. Conclusion and the character qualification

In rank one, `T` is a scalar and `T^3=1`. If `T=1`, equation (2)
reads `3=0`, impossible for `p>3`. Therefore `T` has order three.
Our hypothesis on `chi` ensures that `chi(T)` also has order three.
By (1) the half-form module is `M_0` or `M_1`, and its defect vanishes.

In particular, if the residue field is literally `F_p` and
`p=2 mod 3`, no rank-one clean arithmetic cubic germ can occur under
these hypotheses. For a larger residue field the relevant condition
is whether `k*` contains an element of order three.

An arbitrary multiplicative character can send `T` to one. In that
case the resulting half-form module is `M_2`, with defect `1/3`.
Thus the arithmetic relation is a statement about actual finite-field
monodromy; it is preserved by faithful characters but not by all
characters. This observation is a conditional failure of arbitrary
character conversion at a cubic point. It is not, by itself, a
global arithmetic counterexample: that would require an actual
projective `X,V` realizing such a singular spectral point.

The additional geometric reduction in
`normal_lagrangian_conformal_grading.md`, also proved by the shorter
good-action and symplectic-homogenization route, now extends the
result to every normal spectral surface singularity. In higher
dimensions the scalar point defect still requires a separate
formulation.
