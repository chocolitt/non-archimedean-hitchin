# Codimension-one singularities: a valid split case and its limits

Date: 2026-09-05.

This bounded audit does not establish arithmetic-to-complex transfer
along arbitrary nonnormal curves. It proves a precise sufficient
hypothesis for a planar product reduction, constructs a formal
quantization in that case, and identifies why the existing nonplanar
example requires additional work.

## 1. The exact Hamiltonian splitting hypothesis

Let \(Y\) be a reduced Lagrangian surface germ in a smooth complex
symplectic fourfold \((P,\Omega)\), at \(y\in Y\). Suppose its
ideal contains a germ \(f\) with \(df(y)\ne0\). Equivalently,
the embedding dimension of \(Y\) at \(y\) is at most three.
Then there are local symplectic coordinates \((x,z;\xi,\eta)\)
in which
\[
 Y=\{\eta=0,\ f_0(x,\xi)=0\}
   =C\times\mathbf C_z.
 \tag{1}
\]
Here \(C\) is a reduced plane-curve germ, possibly reducible.

**Proof.** The reduced Lagrangian ideal is involutive. Indeed, on
\(Y^{\mathrm{reg}}\), the Hamiltonian vector field of a function
vanishing on \(Y\) is tangent to \(Y\), so its Poisson bracket
with any other such function vanishes there and hence on all of
\(Y\). Thus the nonsingular Hamiltonian vector field \(H_f\)
preserves \(Y\). Complete \(f\) to a local holomorphic canonical
coordinate pair \((z,\eta)\) with \(\eta=f\). Then
\(H_f=\pm\partial_z\). The set \(Y\) lies in \(\eta=0\)
and is invariant under translation in \(z\). Taking the transverse
slice \(z=0\) gives a reduced curve in the remaining symplectic
plane and proves (1).

This is the Hamiltonian-flow argument in
[Givental, Chapter 1, Section 1, Proposition 1](https://math.berkeley.edu/~giventh/papers/sing_lag_var.pdf).
Terminological caution: his “reduced germ” at that point of the paper
means a germ with its smooth product factors removed; it is not the
scheme-theoretic reducedness used in the statement above.

Smoothness of the singular locus does not supply \(df(y)\ne0\).
The relevant condition is the embedding dimension, not merely the
dimension or smoothness of the singular stratum.

## 2. Every finite planar product has some formal quantization

After a linear symplectic change in the remaining plane, the curve
projection \(C\to\Delta_x\) is finite. A Weierstrass equation is
\[
 f_0(x,\xi)=\xi^r+\sum_{j=0}^{r-1}a_j(x)\xi^j.
\]
Let \(B(x)\) be the companion matrix of this polynomial, acting by
multiplication by \(\xi\) on
\(\mathcal O_C\), with basis \(1,\xi,\ldots,\xi^{r-1}\).
On \(\mathcal O_{\Delta_x\times\Delta_z}[[h]]^r\) set
\[
 D_x=h\partial_x+B(x),\qquad D_z=h\partial_z.
 \tag{2}
\]
The two operators commute, and satisfy the \(h\)-Leibniz rule.
Their central spectral module is exactly
\(\mathcal O_C\boxtimes\mathcal O_{\Delta_z}\). Thus (2)
is a coherent integral formal quantization, free over the base, with
the reduced spectral support (1) and generic multiplicity one on
each component. Equivalently, it is the cyclic module for the monic
scalar operator \(f_0(x,h\partial_x)\), together with
\(h\partial_z\).

This construction proves existence of **some** local formal
\(h\)-connection. It does not identify its smooth microline with
a previously prescribed one. It also does not, without the appropriate
comparison, produce a regular holonomic microdifferential object on a
specified contactification. For a nonnormal germ, a primitive of the
tautological form on its normalization need not descend to the germ;
that contactification issue cannot be suppressed.

The symplectic coordinate change in Section 1 is local. Transporting
(2) back to an untwisted formal DQ algebra requires the usual local
quantized symplectic-coordinate equivalence. It does not assert that
the new finite projection is the original spectral projection on
\(X\), nor does it establish the global integral descent needed by
the projective realization theorem.

## 3. A prescribed microline is additional data

Even within scalar quantizations, varying holomorphic lower-order
terms does not freely prescribe the puncture monodromy. The leading
transport correction from a subprincipal term \(g\) is, in
half-form notation,
\[
 g\,\eta_C,
 \qquad \eta_C=\frac{dx}{\partial_\xi f_0}.
 \tag{3}
\]
This follows by substituting a formal WKB solution into the scalar
operator; one may use Weyl ordering to specify the subprincipal
symbol. It is a statement about the transport of a particular
quantization, not a coefficient-field transfer theorem.

For example, on \(\xi^2=x^3\), put \(x=t^2,\xi=t^3\).
Then \(\eta_C=dt/t^2\). For every
\(g\in\mathbf C\{t^2,t^3\}\), the differential
\(g\eta_C\) has residue zero because the curve ring contains no
term of order one. Holomorphic scalar subprincipal changes therefore
cannot change this residue arbitrarily. The normalization matters:
the intrinsic half-form \(\sqrt{\eta_C}=t^{-1}\sqrt{dt}\)
has trivial monodromy, whereas \((\partial_\xi f_0)^{-1/2}\)
alone has a sign. No classification of all possible coherent symbols
or all quantizations is being inferred from this scalar example.

In particular, applying a multiplicative character to a finite-field
microline does not construct the matrix and extension data of a
complex quantization. The split geometry alone does not remove that
comparison problem.

## 4. The nonplanar model is outside the splitting theorem

The example already recorded in
[arbitrary_spectral_geometry_reduction.md](arbitrary_spectral_geometry_reduction.md#generic-codimension-one-nonnormality-need-not-be-planar)
has
\[
 a=t^4,\qquad b=t^5+t^7,\qquad
 c=\frac49t^9+\frac4{11}t^{11},\qquad dc=b\,da,
\]
and symplectization
\[
 \Omega=d\bigl(s(dc-b\,da)\bigr),\qquad s\ne0.
\]
Its surface has embedding dimension four all along \(t=0\).
Consequently its ideal contains no function with nonzero differential
there, and the Hamiltonian splitting in Section 1 is unavailable.

This is a substantive symplectic phenomenon. Givental gives a
nonplanar Legendrian-curve symplectization in the same section as the
splitting argument; the Lagrangian germs can even vary in symplectic
isomorphism type as the point moves along the singular edge. Thus a
general locally constant transverse symplectic model cannot be inferred
from smoothness of that edge.

The theorem classifying multiplicity-one systems in
[Neto--Silva, *On regular holonomic systems with solutions ramified along* \(y^k=x^n\)](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p11-p.pdf)
does not cover arbitrary nonplanar Legendrian curves. Its stated
geometric hypothesis is containment of the conic support in a smooth
involutive submanifold of codimension \(m-1\). For a conic
Lagrangian surface in a cotangent fourfold this would give a smooth
hypersurface containing it. The embedding-dimension-four example
violates exactly that hypothesis.

## 5. An explicit obstruction to the naive intersection-complex route

The nonplanar model does have a useful exact description. In the
cotangent bundle with base coordinates \((a,c)\), it is the
conormal of the irreducible plane curve
\[
 D:\quad (a,c)=\left(t^4,
       \frac49t^9+\frac4{11}t^{11}\right)
\]
in the chart \(p_c=s\ne0\), since
\((p_a,p_c)=(-sb,s)\). This is a conormal description, not the
product splitting (1).

Taking the normalization intersection complex does not give a clean
object on this conormal. Let \(\nu:\Delta_t\to D\). Then
\(\mathrm{IC}_D=\nu_*\mathbf C_{\Delta_t}[1]\), regarded as
a perverse sheaf on the smooth \((a,c)\)-plane. Its characteristic
cycle is
\[
 \operatorname{CC}(\mathrm{IC}_D)
 =\bigl[\overline{T^*_{D^{\mathrm{reg}}}\mathbf C^2}\bigr]
   +3\bigl[T^*_0\mathbf C^2\bigr].
 \tag{4}
\]
Indeed, the smooth conormal has multiplicity one. A generic linear
function on the plane pulls back to a function of order four on the
normalization. Its Milnor fiber consists of four points, so its
reduced degree-zero cohomology has dimension three. The defining
microlocal Morse/vanishing-cycle calculation of the characteristic
cycle gives the second coefficient in (4); see
[Massey, *Perverse cohomology and the vanishing index theorem*](https://arxiv.org/abs/math/0007047)
for this relation between characteristic multiplicities and normal
Morse data.

Under the linear symplectic coordinate change
\[
 (a,c;p_a,p_c)\longmapsto(s=p_c,a; p_s=-c,p_a),
\]
the desired conormal becomes the finite spectral model with momenta
\((-c,-sb)\). The extra component becomes
\[
 \{a=0,\ p_s=0\},
\]
which meets the desired surface along its entire singular curve.
Thus the most direct normalization/IC construction has genuinely
additional microsupport precisely where it would be needed for clean
codimension-one gluing. This is a counterexample to that construction,
not a proof that no other clean quantization exists.

## 6. Consequence for the global gluing program

The codimension-two gluing lemma can be applied only after the full
complex quantization and its integral lattice have been supplied on
the complement, including these codimension-one strata. Section 2
provides local formal quantizations for the planar split subclass;
it does not match arbitrary prescribed complement data. The nonplanar
case additionally requires a singular Legendrian-curve extension
theorem or a direct construction with its coefficient comparison.

No arithmetic exclusion of the nonplanar model, no arbitrary
finite-characteristic transfer theorem, and no general clean extension
theorem along codimension one has been proved in this audit.
