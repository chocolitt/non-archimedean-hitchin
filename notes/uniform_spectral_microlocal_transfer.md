# Uniformity of characteristic transfer for fixed X and rank

Research memorandum, 4 September 2026. The conclusions here concern the
finite-type argument, not a proof of the arbitrary spectral realization
theorem. The separate sufficient DQ-to-Higgs theorem is proved in
[global_dq_lattice_higgs_bridge.md](global_dq_lattice_higgs_bridge.md).

## 1. What algebraic boundedness does give

Fix a smooth projective complex variety X and a rank r. The spectral data
belong to a finite-dimensional algebraic Hitchin parameter space. The
universal incidence support is an algebraic family in \(T^*X\) over the
appropriate spectral-data locus. Its fibers are finite over X and hence
compact. Alternatively one can work in a projective compactification of
\(T^*X\), keeping the infinity divisor as a marked subset.

Regarding all these spaces as real semialgebraic sets, Hardt triviality gives
a finite partition of the parameter space with topologically trivial
fibers, compatibly with any fixed finite list of semialgebraic subsets.
One may include the singular loci and then refine by finite stratifications.
Thus there really are finitely many relevant stratified topological models
of the compact supports; noncompactness of the affine Hitchin base itself
does not invalidate this conclusion. See [Hardt, *Semi-Algebraic
Local-Triviality in Semi-Algebraic Mappings*](https://www.jstor.org/stable/2374240);
the compatible-family statement is recalled explicitly in
[Koike, Theorem 1.4](https://citeseerx.ist.psu.edu/document?doi=4b64b331c3f8f0fec78a0a30ac4e73df79c65479&repid=rep1&type=pdf).

This controls ordinary finite constructible-sheaf diagrams **on those
stratified topological supports**, once dimensions and degrees are bounded.
It does not yet identify their microlocal categories. A support in a
symplectic manifold carries more data than its topology: local symplectic
polarizations, singular extension categories, the twisting of those
categories, and their restriction and descent functors. A Hardt
homeomorphism is not a contact transformation and does not supply the
microlocal sheaf-quantization kernel of a contact transformation.

Even ambient topology of a Legendrian link and its front does not by itself
recover its category of sheaves admitting extension through the ambient
space. Legendrian contact geometry is precisely information such
categories can detect. This observation concerns the extension category;
it should not be confused with the locally constant microlocal stack along
a smooth Legendrian itself.

**A concrete limitation, 5 September 2026.** The
[cross-ratio example](singular_spectral_contact_cross_ratio_obstruction.md)
now proves that a finite contact-isotopy stratification is impossible in
general. On one fixed projective surface, the rank-four diagonal spectra
with forms 0, alpha, 2 alpha, and t alpha have infinitely many local
contact types along a zero of alpha, even for t in a compact interval.
The reduced four-plane tangent cross-ratio is t/(2(t-1)); it survives
normalization and a common ambient primitive. This refutes that geometric
route to finite models, not the existence of finite categorical models
by another method.

**A finite-test improvement, 5 September 2026.** Once a finite ambient
Whitney triangulation is fixed, the microsupport exclusions are indeed
given by finitely many integral perfect tests: take one microstalk on
each connected component of the smooth conormal Legendrian. The
exceptional-prime bound can be chosen uniformly over all closed isotropic
support conditions inside that fixed conormal set. See
[the finite-test proof](finite_microsupport_tests_for_fixed_triangulation.md).
This avoids requiring a contact isotopy within that fixed diagram model.
It still does not produce uniformly bounded ambient models and descent
data for the varying periodic spectral fronts.

## 2. A sufficient uniform finite-model theorem

The following package would suffice. Suppose that, for all spectral data
under consideration, there are finitely many models with these properties:

1. Each model is a finite diagram of finite complexes and maps, with
   relations over \(\mathbf Z[1/N]\). It describes actual global objects,
   including restrictions to overlaps, descent cocycles, and the required
   twisting, rather than only objects on individual neighborhoods.
2. All complexes in objects of interest can be represented in a common
   finite degree interval with term dimensions bounded by B.
3. The prescribed generic microranks, boundary conditions, and all
   microsupport exclusions are expressed by finitely many polynomial and
   rank conditions in this model. In particular, the required microlocal
   Morse complexes and their continuation maps are among the finite data.
4. The identifications with the desired categories work over every
   coefficient field of characteristic prime to N, with the same integer
   diagrams and normalizations.

Then there is a finite set P, depending only on these models and B, such
that the existence of the desired object over \(\overline{\mathbf F}_p\)
for \(p\notin P\) implies its existence over \(\mathbf C\). Indeed, choose
bases, impose the relations and rank conditions by equations and minors,
and take the finite union over possible dimension vectors and models.
This produces a finite-type solution scheme over \(\mathbf Z[1/N]\).
If its characteristic-zero fiber were empty, some nonzero integer would
annihilate its coordinate rings on a finite affine cover; only finitely
many primes could have nonempty fibers. This is the elementary argument
in [the preceding memorandum](arbitrary_spectral_microlocal_obstructions.md).

If this package were uniform in fixed X and r, then the resulting prime
bound would also be uniform in X and r. Thus the finite-type strategy is a
valid target. The missing point is the four-part finite-model theorem, not
the arithmetic specialization argument at its end.

## 3. Why a bound on generic microranks is not yet the required bound

A different, pointwise alternative is available when the actual finite
diagram lifts over a mixed-characteristic DVR. The
[mixed-characteristic lifting criterion](mixed_characteristic_diagram_lifting_criterion.md)
shows that a vertexwise free lift preserves all pure integral microstalk
tests, without excluding any prime. Vanishing diagram self-Ext in degree
two is a sufficient condition. This avoids a uniform bad-prime estimate,
but still requires an actual lift in a verified finite model, together
with any prescribed descent and normalization. Honest p-adic lattices
realizing the residue subspaces do not by themselves constitute that
fixed-rank lift; the Fano example already obstructs one over Z/4.

For ordinary sheaf representatives on a real base M, adding
\(k_M^{\oplus n}\) changes no microstalk at a nonzero covector, but makes
ordinary stalk dimensions unbounded. Hence a bound on microranks alone
cannot be substituted for an ordinary-stalk bound in a matrix argument.
Microlocal localization removes such invisible summands categorically; it
does not, without an additional construction, select uniformly bounded
representatives of all localized objects and all their gluing maps.

There are useful additional normalizations. For a fixed front, a vanishing
condition below the front removes constant summands. A fixed Maslov
potential controls degrees. In particular,
[Shende--Treumann--Zaslow, Proposition 5.20](https://arxiv.org/pdf/1402.0490)
proves finite type of fixed-microrank moduli for a front with a binary
Maslov potential. These are substantive hypotheses in a boundedness
theorem; they should not be omitted when changing the class of fronts.

In the arithmetic construction there is a favorable local bound: a quotient
cut from one period of a rank-r lattice is an ordinary subsheaf of a
constant r-dimensional residue vector space. This gives the local stalk
bound needed for transfer on a **fixed** finite front. To use it uniformly,
one must additionally control the number and type of the local charts and
the transition data, or construct a compact microlocal model that retains
the bound without using such a global front.

## 4. Periodic contactifications are not automatically an algebraic family

There is a concrete reason not to apply Hardt directly to the arithmetic
periodic fronts. Take the square elliptic curve
\(E=\mathbf C/(\mathbf Z+i\mathbf Z)\), or the fixed projective surface
\(X=E\times E'\). The holomorphic forms \(\alpha_n=n\,dz\), for integers
n, have integral real periods. Their spectral graphs are smooth and all
isomorphic to X. A periodic primitive front is
\[
 t=n\,\operatorname{Re}z\pmod {\mathbf Z}
 \quad\text{in }X\times(\mathbf R/\mathbf Z).
\]
Its winding in the fixed product grows with n. These data already arise
from rank-one p-adic characters with valuation homomorphism n times an
integral cohomology class. Fixed rank and fixed topology of the spectral
support therefore do not bound this winding.

Integrality of the real periods selects a discrete unbounded subset of the
continuous Hitchin parameter space. The resulting collection of periodic
fronts is not automatically the restriction of one finite semialgebraic
family to which Hardt can be applied with all the prescribed polarization
and period data. Similarly, passing to the real height cover introduces
infinitely many translates of the front.

This example is **not** a counterexample to uniform transfer. These
particular fronts can be related by explicit translations of the circle
coordinate. It identifies a step that has to be supplied: account for such
translations and their coefficient/descent action uniformly, or formulate
the transfer directly for a compact stack on Y whose integral description
has already incorporated the periods. Merely knowing finitely many
topological types of Y does not perform that step.

The [relative-height audit](local_contact_height_uniformity_audit.md)
adds a local obstruction independent of large global winding. In the
nodal smoothing xi^2=z^2-t, the Liouville period around a vanishing
loop is -pi*i*t. Consequently no one neighborhood of the total central
point carries real-height primitives for all nearby fibers. A model
with cuts, translations, and descent remains possible. The same note
gives a positive boundedness statement when an actual finite integral
diagram of GKS kernels has been supplied; endpoint compactness alone
does not bound the continuation shifts.

## 5. What a complex microlocal object would still have to supply

There is a well-established symbol/index comparison in the appropriate
quantized categories. [Bressler--Nest--Tsygan, *Riemann--Roch theorems via
deformation quantization I*](https://arxiv.org/pdf/math/9904121)
proves the microlocal Riemann--Roch comparison for good D-modules; its
introductory formula 1.2.2 involves the degree-\(2\dim X\) part of the
Chern character of an **actual associated symbol complex**, multiplied
by the Todd class. Its fuller formulation uses periodic cyclic Chern
characters. It is not a procedure that turns an arbitrary finite-field
microline or a Lagrangian cycle into such a symbol.

For our purpose the simpler sufficient package is now concrete:

* a global **good** coherent module over the **untwisted** cotangent WKB/DQ
  algebra;
* compact support finite over X, with the desired generic multiplicities.

The finite-projection theorem, formal GAGA, total-space reflexive hull, and
semistable reduction in the
[5 September arbitrary-cycle extension](dq_semistable_reduction_arbitrary_cycles.md)
then produce a polystable zero-Chern Higgs bundle with the same Hitchin
point. No initial purity or semistability condition on the good lattice,
and no generic irreducibility or multiplicity-one condition, is required.
Thus the Chern-class step follows from the right global quantization; it
need not remain an independent local-index computation.

The unproved bridge is from the transferred object to that precise
quantization. The complex microlocal Riemann--Hilbert theorem has stated
complex/equivariant hypotheses, and its canonical W-algebroid is
half-form-twisted. A real microsheaf is not automatically its input. Nor is
a twisted Laurent object automatically a global good module over the
untwisted algebra. The semistability issue for reducible and multiple
spectra is now resolved by the cited lattice-modification argument; the
construction, comparison, and untwisting of the global complex object
remain to be established.
