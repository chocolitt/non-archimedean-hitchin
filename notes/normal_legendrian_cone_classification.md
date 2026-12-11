# Normal Legendrian surface cones in a symplectic four-space

This note gives a self-contained proof of the following classification. It uses
**projective normality**, which is stronger than linear normality.

**Theorem.** Let \((V,\omega)\) be a complex symplectic vector space of dimension
four. Let \(Y\subset V\) be an irreducible, normal, two-dimensional affine cone,
with its reduced structure, invariant under ordinary scalar multiplication.
Assume that \(Y\) is Lagrangian on its smooth locus. Then, after a linear
symplectic change of coordinates, \(Y\) is either a Lagrangian linear plane or
the cone over the twisted cubic. In the latter case it is the quotient
singularity \(\mathbb C^2/\mu _3\), with scalar action of \(\mu _3\).

The classification of projectively normal involutive curves was published by
Daniel Levcovitz and Timothy C. McCune in *Projectively normal involutive
curves*, Journal of Pure and Applied Algebra **174** (2002), 153--162,
[doi:10.1016/S0022-4049(02)00045-2](https://www.sciencedirect.com/science/article/pii/S0022404902000452).
Here is an independent proof, including an injectivity argument that avoids
the differential-operator iteration in that paper's Lemma 1. No result from
the withdrawn preprint [arXiv:2008.01418](https://arxiv.org/abs/2008.01418) is used.

## 1. Reduction to a projectively normal Legendrian curve

Put \(C=\operatorname{Proj}\mathbb C[Y]\subset\mathbb P(V)\). Its homogeneous
coordinate ring is a normal domain generated in degree one. Hence \(C\) is a
smooth irreducible projectively normal curve. Write

\[
L=\mathcal O_C(1),\qquad d=\deg L,\qquad g=g(C),\qquad
s=\min\{k\geq 1:I_k\ne0\},
\]

where \(I\subset\operatorname{Sym}V^*\) is the homogeneous ideal of \(Y\).
The curve \(C\) is Legendrian for the contact structure induced by \(\omega\).
For all \(k\geq0\), projective normality gives

\[
h^0(C,L^k)=\binom{k+3}{3}-\dim I_k.
\tag{1}
\]

In particular, \(h^0(C,L^k)=\binom{k+3}{3}\) when \(0\leq k<s\).

## 2. Injectivity of the Hamiltonian map in minimal degree

Let \(E\) be the ordinary Euler vector field on \(V\). For \(F\in I_s\),
let \(X_F\) be its Hamiltonian vector field, with convention
\(\iota_{X_F}\omega=dF\). Since \(dF\) vanishes on the tangent space to the
smooth Lagrangian locus of \(Y\), \(X_F\) is tangent to that locus. Its
homogeneous degree is \(s-1\), so it induces a section of
\(T_C\otimes L^{s-2}\). Thus there is a linear map

\[
\Phi:I_s\longrightarrow H^0(C,T_C\otimes L^{s-2}).
\tag{2}
\]

**Lemma.** The map \(\Phi\) is injective.

**Proof.** Suppose \(\Phi(F)=0\). On the punctured cone \(Y^*=Y\setminus\{0\}\),
this means

\[
X_F=aE
\]

for a regular function \(a\) on \(Y^*\), homogeneous of degree \(s-2\).
Regularity follows by solving for \(a\) on the open sets where a coordinate
of the nonzero radial vector \(E\) does not vanish. Normality and
\(\operatorname{codim}_Y\{0\}=2\) extend \(a\) to a regular function on \(Y\).
The extension remains homogeneous. If \(s=1\), a regular homogeneous function
of degree \(-1\) is zero. If \(s\geq2\), choose a homogeneous polynomial
\(\widetilde a\) of degree \(s-2\) representing \(a\) in \(\mathbb C[Y]\).

Each coefficient of \(X_F-\widetilde aE\) has degree \(s-1\) and vanishes on
\(Y\). Minimality of \(s\) therefore makes every coefficient identically
zero as a polynomial on \(V\). Thus \(X_F=\widetilde aE\) on \(V\). Euler's
identity now gives

\[
sF=dF(E)=\omega(X_F,E)=\widetilde a\,\omega(E,E)=0.
\]

Consequently \(F=0\). The same argument with \(a=0\) covers \(s=1\). \(\square\)

In particular, because \(I_s\ne0\),

\[
\deg(T_C\otimes L^{s-2})=(s-2)d-(2g-2)\geq0.
\tag{3}
\]

## 3. The plane case

Suppose \(s=1\), and choose a nonzero linear equation \(F\) of a hyperplane
\(W\subset V\) containing \(Y\). The constant nonzero vector \(v=X_F\) is
tangent to \(Y\). Equivalently, the ideal \(I\) is preserved by the constant
derivation \(X_F\); its exponential is translation by \(tv\), so these
translations preserve \(Y\).

Choose \(q\in Y\) not proportional to \(v\), which is possible because
\(\dim Y=2\). Scalar invariance and translation invariance show that
\(\lambda q+tv\in Y\) for all \(\lambda,t\in\mathbb C\). Thus \(Y\) contains
the two-dimensional linear plane spanned by \(q,v\). Irreducibility and
dimension give equality. This plane is Lagrangian, and \(C\) is a line.

In what follows assume \(s\geq2\).

## 4. Riemann--Roch leaves only two cases

By (3),

\[
(s-1)d>(s-2)d\geq2g-2.
\]

Thus \(L^{s-1}\) is nonspecial. Equation (1) and Riemann--Roch give

\[
(s-1)d-g+1=\binom{s+2}{3}.
\tag{4}
\]

First suppose \((s-2)d>2g-2\). Then \(L^{s-2}\) is also nonspecial, so

\[
(s-2)d-g+1=\binom{s+1}{3}.
\tag{5}
\]

Subtracting (5) from (4), and then substituting back, yields

\[
d=\frac{s(s+1)}2,\qquad
g=1+\frac{s(s+1)(2s-5)}6.
\tag{6}
\]

Consequently

\[
(s-2)d-(2g-2)=\frac{s(s+1)(4-s)}6>0,
\]

so \(s<4\). For \(s\geq2\), the possibilities are

\[
(s,d,g)=(2,3,0)\quad\text{or}\quad(3,6,3).
\tag{7}
\]

Now suppose \((s-2)d=2g-2\). By (2), the degree-zero line bundle
\(T_C\otimes L^{s-2}\) has a nonzero section, hence is trivial. Therefore
\(L^{s-2}\cong K_C\), and (1) gives

\[
g=\binom{s+1}{3}.
\tag{8}
\]

Using \(g=1+(s-2)d/2\) in (4) gives

\[
\frac{s d}{2}=\binom{s+2}{3},\qquad
d=\frac{(s+1)(s+2)}3.
\tag{9}
\]

Substitution of (9) in (8) gives \((s-1)(s-2)=0\). As \(s\geq2\), the only
possibility in this case is \((s,d,g)=(2,4,1)\).

This last possibility is impossible: by Riemann--Roch,
\(h^0(C,L^2)=8\), hence \(\dim I_2=10-8=2\), whereas
\(h^0(C,T_C)=1\) for a genus-one curve. This contradicts the injectivity of
\(I_2\to H^0(C,T_C)\).

## 5. Excluding the degree-six genus-three case

For \((s,d,g)=(3,6,3)\), Riemann--Roch gives

\[
\dim I_3=20-h^0(C,L^3)=20-(18-3+1)=4.
\]

On the other hand,

\[
\deg(T_C\otimes L)=2-2\cdot3+6=2.
\]

A line bundle of degree two on a smooth curve has at most three global
sections. Thus the injective map

\[
I_3\hookrightarrow H^0(C,T_C\otimes L)
\]

would inject a four-dimensional space into a space of dimension at most
three, which is impossible. No classification of genus-three curves or
Clifford-theorem equality case is needed.

The sole nonplanar case left is \((s,d,g)=(2,3,0)\). Since \(C\) is smooth,
rational, and projectively normal, its embedding is the complete linear
system \(|\mathcal O_{\mathbb P^1}(3)|\). Hence \(C\) is the twisted cubic.

## 6. Symplectic normal form

In suitable linear coordinates, the twisted-cubic cone is

\[
(u,v)\longmapsto(z_0,z_1,z_2,z_3)
=(u^3,u^2v,uv^2,v^3).
\]

Its coordinate ring is the third Veronese subring of \(\mathbb C[u,v]\),
namely \(\mathbb C[u,v]^{\mu _3}\), where \(\mu _3\) acts by scalar
multiplication. A constant alternating form making this cone Lagrangian
is necessarily proportional to

\[
\omega_0=dz_0\wedge dz_3-3\,dz_1\wedge dz_2.
\]

Indeed, on the affine projective chart write
\(w(t)=(1,t,t^2,t^3)\). Requiring \(\omega(w(t),w'(t))=0\) identically makes
all coefficients of the alternating form vanish except those of
\(dz_0\wedge dz_3\) and \(dz_1\wedge dz_2\), with ratio \(1:-3\).
Since the ambient form is nondegenerate, the proportionality scalar is
nonzero. A common scalar dilation of the coordinates changes that scalar
and preserves the cone. Thus the preceding linear equivalence can be
chosen symplectic.

## 7. Scope

The theorem concerns an **ordinary homogeneous cone that is itself normal**.
It does not classify arbitrary normal Lagrangian surface germs without an
additional argument identifying them with their ordinary tangent cones.
It also does not assert the analogous classification under linear
normality alone. The proof uses normality of the whole cone exactly in
extending the radial coefficient \(a\) in Section 2; equations (1) use the
corresponding projective normality of \(C\).
