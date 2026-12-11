# From exactness to a positive conformal grading

Status: the complete reduction has passed an independent audit,
including the precise formal-to-analytic group theorem, cotangent
representations, and convergence in the Poincare domain. The final
classification also uses the two companion arguments named in Section 6.

Let `(Y,0)` be an isolated normal singular Lagrangian surface germ in a
smooth holomorphic symplectic fourfold. This note supplies the step from
local exactness to the positive conformal-symplectic grading required by
`weighted_normal_lagrangian_rationality.md`. A cyclic quotient
singularity can be separated off at the start, since it is rational.

## 1. The conformal derivation and its trace

Use Darboux coordinates with constant symplectic form `Omega`, and let

\[
 E_0=\frac12\sum_{i=1}^4 z_i\partial_{z_i},\qquad
 \lambda=\iota_{E_0}\Omega.
\]

The exactness lemma in
`normal_lagrangian_exactness_and_tangent_cones.md` gives a holomorphic
function `f` on `Y` satisfying `df=lambda|Y_reg`. Lift it to an ambient
holomorphic function `F`, set `i_(X_F)Omega=dF`, and put

\[
 D=E_0-X_F.
\]

Then `D` preserves the ideal of `Y` and `L_D Omega=Omega`. Its local
flow preserves the unique singular point, so `D(0)=0`.

The ambient embedding is minimal: if an equation of `Y` had a nonzero
linear differential at `0`, its Hamiltonian field would be a nonzero
vector field tangent to `Y`. Its local flow would move the isolated
singular point, a contradiction. Thus `I(Y)` is contained in the square
of the ambient maximal ideal, and the four-dimensional ambient
cotangent space is the intrinsic cotangent space of `Y`.

Writing `D_1` for the linear part, the conformal symplectic identity
gives

\[
 \operatorname{tr}(D_1)=2.
\]

For example, this follows by applying `L_D` to the volume form
`Omega^2`, which has eigenvalue `2`, and evaluating at `0`.

## 2. A nontrivial formal torus on the surface

Let `D^S` be the intrinsic formal semisimple part of `D`. After a
formal change of ambient coordinates it is diagonal:

\[
 D^S=\sum_{i=1}^4\lambda_i z_i\partial_{z_i}.
\]

The eigenvalues are those of `D_1`. The completed ideal of `Y` is
preserved by `D^S`: on every finite jet algebra the invariant ideal
subspace is invariant under the semisimple part of the corresponding
linear operator; passing to the inverse limit proves the assertion.
Equivalently, this is Theorem 3.2 of
[Kruff, *Invariant ideals of local analytic and formal vector fields*](https://arxiv.org/pdf/1811.02389).

The formal semisimple part also satisfies

\[
 \mathcal L_{D^S}\Omega=\Omega.
\]

This is precisely Lemma 2.1 of
[Jiang--Truong--Zung, *Normalization of Singular Contact Forms and Primitive 1-forms*](https://link.springer.com/article/10.1007/s40306-024-00545-5).
Their Theorem 1.3(i) also supplies a simultaneous formal symplectic
and Poincare--Dulac normalization. We do not yet assert convergence.

Let `T` be the Zariski closure, in the diagonal algebraic torus of
`GL(4,C)`, of the one-parameter subgroup

\[
 t\longmapsto \operatorname{diag}(e^{t\lambda_1},\ldots,
 e^{t\lambda_4}).
\]

It is a connected algebraic torus. On each finite jet algebra the
completed ideal is invariant under this one-parameter subgroup and
hence its algebraic closure. Therefore `T` acts rationally on the
completed surface germ. Its action is faithful on the cotangent
space, and it is positive dimensional because the trace is `2`.
The element `D^S` belongs to its Lie algebra.

## 3. Normal surface automorphism groups force positive spectrum

The formal torus can be transferred to an analytic action with the
same cotangent representation. The exact source is Theorem 2 of
[Hauser--Muller, *Algebraic singularities have maximal reductive automorphism groups*, Nagoya Math. J. 113 (1989), 181--186](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/347C44A6020A53B2F8C7E9BA860FE223/S0027763000001343a.pdf/algebraic-singularities-have-maximal-reductive-automorphism-groups.pdf).
Their notion of algebraic singularity includes all isolated analytic
singularities, by Artin's algebraization theorem, as stated immediately
before Theorem 2. Algebraizing an isolated germ first does not change
its intrinsic cotangent representation.

We now use the two structural facts for normal surface singularities
recorded in Theorems 1 and 2 and their proofs in
[Muller, *Symmetries of Surface Singularities*](https://arxiv.org/pdf/alg-geom/9604015):

* reductive subgroups are contained, up to conjugacy, in a maximal
  reductive group; if this group is positive dimensional, the surface
  admits a good `C*` action;
* for a weighted homogeneous normal surface which is not a cyclic
  quotient, the identity component of that maximal reductive group is
  the `C*` giving the good action.

Assume from now on that `Y` is not a cyclic quotient. The transferred
torus `T` is consequently one dimensional, and its cotangent
representation is, up to conjugacy and orientation of `C*`, the good
representation with positive integer weights `w_1,...,w_4`.
Since `D^S` lies in its Lie algebra, its eigenvalues are

\[
 \lambda_i=cw_i
\]

for one nonzero complex number `c`. Taking the trace determines the
scalar:

\[
 c=\frac{2}{w_1+w_2+w_3+w_4}>0.
\]

Thus **every eigenvalue of the original analytic derivation `D` is
positive real**. This is the step which cannot be obtained just by
examining an arbitrary quadratic lift of the primitive.

## 4. Convergence and a compatible Darboux chart

The spectrum now lies in the Poincare domain. The convergent
Poincare--Dulac theorem gives analytic ambient coordinates in which

\[
 D=S+N,\qquad S=\sum_i\lambda_i z_i\partial_{z_i},
 \qquad[S,N]=0,
\]

with `N` polynomial and with nilpotent linear part. The theorem allows
resonances and a nonsemisimple linear part. An explicit primary
statement is in Section 1.2, page 144, of
[Chaperon, *C^k-conjugacy of holomorphic flows near a singularity*, Publ. Math. IHES 64 (1986)](https://www.numdam.org/item/PMIHES_1986__64__143_0.pdf).
It follows that the intrinsic formal semisimple part is convergent.

The resulting `S` still preserves the analytic ideal of `Y` and
satisfies `L_S Omega=Omega`. Indeed, both assertions hold after
completion by Section 2; an analytic function or tensor vanishing in
the completion vanishes analytically. Put

\[
 E=S/c,\qquad k=1/c.
\]

The positive integer Euler weights are `w_i`, and `L_E Omega=k Omega`.
The nonzero constant symplectic form at the origin pairs weights with
sum `k`, so in particular `k` is a positive integer.

For completeness, the symplectic form can be made constant without
losing this Euler field. In these analytic coordinates write

\[
 \Omega=\Omega_0+\eta,\qquad
 \alpha=\frac1k\iota_E\eta.
\]

Both `Omega_0` and `eta` have weight `k`, `eta` has no constant
coefficient, and `d alpha=eta`. For `Omega_t=Omega_0+t eta`, solve

\[
 \iota_{V_t}\Omega_t=-\alpha.
\]

The fields `V_t` vanish to second order and commute with `E`. Their
local analytic Moser isotopy commutes with the positive `C*` action
and pulls `Omega` back to `Omega_0`. Transport `Y` through the same
isotopy. We now have a positive linear grading, a homogeneous
constant symplectic form, and a homogeneous Lagrangian surface.

An analytic ideal invariant under a positive integer Euler field is
generated by weighted homogeneous polynomials: its homogeneous
components belong to the ideal, and Noetherianity together with
completion and faithful flatness gives a finite set of such
generators. The resulting affine cone is normal and smooth away from
the vertex. Any failure of either property would be invariant under
the positive action and accumulate at the vertex, contradicting the
corresponding local property of our original germ.

## 5. Why an arbitrary chosen Liouville field need not be positive

The exclusion of cyclic quotients in Section 3 is essential. On the
twisted-cubic cone

\[
 (a,b,c,d)=(u^3,u^2v,uv^2,v^3),\qquad
 \Omega=da\wedge dd-3\,db\wedge dc,
\]

take `F=-3(ad-bc)/2`, which vanishes on the cone. Then

\[
 E_0-X_F=2a\partial_a+b\partial_b-d\partial_d.
\]

This conformal Liouville field preserves the cone and has spectrum
`(2,1,0,-1)`. The primitive `lambda|Y` is still zero. Thus one cannot
deduce a positive spectrum from exactness for each arbitrary choice
of `F`; normal surface automorphism theory and the separate cyclic
quotient case are doing real work.

## 6. Consequence of the reduction

If `Y` is a cyclic quotient, it is rational. Otherwise Sections 1--4
put the germ within the hypotheses of
`weighted_normal_lagrangian_rationality.md`, so it is rational as
well. This proves:

**Theorem.** Every isolated normal Lagrangian surface germ
in a smooth holomorphic symplectic fourfold is a rational surface
singularity.

Combining this with `normal_rational_lagrangian_surfaces.md` gives
the stronger conclusion that every singular such germ is
holomorphically symplectomorphic to the twisted-cubic cone. The proof
does not assert that the full Liouville vector field can always be
linearized; it uses its convergent semisimple part in the noncyclic
case, and rationality directly in the cyclic quotient case.
