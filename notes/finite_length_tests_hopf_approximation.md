# Finite translation-length tests and normalized Hopf differentials

5 September 2026. This refines [the global boundary note](global_spectral_boundary_horizontalization_audit.md) and [the finite-coordinate arithmetic approximation note](rigidity_integrality_spectral_realization.md). It does not produce an accuracy-independent exceptional-prime bound.

## 1. A uniform finite-accuracy theorem in rank two

Fix a compact Riemann surface C of genus at least two and put G=pi_1(C). Let PLF(G) denote nonzero projective translation-length functions of G-actions on real trees. All actions are allowed; smallness is not imposed.

Two primary-source theorems apply:

* Culler--Morgan, [*Group actions on R-trees*](https://marc-culler.info/static/home/papers/RTrees.pdf), Theorem 4.5, proves that PLF(G) is compact in the projective pointwise topology.
* Daskalopoulos--Dostoglou--Wentworth, [*On the Morgan--Shalen compactification of the SL(2,C) character varieties of surface groups*](https://math.umd.edu/~raw/papers/MorganShalen.pdf), Theorem 3.9, gives a continuous map H_C:PLF(G)->SQ(C), whose value is the normalized harmonic Hopf differential. SQ(C) is the unit sphere of quadratic differentials for the L1 norm. Abelian length functions are included.

A **fixed finite** set F_0 normalizes all length functions. For example, for generators s_1,...,s_n, take all signed words in which each generator occurs at most once, in arbitrary order. Culler--Morgan Proposition 4.1 shows that

    N(ell) = max_{gamma in F_0} ell(gamma)

is positive for every nonzero tree-length function and bounds every other length in terms of word length. The slice K={ell:N(ell)=1} is therefore a compact model for PLF(G) in the ordinary coordinatewise topology.

**Proposition.** For every epsilon>0 there are a finite set F_epsilon containing F_0 and a number delta_epsilon>0 such that, for ell,ell' in K,

    max_{gamma in F_epsilon}|ell(gamma)-ell'(gamma)| < delta_epsilon

implies

    ||H_C([ell])-H_C([ell'])|| < epsilon.

Any fixed norm on quadratic differentials may be used.

**Proof.** The subset of K x K where the Hopf distance is at least epsilon is compact and disjoint from the diagonal. For each of its pairs, some length coordinate differs. Coordinate inequalities with positive thresholds give an open cover. Choose a finite subcover, unite its coordinate lists, and take the minimum threshold. The empty-subset case is immediate.

Thus exact agreement on F_epsilon guarantees epsilon-agreement of the Hopf data. No determination of the whole tree is needed. The proof uses compactness of the domain and continuity; finite-dimensionality of the codomain alone would not suffice.

## 2. An arithmetic consequence

Let X be fixed and smooth projective. Choose the detecting curve i:C->X from Section 1 of the global boundary note: pi_1(C)->pi_1(X) is onto and

    R_2:H^0(X,Sym^2 Omega_X^1)->H^0(C,K_C^2)

is injective. Normalize nonzero quadratic data q on X by ||R_2(q)||=1. Let B_X be the rank-two, trivial-determinant, zero-Chern Hitchin image, and B_X^1 its intersection with this unit sphere. B_X^1 is compact and closed by properness of the Hitchin map. Measure distances using R_2.

**Corollary.** For every epsilon>0 there is a finite set of primes P_epsilon such that, for p outside P_epsilon and every semisimple representation pi_1(X)->SL_2(K), with K a finite extension of Q_p and nonzero building quadratic differential q,

    dist(q/||R_2(q)||, B_X^1) < epsilon.

If B_X^1 is empty, there are no such unbounded representations outside P_epsilon. This special case is separately known for all primes by integrality.

**Proof.** Push the finite list F_epsilon on pi_1(C) to pi_1(X). Include finitely many trace functions generating its affine SL_2 character algebra. The finite-coordinate tropical approximation lemma in the rigidity/integrality note supplies a finite exceptional-prime set uniform for this list.

For a p-adic representation outside that set it gives complex characters rho_j and scales R_j->infinity whose rescaled trace growth matches the target valuation on the selected functions. Taking positive parts converts this to translation-length agreement, with a common normalization. A test in F_0 has nonzero growth, so the characters escape every compact set.

The selected trace generators bound the rescaled positive growth of every other fixed trace, because it is a polynomial in them. Consequently a subsequence has a nonzero Morgan--Shalen boundary length function ell' with the prescribed lengths on the selected list **at the same scale**. One can either take a diagonal limit of all rescaled trace-growth coordinates, or first take a projective Morgan--Shalen limit and use F_0 together with the generator bounds to identify the scale. Its pullback to pi_1(C) has N=1, exactly as the normalized target length function does.

Explicitly, absorb the fixed rank-two length factor into R_j and set a_j(gamma)=R_j^{-1}log(2+|tr rho_j(gamma)|). Every fixed coordinate is bounded above by the polynomial-generator argument and bounded below by zero. Diagonal extraction over the countable group gives a limit a_infinity. The already convergent selected coordinates survive unchanged, so max_{gamma in F_0}a_infinity(gamma)=1. Thus a_infinity is nonzero and its projective Morgan--Shalen limit retains precisely the required normalized representative; no faster hidden scale is introduced.

The proposition gives epsilon-agreement of their normalized Hopf differentials. By the DDW Main Theorem, H_C([ell']) is the limit of the normalized quadratic differentials of rho_j|pi_1(C). Naturality of nonabelian Hodge theory, injectivity of R_2, and closedness of the Hitchin image show that this limit is the restriction of a point of B_X^1. This proves the assertion.

The only arithmetic input is the finite-coordinate lemma already proved in the rigidity/integrality note, using a finite tropical basis and Jonsson's logarithmic-limit theorem. No simultaneous arithmetic lifting of all traces is asserted.

Equivalently, if p_j->infinity and q_j are normalized quadratic data of p_j-adic representations, every accumulation point of q_j belongs to B_X^1.

## 3. Why this does not give exact realization at one uniformly large prime

The proved quantifiers are

    for every epsilon>0, there is P(epsilon),
    such that p>P(epsilon) implies distance(q_p,B_X^1)<epsilon.

They are not

    there is P, such that for all p>P and every epsilon>0,
    distance(q_p,B_X^1)<epsilon.

Compactness does not interchange these quantifiers. The points 1/p in the compact interval [0,1] approach the closed algebraic subset {0} without belonging to it. Algebraicity of the Hitchin cone gives no positive gap between its unit section and its complement. Normalized integral period vectors have unbounded denominators, so discreteness of the original valuation group supplies no such gap either.

Likewise, a continuous function on a compact subspace of a countable product with finite-dimensional target need not factor through finitely many coordinates. The function

    (a_n) in {0,1}^N |-> sum_{n>=1} 3^(-n)a_n

is a direct countertest. It admits uniform finite-coordinate approximations but no exact finite-coordinate formula. This is an abstract countertest, not a counterexample for actual Hopf maps.

This audit proves neither a general exact finite-determination theorem nor its negation for H_C on all tree actions. An exact finite-determination theorem, a uniform integral tropicalization theorem, or an additional arithmetic separation theorem could strengthen the corollary. None follows just from DDW continuity and finite-dimensionality.

## 4. An exact finite case and a higher-rank warning

For **abelian** length functions exact finite determination is elementary. Test an integral basis e_i of H_1(C,Z) and words representing e_i+e_j. If ell(gamma)=|mu(gamma)| for a homomorphism mu:H_1(C,Z)->R, then

    mu(e_i)mu(e_j)
      = (ell(e_i+e_j)^2-ell(e_i)^2-ell(e_j)^2)/2.

These tests recover mu up to a global sign. Its real periods determine a holomorphic one-form alpha uniquely, and alpha^2 is unchanged by that sign. DDW Proposition 3.6 and Theorem 3.7 identify this square with the harmonic Hopf differential, even when an action with abelian length function does not act on a line. The assertion concerns comparison **within the abelian class**; agreement with an arbitrary nonabelian action on this finite list is not shown to force the same Hopf datum.

The compactness argument formally extends to higher rank if one has a compact space of normalized marked Jordan data and a continuous map to the normalized invariant Higgs differentials. The rank-two sources above do not supply that higher-rank map.

There is also an elementary exact finite statement for diagonal apartment actions in any fixed rank. Write their translation characters as mu_1,...,mu_r in Hom(H_1(C,Z),R). At a homology class v, the full Jordan vector gives the unordered numbers mu_i(v), hence all coefficients of the polynomial product_i(t-mu_i(v)). Each coefficient is a polynomial of degree at most r in the coordinates of v. Evaluating on the finite integral grid {0,...,r}^{2g} recovers these polynomials by interpolation. Unique factorization then recovers the unordered linear forms mu_i, and real-period Hodge theory recovers their holomorphic one-forms and invariant spectral data. This statement is restricted to comparisons between diagonal apartment actions; it does not identify an arbitrary building action from those tests.

Even all **scalar** translation lengths cannot replace full Jordan data in higher rank. Diagonal SL_3 Higgs fields with eigenforms (alpha,alpha,-2alpha) and (-alpha,-alpha,2alpha) have opposite nonzero cubic invariants. Their apartment translation vectors are negatives, so their scalar translation lengths agree on every group element. The vectors in a fixed Weyl chamber can distinguish them. Both diagonal spectra are realized; the example only shows why scalar lengths or energy alone cannot recover the full higher-rank Hitchin datum.

Independent check: the auxiliary agent verified the Culler--Morgan and DDW hypotheses, the finite normalization, and the same-scale diagonal extraction in Sections 1--2. In particular the corollary does not require small tree actions, and its exceptional-prime set remains accuracy-dependent.
