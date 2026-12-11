# Genus-zero near-balanced spectral realization: degree and pencil reductions

5 September 2026.

This note treats effective compact hyperbolic orbicurves with coarse curve
\(C=\mathbb P^1\), and even rank. It gives a reduction to explicitly
described spectral pencils. The local weighted companion construction
removes the need for generic Newton ramification; it does not itself
imply stability for a reducible spectral curve.

The final even-degree/even-block-count case is now solved by
[stable pair gluing](even_degree_pencil_spectral_gluing.md).
Together, the reduction and gluing cover every genus-zero hyperbolic
orbicurve factorization in every rank and residue characteristic,
without restrictions on the spectral cycle. The even/even case below
records where the generic-integral-curve argument ends and the new
gluing argument enters.

## 1. Arithmetic setting and the constrained coefficient spaces

Assume the hypotheses of
[the near-balanced theorem](near_balanced_orbicurve_spectral_realization.md),
except for its coarse-genus restriction. In particular, the projectivization
of the given semisimple rank-\(r\) characteristic-zero non-Archimedean local
system factors through a holomorphic map
\(f:X\to\mathcal C\), and its trace-free building datum is the pullback of the
holomorphic orbifold datum under discussion. The latter is the differential
of the descended actual harmonic map. We do not replace this assumption by
an arbitrary invariant characteristic polynomial.

Let the cone orders be \(m_1,\ldots,m_n\). Choose the reference complex
projective orbifold bundle and a genuine topological \(\mathrm U(r)\)-lift
\(V_0\). Use its determinant exponents to choose balanced or one-transfer
near-balanced inertia, as in the linked theorem. Write \(T\) for the subset
of cone points where the second choice is needed. Thus \(m_i\mid r\) at
every point of \(T\). The chosen local bounds are
\[
 \gamma_k(x_i)=\left\lceil\frac{k}{m_i}\right\rceil
 \quad(k<r),\qquad
 \gamma_r(x_i)=\left\lceil\frac{r}{m_i}\right\rceil
                  +\mathbf 1_{x_i\in T}.
 \tag{1}
\]
The actual harmonic norm theorem proves the extra determinant vanishing
at \(T\), in every residue characteristic.

Put \(A=K_C(D)\), where \(D=\sum_i x_i\), and
\[
 V_k=H^0(C,L_k),\qquad
 L_k=A^k\left(-\sum_i\gamma_k(x_i)x_i\right).
 \tag{2}
\]
The trace-free constrained base is \(\mathcal B=\prod_{k=2}^r V_k\).
Its determinant degree is
\[
 \Delta=\deg L_r
 =-2r+\sum_i\left(r-\left\lceil\frac r{m_i}\right\rceil\right)-|T|.
 \tag{3}
\]
For \(k<r\), \(V_k\) is the full space
\(H^0(\mathcal C,K_{\mathcal C}^k)\). We freely regard an element of (2)
as a logarithmic coefficient on \(C\) or as an orbifold differential.

We use the following established input:

> If \(\mathcal B\) contains one integral spectral curve, every datum in
> \(\mathcal B\) is realized after pullback to \(X\), with the required
> linear lift.

The proof is
[the weighted-companion criterion, Sections 2--4](weighted_companion_parabolic_realization.md).
It constructs a parabolic Higgs bundle for every allowed polynomial,
proves stability when its generic characteristic polynomial is
irreducible, adjusts the coarse determinant without changing local
flags, and then applies parabolic nonabelian Hodge theory and closedness
of the ordinary zero-Chern Hitchin image on \(X\). No generic
normalization theorem is being invoked in genus zero.

## 2. The determinant-degree trichotomy

**Proposition.** Realization holds if \(\Delta<0\) or if \(\Delta>0\).
When \(\Delta=0\), it holds if
\[
 \gcd\bigl(r,\gamma_r(x_1),\ldots,\gamma_r(x_n)\bigr)=1.
 \tag{4}
\]

If \(\Delta<0\), the actual determinant coefficient vanishes identically.
Consequently
\[
 \lambda^r+q_2\lambda^{r-2}+\cdots+q_{r-1}\lambda
 =\lambda\bigl(\lambda^{r-1}+q_2\lambda^{r-3}
                         +\cdots+q_{r-1}\bigr).
 \tag{5}
\]
The factor of degree \(r-1\) is trace-free and has holomorphic orbifold
coefficients. Since \(r-1\) is odd,
[the odd-rank theorem](odd_rank_orbicurve_hitchin_section.md) realizes it
on \(\mathcal C\). Add the trivial zero-Higgs line and pull back to \(X\).
This bypass does not retain the reference inertia, which is unnecessary
for realization of the spectral datum.

If \(\Delta>0\), choose \(a_r\in V_r\) with a simple zero at an unmarked
point. Such a section exists because \(L_r\simeq\mathcal O_{\mathbb P^1}
(\Delta)\). The polynomial \(\lambda^r+a_r\) is Eisenstein at that point.
It is therefore irreducible over \(\mathbb C(C)\), and the weighted
companion criterion applies.

Suppose \(\Delta=0\) and take \(a_r\ne0\). Its divisor as a section of
\(A^r\) is exactly \(\sum_i\gamma_r(x_i)x_i\). Choose a rational frame
\(e\) of \(A\) and put \(g=a_r/e^r\in\mathbb C(C)^*\). Then
\[
 \operatorname{div}(g)=\sum_i\gamma_r(x_i)x_i-r\operatorname{div}(e).
 \tag{6}
\]
For a prime \(\ell\), a rational function on \(\mathbb P^1\) is an
\(\ell\)-th power exactly when every valuation is divisible by \(\ell\).
Indeed, the divided divisor has degree zero and is principal, and the
remaining nonzero constant has an \(\ell\)-th root.

Over a field containing all roots of unity, \(t^r-g\) is irreducible
exactly when \(g\) is not an \(\ell\)-th power for any prime \(\ell\mid r\).
For completeness, if \(\alpha^r=g\), then the extension generated by
\(\alpha\) is already a splitting field. Its Galois group is a subgroup
of \(\mu_r\), of order \(d\mid r\). If \(d<r\), then \(\alpha^d\) belongs
to the ground field, so \(g=(\alpha^d)^{r/d}\); the converse follows by
factoring a difference of powers. Applied to (6), this proves (4).
The sign in \(\lambda^r+a_r\) has no effect over \(\mathbb C\).

Thus (4) is an exact criterion for this binomial to be irreducible.
Failure of (4) is not an obstruction to integrality of a polynomial
using additional coefficients.

## 3. A stronger integral-curve test when the determinant degree is zero

Assume \(\Delta=0\). Compactify \(\operatorname{Tot}(A)\) to its ruled
surface. Consider the linear system spanned by the monic term
\(\lambda^r\) and all terms \(q_k\lambda^{r-k}\), \(q_k\in V_k\), with
the corresponding homogeneous expressions on the compactification.
It has no fixed curve: the nonzero determinant term excludes the zero
section as a fixed component, and the monic term excludes a fiber or
the infinity section.

**Bertini criterion.** If the rational map of this linear system has
two-dimensional image, its general spectral curve is integral.

Here one can use
[Stacks, Lemma 37.32.3](https://stacks.math.columbia.edu/tag/0G4C).
On a nonempty open set the map is generically finite onto its
two-dimensional image. Two suitable hyperplanes have inverse images
intersecting in an isolated point there; a third avoids that point.
This verifies condition (3) of the lemma, while absence of a fixed
curve verifies its condition (4). Geometric irreducibility follows.
The general polynomial is also separable over \(\mathbb C(C)\):
the binomial with nonzero determinant already is separable in
characteristic zero. Hence the general spectral curve is integral.

There are elementary ways to check that the image has dimension two:

* Some \(V_k\) has dimension at least two. Ratios of two independent
  sections give a nonconstant function of the base, and a spectral
  coordinate remains transcendental over the base function field.
* For some \(0\ne q_k\in V_k\), the rational function
  \[
      q_k^r/q_r^k
      \tag{7}
  \]
  is nonconstant, where \(0\ne q_r\in V_r\).

For the second test, in a rational trivialization write
\(u=q_k/\lambda^k\), \(v=q_r/\lambda^r\). Then \(u^r/v^k\) is the
nonconstant base function (7). It is transcendental over \(\mathbb C\),
and \(v\) is transcendental over the base field, proving that the
rational map has two-dimensional image. The same reasoning verifies
the first test.

Either test, together with Section 1, proves realization for the whole
constrained base, not just its integral points.

## 4. What remains when the linear system is composed with a pencil

Suppose both preceding tests fail. Every nonzero \(V_k\) is
one-dimensional, and all ratios (7) are constant. Let
\[
 I=\{k:2\le k\le r,\ V_k\ne0\},\qquad d=\gcd I.
 \tag{8}
\]
There is a nonzero holomorphic orbifold differential
\(q_d\in H^0(\mathcal C,K_{\mathcal C}^d)\) such that
\[
 V_k=\mathbb C q_d^{\,k/d}\quad(k\in I).
 \tag{9}
\]

To prove this, choose nonzero generators \(q_k\) and integers \(a_k\)
with \(\sum_{k\in I}a_k k=d\). The product \(\prod q_k^{a_k}\) is a
meromorphic section of \(K_{\mathcal C}^d\). Constancy of (7) shows that
its divisor is \((d/r)\operatorname{div}(q_r)\), which is effective.
Thus the product is holomorphic. After adjusting nonzero constants,
its powers give (9), since the quotients have trivial divisor.

In genus zero \(d\ne1\), since there is no nonzero holomorphic orbifold
one-form: invariant one-forms descend holomorphically to the coarse
curve. All positive multiples of \(d\) up to \(r\) occur in \(I\):
below \(r\) the coefficient spaces have no extra determinant
constraint, and at \(r\) the assertion is (9). Write \(r=e d\).
The entire constrained base therefore consists of polynomials
\[
 \lambda^r+c_1q_d\lambda^{r-d}+\cdots+c_e q_d^e.
 \tag{10}
\]
A general such polynomial factors into \(e\) distinct binomials
\(\lambda^d-\alpha_jq_d\).

Each binomial is integral. If it were reducible, the Kummer argument
would give a meromorphic \(q_b\) with \(q_d=q_b^{d/b}\) for a proper
divisor \(b\mid d\). Its divisor is effective, so it is holomorphic,
and it would give a nonzero coefficient space in degree \(b<d\),
contradicting (8). This also shows that when \(e=1\), the constrained
base already contains an integral curve.

If \(d\) is odd, every binomial in (10) is realized by the odd-rank
theorem. Their direct sum realizes a general datum, and the same
construction or closedness handles repeated and zero factors.

There is also a realization theorem when \(e\) is odd, even if \(d\)
is even. It uses the determinant class of the original reference
bundle; it does not assume the existence of a rank-\(d\) arithmetic
representation.

**Odd-index reduction.** If \(e\) is odd, every datum (10) is realized
after pullback to \(X\).

Put \(c=c_1(\det V_0)\). We will give each rank-\(d\) projective factor
the central lifting class \(c\bmod d\in H^2(\mathcal C,\mathbb Z/d)\).
At a cone of order \(m\nmid d\), balanced rank-\(d\) inertia can match
any required determinant residue modulo \(\gcd(m,d)\). At a cone
with \(m\mid d\), write \(A\) for the determinant exponent of \(V_0\).
The balanced rank-\(d\) determinant exponent is
\[
 A_{\mathrm{bal},d}=\frac dm\frac{m(m-1)}2\pmod m.
\]
It has order at most two. Since \(r=ed\) with \(e\) odd,
\(A_{\mathrm{bal},r}=eA_{\mathrm{bal},d}=A_{\mathrm{bal},d}\).

If \(A\ne A_{\mathrm{bal},d}\), this point belongs to the rank-\(r\)
set \(T\). Consequently the **whole adjusted coefficient space**
\(V_r=\mathbb Cq_d^e\) has the additional determinant vanishing there.
It follows that \(q_d\) has zero uniformizing value at the cone.
Since \(m\mid d\), its uniformizing coefficient is invariant under
\(\mu_m\); positive order is therefore at least \(m\). In logarithmic
coordinates its order is at least \(d/m+1\). This is exactly the extra
bound needed by one-transfer near-balanced rank-\(d\) inertia.
This argument does not suppose that the chosen actual determinant
coefficient is nonzero.

Choose the resulting balanced or near-balanced rank-\(d\) inertia at
every cone. The Bézout/coarse-determinant calculation in
[the matching lemma](balancing_orbifold_inertia_preserving_central_lift.md)
gives precisely the target class \(c\bmod d\). It applies to the
integral class \(c\); it does not require a pre-existing rank-\(d\)
vector bundle. Each integral binomial \(\lambda^d-\alpha q_d\),
\(\alpha\ne0\), obeys these local bounds. The weighted companion
criterion therefore constructs a stable projective orbifold Higgs
bundle with that polynomial and that class.

For an original \(\mathrm{SL}_r\)-local system,
\(f^*(c\bmod r)=0\), hence also \(f^*(c\bmod d)=0\).
Every constructed factor therefore has an \(\mathrm{SL}_d\)-lift
on \(X\). Their direct sum realizes (10).

For an original \(\mathrm{GL}_r\)-local system, choose a unitary flat
line \(B\) whose topological class is the reference determinant on
\(X\). Pair each projective factor with \(B\); the pair has the
required \(\mathrm{GL}_d\)-lift because its obstruction vanishes.
Its Higgs trace is zero since \(B\) is unitary. Direct sum realizes
the trace-free polynomial, and a common topologically trivial Higgs
line restores the desired trace.

If retaining the reference determinant topology is also desired,
give \((e+1)/2\) factors target class \(c\bmod d\), and the remaining
\((e-1)/2\) factors target \(-c\bmod d\). The negative target satisfies
the same local argument because the balanced determinant exponent
equals its negative. Lift these factors with unitary determinants
\(B\) and \(B^{-1}\), respectively. Their product is \(B\).
Repeated factors present no problem; zero factors follow by
closedness of the ordinary Hitchin image on \(X\).

Thus only the case with **both \(d\) and \(e\) even** is not covered
by the reductions so far. One cannot generally divide the total
lifting class by an even block count. Instead,
[the stable pair-gluing theorem](even_degree_pencil_spectral_gluing.md)
constructs a stable \(\mathrm{SL}_{2d}\)-Higgs bundle for each pair
of distinct integral binomials. Pair all \(e\) factors, take their
direct sum, and use ordinary Hitchin closedness on \(X\) for
degenerate parameters. This completes the even/even case without
dividing the reference class.

Consequently the genus-zero hyperbolic-orbicurve realization
problem is solved in every rank. Combined with
[the odd-rank theorem](odd_rank_orbicurve_hitchin_section.md),
[the genus-one theorem](genus_one_orbicurve_spectral_realization.md),
and [the higher-genus theorem](near_balanced_orbicurve_spectral_realization.md),
this solves hyperbolic-orbicurve factorizations in all ranks.

## 5. A reducible generic example, and its separate repair

Take signature \((2,2,2,3)\), rank \(r=6\), and near-balanced inertia
only at the order-three point. Before the determinant adjustment,
\[
 \deg L_k=2k-3\lceil k/2\rceil-\lceil k/3\rceil
 \quad\text{has values }(0,-1,0,-1,1)
 \quad(k=2,3,4,5,6).
 \tag{11}
\]
The last degree becomes zero after the additional determinant
vanishing. Thus \(q_3=q_5=0\), while
\[
 q_4=c_4q_2^2,\qquad q_6=c_6q_2^3.
 \tag{12}
\]
The nonzero quadratic \(q_2\) has a simple zero on the uniformizing
disk at the order-three point and no other orbifold zeros. Its
coarse quadratic expression has a simple pole at each of the four
marked points.

The general spectral polynomial factors into three distinct
quadratics \(\lambda^2-\alpha_jq_2\). At the order-three point, with
coarse coordinate \(w\) and logarithmic spectral coordinate \(\lambda\),
its leading expression is
\[
 \lambda^6+C_2w\lambda^4+C_4w^2\lambda^2+C_6w^3.
 \tag{13}
\]
It has three quadratic branches and Newton ramification partition
\((2,2,2)\). The chosen near-balanced multiplicities \((3,2,1)\)
have conjugate partition \((3,2,1)\). This proves that the
coarse-genus-at-least-two generic normalization proof cannot simply be
reused. The weighted companion nevertheless supplies a local module;
the remaining issue here is global stability and lifting.

This particular case can be repaired. Write \(D_i\) for the root-line
classes and \(F\) for the coarse point class. Modulo two,
\[
 H^2(\mathcal C,\mathbb Z/2)
   =\langle D_1,D_2,D_3\rangle,\qquad F=D_4=0,
 \tag{14}
\]
because \(2D_i=F\) for \(i\le3\), and \(3D_4=F\).
Every full-flag rank-two projective realization has class
\(w_2=D_1+D_2+D_3\). This equals the reduction modulo two of the
rank-six reference class: since the recipe makes no adjustment at
the order-two points, its determinant exponent there is
\(3\equiv1\pmod2\); the
order-three point contributes nothing to (14).

Each nonzero \(\alpha_jq_2\) has a smooth connected coarse double
spectral cover, branched at the four marked points. Rank-two BNR
with full flags and any chosen coarse determinant, followed by
parabolic nonabelian Hodge theory, gives the requisite projective
realization. In the original \(\mathrm{SL}_6\) case, (14) shows that
its pullback has an \(\mathrm{SL}_2\)-lift. Their direct sum gives
the rank-six realization.

In the \(\mathrm{GL}_6\) case choose a unitary flat line \(B\) with
the topological class of the reference determinant. Such a line
exists because this class is torsion on the smooth projective \(X\).
The three projective factors lift with determinants \(B,B,B^{-1}\);
both signs have the required class modulo two. Their trace-free
Higgs forms are unchanged since these determinant connections are
unitary. Direct sum and a common topologically trivial Higgs-line
twist restore the desired rank-six trace. Degenerate factors follow
by the ordinary closed-image argument on \(X\).

This example is a genuine obstruction to the unchanged proof and
a positive realization result after the separate class calculation.
It is not an arithmetic counterexample.

A useful even/even example is signature \((2,3,7)\), rank
\(12\), with no determinant adjustment. Below degree \(12\), only
degree \(6\) has a nonzero coefficient space, and that space has
dimension one; in degree \(12\) the space is generated by \(q_6^2\).
The general polynomial is
\[
 \lambda^{12}+c_1q_6\lambda^6+c_2q_6^2
   =(\lambda^6-\alpha_1q_6)(\lambda^6-\alpha_2q_6).
\]
Here \(d=6\) and \(e=2\) are both even. This verifies that the
extra gluing case actually occurs geometrically. The stable
pair-gluing theorem now realizes it. No assertion of arithmetic
occurrence or arithmetic counterexample is made.

## 6. Scope and primary inputs

The new elementary arguments are the determinant-degree reduction,
the exact Kummer test, and the explicit pencil analysis. Their
geometric input is the separately proved weighted companion
construction. The arithmetic input remains the actual clean norm
sheaf and its regular-inertia consequence; all residue primes are
allowed.

The generic normalization theorem of
[Su--Wang--Wen, Theorem 4.12](https://arxiv.org/pdf/1906.04475)
is formulated under coarse genus at least two and a specific generic
Newton condition (see the introduction and Definition 4.10).
It cannot directly replace the argument here. The analytic
nonabelian Hodge and inertia conventions are the checked inputs in
the weighted-companion note. The odd-rank construction uses the
equivariant Hitchin section and nonabelian Hodge theory described in
[Alessandrini--Lee--Schaffhauser, Sections 3--4](https://arxiv.org/pdf/1811.05366).

No smooth finite cover is used to presume descent of an arbitrary
Higgs bundle. If one first replaces an orbicurve factorization by
the finite cover associated to \(f_*\pi_1(X)\), the map \(f\) itself
lifts and the descended harmonic datum must still be retained. If
that cover has positive coarse genus, the established positive-genus
results can instead apply directly on the lifted target.
