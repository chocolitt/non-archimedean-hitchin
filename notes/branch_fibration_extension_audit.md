# Extending the smooth-branch fibration argument

This note records the precise reach of the argument in
[smooth_branch_fibration.tex](smooth_branch_fibration.tex). It does not
modify the existing spectral-surface notes.

## Crossings: two curve families can be necessary

The positive extension is already proved in
[snc_branch_spectral_reduction.tex](snc_branch_spectral_reduction.tex):
for a smooth finite embedded spectral surface over a smooth projective
surface \(X\), with \(c_2(X)\ne0\) and reduced simple-normal-crossing
branch, there are at most two curve families. In the two-family case,
after finite étale base change the spectrum is a product of two
collinear spectral covers, and \(X\) has a finite étale product-of-curves
cover. The last proposition of
[global_cusp_constraints.tex](global_cusp_constraints.tex) extends this
to ordinary normal crossings, allowing self-nodes. Its normalization
argument uses the immersion normal bundle, rather than the
self-intersection of the singular branch component.

One common curve fibration is already false in this class. Choose
smooth projective curves \(C_i\) of genus at least two and quadratic
differentials \(q_i\) with simple zeros, and put
\[
 D_i=\{\xi_i^2=q_i\}\subset T^*C_i,\qquad
 X=C_1\times C_2,\qquad S=D_1\times D_2\subset T^*X .
\]
Then \(S\) is smooth, connected, and finite of degree four over \(X\).
Its branch divisor consists of vertical and horizontal curves;
at their intersections the map is \((u,v)\mapsto(u^2,v^2)\).
Writing \(\lambda_i\) for the tautological forms on the factors,
the two inertia differences are \(2\lambda_1\) and \(2\lambda_2\), and
\[
 (2\lambda_1)\wedge(2\lambda_2)\ne0.
\]
Forms pulled back from one curve have zero wedge. The displayed wedge
remains nonzero under every dominant generically finite base change
and resolution. Thus this compact example excludes a single common
fibration, while agreeing with the two-family theorem.

## Cusps: the negative self-intersection is exact

Assume now that the spectral cover has degree three and all its
ramified germs are ordinary folds or ordinary cusps. Its normal
Galois closure \(Z\) is smooth: at a cusp it is the surface of three
ordered roots of \(t^3+xt+y\), whose sum is zero. Let \(F\subset Z\)
be a connected reflection curve where two specified roots coincide,
and \(C_F\) the reduced divisor of cusp points on \(F\). Then
\[
 N_{F/Z}^{-3}\simeq\mathcal O_F(C_F),
 \qquad 3F^2=-\deg C_F .
\]
These are equalities, not inequalities or expected corrections.
The full proof, including independence of the chosen generating
function, is in
[cusp_ramification_normal_bundles.tex](cusp_ramification_normal_bundles.tex),
Proposition 3 (the correction on the Galois closure).

Here is the local calculation explaining the correction. For
\[
 \Phi(t;x,y)=t^4/4+xt^2/2+yt,
\]
write \(z=t_i-t_j\) and \(w=t_k\). The difference of the two critical
values is a nonzero constant times \(z^3w\). Its differential is
\[
 \alpha=\omega_i-\omega_j
       =\text{constant}\cdot z^2(3w\,dz+z\,dw).
\]
The leading conormal term \(\alpha/z^2|_F\) is therefore a section of
\(N_{F/Z}^{-3}\) with a simple zero at the cusp. At every ordinary
fold it is nonzero. The cited proof shows that embeddedness forces
the same unit-times-\(w\) coefficient for an arbitrary Lagrangian cusp,
so these local zero orders determine the global line-bundle equality.
If other ramification singularities are allowed, their contributions
must also be computed; the fold-and-cusp formula alone does not cover
them.

Consequently a reflection curve meeting a cusp is not a fiber
component of the kind used in the smooth-branch proof. A spectral
difference still restricts to zero on \(F\), but an Albanese quotient
contracting \(F\) can have a two-dimensional image: a contracted curve
of negative square is entirely consistent with Hodge index.

## Why resolution does not repair that argument

For a sequence of blowups \(b:\widetilde Z\to Z\), the total transform
satisfies
\[
 (b^*F)^2=F^2<0.
\]
If \(\widetilde F\) is the strict transform, then
\[
 \widetilde F^2=F^2-\sum_p m_p^2\le F^2<0,
\]
where the sum runs over centers on the successive transforms and
\(m_p\) is their multiplicity there. Thus neither transform supplies
the nef square-zero divisor required by the original Albanese lemma.
This does not exclude finding a different divisor by a new global
argument; such a divisor is not furnished by resolving \(F\).

Resolving the branch on the base also fails to preserve an essential
hypothesis automatically. If \(b:\widetilde X\to X\) blows up \(x\),
at an exceptional point corresponding to a line
\(\ell\subset T_xX\), the map \(db\) has image \(\ell\). Two distinct
spectral covectors \(\xi_1,\xi_2\) over \(x\) therefore have the same
pullback whenever \(\ell=\ker(\xi_1-\xi_2)\). In particular, even an
étale collection of distinct sheets can acquire collisions under the
natural map to \(T^*\widetilde X\). Normalizing the finite pullback
does not turn that map into a cotangent embedding. One cannot resolve
the branch and then apply the normal-crossing theorem without
reestablishing its embedding hypothesis.

The proved normal-crossing reduction therefore handles two commuting
curve directions. At a cusp the negative reflection-curve formula
identifies the exact missing input for the square-zero argument.
No global compact cuspidal counterexample, or general classification
excluding such examples, is asserted here.
