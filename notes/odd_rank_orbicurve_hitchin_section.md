# Odd-rank spectral realization on every compact effective orbicurve

5 September 2026.

The ordinary odd-rank Hitchin construction works on a compact orbicurve without a restriction on its coarse genus. It realizes the entire holomorphic orbifold Hitchin base. In particular, for this existence problem there is no need to retain the inertia multiplicities or topological type of a given arithmetic representation.

## 1. Statement and scope

Let \(\mathcal C\) be a smooth connected proper effective complex orbicurve, without boundary, and let \(K_{\mathcal C}\) be its canonical orbifold line bundle. Put \(r=2n+1\). For
\[
 q=(q_2,\ldots,q_r),\qquad
 q_k\in H^0(\mathcal C,K_{\mathcal C}^{\,k}),
 \tag{1}
\]
write the prescribed characteristic polynomial as
\[
 P_q(\lambda)=\lambda^r+q_2\lambda^{r-2}+\cdots+q_r.
 \tag{2}
\]

**Theorem.** Every datum (1) is the Hitchin datum of a semisimple complex \(\mathrm{SL}_r\)-local system on \(\mathcal C\). Consequently, for every holomorphic map \(f:X\to\mathcal C\) from a smooth projective complex variety, \(f^*q\) is realized by a semisimple complex \(\mathrm{SL}_r\)-local system on \(X\).

No assumption is made on the reducedness, irreducibility, or singularities of (2). Rank one is immediate; below \(r\geq3\). The theorem constructs a new local system, without prescribing its inertia representation or its topological class.

For an arithmetic application, suppose that the trace-free building datum of a semisimple rank-\(r\) \(p\)-adic local system on \(X\) is the pullback of (1). The theorem realizes it for every residue prime. The construction below only requires the descended holomorphic datum; it does not use an arithmetic microlocal extension theorem. Section 5 explains the reduction from projective factorization to a reductive orbicurve representation.

## 2. The companion Higgs bundle when \(\deg K_{\mathcal C}>0\)

Set
\[
 E=\bigoplus_{j=0}^{r-1}E_j,\qquad
 E_j=K_{\mathcal C}^{\,n-j}.
 \tag{3}
\]
The determinant of (3) has its canonical trivialization because \(\sum_{j=0}^{r-1}(n-j)=0\).

Define \(\theta(q):E\to E\otimes K_{\mathcal C}\) by the companion matrix with identity entries in positions \((j+1,j)\), \(0\leq j<r-1\), and last column
\[
 (\theta_{0,r-1},\ldots,\theta_{r-1,r-1})^t
   =(-q_r,-q_{r-1},\ldots,-q_2,0)^t.
 \tag{4}
\]
All other entries vanish. These formulas are intrinsic: the subdiagonal maps identify \(E_j=E_{j+1}\otimes K_{\mathcal C}\), while the entry in row \(j\) of the last column is a section of
\[
 \operatorname{Hom}(E_{r-1},E_j\otimes K_{\mathcal C})
   =K_{\mathcal C}^{\,r-j}.
\]
The matrix has trace zero and characteristic polynomial (2).

We prove that (3)--(4) is stable for every \(q\). This can either be done with orbifold degrees or on a finite smooth Galois orbifold cover \(p:C'\to\mathcal C\). Such a cover exists when \(\deg K_{\mathcal C}>0\); it satisfies \(p^*K_{\mathcal C}=K_{C'}\). See [Alessandrini--Lee--Schaffhauser, Section 2.1](https://arxiv.org/pdf/1811.05366).

At \(q=0\), the generic matrix is one regular nilpotent Jordan block. Its only invariant subspace of dimension \(d\) is the span of the last \(d\) basis vectors. Accordingly, the saturation of any rank-\(d\) invariant subsheaf is contained in the terminal bundle
\[
 F_d=\bigoplus_{i=-n}^{-n+d-1}K_{\mathcal C}^{\,i},
 \qquad
 \deg F_d=-\frac{d(r-d)}2\deg K_{\mathcal C}<0
 \quad(0<d<r).
 \tag{5}
\]
In fact the generic subspaces are equal, and saturation identifies the saturated subsheaf with \(F_d\). Thus every proper invariant subsheaf has negative degree. This proves stability at zero, and the same argument proves ordinary stability of its pullback to \(C'\).

For \(t\in\mathbb C^\times\), let \(g_t\) act on \(E_j\) by \(t^{n-j}\). Its determinant is one. Direct calculation gives
\[
 g_t\bigl(t\theta(q)\bigr)g_t^{-1}
   =\theta(t^2q_2,t^3q_3,\ldots,t^rq_r).
 \tag{6}
\]
Indeed the factor on a subdiagonal entry is \(t\,t^{n-j-1}/t^{n-j}=1\), and the factor on the last-column entry in row \(j\) is \(t^{r-j}\).

Stability is open in the family of Higgs bundles parametrized by (1). For any fixed \(q\), the right side of (6) approaches the stable zero point, so it is stable for some nonzero sufficiently small \(t\). Gauge isomorphism and multiplication of the Higgs field by a nonzero scalar preserve the invariant subsheaves. Hence \((E,\theta(q))\) is stable. Applying this argument on \(C'\) also proves that its pullback is ordinarily stable for every \(q\).

## 3. Genuine linear descent of the harmonic metric

The pulled-back bundle on \(C'\) has a genuine action of the deck group, because (3)--(4) were defined on \(\mathcal C\). Its canonical determinant trivialization is also invariant. Ordinary nonabelian Hodge theory gives the stable degree-zero Higgs bundle a harmonic metric, uniquely determined after the determinant metric is normalized to be the constant metric in this trivialization.

Each deck transformation pulls this metric back to another harmonic metric with the same determinant normalization. Uniqueness therefore makes the metric invariant. Its Chern connection and the flat connection
\[
 \nabla=D_h+\theta+\theta^{*h}
 \tag{7}
\]
are invariant as well. The determinant connection in (7) is the trivial connection, because \(\det E\) has constant metric and \(\operatorname{tr}\theta=0\). Thus (7) descends to an actual flat \(\mathrm{SL}_r\)-bundle on \(\mathcal C\).

For the equivariant nonabelian Hodge input, [Alessandrini--Lee--Schaffhauser, Section 3.3](https://arxiv.org/pdf/1811.05366) explicitly explains that Simpson's 1988 Theorem 1 already applies to finite groups of holomorphic automorphisms. Their Proposition 3.20 gives invariance of the Chern connection, and their Lemma 4.3 gives the equivariance of the general Hitchin section. Their displayed group theorems concern adjoint groups; the preceding determinant-normalized vector-bundle argument supplies the actual \(\mathrm{SL}_r\) statement needed here.

This is descent of specified equivariant bundles and metrics. It does not infer an extension of an arbitrary invariant representation. Local stabilizers act through the given finite deck group, so the resulting local system has genuine finite-order orbifold inertia.

Pulling back (7), its Higgs field, and its metric along \(f\) gives a harmonic bundle on \(X\). Harmonic-bundle equations are preserved by holomorphic pullback. On compact projective \(X\) the resulting flat local system is semisimple, and its Higgs field has characteristic coefficients \(f^*q_k\).

## 4. The nonhyperbolic cases

If \(\deg K_{\mathcal C}<0\), every positive tensor power of \(K_{\mathcal C}\) has no nonzero holomorphic section. Thus (1) is zero and the trivial rank-\(r\) local system realizes it. This also covers the bad spherical orbifolds, for which no smooth finite orbifold cover is asserted.

Suppose \(\deg K_{\mathcal C}=0\). Then \(\mathcal C\) has a finite elliptic Galois orbifold cover \(C'\to\mathcal C\). Explicitly, the possibilities are an elliptic curve without cone points or the sphere with cone orders
\[
 (2,2,2,2),\quad(3,3,3),\quad(2,4,4),\quad(2,3,6).
 \tag{8}
\]
The list follows from \(2g-2+\sum_i(1-1/m_i)=0\); the listed spherical orbifolds are the familiar elliptic quotients, and the four-point case is the double cover branched at those four points.

Choose a nowhere-vanishing holomorphic form \(dz\) on \(C'\). Every deck transformation acts by an affine automorphism, and its derivative gives a homomorphism to a cyclic group \(\mu_e\), where \(e=1,2,3,4\), or \(6\). The pulled-back coefficients are
\[
 p^*q_k=c_k(dz)^k,\qquad c_k\in\mathbb C.
\]
Let \(\lambda_1,\ldots,\lambda_r\) be the roots, with multiplicities, of \(\lambda^r+c_2\lambda^{r-2}+\cdots+c_r\). Invariance of the coefficients says that their multiset is stable under multiplication by \(\mu_e\).

On \(\mathcal O_{C'}^r\), take the diagonal Higgs field
\[
 \theta=\operatorname{diag}(\lambda_1,\ldots,\lambda_r)\,dz.
 \tag{9}
\]
Give it the constant Hermitian metric. It is a direct sum of harmonic line bundles, with trace zero and trivial determinant connection.

There is a determinant-one deck linearization preserving (9). To construct it, choose a generator \(\zeta\) of \(\mu_e\). Each nonzero root orbit has exactly \(e\) elements, with a common multiplicity. Let the generator permute their basis vectors according to \(\lambda\mapsto\zeta^{-1}\lambda\); on repeated copies use the same cyclic permutation separately. This is the equivariance condition for (9), since \(d(\gamma z)=\zeta\,dz\). Initially let the zero-root space be fixed.

If \(e\) is odd, every such cycle has determinant one. If \(e\) is even, the number of nonzero roots counted with multiplicities is divisible by \(e\). Since \(r\) is odd, at least one zero-root line exists. On one such line change the action by the inverse of the determinant character of the permutation representation. This character has order at most two, hence defines a character of \(\mu_e\), and it commutes with the zero Higgs field. The resulting action has determinant one. For \(e=1\) no adjustment is necessary.

Compose this representation of \(\mu_e\) with the derivative homomorphism of the deck group. Translations act trivially on the fibers. This is a genuine unitary linearization; it preserves (9), the constant metric, and the determinant trivialization. The flat harmonic bundle therefore descends to \(\mathcal C\). This proves the theorem in the Euclidean case without a stability assertion for the companion bundle there.

## 5. Restoring the trace and the arithmetic conclusion

Let the desired full rank-\(r\) spectral datum on \(X\) have trace \(\tau\in H^0(X,\Omega_X^1)\). Translate the eigenforms by \(-\tau/r\) to obtain its trace-free part. If that part is \(f^*q\), apply the theorem and then tensor the resulting Higgs bundle with
\[
 (\mathcal O_X,\tau/r).
 \tag{10}
\]
The line (10) is a harmonic Higgs line with the constant metric: holomorphic one-forms on a smooth projective variety are closed. Tensoring restores all eigenforms, including their multiplicities, and produces a semisimple complex \(\mathrm{GL}_r\)-local system.

To apply this to projective factorization, write \(\overline\rho=\psi\circ f_*\). If the coarse map \(f\) is constant, its projective image is contained in finite inertia and the trace-free building datum is zero. Otherwise set \(H=f_*\pi_1(X)\). The connected orbifold cover \(\mathcal C_H\to\mathcal C\) associated with \(H\) admits a holomorphic lift of \(f\). The image of this lift is a positive-dimensional compact analytic subset, so it is all of the connected orbicurve \(\mathcal C_H\). Thus the cover is compact and has finite degree. Replace \(\mathcal C\) by this cover. The resulting factor representation has image exactly \(\overline\rho(\pi_1(X))\), hence is reductive.

The standard harmonic-building construction on this compact orbicurve gives holomorphic coefficients (1). Pullback of its pluriharmonic map gives the same trace-free datum on \(X\), by uniqueness of the representation's spectral datum. Applying the theorem and (10) therefore proves spectral realization for every semisimple odd-rank \(p\)-adic representation whose projectivization factors holomorphically through a compact effective orbicurve. There is no residue-characteristic restriction and no spectral smoothness or normality hypothesis.

The advance over [the balancing argument, Section 4](balancing_orbifold_inertia_preserving_central_lift.md) is the removal of the coarse-genus restriction, together with an explicit realization of every datum. The argument bypasses the stronger inequalities imposed by the *original* inertia type: it chooses the canonical odd-rank inertia in the hyperbolic case and the explicit determinant-one permutation inertia in the Euclidean case. It does not prove a local microlocal extension theorem or a pointwise Riemann--Roch defect identity for an arbitrary prescribed spectral module.
