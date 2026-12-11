# Spectral realization through an orbicurve using near-balanced inertia

Date: 2026-09-05.

For a projective representation factoring through a compact effective orbicurve of coarse genus at least two, the local inequalities for its original inertia are unnecessary. One can replace that inertia by a balanced or near-balanced representation with the same central lifting obstruction. Near-balanced inertia adds only one condition to orbifold invariance, and the actual harmonic norm sheaf forces that condition.

## 1. Statement and inputs

Let \(X\) be a smooth projective complex variety, \(K\) a characteristic-zero non-Archimedean local field with finite residue field, and \(r\geq2\). Let
\[
 \rho:\pi_1(X)\longrightarrow\mathrm{GL}_r(K)
\]
be semisimple. Suppose its projectivization has a factorization
\[
 \overline\rho=\psi\circ f_* ,\qquad
 f:X\longrightarrow\mathcal C,\qquad
 \psi:\pi_1^{\mathrm{orb}}(\mathcal C)\longrightarrow\mathrm{PGL}_r(K),
 \tag{1}
\]
where \(f\) is holomorphic, \(\mathcal C\) is a compact effective orbicurve with coarse genus at least two, and \(\psi\) has reductive algebraic image. Assume that the actual trace-free building spectral datum of \(\rho\) is the pullback of that of a \(\psi\)-equivariant harmonic map on \(\mathcal C\). In the usual factorization with \(f_*\) surjective, reductivity of \(\psi\) follows from semisimplicity of \(\rho\); the statement here makes the descending harmonic datum explicit.

**Theorem.** The full spectral datum of \(\rho\) is realized by a semisimple complex \(\mathrm{GL}_r\)-local system on \(X\). If \(\rho\) takes values in \(\mathrm{SL}_r\), the realization can be chosen in \(\mathrm{SL}_r\). There is no restriction on the residue prime, rank, singularities, or generic multiplicities of the spectral cycle.

This is a factorization theorem with the hypotheses (1). It does not assert such an orbicurve factorization for arbitrary higher-rank monodromy. The proof uses three previously established inputs:

1. [The actual harmonic norm-sheaf theorem](clean_harmonic_norm_microsupport_arbitrary_spectra.md) and its [nonzero-fiber inertia consequence](nonzero_spectral_cluster_inertia_bound.md): if every spectral cotangent value at a cyclic orbifold center is nonzero, a finite-order linear inertia lift is a sum of regular representations, in every residue characteristic.
2. [The determinant-class matching lemma](balancing_orbifold_inertia_preserving_central_lift.md): new local determinant exponents can preserve the orbifold \(\mu_r\)-obstruction by adjusting the coarse determinant precisely when they match modulo \(\gcd(m,r)\) at a cone of order \(m\).
3. [The genus-at-least-two parabolic realization criterion](arbitrary_rank_orbicurve_local_inertia_criterion.md): generic normalized spectral BNR, with prescribed rational weights and coarse determinant, produces stable projective Higgs bundles; parabolic nonabelian Hodge theory and a finite central lift give complex local systems on \(X\), and properness on \(X\) handles nongeneric limits.

Only the first input concerns the original arithmetic inertia. The new complex inertia need not be faithful on a cone group.

## 2. Balanced and near-balanced partitions

Work at a cone of order \(m\), with uniformizing coordinate \(w=z^m\). Write the coefficient of degree \(k\) of the trace-free spectral polynomial as
\[
 a_k(z)(dz)^k=b_k(w)(dw/w)^k.
 \tag{2}
\]
Orbifold invariance gives
\[
 m^k b_k(z^m)=z^k a_k(z),\qquad
 \operatorname{ord}_w b_k\geq\lceil k/m\rceil.
 \tag{3}
\]
Orders of identically zero coefficients are interpreted as infinity.

Choose a genuine orbifold \(\mathrm U(r)\)-lift \(V_0\) of a complex reference projective bundle obtained from (1) by a coefficient embedding. Let \(A\in\mathbb Z/m\) be the determinant exponent of its local fiber representation. It uses the quotient fiber-action convention; it is not silently identified with positive-loop holonomy, which uses the inverse convention.

If \(m\nmid r\), write \(r=qm+s\) with \(0<s<m\). A balanced multiplicity vector has \(q+1\) copies of each character in a subset \(S\) of size \(s\), and \(q\) copies of the other characters. Its determinant exponent is
\[
 q\frac{m(m-1)}2+\sum_{a\in S}a.
\]
The subset sums attain every residue modulo \(m\), as proved in the matching note. Thus one can match \(A\) modulo \(\gcd(m,r)\). The resulting parabolic orders are exactly \(\gamma_k=\lceil k/m\rceil\), already supplied by (3).

Now suppose \(m\mid r\), and put \(r=qm\). The regular multiplicity vector \((q,\ldots,q)\) has determinant exponent
\[
 A_{\mathrm{reg}}=q\frac{m(m-1)}2\pmod m.
 \tag{4}
\]
If \(A=A_{\mathrm{reg}}\), choose this balanced vector. Otherwise put \(\delta=A-A_{\mathrm{reg}}\ne0\). Choose distinct characters \(a,b\) with \(a-b=\delta\pmod m\), and transfer one copy from \(b\) to \(a\):
\[
 n_a=q+1,\qquad n_b=q-1,\qquad n_c=q\quad(c\ne a,b).
 \tag{5}
\]
This nonnegative vector has rank \(r\) and determinant exponent exactly \(A\pmod m\).

Its conjugate partition is
\[
 \mu=(\underbrace{m,\ldots,m}_{q-1\text{ entries}},m-1,1).
 \tag{6}
\]
When \(q=1\), the repeated initial part is empty and the zero multiplicity in (5) is omitted. For a block partition, the required logarithmic order is
\(\gamma_k=\min\{h:\mu_1+\cdots+\mu_h\geq k\}\). Formula (6) therefore gives
\[
 \gamma_k=\lceil k/m\rceil\quad(k<r),\qquad
 \gamma_r=q+1.
 \tag{7}
\]
Thus the replacement changes only the determinant order.

## 3. The actual harmonic map forces the extra determinant order

Normalize the original local projective inertia to a linear lift \(U\) with \(U^m=1\), after a finite coefficient extension if necessary. Indeed, if a matrix representative has \(T^m=cI\), rescale it by an \(m\)-th root of \(c^{-1}\). A constant determinant-height lift of the projective harmonic map to the enlarged \(\mathrm{GL}_r\)-building is \(U\)-equivariant: a finite-order matrix has zero determinant valuation. Its spectral datum is the prescribed trace-free datum. Finite coefficient extensions are taken with compatible valuation and building normalization.

If \(a_r(0)\ne0\), all \(r\) cotangent values at the center are nonzero. The nonzero-fiber inertia theorem then gives
\[
 K^r\simeq K[C_m]^q.
 \tag{8}
\]
Consequently the reference fiber representation is also regular with multiplicity \(q\). To check the comparison, its projectivization is the complex coefficient embedding of the original inertia, with the chosen quotient convention. An order-\(m\) fiber lift differs from the corresponding embedded linear lift by an \(m\)-th-root scalar; positive-loop versus fiber-action conventions may also invert it. Scalar twists, inversion, and relabeling roots of unity all preserve the regular character multiset. Hence (8) necessarily implies \(A=A_{\mathrm{reg}}\).

It follows that, in precisely the mismatch case where (5) is needed,
\[
 A\ne A_{\mathrm{reg}}\quad\Longrightarrow\quad a_r(0)=0.
 \tag{9}
\]
The converse is unnecessary and is not claimed. Since \(m\mid r\), invariance makes \(a_r(z)\) a holomorphic function of \(z^m\). Its vanishing in (9) gives \(\operatorname{ord}_z a_r\geq m\). Equation (3) now yields
\[
 \operatorname{ord}_w b_r
 =\frac{r+\operatorname{ord}_z a_r}{m}\geq q+1.
 \tag{10}
\]
This is exactly the additional condition in (7). No higher-order analysis of the zero cluster is needed.

## 4. Global class matching and realization

Choose the new inertia independently at every marked point as in Section 2. The actual building coefficients belong to its parabolic Hitchin base by (3) and (10). Every new determinant exponent \(A'_i\) satisfies
\[
 A'_i\equiv A_i\pmod{\gcd(m_i,r)}.
 \tag{11}
\]
For clarity, write the topological orbifold line classes as
\[
 \langle F,D_i\mid m_iD_i=F\rangle,
 \qquad c_1(\det V_0)=dF+\sum_i A_iD_i.
\]
Choose integers \(u_i,v_i\) with \(A'_i-A_i=r u_i+m_i v_i\), and choose new coarse determinant degree \(d'=d-\sum_i v_i\). The new determinant class differs by \(r\sum_i u_iD_i\). Therefore its projectivization has exactly the reference class
\[
 w(P)=c_1(\det V_0)\pmod r
 \quad\text{in }H^2(\mathcal C,\mathbb Z/r).
 \tag{12}
\]
Equality of this central obstruction is sufficient; the new orbifold projective bundle generally has different inertia and need not be isomorphic to the reference bundle.

Apply the generic parabolic construction with these fixed new weights and a coarse determinant line of degree \(d'\). In coarse genus at least two, the generic locus has integral spectral curve and smooth connected normalization. Normalized BNR gives a line-bundle construction with the specified flag sizes. The norm map on line bundles fixes the required coarse determinant. Irreducibility of the spectral polynomial gives stability for these actual weights, including repeated weights.

The relevant primary results are [Su–Wang–Wen, Theorems 3.4 and 4.12](https://arxiv.org/pdf/1906.04475), and [Biquard–García-Prada–Mundet, Theorem 7.8, Proposition 7.7 and Table 1](https://arxiv.org/pdf/1510.04207). The latter permits nongeneric weights. Strong parabolicity makes the graded residue zero, so the local projective monodromy is the full prescribed finite-order conjugacy class and the flat connection extends over the orbicurve. The sign of the weights is fixed by the quotient/holonomy convention in the linked parabolic criterion. This constructs generic complex projective realizations with the class (12).

For an original \(\mathrm{SL}_r\)-representation, the reference pullback has \(f^*w(P)=0\). Thus every new pulled-back flat projective connection has an \(\mathrm{SL}_r\)-lift. For an original \(\mathrm{GL}_r\)-representation, retain its reference complex flat determinant \(D_0\). The reference vector bundle gives \(f^*w(P)=c_1(D_0)\pmod r\), exactly the condition for lifting the pair through
\[
 \mathrm{GL}_r\longrightarrow\mathrm{PGL}_r\times\mathbb G_m,
 \qquad g\longmapsto([g],\det g).
\]
These finite central coverings are isomorphisms on Lie algebras, so the flat connections and harmonic structures lift. Holomorphic pullback of the orbifold harmonic bundles gives harmonic bundles on compact \(X\), hence semisimple local systems. Their trace-free spectra are the required generic pullbacks.

In the \(\mathrm{GL}_r\) case, tensor by a topologically trivial harmonic line to make the trace Higgs one-form equal to that of \(\rho\): its Higgs field is one \(r\)-th of the required trace difference. This operation preserves the rational Chern classes. Finally approximate the prescribed point by generic points in this one fixed parabolic base. Properness of the zero-Chern Hitchin map on projective \(X\) makes its image closed and supplies the prescribed limit. Equality is of full characteristic data and therefore retains the spectral multiplicities. The prescribed cycle may be reducible, singular, or nonreduced.

## 5. Limits of the conclusion

The proof does not establish the local parabolic inequalities for the original inertia partition. It replaces that partition while retaining the central lifting class. It also does not use a characteristic-zero lift of an arithmetic microsheaf or identify a singular square-root gerbe.

The genus assumption is used in this generic parabolic construction. The subsequent [elliptic-coarse-curve theorem](genus_one_orbicurve_spectral_realization.md) removes it in genus one. The [weighted-companion construction](weighted_companion_parabolic_realization.md) gives a genus-independent replacement for normalized BNR whenever the constrained base contains an integral spectral curve. The [genus-zero reductions](genus_zero_near_balanced_spectral_realization.md), completed by [even-degree pairwise gluing](even_degree_pencil_spectral_gluing.md), now cover every hyperbolic-orbicurve factorization. Odd-rank orbifold realizations have the separate Hitchin-section argument recorded in [the odd-rank orbicurve note](odd_rank_orbicurve_hitchin_section.md). The [combined compact-orbicurve theorem](orbicurve_factorization_spectral_realization.md) also treats nonhyperbolic targets and verifies descent of the actual harmonic datum from representation factorization.
