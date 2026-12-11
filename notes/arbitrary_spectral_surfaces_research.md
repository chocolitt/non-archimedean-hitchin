# Beyond normal spectral surfaces

Research memorandum, 4 September 2026.

**Focused update, 6 September 2026.** The isolated whole
multiplicity-one quintic cone is now excluded from clean complex
rank-one microlocal support by the
[torus-weight argument](quintic_cone_exclusion.md), which includes
non-CM canonical symbols. Fixed-front transfer excludes its specified
arithmetic model for sufficiently large residue primes. The
unrestricted all-prime objective below remains unproved.

The objective is the following: for a smooth projective complex surface
\(X\), a p-adic local system \(V\) of rank \(r\), and its building spectral
datum \(a_V\), construct a polystable complex Higgs bundle with vanishing
rational Chern classes and Hitchin datum \(a_V\). Throughout, the datum
includes the multiplicities of the irreducible spectral components. Merely
recovering the reduced support would be a weaker assertion.

This memorandum proves the rank-two assertion without restrictions on
spectral singularities (Section 7), and establishes reductions and
sufficient conditions in higher rank. It does not prove the assertion in
full generality, even with a large-residue-characteristic hypothesis.
In particular, the arithmetic construction of the complex quantization
in Section 5 is a remaining problem.

**Update, 5 September 2026.** The formal-quantization criterion has been
proved for arbitrary spectral cycles, including reducible cycles and
all generic multiplicities. Semistable reduction exchanges Higgs factors
without changing their joint eigenvalues, and the zero-Chern calculation
then produces a polystable realization. Conversely, a harmonic bundle
gives the required formal family. Thus existence of some global coherent
flat formal h-connection with the prescribed central cycle is an
equivalent target for the full question. See
[the arbitrary-cycle proof](dq_semistable_reduction_arbitrary_cycles.md).
This does not yet construct that formal family from the p-adic data.

**Further local calculation, 5 September 2026.** The
[four-monomial cone test](monomial_cone_first_order_quantization.md)
now classifies first-order quantizations of all rank-one Cohen–Macaulay
modules for the isolated cones
\(Y_n=(u^n,u^{n-1}v,uv^{n-1},v^n)\), for \(3\le n\le8\).
Exactly the zero-defect modules lift; the quartic has an explicit
all-orders lift, while degrees 5 through 8 have none. This excludes
those whole reduced multiplicity-one cone germs from complex-local-system
spectra, in the specified symplectic model. Establishing their absence
on the arithmetic side remains a concrete comparison problem; the
calculation is not an arithmetic counterexample or a general
singularity classification.

**Gluing improvement, 5 September 2026.**
[Codimension-two extension](codimension_two_quantization_gluing.md) now
shows that local clean complex quantizations glue uniquely once their
full object on the complement is fixed. In the locally irreducible
rank-one setting, local pure lattices also glue to a specified complement
lattice. On a projective spectral surface their original symbol is then
CM, and its original Higgs pushforward is already Chern-zero and
polystable. No pointwise defect calculation is needed for this conditional
global route. Constructing and transferring the arithmetic singular
object, and supplying codimension-one data in general, remain open steps.

The independent [shortest-disk calculation](monomial_cone_zero_moment_disk_exclusion.md)
excludes zero-moment disks in the stated integrable one-ended model and
proves nonvanishing of four coordinates at nonzero moment. The resulting
[winding restriction](quintic_short_disk_symmetry_and_coefficients.md)
reduces a prospective quintic coefficient to two loop labels; its signed
count and the comparison to the CE model remain to be established.

## 1. Normalization gives a useful spectral module

First suppose the reduced spectral surface \(Y\subset T^*X\) is integral
and generically has multiplicity one. Let
\[
 \nu:N\longrightarrow Y,\qquad
 f_N=\pi\nu:N\longrightarrow X
\]
be its normalization and its finite projection. If \(A\) is a rank-one
reflexive sheaf on \(N\), then
\[
 E=(f_N)_*A
\]
is a vector bundle. Indeed, normal surfaces are Cohen--Macaulay, and their
reflexive sheaves are maximal Cohen--Macaulay. A system of parameters from
the smooth base remains a system of parameters under a finite morphism;
the resulting finite module over each regular local ring of \(X\) is free.

The tautological covector gives \(E\) a Higgs field \(\theta\). Its generic
spectral module is one-dimensional over \(K(Y)\). Consequently it has no
nonzero proper Higgs-invariant subspace over \(K(X)\), and \((E,\theta)\)
is stable for every polarization. It has the prescribed spectral cycle.
The remaining requirements are its Chern classes.

Thus, for existence of a realization, it is permissible to use
\(\nu_*A\) as the spectral sheaf. There is no obligation to reconstruct
the conductor gluing of a previously specified sheaf on \(Y\).

This does not reduce the problem to the normal embedded case: the map
\(N\to T^*X\) need not be an immersion. For example,
\[
 (t,z)\longmapsto(x,z;\xi,\eta)=(t^2,z;t^3,0)
\]
normalizes the cusp cylinder \(\xi^2=x^3,\eta=0\). Its differential
drops rank along \(t=0\), although \(N\) is smooth.

## 2. The Chern-class calculation on a resolution

Choose a projective resolution \(\mu:Z\to N\), an isomorphism over
\(N_{\mathrm{reg}}\), and a line bundle \(B\) on \(Z\) restricting to
\(A\) there. Put
\[
 f=f_N\mu:Z\longrightarrow X,\qquad
 g:Z\longrightarrow T^*X.
\]
Define rational cohomology classes
\[
 b=c_1(B)-\frac12(K_Z-f^*K_X),\qquad
 \Delta_g=p_1(TZ)-f^*p_1(TX),
\]
where \(p_1(TW)=c_1(TW)^2-2c_2(TW)\) for a complex surface \(W\).
Finally, define the nonnegative integer
\[
 \epsilon(A,B)=
 \operatorname{length}(A/\mu_*B)
 +\operatorname{length}(R^1\mu_*B).
\]
The inclusion \(\mu_*B\subset A\) follows from reflexivity; both
sheaves in the length formula are supported on the finite singular
locus of \(N\).

Grothendieck--Riemann--Roch gives
\[
 \boxed{\quad c_1(E)=f_*b,\qquad
 \int_X\operatorname{ch}_2(E)
 =\frac12\int_Z b^2-\frac1{24}\int_Z\Delta_g+\epsilon(A,B).
 \quad}                                                    \tag{1}
\]
For completeness, on a surface
\[
 \operatorname{td}(TW)=e^{-K_W/2}\left(1-\frac{p_1(TW)}{24}\right).
\]
Substitution into GRR gives
\[
 \operatorname{ch}(Rf_*B)
 =f_*\left(1+b+\frac12b^2-\frac{\Delta_g}{24}\right).
\]
The equality
\([E]-[Rf_*B]=[(f_N)_*(A/\mu_*B)]+[(f_N)_*R^1\mu_*B]\)
adds precisely \(\epsilon(A,B)\) in degree four, proving (1).

Therefore this particular construction realizes the complex spectral
datum if and only if
\[
 \boxed{\quad f_*b=0,\qquad
 -\frac12\int_Zb^2+\frac1{24}\int_Z\Delta_g
       -\epsilon(A,B)=0.\quad}                              \tag{2}
\]
The first equality is in \(H^2(X,\mathbf Q)\). Under it the second
expression is \(\int_Xc_2(E)\). Stability and non-abelian Hodge theory
then supply a complex local system.

In the normal embedded argument the half-Chern condition away from
finitely many points made \(b\) exceptional. The expression in (2)
then separated into the local numbers \(d_y\). In the present situation
\(b\) can have divisorial contributions, and the failure of immersion
can also be supported on curves. A list of numbers at isolated singular
points of \(N\) is no longer the complete calculation.

Equation (2) is a criterion for a sheaf obtained by this normalization
construction. It is not asserted that every possible complex realization
must arise from a rank-one reflexive sheaf on the normalization.

## 3. What the failure of immersion contributes

The holomorphic symplectic form defines a complex
\[
 TZ\xrightarrow{dg}g^*T(T^*X)\xrightarrow{(dg)^*\omega}\Omega_Z^1.
                                                               \tag{3}
\]
The composite vanishes because \(g\) is Lagrangian. Its first map is
injective as a sheaf map, since it is injective generically. Write
\(\mathcal H^1\) and \(\mathcal H^2\) for the middle and last cohomology
sheaves of (3). They are supported on the failure-of-immersion locus.
The cotangent-bundle tangent sequence yields
\[
 [TZ]+[\Omega_Z^1]-[g^*T(T^*X)]
       =[\mathcal H^2]-[\mathcal H^1].
\]
Its degree-two Chern character is zero; its degree-four Chern character
is \(\Delta_g\). Consequently
\[
 \int_Z\Delta_g=\chi(Z,\mathcal H^2)-\chi(Z,\mathcal H^1).       \tag{4}
\]

Two local models show why this term should not be discarded.

* For a uniform ordinary cusp along a smooth divisor \(D\) on a smooth
  normalization, with no further exceptional points,
  \(\mathcal H^1\simeq i_*N_{D/Z}^{\otimes2}\) and
  \(\mathcal H^2\simeq i_*N_{D/Z}^{-1}\). Thus its contribution to
  (4) is \(-3D^2\). At \(b=0\), its contribution to \(c_2\) is
  \(-D^2/8\). The assertion about the line bundles includes the uniform
  cusp hypothesis; a varying singularity type can add point corrections.
* For the open Whitney umbrella
  \[
   (u,v)\mapsto(a,b,c,d)=(u,v^2,uv,\tfrac23v^3),\qquad
   \omega=da\wedge dd+db\wedge dc,
  \]
  the normalization is smooth and the map is finite of degree two over
  \((a,b)\). Direct calculation gives
  \(\mathcal H^1=0\) and \(\mathcal H^2=\mathbf C_0\).
  Hence this isolated critical point contributes \(+1\) to (4).
  When these local terms occur in a compact global calculation with
  \(b=0\), its contribution to the second term of (2) is \(+1/24\).

These are geometric examples, not assertions that the germs arise from
p-adic local systems on projective surfaces. In particular, neither
example is a counterexample to the desired theorem. The umbrella
calculation is a contribution to a global formula, not a definition of
the former normal-singularity invariant \(d_y\) for a nonnormal germ.

## 4. A genuine extension to immersed normalizations

**Proposition.** Suppose the normalization \(N\) of an integral spectral
surface is smooth, its map \(g:N\to T^*X\) is an immersion, and there
is a line bundle \(B\) on \(N\) such that
\[
 c_1(B)=\frac12(K_N-f_N^*K_X)\quad\text{in }H^2(N,\mathbf Q).
                                                               \tag{5}
\]
Then its spectral datum is realized by a complex local system on \(X\).

Indeed, (3) is exact, so \(\Delta_g=0\). In (1) take \(Z=N\),
\(b=0\), and \(\epsilon=0\). The resulting stable Higgs bundle
\((f_N)_*B\) has vanishing rational Chern classes, as required. Self-intersections of
the image cause no change to this proof.

If each normalization component has finite étale projection to \(X\),
the conclusion is unconditional: take \(B=\mathcal O_N\). Equivalently,
the tautological covector becomes a closed holomorphic one-form on
\(N\); its Higgs line bundle can be pushed forward along the étale
map. Direct sums, with repetitions, realize arbitrary multiplicities
of such components.

More generally, direct sums extend the proposition whenever its
hypotheses hold separately on every component. They do not establish
that the p-adic representation itself decomposes according to its
spectral components, or that its arithmetic coefficient has rank one
on a component of larger multiplicity.

## 5. A sufficient quantization statement

There is another way to eliminate all the terms of (2) simultaneously.
Here is a precise version for an integral spectral cycle of multiplicity
one, without normality or a smooth-normalization assumption.

**Proposition.** Set \(R=\mathbf C[[\hbar]]\), and let \(X_R\) be the
constant projective surface over \(R\). Suppose \(\mathcal F\) is a
coherent \(\mathcal O_{X_R}\)-module, flat over \(R\), with an integrable
relative \(\hbar\)-connection
\[
 \nabla(fs)=f\nabla(s)+\hbar\,df\otimes s.
\]
Suppose that the generic Higgs module of \(\mathcal F/\hbar\mathcal F\),
over \(K(X)\), is one-dimensional over the function field of the
prescribed integral spectral surface \(Y\). Then \(Y\) is the spectral
surface of a complex local system on \(X\).

Here a formal analytic construction must first give such a coherent
family by formal GAGA, with a compatible connection. A module only
after inverting \(\hbar\), or only locally on a contactification, is
not the hypothesis.

**Proof.** The generic fiber of \(\mathcal F\) carries an ordinary
integrable connection, after dividing by \(\hbar\); hence it is locally
free. Flatness over \(R\) then shows that \(\mathcal F\) is torsionfree
on the regular three-dimensional scheme \(X_R\). Replace it by its
total-space reflexive hull \(\mathcal G=\mathcal F^{**}\). To extend
the connection, restrict a section of \(\mathcal G\) to the open set
where \(\mathcal F=\mathcal G\), apply the connection there, and extend
its image by Hartogs in the reflexive sheaf
\(\mathcal G\otimes\Omega^1_{X_R/R}\). This construction is valid
even though a connection is not \(\mathcal O\)-linear. The Leibniz
and integrability identities extend as well.

The sheaf \(\mathcal G\) is \(R\)-flat, and \(E_0=\mathcal G/\hbar\mathcal
G\) satisfies Serre's condition \(S_1\), by the depth lemma. It has
full support and is generically free, so it is torsionfree on \(X\).
At the generic point of the central fiber the original module was
already free over a discrete valuation ring. Thus its generic Higgs
module is unchanged. In particular \(E_0\) is a stable Higgs sheaf.

The flat generic fiber has vanishing de Rham Chern classes. Chern
specialization in the constant smooth projective family gives
\(c_1(E_0)=0\) in rational cohomology and \(\int_Xc_2(E_0)=0\).
Indeed, the coherent family is perfect on the regular total space.
Its relative de Rham Chern classes lie in the torsion-free module
\(H_{\mathrm{dR}}^*(X/\mathbf C)\otimes_{\mathbf C}R\). Their
vanishing after inverting \(\hbar\) implies their vanishing before
specialization. On the complex special fiber, the de Rham comparison
then gives the stated rational Chern-class vanishing.

Let \(E=E_0^{**}\) on the surface. It is a vector bundle, its Higgs
field extends, and stability is unchanged. If
\(q=\operatorname{length}(E/E_0)\), then
\[
 c_1(E)=0,\qquad \int_Xc_2(E)=-q.
\]
The Higgs Bogomolov inequality for the stable bundle \(E\) gives
\(\int_Xc_2(E)\ge0\). Hence \(q=0\). Thus \(E_0=E\) is already a
stable vector bundle with vanishing Chern classes, and non-abelian
Hodge theory proves the assertion. \(\square\)

The proposition removes an initial local-freeness or Cohen--Macaulay
hypothesis on the classical fiber. Integral generic support is used in
this short proof to obtain stability. The
[5 September semistable-reduction argument](dq_semistable_reduction_arbitrary_cycles.md)
removes that restriction: for any coherent h-flat formal h-connection,
there is a polystable zero-Chern Higgs bundle with the same generic
central spectral cycle. The paired exact sequences in that argument
verify preservation of joint eigenvalues and all multiplicities.

A concrete sufficient input is a good global holonomic module over the
**untwisted** formal cotangent quantization, with the prescribed spectral
cycle, allowing arbitrary reducibility and multiplicity. Goodness and
compact support supply a global coherent lattice near its support.
The finite-projection equivalence of
[Petit, Propositions 3.16 and 3.18](https://orbilu.uni.lu/bitstream/10993/19310/1/codim3v36arxiv.pdf)
turns that lattice into a coherent formal \(\hbar\)-connection on \(X\).
Its central fiber need not initially be pure or semistable: total-space
reflexivization and semistable reduction repair it while preserving the
generic spectral cycle.
The untwisting is an actual hypothesis, since a module over a half-form
algebroid is not automatically a module over differential operators on
functions. The [companion proof](global_dq_lattice_higgs_bridge.md) gives
the precise algebra, globalization, formal GAGA, and lattice statements.

Existence of a global coherent flat formal \(\hbar\)-connection with the
prescribed central cycle is also **necessary** for complex spectral
realizability: a polystable Chern-zero Higgs realization admits a harmonic
metric and its holomorphic twistor family of \(\lambda\)-connections.
Completion at \(\lambda=0\), followed by formal GAGA, gives the required
formal connection. See the
[precise equivalence](dq_semistable_reduction_arbitrary_cycles.md#9-the-formal-connection-target-is-equivalent-to-complex-realizability).
This existential assertion allows the spectral sheaf to vary; it does
not construct the formal family from the arithmetic data.

## 6. The arithmetic step remains substantial

A multiplicative character \(k^\times\to\mathbf C^\times\) transfers
rank-one local systems on smooth strata. It does not transfer additive
relations between maps in a singular microlocal object. For example,
over \(\mathbf F_5\), the equality \(2+4=1\) is not preserved by the
character taking \(2\) to \(i\). Thus the coefficient change used to
interpret the cubic monodromy condition is not, by itself, a global
complex quantization construction.

For a fixed graded Legendrian link in standard contact three-space,
rank-one sheaf existence is independent of the coefficient field:
Ng--Rutherford--Shende--Sivek--Zaslow identify augmentations with sheaves,
and Leverson characterizes augmentation existence by a graded normal
ruling. This is encouraging for some local transverse models. It does
not preserve chosen boundary monodromies or provide global descent,
and an isolated surface singularity is not generally a transverse
Legendrian-link problem in contact dimension three.

Likewise, a fixed finite-type moduli problem over the integers has the
property that a point in sufficiently large residue characteristic
implies a complex point. A uniform assertion for fixed \(X,r\) needs
uniform control of the entire microlocal diagram, including ordinary
stalk bounds, overlap data, and periods. No such bound or holomorphic
quantization comparison is proved here.

Consequently, a precise next target is to produce the coherent formal
\(\hbar\)-connection of Section 5 from the full arithmetic microlocal
object. Alternatively, the normalization approach must construct
\(A\) and \(B\) satisfying both equations (2), including the curve
contributions. Trivializing a square-root gerbe alone does not establish
either of these statements.

## 7. Rank two can instead be treated through curves

There is an independent positive result which avoids restrictions on the
singularities entirely. For a semisimple rank-two p-adic local system,
the projective building is a tree. In the nonelementary case,
Gromov--Schoen factorization, in the form of
[Delzant, Theorem 3](https://irma.math.unistra.fr/~delzant/KahlerTrees.pdf),
gives a holomorphic map to a compact hyperbolic orbifold curve and a
quadratic differential \(q\) on that curve whose pullback is the
trace-free building datum.

The relevant rank-two parabolic Hitchin map on the curve is surjective
with the fixed determinant and finite inertia types required by the
representation. A generic spectral-curve construction proves dominance:
choose a line bundle on the smooth spectral double cover with the
specified norm, and use the kernel of each nilpotent residue as its
parabolic flag. Irreducibility of the generic spectral cover gives
stability for any prescribed weights. Semistable properness gives all
remaining fibers. When the coarse curve is elliptic and at most one
point has noncentral inertia, \(q\) is already a square on the coarse
curve, so its pullback is realized by a diagonal Higgs bundle.

In the remaining cases, for \(\mathrm{SL}_2\) one retains the central \(\mu_2\)-gerbe in the
factorization and performs this construction there. For
\(\mathrm{GL}_2\), a map from \(X\) to that gerbe need not exist;
instead one retains its group-cohomology obstruction class. The
projective complex representation has the same \(\mu_2\)-lifting
obstruction as the p-adic projective representation. After pullback to
\(\pi_1(X)\), its image in \(H^2(\pi_1(X),\mathbf C^\times)\) is zero,
because the original linear representation, after an abstract complex
embedding of a field of definition, trivializes that obstruction.
Thus the new projective representation has a complex linear lift.
Tensoring its Higgs bundle by a Higgs line adjusts its trace to the
prescribed one without changing its trace-free quadratic differential.

Bounded projective actions have zero trace-free datum. Elementary
unbounded actions reduce to monomial representations, for which a
multiplicative character whose logarithmic absolute value is the
p-adic valuation gives the complex realization directly.

This proves rank-two spectral-cycle realization for every residue
characteristic, with no normality assumption. The detailed argument,
including the central extension, degree, parabolic, and low-genus
checks, is in [the rank-two note](rank_two_arbitrary_spectral.md).
An independent [orbifold and lifting audit](rank_two_dm_curve_spectral_realization.md)
gives a formulation using genuine orbifold vector bundles and topological
lifts on X. The stronger
[fixed-topological-type proposition](pgl2_spectral_realization_with_topological_type.md)
retains the entire projective bundle; its elliptic one-cone case requires
the fixed-type construction rather than the diagonal shortcut above.

## 8. Arbitrary dimension with monodromy of type A1

The rank-two input also proves realization when every almost-simple
factor of the identity component of algebraic monodromy has type A1.
The representation may have arbitrary dimension and the group may be
disconnected. The [complete proof](a1_monodromy_arbitrary_spectral_realization.md)
retains the fixed component cover and the topological lifting data.
It constructs projective factors on orbit-stabilizer covers and induces
them to X, treats the virtually-torus quotient on its compact reference
bundle, and lifts the resulting flat connection through a finite group
cover. On the component cover, weights of the original representation
recover all joint eigenforms with multiplicities. This proves the full
spectral-cycle statement without a restriction on singularities or primes.
It does not imply that the arithmetic spectral sheaf is retained or that
its individual local corrections vanish.

## 9. Arbitrary-rank orbicurve factorizations

The [combined compact-orbicurve theorem](orbicurve_factorization_spectral_realization.md)
proves realization in every rank and residue characteristic when the
projective representation factors holomorphically through a compact
effective orbicurve, allowing a smooth projective modification of the
source. Finite-equivariant harmonic-map existence and common-apartment
spectral uniqueness verify descent of the actual trace-free datum.
No spectral singularity or multiplicity restriction is imposed.

The key replacement is to retain only the central lifting obstruction,
using balanced or one-transfer near-balanced inertia. The latter changes
only the determinant's required order. The
[actual arithmetic norm theorem](clean_harmonic_norm_microsupport_arbitrary_spectra.md)
and its [regular-summand consequence](nonzero_spectral_cluster_inertia_bound.md)
force exactly this extra vanishing. There is no need to prove all the
stronger inequalities for the original inertia.

The [weighted-companion construction](weighted_companion_parabolic_realization.md)
gives explicit strongly parabolic matrices for every allowed coefficient
tuple. They glue to a global Higgs bundle, and integral generic spectrum
gives stability with any prescribed weights and coarse determinant.
Consequently the constrained base needs only to contain one integral
spectral curve; prescribed generic Newton ramification is unnecessary.
This yields the [genus-zero degree and pencil reductions](genus_zero_near_balanced_spectral_realization.md).
Odd ranks also have a direct [orbifold Hitchin construction](odd_rank_orbicurve_hitchin_section.md)
in every coarse genus.

The former remaining genus-zero case, a pencil with an even number
of integral factors of even degree, is resolved by
[pairwise spectral gluing](even_degree_pencil_spectral_gluing.md).
Its invariant kernel, twisted by the integral power K^(d/2), has
trivial determinant and strictly negative degree on either possible
proper invariant saturation. All hyperbolic cases are therefore
covered. For Euclidean orbicurves, diagonal harmonic Higgs bundles
on an elliptic cover descend using genuine permutation linearizations
in every rank; no determinant-one restriction is needed for the
requested GL realization. Spherical targets give zero trace-free datum.

The [rank-one differential argument](rank_one_building_differential_orbicurve_factorization.md)
supplies such an actual orbicurve factorization for unbounded dense
PGL_r monodromy when all trace-free spectral one-forms pairwise
wedge to zero. It uses Simpson's integral-leaf theorem, followed by
triviality of bounded normal subgroups of the adjoint simple image.
An arbitrary surface differential can have complex rank two, so
this is not a factorization theorem in the unrestricted case.
The full surface objective remains unproved.

## Sources and companion calculations

* [Geometry, conductor, and differential-complex calculations](arbitrary_spectral_geometry_reduction.md).
* [Microlocal field transfer and its limitations](arbitrary_spectral_microlocal_obstructions.md).
* [Hitchin-image results and the obstruction to normal approximation](arbitrary_spectral_hitchin_image.md).
* [The first-order holomorphic quantization criterion](first_order_holomorphic_quantization_criterion.md).
* [The complete rank-two argument, including GL2 descent](rank_two_arbitrary_spectral.md).
* [Global DQ lattices and the reflexive-hull repair](global_dq_lattice_higgs_bridge.md).
* Song--Sun, [On the image of Hitchin morphism for algebraic surfaces](https://arxiv.org/abs/2107.01679), Theorem 4.3: unrestricted Higgs realization, without the zero-Chern requirement.
* Simpson, [Higgs bundles and local systems](https://www.numdam.org/item/PMIHES_1992__75__5_0/): non-abelian Hodge theory and the Higgs Bogomolov inequality.
* Ng--Rutherford--Shende--Sivek--Zaslow, [Augmentations are sheaves](https://arxiv.org/abs/1502.04939), Theorem 7.1.
* Leverson, [Augmentations and rulings of Legendrian links](https://arxiv.org/abs/1510.06071), Theorem 1.1.
