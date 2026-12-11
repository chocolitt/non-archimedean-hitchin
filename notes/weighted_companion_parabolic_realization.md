# Weighted companion matrices and parabolic spectral realization

Date: 2026-09-05.

The local parabolic coefficient inequalities admit an explicit matrix realization for **every** allowed polynomial. Neither a generic Newton polygon nor a smooth normalization is necessary. Globally this gives a realization criterion whenever the constrained base contains an integral spectral curve, in any coarse genus. The argument below was checked independently by two agents at the local combinatorial step.

## 1. A local construction

Let \(R=\mathbb C[[w]]\), and fix an ordered flag type with nonzero block dimensions \(n_1,\ldots,n_s\), whose sum is \(r\). Label the blocks by their flag positions \(1,\ldots,s\). Our convention is that a strongly parabolic logarithmic Higgs matrix reduces modulo \(w\) to a matrix which sends each block strictly to later blocks.

Put
\[
 S_h=\{j:n_j\ge h\},\qquad
 \gamma_k=\min\left\{h:\sum_j\min(h,n_j)\ge k\right\}.
 \tag{1}
\]
Within each \(S_h\), list the labels increasingly. Concatenate these lists in the order \(S_H,S_{H-1},\ldots,S_1\), where \(H=\max n_j\). This produces a word \(c_1,\ldots,c_r\) in which label \(j\) appears exactly \(n_j\) times. Define
\[
 d_i=\begin{cases}1,&c_i<c_{i+1},\\ w,&c_i\ge c_{i+1},\end{cases}
 \qquad 1\le i<r.
 \tag{2}
\]

**Lemma.** For arbitrary \(b_k\in w^{\gamma_k}R\), the matrix determined by
\[
 B e_i=d_i e_{i+1}\quad(i<r),\qquad
 B e_r=-\sum_{k=1}^r
     \frac{b_k}{d_{r-k+1}\cdots d_{r-1}}e_{r-k+1}
 \tag{3}
\]
is an \(R\)-matrix, is strongly parabolic for the indicated block labels, and has characteristic polynomial
\[
 \det(\lambda-B)=\lambda^r+b_1\lambda^{r-1}+\cdots+b_r.
 \tag{4}
\]
Empty products are one. In particular one can set \(b_1=0\).

**Proof.** Within a row \(S_h\), every edge in (2) is increasing. At a row boundary it is weakly decreasing, because \(S_h\subset S_{h-1}\) implies \(\max S_h\ge\min S_{h-1}\). A suffix of \(k\) letters meets exactly \(\gamma_k\) rows: reading from the end, the successive row lengths are \(|S_1|,|S_2|,\ldots\). Therefore
\[
 d_{r-k+1}\cdots d_{r-1}=w^{\gamma_k-1}.
 \tag{5}
\]
Every coefficient in the last column of (3) consequently belongs to \(wR\). The word ends in the maximal block label, so those entries have precisely the divisibility needed to be strongly parabolic. The subdiagonal entries satisfy the same condition by construction.

Over \(\mathbb C((w))\), replace \(e_i\) by \((d_1\cdots d_{i-1})e_i\). This conjugates (3) to the ordinary companion matrix of (4). Its characteristic polynomial is consequently (4), and it is cyclic over that field. All identities are polynomial identities after the allowed divisibilities, so the same construction works over convergent power series or a local coordinate ring. \(\square\)

The inequalities in the lemma are also necessary, by the principal-minor argument in [the arbitrary-rank criterion, Section 1](arbitrary_rank_orbicurve_local_inertia_criterion.md). Thus they characterize exactly the image of the local strongly parabolic characteristic-polynomial map. This is a matrix-existence statement, not a statement about semistability or arithmetic harmonic maps.

## 2. The matrices glue on a projective curve

Let \(C\) be a smooth projective complex curve, let \(D=\sum_x x\) be a reduced divisor, and put \(A=K_C(D)\). Fix an ordered block type at every \(x\in D\), and write \(\gamma_k(x)\) for (1). The constrained trace-free base is
\[
 \mathcal B=\prod_{k=2}^r
 H^0\left(C,A^k\left(-\sum_x\gamma_k(x)x\right)\right).
 \tag{6}
\]
For each marked point use the word of Section 1. Let \(\nu_i(x)\) count the weakly decreasing edges preceding the \(i\)-th letter; thus \(\nu_1(x)=0\). Define
\[
 E_i=A^{-(i-1)}\left(\sum_x\nu_i(x)x\right),
 \qquad E=\bigoplus_{i=1}^r E_i.
 \tag{7}
\]
Give \(E_x\) the flag whose block labels are those of the word at \(x\). Starting with the usual companion \(A\)-valued Higgs matrix, replace the local lattice generator of its \(i\)-th summand by \(w^{-\nu_i(x)}e_i\). Its local matrix becomes exactly (3): the subdiagonal is multiplied by \(w^{\nu_{i+1}-\nu_i}\), and the last-column coefficient is divided by the product in (5).

Equivalently, the subdiagonal maps in (7) are the canonical sections of the effective line bundles \(\mathcal O_C(\sum_x(\nu_{i+1}(x)-\nu_i(x))x)\). The last-column maps are defined by the given coefficients in (6), with (5) proving their holomorphicity. These descriptions are coordinate-independent maps of line bundles, so they give a global strongly parabolic Higgs bundle with the prescribed polynomial.

This proves existence as a parabolic Higgs bundle for every point of (6), with no genus restriction. It does **not** assert semistability for every point or for arbitrary weights.

## 3. Integral spectral curves allow any coarse determinant

Fix any admissible rational parabolic weights for these flags, allowing repeated weights in the indicated blocks. Suppose \(a\in\mathcal B\) has characteristic polynomial irreducible over \(\mathbb C(C)\). The bundle (7) is stable for these weights: a nonzero proper invariant subsheaf of smaller rank would give a proper invariant subspace of its generic field module. None exists.

Its coarse determinant can moreover be replaced by **any** prescribed line bundle \(L\), without altering the coefficients, weights, or local flags. Here are details which avoid a smooth-normalization assumption. The finite integral spectral curve \(\Sigma_a\subset\operatorname{Tot}(A)\) is the relative spectrum of its characteristic algebra. The Higgs bundle corresponds directly to a torsion-free rank-one coherent module \(M\) on this curve, since it is generically its field module and is torsion-free over \(C\).

Choose a smooth point \(p\in\Sigma_a\) outside the inverse image of \(D\) and outside the branch locus. Such points exist in characteristic zero. Tensoring \(M\) by \(\mathcal O_{\Sigma_a}(p)\) changes the degree of its pushforward by one and changes no local data at \(D\); tensoring by its inverse changes the degree by minus one. The pushforward remains a vector bundle, because it is torsion-free on the smooth curve \(C\). Thus an integer multiple of \(p\) first arranges the desired determinant degree.

The remaining determinant discrepancy is in \(\operatorname{Pic}^0(C)\). Choose its \(r\)-th root \(T\in\operatorname{Pic}^0(C)\), which exists because multiplication by \(r\) on the Jacobian is surjective. Tensoring \(M\) by the pullback of \(T\) tensors the pushforward by \(T\), changing its determinant by \(T^r\). This gives precisely \(L\). Generic irreducibility still proves stability.

## 4. Consequence for orbifold realizations

Let \(f:X\to\mathcal C\) and a reference projective representation satisfy the factorization and descending harmonic-datum hypotheses of [the near-balanced theorem, Section 1](near_balanced_orbicurve_spectral_realization.md), without its genus restriction. Apply Section 3 to chosen parabolic types and rational character weights on \(\mathcal C\). Assume that (i) the desired building coefficient tuple belongs to (6), (ii) this base contains an integral spectral curve, and (iii) the chosen local determinant exponents can match the reference central obstruction by a choice of coarse determinant degree. Condition (iii) is precisely \(A'_x\equiv A_x\pmod{\gcd(m_x,r)}\) at every cone, by [the matching lemma](balancing_orbifold_inertia_preserving_central_lift.md); it holds for the balanced or near-balanced choices used in our arithmetic application.

Integral fibers form an open locus in the proper flat family of monic spectral curves, so they are dense in this affine base.

Choose a coarse determinant making the resulting projective orbifold bundle have the same \(\mu_r\)-lifting obstruction as a reference arithmetic projective bundle. Section 3 gives a stable parabolic Higgs bundle at every integral point of the base with exactly that determinant and those weights. Parabolic nonabelian Hodge theory gives a flat projective orbifold connection: strong parabolicity makes the graded residue zero, so its inertia has the prescribed finite-order conjugacy class. The weight and holonomy conventions are those checked in [the arbitrary-rank criterion, Section 3](arbitrary_rank_orbicurve_local_inertia_criterion.md); the primary analytic input is [Biquard–García-Prada–Mundet, Theorem 7.8 and Proposition 7.7](https://arxiv.org/pdf/1510.04207).

After pullback to \(X\), equality of the central obstruction permits the required finite central lift to \(\mathrm{SL}_r\), or to \(\mathrm{GL}_r\) after pairing with the reference flat determinant. Properness of the zero-Chern Hitchin map on \(X\) then includes every point of (6), including reducible and multiple spectral limits. The exact factorization and descending harmonic-datum hypotheses are those in [the near-balanced theorem](near_balanced_orbicurve_spectral_realization.md).

Thus, once the datum belongs to the constrained base and the chosen inertia matches the reference central obstruction, **existence of one integral spectral curve in that base is sufficient**, in every coarse genus. Prescribed local Newton ramification and smoothness of that curve away from the markings are unnecessary.

For coarse genus zero, put
\[
 \Delta_r=-2r+\sum_x(r-\gamma_r(x)).
 \tag{8}
\]
If \(\Delta_r\ge1\), a section of the determinant coefficient line can have a simple zero away from \(D\); the polynomial \(\lambda^r+a_r\) is Eisenstein there and hence integral. If \(\Delta_r=0\), a nonzero determinant section has divisor supported on \(D\), with logarithmic vanishing orders exactly \(\gamma_r(x)\). In a rational trivialization of \(A\), its valuations away from \(D\) are multiples of \(r\). Hence
\[
 \gcd\bigl(r,\{\gamma_r(x):x\in D\}\bigr)=1
 \tag{9}
\]
implies that \(\lambda^r+a_r\) is irreducible over \(\mathbb C(C)\): a rational function on \(\mathbb P^1\) is a \(d\)-th power exactly when its divisor is divisible by \(d\), since constants have all roots, and the binomial irreducibility criterion applies over a field containing all roots of unity. Condition (9) is sufficient, not necessary for the full constrained base to contain an integral curve.

The arithmetic use of (8) and (9), together with the determinant-zero bypass and the remaining composed-pencil case, is treated separately in the genus-zero analysis. No existence theorem for an arbitrary surface representation follows merely from the local companion construction.
