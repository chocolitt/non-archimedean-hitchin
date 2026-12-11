# An arbitrary-rank orbicurve criterion and its missing local input

Date: 2026-09-05.

This extends the mechanism of [the rank-two DM-curve audit](rank_two_dm_curve_spectral_realization.md). It gives a sufficient condition for arbitrary rank, including a balanced-inertia subcase in every residue characteristic. It does not prove that an arbitrary building differential satisfies the condition.

**Subsequent developments.** The
[actual clean-support theorem](clean_harmonic_norm_microsupport_arbitrary_spectra.md)
now supplies the finite arithmetic microsupport hypothesis used in
Section 6 for arbitrary spectral cycles. The
[nonzero-cluster bound](nonzero_spectral_cluster_inertia_bound.md)
also handles a partial nonzero fiber and proves the full local bound
for rank four with involution multiplicities (3,1). Separately,
[balancing inertia while retaining the central obstruction](balancing_orbifold_inertia_preserving_central_lift.md)
and the [odd-rank orbicurve Hitchin construction](odd_rank_orbicurve_hitchin_section.md)
show why realization need not retain the original inertia type. These
existence results do not prove all inequalities for that original type.

The subsequent [near-balanced theorem](near_balanced_orbicurve_spectral_realization.md)
now proves the full factorization result in coarse genus at least two:
changing one character adds only a determinant condition, which the
actual arithmetic norm theorem supplies. The [genus-one extension](genus_one_orbicurve_spectral_realization.md)
covers elliptic coarse curves in every rank as well. Finally the
[weighted-companion construction](weighted_companion_parabolic_realization.md)
realizes all allowed local coefficient tuples explicitly and removes
the generic Newton assumptions whenever the global constrained base
contains an integral spectral curve.

## 1. The two different local bounds

Let \(\mathcal C\) be an effective compact complex orbicurve, with coarse curve \(C\). At a marked point write the uniformizing chart as \(w=z^m\). If an invariant holomorphic \(k\)-differential upstairs is written downstairs as
\[
 a_k=b_k(w)(dw/w)^k,
\]
then
\[
 \operatorname{ord}_w b_k\geq \left\lceil k/m\right\rceil.
 \tag{1}
\]
Indeed, upstairs this expression is \(m^k b_k(z^m)z^{-k}(dz)^k\). This proves (1) directly, including when \(k>m\). Equivalently, its ordinary pole order downstairs is at most \(k-\lceil k/m\rceil\).

Now fix an actual orbifold vector-bundle inertia representation. List the dimensions of its nonzero character eigenspaces as \(m_1,\ldots,m_s\). These are the block sizes of the parabolic flag; repeated eigenvalues give blocks of size greater than one. Sort them decreasingly as \(n_1\geq\cdots\geq n_s\), and let
\[
 \mu_t=\#\{j:n_j\geq t\},\qquad
 \gamma_k=\min\left\{h:\sum_{t=1}^{h}\mu_t\geq k\right\}.
 \tag{2}
\]
Holomorphic orbifold Higgs bundles correspond to strongly parabolic Higgs bundles. Their logarithmic coefficients satisfy the stronger bound
\[
 \boxed{\operatorname{ord}_w b_k\geq\gamma_k.}
 \tag{3}
\]
The resulting base is
\[
 \mathcal B_P=\prod_{k=1}^r
 H^0\!\left(C,K_C^k\left(\sum_{x\in D}(k-\gamma_k(x))x\right)\right).
 \tag{4}
\]
For trace-free fields omit the \(k=1\) factor. These statements and the generic normalized-spectral correspondence are in [Su–Wang–Wen, Definition 3.2, Theorem 3.4, and Theorem 4.12](https://arxiv.org/pdf/1906.04475).

Here is an elementary proof of (3). Choose a basis adapted to the parabolic flag and write the logarithmic Higgs matrix as \(B(w)\). Modulo \(w\), its only possibly nonzero entries strictly move from one flag block to a later block. The \(k\)-th characteristic coefficient is a sum of principal minors. In one such minor let \(\delta_j\) be the number of selected basis elements in block \(j\). In a permutation term, call an edge bad if it fails to move strictly to a later block. Its matrix entry is divisible by \(w\). Cutting the permutation cycles at all bad edges leaves strictly increasing chains, each containing at most one element of any given block. Consequently the number of bad edges is at least \(\max_j\delta_j\). Since
\[
 \sum_j\delta_j=k,\qquad 0\leq\delta_j\leq m_j,
\]
the smallest possible value of this maximum is
\[
 \min\{h:\sum_j\min(h,m_j)\geq k\}=\gamma_k.
\]
Every determinant term is therefore divisible by \(w^{\gamma_k}\).

This argument also explains why merely preserving the flag is insufficient: the residue must strictly lower the filtration. Some wording in the cited paper's Claim 3.5 abbreviates this point; its Definition 4.1 states the required strict condition.

## 2. Balanced inertia is a positive case

Include zero multiplicities and index them by all \(m\) characters of the cyclic inertia group. Call the representation balanced if each multiplicity is either \(\lfloor r/m\rfloor\) or \(\lceil r/m\rceil\). This notion is unchanged by multiplying the inertia lift by a scalar character or by applying a Galois automorphism to the roots of unity.

Write \(r=qm+s\), with \(0\leq s<m\). For balanced multiplicities the conjugate partition consists of \(q\) entries equal to \(m\), followed, if \(s>0\), by the entry \(s\). Therefore
\[
 \gamma_k=\lceil k/m\rceil,\qquad 1\leq k\leq r.
 \tag{5}
\]
Thus **orbifold invariance alone puts every building differential in the correct parabolic base when the inertia is balanced**. No smoothness, reducedness, or irreducibility of the prescribed spectral curve is used in this observation.

For comparison, let \(r=4\), \(m=2\), and let the inertia eigenmultiplicities be \((3,1)\). Then \(\mu=(2,1,1)\) and
\[
 (\gamma_1,\gamma_2,\gamma_3,\gamma_4)=(1,1,2,3).
\]
An invariant holomorphic quartic differential on the uniformizing disk can be a nonzero constant times \((dz)^4\); it has \(\operatorname{ord}_w b_4=2\). Such a differential violates (3), which requires order at least three. This is a countertest to deducing (3) solely from invariance. It is not an example arising from the specified inertia acting on an actual harmonic building map.

The existing [balanced dyadic inertia note](balanced_orbicurve_inertia.tex) establishes balance for a specific smooth full spectral curve situation using the actual norm sheaf and its equivariance. Its hypotheses do not automatically cover singular or multiple spectral curves, other coefficient fields, or arbitrary projective inertia.

## 3. A sufficient global criterion

Let \(r\geq2\), let \(X\) be smooth projective, and suppose a semisimple \(\mathrm{SL}_r(K)\)-representation has projectivization factoring through
\[
 f:X\longrightarrow\mathcal C,\qquad
 \psi:\pi_1^{\mathrm{orb}}(\mathcal C)\longrightarrow\mathrm{PGL}_r(K),
 \tag{6}
\]
where \(K\) has characteristic zero and finite residue field. Assume that the coarse genus is at least two. Use the usual building differential on \(\mathcal C\), whose pullback is the trace-free spectral datum on \(X\).

Choose a complex embedding of the finitely generated coefficient field needed to describe (6) and the original representation on generators. It supplies a reference complex projective orbifold bundle \(P_0\), whose pullback has an actual \(\mathrm{SL}_r\)-lift. Choose a genuine topological orbifold \(\mathrm U(r)\)-lift \(V_0\) of \(P_0\), and retain its exact inertia characters and coarse determinant.

**Criterion.** If the building coefficients on \(\mathcal C\) satisfy (3) for these inertia multiplicities, then the given spectral datum on \(X\) is realized by a semisimple complex \(\mathrm{SL}_r\)-local system. In particular, this holds when every inertia representation is balanced.

The following details verify the construction and its scope.

### Existence and topological role of \(V_0\)

An effective orbicurve has \(H^3(\mathcal C,\mathbb Z)=0\): in the coarse-space Leray spectral sequence, the only nonzero positive low-degree local group-cohomology sheaf is a degree-two skyscraper sheaf. Local cyclic \(\mathrm{PU}(r)\)-representations lift to \(\mathrm U(r)\), by rescaling a lift of a generator to make its \(m\)-th power one. The gerbe of their local lifts has class in
\[
 H^2(\mathcal C,C^\infty(\mathrm U(1)))
 =H^3(\mathcal C,\mathbb Z)=0.
\]
Here the smooth exponential sequence and invariant partitions of unity justify the equality. Thus this is a lift by genuine orbifold vector bundles.

Such bundles of fixed rank are classified by their exact local inertia representations and determinant line. One can see the relevant assertion by removing small disks around the marked points and comparing clutching maps on their boundary circles: after matching determinants, the remaining maps take values in \(\mathrm{SU}(r)\), whose fundamental group is zero. The fixed local inertia representations identify the bundles on the orbifold disks. Consequently preserving the exact inertia data and coarse determinant preserves the orbifold topological vector bundle, and hence its projectivization. A scalar shift of the chosen weights is not to be discarded while making this comparison.

### Generic spectra with fixed determinant and the actual weights

For a generic point \(a\) of the trace-free subspace of (4), its spectral curve is integral, and normalization gives a smooth connected curve
\[
 \widetilde\pi:\widetilde\Sigma_a\longrightarrow C.
\]
Over a marked point its ramification degrees are the parts \(\mu_t\). The generic spectral curve itself need not be smooth. Parabolic BNR sends a line bundle \(M\) on this normalization to \(\widetilde\pi_*M\) with the prescribed flag block sizes and a strongly parabolic Higgs field. It works with any number of marked points by the same local construction at each point.

For completeness, the generic locus is nonempty in coarse genus at least two. Local Newton nondegeneracy imposes open conditions on the leading allowed coefficients. Each relevant \(K_C^k\)-twisted line bundle, for \(k\geq2\), is globally generated. Thus its leading coefficient at any one marked point can be prescribed; simultaneous surjectivity of evaluation at all markings is unnecessary, since finitely many nonempty open conditions intersect in the affine base.

The local open conditions are nonempty even with trace zero. Start with
\(\prod_t(\lambda^{\mu_t}-c_tw)\), with nonzero constants distinct among factors of the same degree. If there are no degree-one factors, its trace is already zero. If there are at least two, choose their constants to sum to zero while remaining nonzero and pairwise distinct. If there is exactly one, say \(\lambda-c_0w\), add \(c_0w\lambda^{d-1}\) to a factor of degree \(d>1\). This cancels the trace, and the added monomial lies strictly above that factor's Newton edge. These choices retain the required Newton nondegeneracy.

Here is a precise argument for the remaining generic properties. Put \(A=K_C(D)\) and compactify \(\operatorname{Tot}(A)\) to the corresponding projective-line bundle. The projective linear system generated by the trace-free spectral equations
\(\lambda^r+a_2\lambda^{r-2}+\cdots+a_r\)
has base points exactly at the zero cotangent values above \(D\). Indeed the leading term is nonzero at infinity and at nonzero cotangent values, while the \(a_r\)-system is globally generated off \(D\). At each point of \(D\), all its sections vanish at \(\lambda=0\), since \(\gamma_r\geq1\); this remains true when \(\gamma_r=r\). Bertini therefore gives a dense open set of these divisors smooth away from these base points. Intersect with the affine chart where the leading coefficient is one. Integrality is a nonempty open condition in this proper family: an example is \(\lambda^r+a_r\) with \(a_r\) having a simple zero away from \(D\), since the polynomial is Eisenstein at that zero. Intersect these dense open sets with the local Newton conditions.

If \(L\) is the required coarse determinant, choose \(M\) to solve
\[
 \operatorname{Nm}_{\widetilde\pi}(M)
   =L\otimes\det(\widetilde\pi_*\mathcal O_{\widetilde\Sigma_a})^{-1}.
 \tag{7}
\]
The norm is surjective: first obtain the required degree with a divisor supported at one point upstairs, then use an \(r\)-th root in \(\operatorname{Pic}^0(C)\), since
\(\operatorname{Nm}(\widetilde\pi^*T)=T^r\).
Equation (7) is the usual determinant-of-pushforward identity, so it fixes the determinant exactly.

Equip the flags with the retained rational weights, including repeated-weight block dimensions. The resulting Higgs bundle is stable for these weights: an irreducible characteristic polynomial has no nonzero proper invariant subspace over \(\mathbb C(C)\). This avoids using a generic-weight moduli theorem at the possibly nongeneric weights supplied by finite inertia.

Parabolic nonabelian Hodge theory gives a flat projective connection on this stable projective Higgs bundle. For a primary arbitrary-rank formulation use [Biquard–García-Prada–Mundet, Remark 2.6, Theorem 7.8, and Table 1](https://arxiv.org/pdf/1510.04207). Their weights are decreasing and their monodromy convention is \(\exp(2\pi i\alpha)\). To translate our usual increasing weights \(w_j\), use \(\alpha=-\operatorname{diag}(w_j)\), modulo scalars for \(\mathrm{PGL}_r\), and the corresponding flag order. Thus the monodromy agrees with the reference orbifold convention; it is not inadvertently inverted while keeping its weights fixed.

All eigenvalue differences of \(\operatorname{ad}\alpha\) lie strictly between \(-1\) and \(1\). Hence the only integral such differences are zero, and the generalized graded residue in that theorem is precisely the residue in the equal-weight blocks. Strong parabolicity makes it zero, also when some weights repeat. Therefore \(s=Y=0\), \(\beta=0\), and the local monodromy is the prescribed finite-order elliptic element. Their Proposition 7.7 gives \(L_\beta=G\) and \(S(0,\mathbf C)=R(\mathbf C)\), where \(\mathbf C\) is the collection of prescribed conjugacy classes. Thus the assertion fixes the full monodromy conjugacy class, not merely a projection to a proper Levi subgroup. Theorem 7.8 permits these possibly nongeneric weights. The connection consequently extends as an orbifold flat projective connection. Work with \(\mathrm{PGL}_r\) here; no assertion that the chosen \(\mathrm U(r)\)-lift has parabolic degree zero is needed.

### Pullback, linear lift, and the nongeneric limit

The projectivization has the same orbifold topological bundle as \(P_0\). After pullback to \(X\), transport the reference topological \(\mathrm{SL}_r\)-lift. The flat connection lifts through the finite central covering
\(\mathrm{SL}_r\to\mathrm{PGL}_r\), since its differential is an isomorphism. Its harmonic metric and Higgs differential also lift and pull back. This gives a semisimple complex local system with spectral datum \(f^*a\).

Finally approximate the prescribed point of (4) by generic points. Properness of the ordinary zero-Chern \(\mathrm{SL}_r\)-Hitchin map on projective \(X\) makes its image closed. It therefore contains the prescribed limit. The limiting spectrum may be singular, reducible, or nonreduced. This uses properness on \(X\), and requires no extra assertion about properness of an orbifold stable moduli space at nongeneric weights.

## 4. The \(\mathrm{GL}_r\) variation

The reference projective bundle on \(X\) need not admit an \(\mathrm{SL}_r\)-lift if the original representation is only \(\mathrm{GL}_r\): its flat determinant can have nontrivial torsion topological class. Retain the reference flat determinant line and use the finite central covering
\[
 \mathrm{GL}_r\longrightarrow\mathrm{PGL}_r\times\mathbb G_m,
 \qquad g\longmapsto([g],\det g),
\]
whose kernel is \(\mu_r\). The reference vector bundle supplies a topological lift of the new projective bundle together with this determinant line. The pair of flat connections lifts because the differential is an isomorphism.

The resulting trace-free Higgs datum is the required one. Adjust the scalar Higgs one-form by tensoring with a topologically trivial rank-one harmonic bundle: every holomorphic one-form occurs on the Higgs line \((\mathcal O_X,\eta)\), and division by \(r\) is allowed over \(\mathbb C\). This recovers the full prescribed \(\mathrm{GL}_r\) spectral datum.

## 5. The exact unresolved local statement

For arbitrary unbalanced inertia, the remaining local statement is:

> Given the actual finite-order projective inertia action and its equivariant harmonic building map on the uniformizing disk, do its characteristic coefficients satisfy \(\operatorname{ord}_w b_k\geq\gamma_k\) for the characteristic-zero inertia multiplicities?

This remains a question about retaining the original inertia. It is no longer required to settle the above factorization subcase, by the near-balanced replacement linked above. Orbifold invariance proves only (1). Knowing the support and its cyclic symmetry, without comparing it to the actual representation, does not supply (3). Reduction modulo the residue prime also cannot silently identify characteristic-zero eigenspaces when that prime divides the inertia order.

No general theorem establishing this original-inertia inequality has been verified here. Nor does the local invariant-polynomial example in Section 2 refute it for actual building maps. The subsequent genus-one theorem and weighted-companion criterion supply the indicated additional global analysis beyond the original genus-at-least-two proof.

## 6. A local freeness lemma beyond smooth spectra

There is a useful partial result toward the missing local statement. It does not require the individual spectral germs to be smooth.

**Lemma.** Let a finite group \(H\) act on a real analytic manifold \(M\), fixing \(m\), and let \(F\) be an \(H\)-equivariant ordinary constructible \(k\)-sheaf. Suppose \(F_m=0\) and
\[
 \operatorname{SS}(F)\cap S_m^*M=\{p_1,\ldots,p_N\}.
\]
Then \(F\) has a canonical decomposition, as a sheaf germ at \(m\), into summands \(F_i\) indexed by these microlocal points, and \(H\) permutes the summands. If \(F\) is constant with value \(V\) on a connected \(H\)-invariant lower collar arbitrarily close to \(m\), and \(H\) acts freely on \(\{p_i\}\), then \(V\) is a free \(k[H]\)-module.

**Proof.** The Sato triangle and the zero-stalk hypothesis give
\[
 \operatorname{End}_{\mathrm{germ},m}(F)
 \simeq
 \bigoplus_i H^0\mu\operatorname{hom}(F,F)_{p_i}.
 \tag{8}
\]
This is compatible with composition. The finite-fiber argument proving (8) is spelled out in the first lemma of [the actual harmonic/Milnor comparison note](actual_harmonic_milnor_local_comparison.tex); smoothness and simplicity are not hypotheses of that lemma.

In the right-hand side choose the identity at \(p_i\) and zero at the other points. The resulting elements of the left-hand side are canonical orthogonal idempotents whose sum is the identity. Represent their finite set of relations on a common sufficiently small neighborhood. They split the ordinary sheaf \(F\): a degree-zero derived morphism between ordinary sheaves is an ordinary sheaf morphism, so the summands are its image sheaves. Naturality of microlocalization makes the decomposition equivariant as a germ. Shrinking once more realizes all the finitely many equivariance identities.

Restrict to a lower collar inside this neighborhood. This gives
\[
 V=\bigoplus_i V_i,\qquad hV_i=V_{hi}.
\]
For a free orbit and a chosen representative \(i\), the map
\[
 k[H]\otimes_k V_i\longrightarrow\bigoplus_{h\in H}V_{hi},
 \qquad h\otimes v\longmapsto hv
\]
is an isomorphism of \(k[H]\)-modules. Summing over the orbits proves the assertion. No reduction-character semisimplicity or uniqueness of rank-one microlocal trivializations is used.

**Norm-filtration consequence.** Let \(A\) be a complete DVR with residue field \(k\), and let \(U^m=1\) act on an \(A\)-lattice \(L\) in a finite-dimensional \(K\)-space. Suppose an equivariant continuous norm family has, in every central phase window, an actual ordinary quotient sheaf with zero central stalk, a finite central cosphere fiber, and free \(H=\langle U\rangle\)-action on that fiber. The lower collar can be placed inside any sufficiently small neighborhood: first choose a smaller phase interval and then use continuity of the norms to make its endpoint levels constant collars.

The lemma makes every successive quotient of the central norm filtration of \(L/\varpi L\) a free \(k[H]\)-module. These quotients are projective, so the filtration splits and \(L/\varpi L\simeq k[H]^q\). Lift a group-ring basis to \(L\) and translate it by \(H\). The resulting map \(A[H]^q\to L\) reduces to an isomorphism and is consequently an isomorphism of \(A\)-modules and of \(A[H]\)-modules. Hence
\[
 L_K\simeq K[H]^q.
 \tag{9}
\]
This works in every residue characteristic, including primes dividing \(m\).

In a cyclic orbifold chart, the action on a cotangent value is
\((z,\lambda)\mapsto(\zeta_m z,\zeta_m^{-1}\lambda)\).
Every nonzero cotangent value at \(z=0\) has trivial stabilizer. Thus if the actual phase residues have exactly the finite spectral covectors and the spectral fiber has no zero cotangent value, (9) applies even to singular or multiple spectral germs. In the rank-four example of Section 2, \(\operatorname{ord}_w b_4=2\) means that the uniformizing quartic coefficient is nonzero at the origin. Under these explicit norm-sheaf hypotheses, (9) forces inertia multiplicities \((2,2)\), excluding \((3,1)\).

The qualification about the actual cosphere fiber matters: finiteness
does not follow from an abstract invariant characteristic polynomial.
The subsequent [harmonic norm theorem](clean_harmonic_norm_microsupport_arbitrary_spectra.md)
does establish it for the actual arithmetic norm sheaf, without a
singularity or multiplicity restriction. The actual zero-cotangent
cluster is still allowed. The stronger
[partial-cluster theorem](nonzero_spectral_cluster_inertia_bound.md)
extracts a regular representation summand from the nonzero cluster.
General inequalities (3) for the original inertia type, involving
successive orders in the zero cluster, remain unresolved here.
