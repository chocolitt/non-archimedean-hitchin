# The local defect for normal spectral surfaces

September 4, 2026.

**Geometric proof audit.** A subsequent adversarial check found an
error in the finite-jet quotient reducer and two false first-order
exclusions in the rational-surface step. The reducer and proof have
been corrected; direct weighted arguments cover both affected cases,
and an independent full-matrix calculation verifies the remaining
exclusions. See the [classification audit](normal_lagrangian_classification_correctness_audit.md).
That audit concerns the geometric classification. A subsequent
[audit of the remaining proof](normal_spectral_remaining_proof_audit.md)
checks the arithmetic microsheaf, integral disk relation, categorical
comparisons, half-form normalization, and Riemann--Roch calculation.
It supplies the previously compressed fixed-weight argument at the
minimum chord and makes the finite-field comparison explicit.

## Result and conventions

This note concerns the **surface** defect. Let `X` be a smooth complex
surface, and let `V` be a local system over a discretely valued local
field with finite residue field `k` of characteristic `p>3`. Assume
its pluriharmonic norm map has an embedded normal reduced spectral
surface `Y -> T*X` and a rank-one microstalk on the component being
considered. Let `y` be a singular point and `U` its punctured germ.

Use the integral spin, or square-root-compatible half-form,
normalization of the arithmetic coefficient local system `L_k` on
`U`. This normalization matters: a coefficient-dependent change of
trivialization can itself introduce a character. Write

\[
\rho:\pi_1(U)\longrightarrow k^\times,
\qquad L_\chi=\mathbf C_{\chi\circ\rho}
\]

for a chosen multiplicative character `chi:k* -> C*`. The coherent
spectral module in this normalization is

\[
M_\chi=j_*\bigl(S\otimes_{\mathcal O_U}
 (L_\chi\otimes_{\mathbf C}\mathcal O_U)\bigr),
\qquad S^{\otimes2}\simeq\omega_U,
\quad j:U\hookrightarrow Y.
\tag{1}
\]

The canonical bundle of the smooth base is locally trivial, so the
relative canonical line gives the same local class. The local square
root `S` is unique in the singularities occurring below. Formula (1)
distinguishes the normalized coefficient line from the coherent
spectral line.

**Theorem.** The group `pi_1(U)` is cyclic of order three, and `rho`
has order three. For a generator `gamma`, put `T=rho(gamma)`. Then

\[
\boxed{
d_y(M_\chi)=
\begin{cases}
0,&\chi(T)\ne1,\\[2pt]
\frac13,&\chi(T)=1.
\end{cases}}
\tag{2}
\]

In particular a faithful character, which one may always choose,
proves the local criterion `d_y=0` at every singular point of a normal
spectral surface. If `k=F_p`, singular points under these hypotheses
can occur only when `p=1 mod 3`.

An arbitrary character is not interchangeable with a faithful one.
For example, the trivial character produces defect `1/3` at any
singular point under consideration. This is a pointwise conditional
statement; this note does not construct a projective local system
whose spectral surface has a singular point. It therefore does not
claim an independently constructed global arithmetic counterexample.

## Definition and calculation of the local defect

For completeness, let `mu:Z -> Y` resolve the germ and let `mathcal L`
extend `M|U` to a line bundle on `Z`. Write `g:Z -> T*X` for the
composite map. The symplectic derivative complex is

\[
T_Z\xrightarrow{dg}g^*T(T^*X)
 \xrightarrow{(dg)^*\Omega}\Omega_Z^1.
\]

Its middle and last cohomology sheaves `mathcal H^1,mathcal H^2`
are supported on the exceptional fiber. Define the rational
exceptional divisor `A` by

\[
A\cdot E_i=\deg(\mathcal L|E_i)-\frac12K_Z\cdot E_i,
\qquad
C_y=\chi(\mathcal H^2)-\chi(\mathcal H^1).
\]

With

\[
\epsilon_y=
\ell(M/\mu_*\mathcal L)+\ell(R^1\mu_*\mathcal L),
\]

the local invariant used here is

\[
d_y(M)=-\frac12A^2+\frac1{24}C_y-\epsilon_y.
\tag{3}
\]

The identification over `U` supplies the injection `mu_*mathcal L -> M`.
The expression is independent of resolution and extension. It is
invariant under an ambient holomorphic symplectomorphism. When `X`
is smooth projective and `M` is a global reflexive module satisfying
the half-Chern condition, its sum is
`r chi(O_X)-chi(Y,M)=deg c_2(pi_*M)`; the argument here establishes
pointwise vanishing, rather than relying on cancellation in that sum.

The local geometric result proved below identifies the singularity
with the twisted-cubic cone

\[
(u,v)\longmapsto(u^3,u^2v,uv^2,v^3)=(a,b,c,d),
\qquad\Omega=da\wedge dd-3db\wedge dc.
\tag{4}
\]

It is `C^2/mu_3` for the scalar action. Let `M_j` denote the
semi-invariant module of total degree `j mod 3`, for `j=0,1,2`.
Its resolution is the total space of `O_(P1)(-3)`, with exceptional
curve `E^2=-3`, `K_Z.E=1`, and extensions
`mathcal L_j=pr*O_(P1)(j)`. Their pushforwards are `M_j` and their
first higher direct images vanish, so `epsilon_y=0`.

The derivative complex in the chart
`(s,t) -> (s,st,st^2,st^3)` has middle and last cohomology
`O_E(-1)` and `O_E(-2)`, respectively. Thus `C_y=-1`. Since
`A.E=j-1/2`, equation (3) gives

\[
d_y(M_j)=\frac{(j-1/2)^2}{6}-\frac1{24}
        =\frac{j(j-1)}6.
\tag{5}
\]

In particular the three defects are `0,0,1/3`. The canonical module
is `M_1`, and its unique square root is `M_2`. Trivial normalized
coefficient monodromy therefore corresponds to the one class with
nonzero defect.

## Why normal surface germs reduce to (4)

**Geometric theorem.** Every singular normal Lagrangian surface germ
in a smooth holomorphic symplectic fourfold is holomorphically
symplectomorphic to (4).

Here is the proof structure, with the full arguments linked at the
steps involving substantial local algebra.

First, the ambient radial Liouville form `lambda` has a holomorphic
primitive on the germ. On a resolution its pullback is closed and
vanishes on every exceptional component. A plumbing neighborhood
retracts onto those components, so all periods vanish. Integrating
and descending by normality gives `df=lambda|Y_reg`. An ambient
lift `F` defines a tangent conformal vector field

\[
D=\tfrac12\operatorname{Euler}-X_F,
\qquad\mathcal L_D\Omega=\Omega.
\]

It fixes the isolated singular point. The embedding is minimal of
dimension four: otherwise an equation with a nonzero linear part
would have a nonvanishing tangent Hamiltonian field whose flow moves
that isolated singular point. Thus the trace of the induced field
on the intrinsic cotangent space is `2`, so this derivation is not
nilpotent.

The Scheja--Wiebe theorem then supplies an abstract good `C*` action
on the normal surface germ. The exact statement is recalled in
[Wahl, Section 3.16](https://www.numdam.org/item/CM_1985__55_3_269_0.pdf)
and [Muller, Theorem 1 and its proof](https://arxiv.org/pdf/alg-geom/9604015).
A fully checked alternative via the formal semisimple torus,
Hauser--Muller's analytic realization theorem, and convergent
normal forms is given in
[the conformal-grading reduction](normal_lagrangian_conformal_grading.md).

An abstract positive action suffices here. In a minimal equivariant
embedding with weights `w_i`, decompose `Omega=sum Omega_j` and put
`W=sum w_i`. A nonzero constant part of `Omega_j` for `2j<W` would
be a closed form of constant rank two near the origin, since
`Omega_j^2=0` by weight. Such a form cannot vanish on a minimal
normal surface: locally it is `df wedge dg` for a submersion, whereas
normality and `df wedge dg=0` on the surface force `f,g` to factor
through one curve-normalization parameter. Their classes in the
cotangent space would be dependent. Therefore the nonzero Pfaffian
of `Omega(0)` comes entirely from `Omega_(W/2)`. This homogeneous
piece is symplectic. Equivariant Darboux makes it constant.
The complete proof, including the curve factorization and a relative
Moser comparison with the original form, is in
[positive grading and symplectic homogenization](positive_grading_symplectic_homogenization.md).

For a normal surface with positive conformal symplectic weights,
[the Hilbert--Burch argument](weighted_normal_lagrangian_rationality.md)
proves rationality. Its key contraction is the bilinear map with no
zero divisors

\[
I_s\times(\omega_R)_{-a}
\longrightarrow R_{s-k-a},\qquad
(F,\kappa)\longmapsto\kappa(E,X_F).
\]

Here `s` is the smallest equation degree, `k` the symplectic weight,
and `a` the a-invariant. Minimality, the Hopf dimension bound, and
smoothness along maximal-weight axes force `a<0`; the
Flenner--Watanabe criterion gives rationality.

Finally, a singular rational germ has embedding dimension four and
multiplicity three. In Tyurina's list, the
[closed-two-form calculation](normal_rational_lagrangian_surfaces.md)
excludes every non-A family, using exact finite jets and uniform
weight identities for the remaining parameter ranges. The A family
has reduced ordinary tangent-cone scheme. The Liouville field then
linearizes the germ symplectically to that cone, and the
projectively normal Legendrian-curve calculation leaves exactly the
twisted cubic. This proves the geometric theorem. These local
arguments are supplied in the linked notes; the classification is
not being attributed as a ready-made theorem to the external sources.

## What the full arithmetic microlocal object forces

The full norm filtration provides a finite constructible real
`k`-microsheaf supported precisely on the singular spectral lift.
It is obtained locally as the ordinary quotient `P/L_+` between
adjacent norm lattices. Gromov--Schoen's derivative-flat splitting
isolates the covector and phase block. After subtracting its flat
height, the residual Lipschitz constants tend to zero; the sheaf
cone estimate excludes additional microsupport at the singular
point. This works in arbitrary original rank and finite projection
degree. The complete construction and its transport through an
analytic contact transformation are in
[the clean arithmetic germ theorem](cubic_arithmetic_clean_microsheaf_germ.md).

On the cubic, every such full supported object has monodromy

\[
1+T+T^2=0
\tag{6}
\]

on microstalk cohomology. The proof is integral. A quaternionic
rotation identifies the link with the fourfold Legendrian cover of
the Chiang Lagrangian. The three shortest disk contributions have
equal signs and loop labels `1,r,r^2` in `pi_1(link)=mu_3`.
They make this norm element a boundary in based-loop
Chekanov--Eliashberg chains. The linking-disk comparison identifies
its action on a microsheaf with microstalk transport, proving (6).
This uses the disk count of
[Evans--Lekili, Lemma 6.1.2](https://homepages.math.uic.edu/~lekili/chiang.pdf)
and the geometric comparisons of
[Asplund--Ekholm](https://arxiv.org/pdf/2102.04858) and
[Ganatra--Pardon--Shende](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf).
The disk lifts, integral signs, loop labels, and continuation maps
are checked in [the cubic calculation](cubic_chiang_short_chord_audit.md).

This is the point at which the **full singular object** is used.
A rank-one line on the punctured cone alone need not satisfy (6).
An Euler cycle alone also cannot distinguish the three module
classes in (5).

Since the microstalk has rank one and `p>3`, equation (6) rules out
`T=1`. Together with `T^3=1` it says that `T` has order three.
If `chi(T)` is nontrivial, (1) has class `M_0` or `M_1`; if it is
trivial, (1) has class `M_2`. Equation (5) proves (2).

No complex coefficient extension of an `F_p`-sheaf is asserted:
there is no such extension of fields. The integral relation is
proved over the residue field itself; a faithful multiplicative
character then preserves the order of the resulting scalar.

## Scope

This settles the pointwise criterion for normal spectral **surfaces**
with a faithful character and the stated rank-one normalization.
It also gives the exact dependence on any other chosen character.
It does not replace `M_chi` by the untwisted coefficient line in (1),
and it does not supply an actual projective arithmetic counterexample
for a nonfaithful character. For varieties of dimension greater than
two, the scalar defect at a point must first be replaced by an
appropriate transverse or cycle-valued formulation; no such
higher-dimensional theorem is asserted here.
