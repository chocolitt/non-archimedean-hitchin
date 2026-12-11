# Spectral realization over an orbicurve with elliptic coarse curve

5 September 2026.

The near-balanced construction extends to coarse genus one. The degree-one coefficient spaces require a separate check, and there is one exceptional generic spectral-curve configuration. That exception has an elementary diagonal realization.

## 1. The result and its arithmetic input

Let \(X\) be smooth projective, let \(K\) be a characteristic-zero non-Archimedean local field with finite residue field, and let \(\rho:\pi_1(X)\to\mathrm{GL}_r(K)\) be semisimple. Suppose its projectivization factors holomorphically through a compact effective orbicurve \(\mathcal C\) whose coarse curve \(C\) has genus one. As in [the near-balanced theorem, Section 1](near_balanced_orbicurve_spectral_realization.md), the factor representation is reductive and the actual trace-free building datum is the pullback of its orbifold harmonic datum; these are part of the factorization hypotheses used here.

**Theorem.** The full building spectral datum of \(\rho\) is realized by a semisimple complex local system of rank \(r\) on \(X\). There is no restriction on the residue prime or on spectral singularities and multiplicities. If \(\rho\) is \(\mathrm{SL}_r\)-valued, the realization can be chosen \(\mathrm{SL}_r\)-valued.

Odd rank follows from [the odd-rank orbicurve Hitchin construction](odd_rank_orbicurve_hitchin_section.md). Rank two follows from [the rank-two realization](rank_two_arbitrary_spectral.md); alternatively the topological projective construction is in [the PGL2 note](pgl2_spectral_realization_with_topological_type.md). If there are no cone points, the orbicurve group is abelian, so the virtually-torus case of [the monodromy theorem](a1_monodromy_arbitrary_spectral_realization.md) applies. We prove the remaining case: even \(r\geq4\) and a nonempty cone divisor \(D=\sum_i x_i\).

As usual, take the finite orbifold cover determined by \(f_*\pi_1(X)\) if needed to make the factor representation reductive. Its coarse genus is at least one, by Riemann--Hurwitz; if it is larger than one, use the near-balanced higher-genus construction. The proof below can also simply start with the descended trace-free building coefficients on the given elliptic orbicurve.

We use precisely the following all-prime arithmetic statement from [the nonzero-cluster theorem](nonzero_spectral_cluster_inertia_bound.md): if the entire degree-\(r\) cotangent fiber at an order-\(m\) cone has no zero value, then its finite-order linear inertia representation is a sum of copies of the regular representation of \(C_m\). This statement includes singular and multiple spectral germs.

## 2. Choosing inertia with the required central class

Choose a complex reference projective orbifold bundle \(P_0\) from the arithmetic factor representation, by embedding a finitely generated coefficient field into \(\mathbb C\). Choose an orbifold \(\mathrm U(r)\)-lift and let \(A_i\) be its determinant character exponent at the order-\(m_i\) cone. Write \(w(P_0)\in H^2(\mathcal C,\mathbb Z/r)\) for its \(\mathrm{SL}_r\)-lifting obstruction.

The [balancing and central-class calculation](balancing_orbifold_inertia_preserving_central_lift.md) allows the following choices.

If \(m\nmid r\), choose balanced multiplicities, differing by at most one, whose determinant exponent equals \(A\) modulo \(\gcd(m,r)\). If \(m\mid r\), write \(r=\ell m\). The regular multiplicities \((\ell,\ldots,\ell)\) have determinant exponent
\[
 A_{\mathrm{reg}}=\ell\,\frac{m(m-1)}2\pmod m.
\]
Use them if \(A=A_{\mathrm{reg}}\). Otherwise move one copy of character \(b\) to character \(a\), choosing \(a-b=A-A_{\mathrm{reg}}\pmod m\). The new multiplicities are \(\ell+1,\ell-1\), and \(\ell\) on the remaining \(m-2\) characters. They have the required determinant exponent.

Call the second choice near-balanced. Its transpose partition is
\[
 \mu=(\underbrace{m,\ldots,m}_{\ell-1},m-1,1).
 \tag{1}
\]
For the balanced choice the transpose partition is
\[
 \mu=(\underbrace{m,\ldots,m}_{\ell},s)
 \quad\text{if }r=\ell m+s,\quad0<s<m,
 \tag{2}
\]
omitting the last part when \(s=0\). If \(\gamma_k\) is the inverse cumulative partition function, these choices give
\[
 \gamma_k=\lceil k/m\rceil
 \quad\text{for every }k,
\]
except that in (1) the last value is
\[
 \gamma_r=\ell+1.
 \tag{3}
\]

The actual arithmetic datum satisfies these bounds. Ordinary orbifold invariance gives \(\operatorname{ord}b_k\geq\lceil k/m\rceil\), where the \(k\)-th differential is \(b_k(w)(dw/w)^k\) and \(w=z^m\). In the near-balanced case the original inertia cannot be regular, since its determinant exponent differs from \(A_{\mathrm{reg}}\). The arithmetic statement above forces the uniformizing determinant coefficient \(a_r(z)\) to vanish at zero. Because \(m\mid r\), this coefficient is invariant; its order is at least \(m\). The identity
\[
 m^r b_r(z^m)=z^r a_r(z)
\]
then proves (3). Only this determinant improvement is used; no stronger inequality for the original unbalanced inertia is assumed.

At every cone the new determinant exponent equals the old one modulo \(\gcd(m_i,r)\). The Bézout calculation in the balancing note therefore permits a coarse determinant degree making the new projective orbifold class exactly \(w(P_0)\). This is equality of the central obstruction, which is what the eventual linear lift needs; full equality of the reference orbifold bundles is not claimed.

## 3. The constrained coefficient spaces on an elliptic curve

Fix a nowhere-vanishing holomorphic form \(\omega\) on \(C\). Put
\[
 L_k=\mathcal O_C\left(\sum_i\delta_k(i)x_i\right),
 \qquad \delta_k(i)=k-\gamma_k(i),
 \qquad
 \mathcal B=\prod_{k=2}^r H^0(C,L_k).
 \tag{4}
\]
The factor \(\omega^k\) identifies (4) with the trace-free parabolic Hitchin base. The arithmetic datum belongs to \(\mathcal B\) by Section 2.

A degree-at-least-two line bundle on an elliptic curve is globally generated. Indeed, for any point \(x\), the line bundle \(L(-x)\) has positive degree and hence \(H^1(C,L(-x))=0\); the evaluation map follows from its exact sequence. On the other hand,
\[
 H^0(C,\mathcal O_C(x))=\mathbb C
\]
when sections are viewed as meromorphic functions. Its sections have no pole at \(x\), so their leading *allowed simple-pole coefficient* vanishes. The one-dimensional space is not zero.

For \(r\geq4\), every balanced or near-balanced choice satisfies
\[
 \delta_k(i)\geq1,\qquad2\leq k\leq r.
 \tag{5}
\]
The near-balanced determinant value has
\[
 \delta_r=r-r/m-1\geq r/2-1\geq1.
\]
Thus if \(|D|\geq2\), all the line bundles (4) have degree at least two. Their evaluations at any one marked point are surjective, and the usual generic normalized-spectral construction applies. Simultaneous surjectivity at every marking is unnecessary: each local Newton condition gives a nonempty open condition in the same affine space, and finitely many such opens intersect.

It remains to check a single cone \(x\).

## 4. One cone of order at least three

Assume \(m\geq3\). Among the coefficient line bundles in (4), only \(L_2=\mathcal O_C(x)\) has degree one; all \(L_k\), \(k\geq3\), have degree at least two. This also holds for the near-balanced determinant term: if \(r=m\), its degree is \(r-2\geq2\); if \(r\geq2m\), it is larger.

The sole unavailable leading coefficient is therefore the coefficient of \(w\lambda^{r-2}\) in the local logarithmic polynomial. It can be set to zero without changing its Newton polygon or edge polynomials.

To see this precisely, the largest part \(\mu_1\) in (1) or (2) is at least three. The point \((k,v_w)=(2,1)\) is strictly above the first Newton edge of slope \(1/\mu_1\). Start with
\[
 \prod_t(\lambda^{\mu_t}-c_t w),
 \tag{6}
\]
where all \(c_t\) are nonzero and the constants belonging to equal \(\mu_t\) are distinct. Its edge polynomials are nondegenerate. Delete the trace term and the \(w\lambda^{r-2}\) term. The trace point \((1,1)\) and the latter point are strictly above the lower Newton polygon, so deleting them preserves every edge polynomial. This gives a trace-free local polynomial with the required partition and with its unavailable leading coefficient zero.

All its required remaining leading coefficients can be supplied globally, by the degree-at-least-two evaluation statement. Thus the local Newton-nondegenerate locus is nonempty in \(\mathcal B\).

## 5. One involution cone

Write \(m=2\) and \(r=2\ell\).

### Balanced inertia

Here \(\mu=(2^\ell)\), with \(\ell\geq2\). The two degree-one coefficient lines are \(L_2\) and \(L_3\). Thus the coefficients of \(w\lambda^{r-2}\) and \(w^2\lambda^{r-3}\) must vanish.

Choose distinct nonzero complex numbers \(c_1,\ldots,c_\ell\) with sum zero, and take
\[
 \prod_{i=1}^{\ell}(\lambda^2-c_iw).
 \tag{7}
\]
The required numbers exist for every \(\ell\geq2\), for example as the \(\ell\)-th roots of a nonzero number. In (7) the \(w\lambda^{r-2}\) coefficient is \(-\sum_i c_i=0\). Every odd-index coefficient, including the entire third coefficient, is zero. The single edge polynomial has distinct nonzero roots \(c_i\), and its endpoint coefficient is \((-1)^\ell\prod_i c_i\ne0\). Thus all \(\ell\) quadratic branches remain.

The other required leading coefficient lines have degree at least two and can be supplied globally.

### Near-balanced inertia in rank at least six

Suppose \(\ell\geq3\). Then \(\mu=(2^{\ell-1},1,1)\). Again \(L_2,L_3\) are the only degree-one lines; the determinant line has degree \(\ell-1\geq2\).

Choose distinct nonzero \(c_1,\ldots,c_{\ell-1}\) summing to zero and \(d\ne0\). Use
\[
 \prod_{i=1}^{\ell-1}(\lambda^2-c_iw)\,
                 (\lambda^2-d^2w^2).
 \tag{8}
\]
The second coefficient is exactly \(-d^2w^2\): its forbidden \(w\)-term is zero. The third coefficient is identically zero, since (8) is even in \(\lambda\). The first edge retains \(\ell-1\) distinct quadratic branches; its endpoint at \(k=2\ell-2\) has coefficient
\[
 (-1)^{\ell-1}\left(\prod_i c_i\right)w^{\ell-1}.
\]
The two remaining branches have leading roots \(+dw\) and \(-dw\), so they are distinct and unramified. The determinant term is
\[
 (-1)^\ell d^2\left(\prod_i c_i\right)w^{\ell+1},
\]
of precisely the required order. This verifies the full partition (1), not merely its Newton slopes.

For comparison, in the more general product
\[
 \prod_i(\lambda^2+a_iw\lambda-c_iw)
       (\lambda-d_1w)(\lambda-d_2w),
\]
the trace vanishes if \(\sum_i a_i=d_1+d_2\). Under this condition the coefficient of \(w^2\lambda^{r-3}\) is \(\sum_i c_i a_i\). Formula (8) takes \(a_i=0\) and \(d_1=-d_2=d\), so both constraints hold identically. No cancellation of a required edge coefficient is being assumed.

### The rank-four near-balanced exception

Here \(\mu=(2,1,1)\) and \((\gamma_2,\gamma_3,\gamma_4)=(1,2,3)\). Thus
\[
 L_2=L_3=L_4=\mathcal O_C(x).
 \tag{9}
\]
There is no polynomial of the preceding generic Newton type with the forced vanishing second leading coefficient. But this is harmless for existence: every global coefficient in (9) is a constant meromorphic function, so every datum in \(\mathcal B\) is
\[
 \lambda^4+c_2\omega^2\lambda^2+c_3\omega^3\lambda+c_4\omega^4.
\]
Its four roots are constant multiples \(\alpha_j\omega\), with \(\sum_j\alpha_j=0\). The diagonal Higgs bundle
\[
 \left(\mathcal O_C^4,\operatorname{diag}(\alpha_1,\ldots,\alpha_4)\omega\right)
\]
with constant metric is an \(\mathrm{SL}_4\) harmonic bundle. Its pullback realizes the prescribed trace-free datum on \(X\). Here one discards the reference central class and inertia entirely. The determinant coefficient \(c_4\) need not be zero.

## 6. Completing the generic construction in every other case

Outside the exception (9), the determinant line \(L_r\) has degree at least two. Choose a section of \(L_r\) with a simple zero away from \(D\). Such sections form a nonempty open set: the complete linear system is base-point-free, its associated map is nonconstant and separable, and a general divisor is reduced and avoids the fixed finite set \(D\).

The polynomial \(\lambda^r+a_r\) is Eisenstein at such a simple zero, so the locus of integral spectral curves is nonempty. Integrality is open in the proper flat spectral family. On the projective-line compactification of \(\operatorname{Tot}(K_C(D))\), the spectral linear system is base-point-free away from the zero cotangent points over \(D\): \(L_r\) is globally generated there, and the leading term excludes base points at nonzero cotangent values and at infinity. Bertini gives a dense open locus smooth away from those fixed base points.

Intersect these open loci with the local Newton-nondegenerate loci proved in Sections 3--5. Their intersection is nonempty because \(\mathcal B\) is an irreducible affine space. Normalization of a spectral curve there gives a smooth connected curve \(\widetilde\Sigma\to C\), with ramification degrees given by (1) or (2) at each cone.

Now apply the local parabolic BNR construction, with the chosen flags and exact rational character weights. The local construction is the one in [Su--Wang--Wen, Section 4](https://arxiv.org/pdf/1906.04475). Its ambient global discussion assumes coarse genus at least two; Sections 3--5 above supply the generic existence argument needed in genus one. The normalization and local flag construction themselves do not use that genus assumption.

Choose the spectral line bundle to have the prescribed coarse determinant:
\[
 \operatorname{Nm}_{\widetilde\Sigma/C}(M)
  =L\otimes
     \det(\widetilde\pi_*\mathcal O_{\widetilde\Sigma})^{-1}.
\]
The norm map is surjective, by first adjusting degree and then using divisibility of \(\operatorname{Pic}^0(C)\) and \(\operatorname{Nm}(\widetilde\pi^*T)=T^r\). Irreducibility of the generic spectral polynomial proves stability for the exact chosen weights.

Parabolic nonabelian Hodge theory gives a flat orbifold projective connection with this datum and these finite inertia characters. The applicable general theorem, including repeated and nongeneric weights, is [Biquard--García-Prada--Mundet, Theorem 7.8 and Proposition 7.7](https://arxiv.org/pdf/1510.04207); the weight conventions and zero graded-residue condition are checked in [the arbitrary-rank criterion, Section 3](arbitrary_rank_orbicurve_local_inertia_criterion.md). The chosen orbifold vector bundle need not have degree zero; its stable projectivization is what is used.

By Section 2 its projective lifting obstruction is \(w(P_0)\). After pullback to \(X\), it therefore admits an \(\mathrm{SL}_r\)-lift whenever the reference representation does. For a reference \(\mathrm{GL}_r\)-representation, pair it with the reference flat determinant and use the finite central map \(\mathrm{GL}_r\to\mathrm{PGL}_r\times\mathbb G_m\). Equality of the obstruction classes guarantees the needed topological lift. The flat connection lifts through this finite covering, whose differential is an isomorphism.

Approximate the desired point of \(\mathcal B\) by these generic points. Properness of the ordinary zero-Chern Hitchin map on \(X\) places its limit in the same image. This preserves the complete spectral cycle, including multiplicities. Finally tensor with a topologically trivial Higgs line to restore the desired trace, as in the arbitrary-rank criterion.

This completes the genus-one case of [the near-balanced orbicurve construction](near_balanced_orbicurve_spectral_realization.md). Together with that construction in coarse genus at least two, the odd-rank theorem in every genus, and the existing rank-two theorem, it leaves coarse genus zero in even rank as the remaining orbicurve case. The proof does not claim the full original-inertia inequalities or a general coefficient-transfer theorem for singular microsheaves.
