# Allowing the real gain to vary

September 2, 2026.

The endpoint discrepancy between a fixed gain ideal and a finite
difference-cap sheaf disappears when the gain is itself a parameter.
This gives a local comparison of actual subsheaves of the constant
Hom space. Restricting that parameter to one fixed value still needs
care at constant-action terms.

## 1. The parameter sheaf

Fix two finite Milnor models \(W_b\subset V_b\) and
\(W_a\subset V_a\) on a base neighborhood \(U\). Their periodic
lattices are \(F^b,F^a\). Fix a complex label \(\gamma\) whose real
part is the integral exponent \(m\), and set
\[
 H=\operatorname{Hom}_k(V_b,V_a).
\]
The label is fixed throughout this argument. Put a new real coordinate
\(d\) on \(U\times\mathbb R\). Define a subsheaf of the constant
sheaf \(\underline H\) by requiring, on every open set where a
matrix \(M\) is a section,
\[
 t^m M F^b_s(x)\subset F^a_{s+d}(x)
 \quad\text{for every }(x,d)\text{ in that open set and every }s.
 \tag{1}
\]
Denote this sheaf by \(\mathscr I^\gamma\). A germ of (1) includes
an open interval of values of \(d\). This is stronger than imposing
the inequality at one fixed value.

We use the homogeneous periodization of the finite models:
\[
 F^b_s(x)=
 \left\{\sum_n t^n v_n:\ v_n\in W_b(x,s-n)\right\},
\]
and likewise for \(a\). Testing on a homogeneous input therefore
gives the exact equivalence
\[
 t^mMF^b_s(x)\subset F^a_{s+d}(x)\ \text{for every }s
 \quad\Longleftrightarrow\quad
 MW_b(x,s)\subset W_a(x,s+d-m)\ \text{for every }s.
 \tag{1a}
\]
This is a statement about the fixed monomial \(t^mM\); no
cancellation between different powers of \(t\) is used.

Let \(W_{\mathrm{diff},\gamma}\subset\underline H\) be the ordinary
finite difference sheaf constructed by real-height convolution, or
equivalently by original-real cap sections of the normalized complex
difference object. Then
\[
 \boxed{\mathscr I^\gamma=W_{\mathrm{diff},\gamma}}
 \quad\text{as subsheaves on }U\times\mathbb R_d.
 \tag{2}
\]
The canonical inclusion of the right side into \(\underline H\) is
the kernel inclusion in (18)--(20) of
[the complex difference note](local_complex_difference_convolution.md).

## 2. The comparison on stalks

Fix \((x_0,d_0)\). Choose fixed gap levels separating the finitely
many central real critical heights in each of the two models. After
shrinking the base, the corresponding gap subspaces are constant.
Choose splittings of these finite chains, solely to check (2).
Write \(h_{a,i},h_{b,j}\) for their central heights.

If (1) holds as a germ, it holds at \(x_0\) for some
\(d>d_0\). The elementary finite-flag calculation therefore makes
every nonzero matrix block satisfy
\[
 m+h_{a,i}-h_{b,j}>d_0.
 \tag{3}
\]
Conversely, a fixed matrix satisfying (3) has a positive minimum
margin, since there are finitely many central height pairs.
Here is why the fixed gap splittings suffice at ramification.
Write \(V_b=\bigoplus_j V_{b,j}\), and similarly for \(a\), for
these splittings. For any sufficiently small \(\delta>0\), shrink
the base so that the \(j\)-th cluster of critical heights lies in
\((h_{b,j}-\delta,h_{b,j}+\delta)\). Constancy of the gap
subspaces implies
\[
 \operatorname{pr}_{b,j}W_b(x,s)=0
       \quad(s\ge h_{b,j}+\delta),\qquad
 V_{a,i}\subset W_a(x,r)
       \quad(r<h_{a,i}-\delta).
 \tag{3a}
\]
No splitting of the varying flags inside these bands is asserted.
If a block \(M_{ij}\) is nonzero, put
\(q_{ij}=m+h_{a,i}-h_{b,j}-d_0>0\).
Choose \(3\delta<\min q_{ij}\) and \(|d-d_0|<\delta\).
Whenever the source projection in (3a) can be nonzero,
\[
 s+d-m<h_{b,j}+d_0+2\delta-m<h_{a,i}-\delta.
\]
Its entire target summand is therefore present. This proves
(1a), hence (1), on a whole neighborhood, including every
internal collision of critical heights.

The vertical finite-flag calculation for the real convolution gives
exactly the same subspace (3) as the stalk of its kernel sheaf.
Thus the two subsheaves of \(\underline H\) have identical stalks.
Their equality is independent of the auxiliary splittings used to
check it. In particular this argument does not infer a neighborhood
inequality from a non-strict inequality at a single point.

## 3. Fixing the gain again

Let \(i_c:U\to U\times\mathbb R_d\) be the slice \(d=c\).
There is a natural inclusion
\[
 i_c^{-1}\mathscr I^\gamma\longrightarrow I_c^\gamma,
 \tag{4}
\]
where \(I_c^\gamma\) imposes (1) only for the fixed gain \(c\),
but still on a whole spatial neighborhood. Inclusion (4) need not
be an isomorphism: a diagonal term of constant gain \(m=c\)
belongs to \(I_c\), whereas that diagonal term is absent from
the stalk of the source in (4).

For the following endpoint description the two models come from
the same smooth embedded spectral variety. Refine each central
height quotient into its distinct central source-point models by
[critical-cluster value excision](central_cluster_value_excision_and_uniform_comparisons.md),
and lift this decomposition using fixed gap splittings.
For a zero-margin block between distinct central spectral points,
there is no discrepancy. Their central cotangent difference
is nonzero. Move the base in a real direction making its real
evaluation negative. The uniform first-order expansions of the
critical values then put every target critical height below every
shifted source height. A zero-margin constant block preserving all
the nearby lattices must vanish. This is the distinct-source case
of the [positive-gap lemma](microlocal_kernel_positive_gain.md).

Consequently (4) is an isomorphism on the two-block problem whenever
every possible zero-margin source/target pair has distinct spectral
endpoints. More generally any discrepancy consists of zero-margin
equal-endpoint terms. More precisely, after subtracting the strict
positive-margin blocks, such a term is an ordinary map between
the two normalized finite models for one central source germ,
with their real phases matched. Their stalks vanish at the central
front and their cosphere fiber there is a single point.
The zero-stalk Sato comparison identifies this map space with \(k\):
the surviving term is a scalar multiple of the normalized local
identification. This also treats a ramified source germ, without
choosing individual sheets through its ramification point.

The two primitive functions for this identical source germ differ
by a constant, so the full complex action of the surviving term is
constant. If the action label is genuinely calibrated by the
primitive and period data, this constant is in the actual complex
period group \(\Gamma\). A positive aligned such term would give
\[
 0\ne Z\in\Gamma\cap e^{i\theta}\mathbb R_{>0}.
\]
The generic-angle condition excludes this. Thus passing to a
positive aligned packet removes this particular fixed-gain endpoint
discrepancy. This conclusion uses the calibrated period condition;
it is not a statement about arbitrary complex constants assigned
to matrix coefficients.

This last observation is about the endpoint comparison. It does not
by itself identify every quotient by packet kernels, prove a
microsupport bound for an image of two sheaf maps, or give global
continuation of a finite selected family of labels. Those further
claims require their own arguments.
