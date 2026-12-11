# A relative conductor criterion for splitting and quantizing a divisorial family

5 September 2026. The conductor formula and threshold were derived
independently by the main task and this audit.

The new point is a computable **relative analytic** condition under
which a nonimmersed spectral normalization still gives a planar
product after a local symplectic change. It permits mixed deck
characters. The product quantization itself was already established
in [the codimension-one audit](codimension_one_quantization_reduction_audit.md).
The criterion is local near one point of the divisor; it does not
glue quantizations from different splitting charts around the whole
divisor.

**Subsequent stronger quantization method.** The
[cyclic-residue Cauchy--Kovalevskaya construction](cyclic_residue_normalization_quantization.md)
quantizes nonimmersed normalization modules with leading normal order
\(k=em+1\), including the nonsplit \((3,7)\) example below.
Combined with the conductor computation, it also quantizes all
transverse degree-three components locally, using an intermediate
monogenic module in the other residue class; see Section 6.
Thus the conductor test distinguishes a sufficient route through
Hamiltonian splitting; its failure is not a quantization obstruction.

## 1. The finite analytic rings and the condition to test

Work on a small bidisk with base coordinates \((z,s)\), and let a
selected transverse normalization component be
\[
                  (u,s)\longmapsto(z=u^e,s),\qquad e\ge2.
\tag{1}
\]
Its spectral covector is
\[
                       p(u,s)\,dz+q(u,s)\,ds,
\tag{2}
\]
with holomorphic coefficients and closed pullback. Thus
\[
                         q_u=e u^{e-1}p_s.
\tag{3}
\]
Subtract the invariant mean, a closed holomorphic base one-form,
so that \(p(0,s)=q(0,s)=0\). This also removes all invariant
terms from the coefficients, though that stronger normalization is
not needed for the conductor formula.

Put
\[
 R=\mathbf C\{z,s\},\qquad
 B=\mathbf C\{u,s\},\qquad
 A=R[p]\subset B.
\tag{4}
\]
Here \(A\) is also the image of
\(\mathbf C\{z,s,\xi\}\to B\), \(\xi\mapsto p\).
Assume the fraction fields of \(A\) and \(B\) agree. Equivalently,
the \(e\) conjugates \(p(\zeta u,s)\), for \(\zeta^e=1\),
are distinct as germs. The full spectral normalization being
birational to its image does not alone guarantee this condition for
the projection using only \(p\); it is an explicit hypothesis here.

If
\[
                                  q\in A,
\tag{5}
\]
there is a jointly holomorphic function \(Q(z,s,\xi)\) with
\(q(u,s)=Q(u^e,s,p(u,s))\). The full spectral surface then lies
in the smooth hypersurface
\[
                            \eta-Q(z,s,\xi)=0
\tag{6}
\]
of the cotangent fourfold. The differential of its defining function
has coefficient one in the \(\eta\)-direction.

The Hamiltonian splitting theorem therefore applies: locally the
surface is symplectically a reduced plane curve times a smooth
line. The precise statement and proof are in
[Sections 1--2 of the codimension-one audit](codimension_one_quantization_reduction_audit.md#1-the-exact-hamiltonian-splitting-hypothesis),
following Givental's Hamiltonian-flow argument. The purpose of the
next section is to verify (5) inside the relative analytic ring,
rather than infer it from unrelated expressions on individual
\(s\)-fibers.

## 2. Exact relative conductor formula

Define the monic polynomial
\[
 P(z,s,\xi)=\prod_{\zeta^e=1}
                         (\xi-p(\zeta u,s)).
\tag{7}
\]
Its coefficients belong to \(R\), by cyclic invariance.
The distinctness assumption makes it the minimal polynomial of
\(p\) over \(\operatorname{Frac}R\), of degree \(e\).
Weierstrass division shows that
\[
 A\simeq R[\xi]/(P),\qquad
 B\simeq R[u]/(u^e-z)
\tag{8}
\]
are finite free \(R\)-modules of rank \(e\). The same division
also identifies the convergent image in (4) with the finite algebra
\(R[p]\).

Let \(F=\operatorname{Frac}B=\operatorname{Frac}A\). For a full
\(R\)-lattice \(M\subset F\), write
\[
 M^\vee=\{x\in F:\operatorname{Tr}_{F/\operatorname{Frac}R}(xM)
                                                    \subset R\}.
\tag{9}
\]
The two monogenic trace-dual identities are
\[
 A^\vee=\frac1{P_\xi(p)}A,
 \qquad
 B^\vee=\frac1{e u^{e-1}}B.
\tag{10}
\]
These identities are valid over \(R\) itself, even though \(R\)
has dimension two and is not a discrete valuation ring.

Here is an elementary verification. For a monic separable polynomial
\(f(T)\) of degree \(e\), Lagrange interpolation gives
\[
 \operatorname{Tr}\left(\frac{g(t)}{f'(t)}\right)
   =[T^{e-1}]\bigl(g(T)\bmod f(T)\bigr).
\tag{11}
\]
On the basis \(1,t,\ldots,t^{e-1}\), the pairing
\((a,b)\mapsto\operatorname{Tr}(ab/f'(t))\) has entries zero
when the exponents sum to less than \(e-1\), and entries one
when they sum to \(e-1\). Reversing the column order makes its
matrix triangular with diagonal entries one. It is therefore a
perfect pairing over the coefficient ring. Applying this first to
\(P\), then to \(T^e-z\), proves (10).

**Relative conductor lemma.** The conductor is exactly
\[
 \mathfrak c=(A:B):=\{x\in B:xB\subset A\}
       =\frac{P_\xi(p)}{e u^{e-1}}B.
\tag{12}
\]

**Proof.** Finite freeness and the nondegenerate generic trace
pairing give \(A^{\vee\vee}=A\). Thus
\[
 xB\subset A
 \quad\Longleftrightarrow\quad
 xA^\vee\subset B^\vee.
\tag{13}
\]
By (10), the latter condition is
\((x/P_\xi(p))A\subset B^\vee\). Since \(B^\vee\) is a
\(B\)-module and \(1\in A\subset B\), this is equivalent
to \(x/P_\xi(p)\in B^\vee\). Formula (12) follows.
In particular its right side already lies in \(A\subset B\).
\(\square\)

Shrink around a parameter for which all the first nonzero
coefficients below are units, and write
\[
 p(u,s)-p(\zeta u,s)=u^{k_\zeta}v_\zeta(u,s),
 \qquad v_\zeta(0,s)\ne0,\quad \zeta\ne1.
\tag{14}
\]
Then the product formula for \(P_\xi(p)\) gives
\[
       \mathfrak c=u^cB,
 \qquad c=\sum_{\zeta\ne1}k_\zeta-e+1.
\tag{15}
\]
This is an equality of relative analytic ideals, with analytic
parameter \(s\). Therefore the directly checkable condition
\[
                                  q\in u^cB
\tag{16}
\]
implies (5). This version allows more than one Puiseux pair when
the orders in (14) are known.

## 3. A coprime leading-order threshold

Suppose
\[
             p(u,s)=a(s)u^k+O(u^{k+1}),
              \qquad a(s)\ne0,\quad \gcd(e,k)=1.
\tag{17}
\]
Every nonidentity \(\zeta\) has \(\zeta^k\ne1\), so (14)
has \(k_\zeta=k\). In particular the fraction-field hypothesis
is automatic, and
\[
                              c=(e-1)(k-1).
\tag{18}
\]

It is useful to normalize \(a(s)\) before comparing this with
the tangential coefficient. Choose a holomorphic root on a small
parameter disk and change base coordinates by
\[
 Z=a(s)^{e/(e+k)}z,
 \qquad U=a(s)^{1/(e+k)}u,
 \qquad Z=U^e.
\tag{19}
\]
This is an ordinary change of base coordinates, with its canonical
cotangent transformation. Put \(f(s)=a(s)^{e/(e+k)}\). The
new covector coefficients are
\[
 \widetilde p=f^{-1}p,
 \qquad
 \widetilde q=q-\frac{f'}f zp
             =q-\frac e{e+k}\frac{a'}a zp.
\tag{20}
\]
They satisfy
\[
 \widetilde p=U^k+O(U^{k+1}),\qquad
 \partial_U\widetilde q=eU^{e-1}\partial_s\widetilde p,
 \qquad \widetilde q(0,s)=0.
\tag{21}
\]
The leading coefficient of \(\widetilde p\) is constant, so
\[
                         \widetilde q\in U^{e+k+1}
                                              \mathbf C\{U,s\}.
\tag{22}
\]
Equivalently, before the coordinate change the possible term
\(e a'(s)u^{e+k}/(e+k)\) in \(q\) is canceled exactly by
the correction in (20).

**Threshold proposition.** Under (17), the spectral surface splits
locally as a planar product, and has some coherent integral formal
quantization with its spectral cycle, whenever
\[
 (e-1)(k-1)\le e+k+1,
       \qquad\text{equivalently}\qquad
                         (e-2)(k-2)\le4.
\tag{23}
\]

Indeed, apply the relative conductor lemma in the new coordinates
to (22). This gives a jointly holomorphic expression
\(\widetilde q=Q(Z,s,\widetilde p)\), hence the smooth
containing hypersurface (6).

The passage from splitting to quantization uses the established
planar-product construction, not a new general quantization theorem:
choose a Weierstrass equation for the transverse plane curve,
quantize it by its monic scalar differential operator, and use the
trivial connection in the product direction. A local filtered
quantized symplectic-coordinate equivalence transports this back.
The central symbol is the structure sheaf of the spectral surface;
it need not be the normalization module. The original projection
remains finite, so the finite-projection correspondence gives a
formal connection in the original base coordinates as well.

For \(e,k\ge3\), the coprime pairs permitted by (23) are
\((3,4),(3,5),(4,3),(5,3)\). The cases with one of \(e,k\)
equal to two are also covered. The statement allows arbitrary higher
terms in (17), including mixed deck characters. It asserts no
global descent of the local splitting maps along a noncontractible
divisor.

## 4. A degree-three mixed-character test outside the threshold

Take
\[
 H(u,s)=\frac3{10}u^{10}+\frac3{11}s u^{11},
 \qquad z=u^3,
 \qquad p=u^7+s u^8,
 \qquad q=\frac3{11}u^{11}.
\tag{24}
\]
Then \(dH=p\,dz+q\,ds\), so the image is an irreducible
Lagrangian spectral surface finite of degree three over \((z,s)\).
The transverse plane branches have constant leading coprime pair
\((3,7)\), but the normalization map into the cotangent bundle
is not immersive at \(u=0\).

Here
\[
                        c=12,\qquad\operatorname{ord}_u(q)=11.
\tag{25}
\]
More than failure of a sufficient inequality occurs: \(q\notin A\)
at every parameter value. Fix \(s=s_0\). Modulo \(u^{12}\),
the products of at least two positive-degree generators of
\(\mathbf C\{u^3,u^7+s_0u^8\}\) are spanned by
\[
                       u^6,\qquad u^9,
                              \qquad u^{10}+s_0u^{11}.
\tag{26}
\]
The order-eleven monomial cannot be expressed using these and the
linear generators: the latter have unmatched leading orders three
and seven, while the last vector in (26) has an unmatched
order-ten term. Thus \(u^{11}\) is not in the plane ring.

The same calculation shows that the full image surface has embedding
dimension four at every \((u=0,s=s_0)\). The four independent
cotangent classes are represented by \(s-s_0,z,p,q\): specialize
at \(s_0\) to use (26), and evaluate at \(u=0\) to retain
the independent parameter class. Hence there is no local analytic,
and in particular no symplectic, identification with a plane-curve
singularity times a smooth line.

This is an obstruction to the proposed automatic splitting reduction,
not a counterexample to existence of a holonomic quantization and
not an assertion that this family occurs arithmetically. Constant
transverse Puiseux data alone does not imply Hamiltonian product
triviality of the full Lagrangian surface.

The primitive itself does descend to this singular image:
\[
                    H=\frac3{10}zp-\frac{s}{10}q.
\tag{27}
\]
Thus the example even has an actual holomorphic Legendrian lift
obtained from its primitive. Its failure to split is not a failure
of the primitive to descend from the normalization.

Moreover, this example is quantizable. Here \(k=7=3\cdot2+1\),
so the [cyclic-residue theorem](cyclic_residue_normalization_quantization.md)
gives an integrable connection of the form
\(\nabla_\hbar=\hbar(d+\Omega)+\Theta\) on the rank-three
normalization module over a small base bidisk. Its central Higgs
operators are multiplication by the exact \(p,q\) in (24).
The obstruction established above is specifically to product
splitting, while that theorem quantizes the nonsplit surface directly.

## 5. Scope of the integrable-system quantization literature

Garay--van Straten,
[*Classical and quantum integrability*, Theorem 1](https://arxiv.org/pdf/0802.1647),
quantize a given commuting integrable system when its degree-two
obstruction module is torsion-free. Their analytic version requires
the stated additional condition on the integrable map. This starts
with an integrable system of ambient functions; it does not produce
one from every parametrized singular Lagrangian. Their smooth formal
neighborhood theorem also assumes smooth support. Consequently those
results do not automatically settle the nonplanar example (24);
the subsequent Cauchy--Kovalevskaya method does settle its local
quantization by a different argument.

The threshold above avoids an unverified application of that theorem:
it proves the containing-hypersurface condition directly, by an exact
relative conductor computation, and then invokes the already proved
planar-product quantization. Beyond it, the general conductor test
(15)--(16) remains usable, but a negative test only rules out this
particular route.

## 6. A different use of the conductor: all transverse degree-three components

The conductor can also permit a change of central spectral module,
without proving a Hamiltonian product decomposition. This combines
with the matrix criterion in
[the cyclic-residue note](cyclic_residue_normalization_quantization.md).

Suppose \(e=3\), the invariant mean has been removed, and
\[
                  p=u^{3m+2}a(u,s),\qquad a(0,0)\ne0.
\]
Set \(c=p/z^m=u^2a\) and \(A'=R[c]\subset B\). Its three
conjugates are generically distinct; thus \(A'\) is free of rank
three over \(R\), with monogenic basis \(1,c,c^2\).
For both nonidentity cube roots \(\zeta\), the difference
\(c(u,s)-c(\zeta u,s)\) has order two with a unit leading
coefficient. The relative conductor formula in Section 2 therefore gives
\[
                          (A':B)=u^2B.
\]
Closedness and the normalization of the primitive along \(u=0\) give
\[
              q\in u^{3m+5}B,\qquad
              d:=q/z^{m+1}\in u^2B\subset A'.
\]
Consequently multiplication by \(p,q\) preserves \(A'\). In its
monogenic basis, their matrices have the form
\[
                 A=z^mC,\qquad B_{\mathrm{mat}}=z^{m+1}D,
\]
where \(C\) is multiplication by \(c\) and is cyclic even at
\(z=0\), and \(D\) is multiplication by \(d\).
The quotient
\[
 \frac{\partial_zB_{\mathrm{mat}}-\partial_sA}{z^m}
                  =(m+1)D+z\partial_zD-\partial_sC
\]
is holomorphic. On the distinct-eigenvalue locus, closedness of
the individual spectral one-forms makes it trace-orthogonal to
every power of \(C\); the same identities then hold at \(z=0\).
All hypotheses of the cited matrix criterion hold. It produces an
actual holomorphic family
\[
                         \nabla_\hbar=\hbar(d+\Omega)+\theta
\]
with exact central module \(A'\) and the original generic spectral
cycle.

Together with the case \(p=u^{3m+1}a\), this covers every genuine
transverse degree-three spectral component at a generic divisor
point. Indeed, subtracting the invariant mean removes all powers of
\(u\) divisible by three from \(p\). Its first nonzero term
therefore has one of these two residues. If the centered \(p\)
vanished identically, closedness and the vanishing along \(u=0\)
would also force centered \(q=0\), contrary to a genuine
degree-three component.

This conclusion is local on the base bidisk. In the residue-two
case its central symbol is \(A'\), not the full normalization
module \(B\). It does not identify a prescribed arithmetic
microline, a specified reflexive module, or gluing data around
the whole divisor.
