# A global boundary criterion, and the mixed-characteristic obstruction

Audit date: 2026-09-05. This supplements
`rigidity_integrality_spectral_realization.md` and
`arbitrary_spectral_hitchin_image.md`. It does not prove the unrestricted
all-rank, all-prime realization statement.

The useful new conclusion is precise in rank two: **membership of the marked
tree-length function in the complex Morgan--Shalen boundary is sufficient for
spectral realization on every smooth projective complex variety.** The analytic
comparison required for this assertion is already a theorem on curves. One
carefully chosen curve detects the whole relevant Hitchin base on the original
variety.

## 1. One curve detects the finite-dimensional Hitchin base

Let X be smooth projective and let r be fixed. There exists a smooth connected
complete-intersection curve i:C -> X, of genus at least two, such that

    pi_1(C) -> pi_1(X) is surjective,

and each restriction map

    R_k : H^0(X, Sym^k Omega_X^1) -> H^0(C, K_C^k),  1 <= k <= r,

is injective. For dim X=1, take C=X when its genus is at least two; the small-genus
cases can be handled directly. The construction below concerns dim X>=2.

Here is a proof that avoids assuming injectivity for an arbitrary ample curve.
A nonzero symmetric tensor s has some evaluation s_x(v,...,v) nonzero. Since each
space of sections is finite-dimensional, finitely many such evaluation
functionals jointly detect every section, in every degree k<=r. The supporting
points can be chosen distinct: at each stage a nonzero remaining section is
nonzero on an open set, so previously used points can be avoided.

Choose sufficiently high-degree ample hypersurfaces through all these points,
with independent prescribed differentials whose common kernel at each point is
the prescribed line C v in T_x X. Jet separation and Bertini give a smooth
complete intersection with those tangent lines, and one can arrange all the
successive intersections to be smooth. Restriction to this curve detects the
chosen evaluations, proving injectivity. The Lefschetz theorem gives the stated
surjectivity on fundamental groups. Increasing the degrees makes its genus at
least two.

In particular, coordinatewise convergence after weighted rescaling in the
Hitchin base can be checked on this one curve: the inverse of R_k on its image
is a continuous linear map between finite-dimensional vector spaces. No
surjectivity of a Hitchin map on X is used here.

## 2. The rank-two analytic implication is established

Let rho:pi_1(X)->SL_2(K) be a reductive representation over a non-Archimedean
local field of characteristic zero, with nonzero tree-length function ell_rho.
Write q_rho in H^0(X,Sym^2 Omega_X^1) for its quadratic spectral datum, using a
fixed compatible normalization of the Hopf and Hitchin differentials.

Suppose there is a sequence of complex reductive representations rho_j of
pi_1(X) and positive numbers epsilon_j tending to zero such that their marked
length functions, multiplied by epsilon_j, converge pointwise on **every**
group element to ell_rho. Equivalently, suppose
[ell_rho] is a point of the complex Morgan--Shalen boundary for this group.
Then q_rho belongs to the image of the rank-two, trivial-determinant,
zero-Chern Dolbeault Hitchin map of X.

Proof. Choose C as in Section 1 for r=2. The restricted representations have the
same nonzero limiting marked length function, pulled back along the surjection
pi_1(C)->pi_1(X). The Daskalopoulos--Dostoglou--Wentworth compactification theorem
on C says that the corresponding normalized Hopf/Hitchin quadratic
differentials converge to that of the limiting tree action. This applies to
abelian as well as nonabelian limiting length functions.

The quadratic differentials in question are R_2(q_j) and R_2(q_rho).
For complex local systems this is naturality of nonabelian Hodge theory under
holomorphic pullback. For the building map, restriction of a pluriharmonic map
to a holomorphic curve is harmonic; equivariance and convexity of energy make
it an energy minimizer for the restricted action. Thus the same pullback
identity holds on the non-Archimedean side.

For any norm on H^0(C,K_C^2), DDW therefore gives

    R_2(q_j) / ||R_2(q_j)|| -> R_2(q_rho) / ||R_2(q_rho)||.

The denominator on the right is nonzero by injectivity. The continuous inverse
of R_2 on its image gives the corresponding convergence on X. Each positively
rescaled q_j remains in the Dolbeault Hitchin image: multiply its Higgs field
by the positive square root of the scaling factor. This image is closed by
properness of the Hitchin map and is a cone. Consequently it contains q_rho.

Primary source: Daskalopoulos--Dostoglou--Wentworth,
[*On the Morgan--Shalen compactification of the SL(2,C) character varieties of
surface groups*](https://math.umd.edu/~raw/papers/MorganShalen.pdf),
Duke Math. J. 101 (2000), Main Theorem and Section 4. Their earlier
[*Character varieties and harmonic maps to R-trees*](https://arxiv.org/pdf/math/9810033)
constructs the relevant harmonic-map limits from compact Riemannian manifolds.
The proof above uses the curve theorem, so it does not posit a new
higher-dimensional compactification theorem.

This is a sufficient criterion, not the assertion that every p-adic marked
length function is such a boundary point. In higher rank, Section 1 likewise
reduces a suitable marked-building-data-to-Hitchin-data comparison to curves,
provided one has a sequence of representations of pi_1(X), not merely
representations of pi_1(C).

## 3. An exact algebraic formulation of the remaining rank-two boundary problem

Let B=C[M_B(X,SL_2)] be the reduced affine character algebra and let t_gamma in B
be the trace function of gamma. Define a *horizontal semivaluation* to mean a
semivaluation

    w:B -> R union {+infinity}

which is trivial on C^*, multiplicative, and satisfies
w(f+g)>=min(w(f),w(g)); as usual w(0)=+infinity. Equivalently, exp(-w) is a
point of the Berkovich analytification of this complex variety over the
trivially valued field C. The word "horizontal" here only specifies this
triviality on constants; it is not an extra geometric theorem.

For a nonzero marked length function ell, the following are equivalent:

1. [ell] belongs to the complex Morgan--Shalen boundary.
2. There is a horizontal semivaluation w with

       2 max{0,-w(t_gamma)} = c ell(gamma)  for every gamma,

   for one constant c>0, with the usual convention at t_gamma=0.

The factor 2 is the conventional SL_2 tree normalization; changing conventions
only changes c. In particular, to apply Section 2 to rho it is enough to
construct w with the same trace-growth data as v_K after truncating at zero.
It is neither necessary nor possible in general to identify w with v_K on
all rational constants.

For (2)=> (1), apply Jonsson's openness theorem to the hybrid analytification
of Spec B. For each j choose an Archimedean point at a hybrid parameter
0<epsilon_j<1/j whose seminorm evaluations approximate those of exp(-w) on
the first j trace functions. Such points exist because the map from the
hybrid space to [0,1] is open at its non-Archimedean fiber. The group is
countable, so a diagonal construction gives complex characters x_j with

    epsilon_j log(|t_gamma(x_j)|+2)
        -> max{0,-w(t_gamma)}

for every gamma. The right side is nonzero for some gamma, so x_j escapes
compact sets. The displayed limit is exactly Morgan--Shalen convergence.
This includes traces whose seminorm is zero: their truncated growth is zero.

For (1)=> (2), take a sequence and normalization epsilon_j tending to zero
realizing the boundary point. The character algebra is generated by finitely
many trace functions. Their truncated logarithmic growth is bounded, so for
each fixed f in B the numbers |f(x_j)|^{epsilon_j} are bounded above. A
product-compactness argument, or an ultrafilter, yields simultaneous limits
for every f in B. They form a multiplicative non-Archimedean seminorm, trivial
on C^*. The ultrametric inequality follows from

    |f+g|^{epsilon_j} <= 2^{epsilon_j}
                            max(|f|^{epsilon_j},|g|^{epsilon_j}).

The prescribed truncated trace growth survives this limit. There is no
requirement that this subnet argument produce pointwise convergence of every
complex-coefficient regular function along an ordinary sequence; the ordinary
sequence was needed only for the countable set of traces.

Primary input for the forward construction: Jonsson,
[*Degenerations of amoebae and Berkovich spaces*](https://arxiv.org/pdf/1406.1430),
Theorem C. This uses the entire trivially valued analytification, not just one
finite-coordinate tropicalization. Consequently the formulation isolates
exactly the missing simultaneous lifting problem.

## 4. The vertical issue remains even for unbounded points of a smooth curve

The following elementary test strengthens the fixed-coordinate example x=p.
For a fixed prime p consider the smooth rational curve in a torus

    Z : x - p y - 1 = 0.

It has a Q_p-point

    y=p^(-2),    x=1+p^(-1),

with valuation vector (v_p(x),v_p(y))=(-1,-2). This vector is not in the
trivially valued complex tropicalization of Z: in the defining polynomial the
three tropical term weights are -1,-2,0, with a unique minimum.

Equivalently, there cannot be complex points of Z with a common scaling
R_j tending to infinity such that

    log|x_j|/R_j -> 1,    log|y_j|/R_j -> 2.

Indeed x_j=p y_j+1 would force the two exponents to agree. The p-adic
cancellation equation instead uses v_p(p)=1. Thus mixed characteristic can
obstruct a proposed Archimedean degeneration even when both chosen
coordinates are unbounded. Smoothness, irreducibility, and positive dimension
of the parameter space do not remove this problem.

This is a countertest to a general algebraic argument, **not** a counterexample
for projective fundamental groups or their spectral data. Trace-growth
horizontalization may hold in special character varieties for additional
reasons. Passing to a finite extension of Q_p merely rescales the same issue.

## 5. Two rank-two sources that should not be overread

Corlette--Simpson, [*On the classification of rank two representations of
quasiprojective fundamental groups*](https://math.univ-cotedazur.fr/~carlos/preprints/classifR2.pdf),
Theorem 5.13, says that a Zariski-dense unbounded SL_2(K) representation with
quasi-unipotent boundary monodromy factors through a DM-curve when K is a
complete local field with finite residue field. Projective X has no boundary
condition to check. There is no large-p restriction in this statement.
This is a strong geometric alternative to the boundary route. A realization
argument on its DM-curve must still handle the stack/orbifold structure and
the requested linear, rather than merely projective, representation; replacing
the DM-curve silently by its coarse curve is not justified.

**September 5 audit update.** These issues are handled in
[the independent DM-curve realization proof](rank_two_dm_curve_spectral_realization.md),
which verifies the Zariski-dense unbounded step of the existing September 4
[rank-two theorem](rank_two_arbitrary_spectral.md). It retains the reference
projective bundle's topological type through the parabolic spectral construction
and lifts its flat connection after pullback to X. Thus this is no longer a
missing step for rank-two spectral realization. It remains separate from the
stronger boundary-membership question in Sections 2–3.

Chen--He, [*On the non-Archimedean Hitchin map for SL_2(F)*](https://arxiv.org/html/2511.03469v1),
Theorems 1.1--1.3, proves continuity in the non-Archimedean topology, a
Jenkins--Strebel restriction for discretely valued fields, and nonsmallness of
unbounded actions over locally compact fields. These statements do not
construct an Archimedean degeneration. Nonsmallness is also not a contradiction
to membership in the boundary of the **full** complex character variety:
DDW's smallness statement concerns the discrete-faithful locus. No equality
of the two boundaries follows from either paper.

## 6. What is actually left

In rank two, the marked-length boundary strategy now has one explicit missing
algebraic assertion: construct the horizontal semivaluation of Section 3 for
the given p-adic trace-growth function, or construct a different complex
boundary length point with the same Hopf datum. The second option is weaker
and would suffice for spectral realization. The independent DM-curve route
in the September 5 update above already proves the Zariski-dense unbounded
rank-two realization statement without either boundary assertion.

In higher rank, even after an appropriate simultaneous algebraic approximation,
one needs a theorem identifying the limiting invariant Higgs differentials
with the invariant differentials of the prescribed building action. The
single-curve lemma removes the higher-dimensional base from that analytic
issue. It does not make finite collections of trace valuations determine
the whole action, and it does not lift arbitrary curve representations to X.

Properness of the Hitchin map then supplies the final closed-image step.
It supplies neither of the preceding comparison assertions.

Independent check: Sections 1--3 were reviewed by the auxiliary microlocal
comparison agent. The only correction was to specify epsilon_j -> 0 in the
sequence formulation of boundary membership; this is included above.
