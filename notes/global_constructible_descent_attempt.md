# Global descent of the Milnor lattice models

September 2, 2026.

The global gluing step is completed in Sections 65--71 for a smooth
compact holomorphic Lagrangian finite over a smooth projective
complex surface, with integral real Liouville periods. Arbitrary
ramification and singularities of the reduced branch divisor are
allowed. The construction gives an ordinary \(\mathbf F_2[[t]]\)-lattice
with the prescribed Milnor models and normalized microline, and an
ordinary \(\mathbf F_2((t))\)-local system after localization.

For the statement and proof overview, read
[the global construction](global_constructible_gluing.md).
The final steps are the prescribed actual comparison lifts,
the uniform bound for their complete transport histories, and
finite-diagram completion. The detailed
[dependency audit](global_constructible_dependency_audit.md)
checks these interfaces. Section 10 explains the relation to KPS;
this existence proof does not identify its object with a particular
KPS quantization.

Earlier sections retain intermediate approaches and the obstructions
they exposed. Statements there that a step remained unresolved describe
that stage of the argument; the final construction is in Sections
65--71.

<details>
<summary>Progress record before the final uniform estimate</summary>

The comparisons between generating-family charts do not yet give a
construction for an arbitrary smooth finite holomorphic Lagrangian.
The degree-two case is constructed globally in Section 11; products
and suitable smooth pullbacks of constructed examples are treated
in Section 12. Sections 13--17 record further local comparisons,
their action data, and the correction of finite tangencies.
Section 18 treats arbitrary degree and simple ramification over a
compact complex curve.
Sections 19--22 give a transport-compatible filtration, a uniform
positive gap for actual comparison defects, and continuation of
complete branch packets. They also identify the remaining global
compatibility problem more precisely.
Sections 23--27 construct the local complex-value and difference
objects, compare their caps with the actual gain ideals, and descend
the finite packet coefficient diagrams. They distinguish these
results from the still-needed comparison of the global obstruction
with a complete, properly continuing aligned source cycle.
Sections 28--36 prove acyclicity for finite aligned gain bands and
for the full ordinary gain bands between consecutive integers,
and identify the remaining integer-layer cohomology with that of \(Y\).
They also give a bounded-length finiteness theorem for genuine
connector labels, identify the required relative obstruction
comparison, and exhibit a compact example showing why that
comparison needs compatible choices at every order.
For the original arithmetic spectral surface, Section 36 constructs
the first global quotient, identifies it canonically with \(Q\),
and identifies the first integer obstruction with
\(c_1(\omega_{Y/X})\bmod2\). Its vanishing remains unproved by
this direct construction.
Section 37 records why exactifying on a base cover and finite
coefficient operations do not remove this step, and why the
arithmetic hypothesis cannot be discarded in a geometric parity
argument.
Section 38 proves finite-time continuation of genuinely labelled
root paths along the chosen complex-action ray, through arbitrary
ramification. It separates this path theorem from the required
continuation of the full coefficient packets.
Section 39 constructs a local system of proper relative-cohomology
packets in the action parameter, with coherent continuation through
ramification, and isolates the further comparison with the original
gain coefficients.
Section 40 proves that comparison for a full forward collar and
identifies the actual gain maps with packet continuation. Section 41
compares the extracted packets across generating-family ancestors by
stationary excision, retaining the complete reduced input objects.
Section 42 identifies the diagonal homotopy that an integer-order
side neutralization would still have to supply.
Section 43 retains that diagonal in a coherent value-level
composition diagram and shows why spatial packet extraction cannot
be substituted for it. Section 44 gives an explicit completed
endomorphism construction and identifies the additional higher
equations beyond an additive splitting. Section 45 constructs the
adapted complex contactification and its real reduction, while
locating the integer returns in that possible realization route.
Section 46 uses the finite coefficient field to remove a separate
compatibility requirement: ordinary realizations at arbitrarily high
finite orders, even obtained using different angles, already suffice
for an ordinary completed lattice with the fixed local models.
Section 47 uses the enhanced geometric period to eliminate the
\(H^1(Y,k)\) component of the second obstruction. Section 48
constructs a multiplicative one-sided angular quotient and explains
why lifting from it still contains the integer obstruction.
Section 49 constructs an actual relative-cohomology lattice on a
neighborhood of an entire compact smooth branch component, with no
restriction on its ramification indices. Its finite outgoing wall
data come from one-variable Milnor models with literal coordinate
changes.
Section 50 combines that tube construction with the smooth-branch
fibration theorem to construct the global ordinary lattice in arbitrary
degree and with arbitrary ramification indices when the reduced branch
divisor is smooth. Singular and intersecting reduced branch components
remain outside the global construction.
Section 51 gives an explicit incoming-to-outgoing cusp transfer in
actual relative cohomology and describes the nonzero affine periods
around a compact singular ramification cycle. Section 52 proves
proper finite-action flow and bounded-history label finiteness using
an invariant metric on a resolved Galois cover. Those geometric
results still require the cohomological changes of basis and initial
singular packets. Section 53 constructs calibrated almost-complex
rotations with a radial barrier; it records the additional analytic
comparison needed to use them in a direct contact-algebra argument.
Section 54 constructs a global small-action cohomological seed,
retaining the full Milnor spaces at singular branch points.
Section 55 controls actual Picard--Lefschetz switches: a compact
unramified source has a common compact reachable region and a
uniform positive cost for every nontrivial conversion. It also gives
a finite homotopy formula for a supplied faithful carrier complex.
Realizing the complete descent defect in that complex, and continuing
its whole blocks at ramification, remain necessary.
Section 56 removes a separate extension issue: an actual ordinary
full-period lattice already constructed on a punctured base ball
extends uniquely over its center. It does not construct that
punctured lattice or apply directly to its torsion quotients.
Section 57 identifies the relative obstruction of a supplied actual
wall presentation with its labelled meridian defect, including the
normal Thom map to the original gain coefficients. Section 58
constructs whole Milnor lattices on tubes of noncompact smooth
branch strata. Its cusp-annulus calculation shows why those reference
tubes still need corrections before they can be joined to the
singular-point models.
Section 59 constructs the ramified angular Thom map by
Mayer--Vietoris on the complex value plane. It relates the full
separated-block gain layer to the actual aligned packet, and
contracts a defect supplied with compatible side cochains and
all its relative boundary faces. Constructing those cochains
globally remains necessary.
Section 60 realizes the initial small-action seed by a finite
presentation using actual Stokes and branch comparison maps.
Its next sources have uniformly positive genuine action; at
ramification they join distinct complete central blocks. This
supplies an initial wall presentation, while leaving its
subsequent whole-packet propagation and ordinary completion
to be constructed.
Section 61 supplies a common full cochain domain along a compact
positive-action arc on a smooth branch stratum. Section 62 keeps
the prescribed side and spatial-anchor terms and extends actual
current wall coefficients to the closed angular sides. Section 63
realizes a supplied packet primitive by actual projector gauges
and genuine matrix-root walls. These remove local interfaces;
simultaneous surface-wide assembly is still required.
Section 64 strengthens the finite-order compactness argument:
shrinking local-model neighborhoods do not obstruct completion.
Two coefficient reductions determine the limiting microstalk,
and a full-circle germ on one fiber per connected base component
fixes the exact period. Actual finite-order existence remains
the required input.
Sections 65--67 address the spatial compatibility in the current
band. The angular quotient sequence descends from actual labelled
collar maps. One common graph reference supplies the initial side
cochains, and the correction formula preserves that reference at
the next order. Section 68 replaces the insufficient additive
projector update by a multiplicative factorization preserving the
physical walls through a fixed target precision. Section 69 contracts
a finite current packet, retaining the exterior cutoff faces and
the complete branch models. Section 70 isolates the remaining
uniformity requirement for reaching arbitrary finite precision.
Without that restriction on the branch divisor, there is a precise
global correction problem. Its local
automorphism groups have a complete filtration, defined independently
of the centers of the charts. Actual corrections at each order can be
found by finite linear algebra, and a successful compatible sequence
converges to the required sheaf. What remains unproved is that these
linear equations can always be solved for the spectral atlas.

This note records that distinction and a concrete test showing why
the universal property of \(Q\), by itself, does not resolve it.

</details>

## 1. The local objects and the global equation

Let \(X\) be a smooth projective complex surface and
\(\pi:Y\to X\) a smooth embedded holomorphic Lagrangian in \(T^*X\),
finite of degree \(r\). Fix
\[
 f:Y\longrightarrow\mathbf R/\mathbf Z,
 \qquad df=\operatorname{Re}(\lambda|_Y),
 \qquad k=\mathbf F_2,\quad B=k[[t]],\quad K=k((t)).
\]
Here \(\lambda\) is the Liouville one-form of the cotangent bundle.
Write \(N=X_{\mathbf R}\times S^1\).

On a sufficiently small spatial open set \(U_i\), the Milnor
construction gives a periodic \(B\)-lattice sheaf \(F_i\) on
\(U_i\times S^1\). Its localization is a rank-\(r\) \(K\)-local system.
At a regular point of the front its active restriction map has the
form
\[
 \operatorname{diag}(t,1,\ldots,1).
\]
Thus its normalized local Morse group, or microstalk, is \(k\).
These microstalks form the constant rank-one sheaf on the corresponding
part of \(Y\). We denote this operation on sheaves by \(\mu\).

The [chart comparisons](generating_family_chart_comparisons.md)
give actual local isomorphisms \(g_{ij}:F_j\to F_i\), after shrinking
overlaps as necessary. They respect the phase and multiplication by
\(t\). Their defect on a triple overlap is
\[
 c_{ijk}=g_{ij}g_{jk}g_{ik}^{-1}\in\operatorname{Aut}(F_i).
 \tag{1}
\]
The desired global sheaf is obtained precisely when comparisons can
be chosen with \(c_{ijk}=1\). The unique nonzero scalar in \(k\)
normalizes their action on the microstalks; it does not imply that
the ambient automorphisms in (1) are trivial.

## 2. A filtration that survives changes of center

On \(U_i\), let \(\mathscr A_i\) be the sheaf of \(B\)-endomorphisms
of \(F_i\), with sections over \(U\subset U_i\) taken on
\(U\times S^1\). Define the ideal
\[
 \mathscr J_i=\ker\!\left(
 \mathscr A_i\longrightarrow\pi_* \mathcal End_k(\mu F_i)
 \right).
 \tag{2}
\]
It consists of endomorphisms inducing zero on every normalized
microstalk. This definition does not choose an ordering of the phases.
Every comparison carries \(\mathscr J_j\) to \(\mathscr J_i\) by
conjugation.

For a local computation, choose a phase cut away from all values over
a point \(x\). In one period the constant lattices in the gaps form
a chain
\[
 \Lambda^0\supset\Lambda^1\supset\cdots
 \supset\Lambda^q=t\Lambda^0,\qquad q\le r.
 \tag{3}
\]
The zero-stalk uniqueness argument for each central cluster identifies
the stalk \(J=(\mathscr J_i)_x\) with the endomorphisms satisfying
\[
 u\Lambda^{a-1}\subset\Lambda^a\qquad(1\le a\le q).
 \tag{4}
\]
Put \(M=\operatorname{End}_B(\Lambda^0)\). Equation (4) gives
\[
 tM\subset J,\qquad J^q\subset tM,
 \qquad t^nM\subset J^n,\quad J^{rn}\subset t^nM.
 \tag{5}
\]
The uniform estimates \(t^nM\subset\mathscr J_i^n\) and
\(\mathscr J_i^{rn}\subset t^nM\) hold for sheaves on a neighborhood
with a safe phase cut, even when the phase partition changes there.
The exponent \(q\) in the stalkwise bound can increase when a cluster
splits; the uniform sheafwise bound uses \(r\).

It follows that the \(J\)-power topology is the original \(t\)-adic
topology. In particular,
\[
 \operatorname{Aut}(F_i)=1+\mathscr J_i,\qquad
 [1+\mathscr J_i^a,1+\mathscr J_i^b]
 \subset1+\mathscr J_i^{a+b}.
 \tag{6}
\]
The inverse of \(1+u\) is the convergent series
\(1-u+u^2-\cdots\). No division by \(2\) is involved.

The finite constructible \(k\)-sheaves
\[
 \mathcal A_n=\mathscr J_i^n/\mathscr J_i^{n+1}
 \tag{7}
\]
glue globally before the \(F_i\) have been glued. Indeed, different
compositions of comparisons differ by an element of \(1+\mathscr J_i\),
whose conjugation action on (7) is trivial. Thus the ambiguity in the
original comparisons disappears on these associated quotients.

## 3. The correction equations and convergence

For the iterative construction, fix a finite cover with comparisons
defined on its entire double overlaps and finite constructible
presentations of the coefficient sheaves on the intersections.
The convergence statement below concerns successful corrections on
this one fixed presentation.

Suppose corrections have made \(c_{ijk}\) lie in
\(1+\mathscr J_i^n\). Set
\[
 a^{(n)}_{ijk}=(c_{ijk}-1)\bmod\mathscr J_i^{n+1}.
 \tag{8}
\]
Associativity of four transition maps gives
\[
 c_{ijk}c_{ikl}
 =\operatorname{Ad}(g_{ij})(c_{jkl})\,c_{ijl},
\]
so \(\delta a^{(n)}=0\).

Replace \(g_{ij}\) by \((1+b_{ij})g_{ij}\), where
\(b_{ij}\) is an actual section of \(\mathscr J_i^n\).
The new defect modulo \(\mathscr J_i^{n+1}\) is
\[
 a^{(n)}_{ijk}
 +b_{ij}+\operatorname{Ad}(g_{ij})b_{jk}-b_{ik}.
 \tag{9}
\]
Over \(k=\mathbf F_2\), cancelling it is the equation
\[
 \boxed{\delta b^{(n)}=a^{(n)}.}
 \tag{10}
\]
The obstruction represented by (8) is a degree-two class with
coefficients in \(\mathcal A_n\). A nonzero class prevents the next
correction.

For an effective calculation on a fixed finite cover, the unknowns
in (10) must be reductions of actual overlap sections of
\(\mathscr J_i^n\). This can also be enforced by finite linear
algebra. In a safe-cut matrix lattice use the finite sheaf
\[
 \mathscr Q_{i,n}
 =\mathscr J_i^n/t^{n+1}M_i.
 \tag{11}
\]
Its sections are locally constant truncated matrices. Their
coefficientwise polynomial lifts are sections of \(\mathscr J_i^n\):
locally they differ from a lift in that ideal by an element of
\(t^{n+1}M_i\subset\mathscr J_i^{n+1}\).
Consequently the allowable unknowns are the finite-dimensional images
\[
 \Gamma(U_{ij},\mathscr Q_{i,n})
 \longrightarrow\Gamma(U_{ij},\mathcal A_n).
 \tag{12}
\]
This formulation does not assume that constructible sheaves are
acyclic on a contractible overlap. Choose corrections on one
orientation of each edge and define reverse comparisons by inversion.

**Convergence statement.** If these equations have actual solutions
at every order on a fixed finite presentation, the corrected maps
converge to a cocycle, and hence to an ordinary \(B\)-lattice sheaf
\(F\) on \(N\) with
\[
 \mu F=k_Y,\qquad F[1/t]\text{ a rank-}r\ K\text{-local system}.
 \tag{13}
\]
Indeed, the correction at stage \(n\) is congruent to \(1\) modulo
\(t^{\lfloor n/r\rfloor}\), by (5). The limiting matrices and their
inverses exist, preserve the lattices, and have zero triple defect.
Each local model is unchanged up to isomorphism, so its singular
support and microstalk calculation give (13).

The proof of these statements, including constructibility across
changes of center, is in
[the correction note](global_angle_scattering_attempt.md).
Completeness proves convergence of a successful sequence; it does
not prove solvability of (10).

## 4. The particular arithmetic quotient

In the original arithmetic problem one has, in addition, the global
mixed-characteristic lattice \(\mathcal P\) and its quotient
\(Q=\mathcal P/2\mathcal P\). Keep the given global identities
\[
 Q=\mu^r(k_Y),\qquad
 k_Y[1]\longrightarrow\mu Q\longrightarrow k_Y
 \xrightarrow{\alpha}k_Y[2],
 \qquad\alpha=c_1(\omega_{Y/X})\bmod2.
 \tag{14}
\]
They imply
\[
 0\longrightarrow H^1(Y,k)\longrightarrow
 \operatorname{Ext}^1_N(Q,Q)\xrightarrow{e}H^0(Y,k)
 \xrightarrow{\alpha\cdot}H^2(Y,k).
 \tag{15}
\]
The functional \(e\) measures the first derivative of geometric
period. Thus the required first thickening has class \(\beta\)
with \(e(\beta)=1\); its existence is equivalent to \(\alpha=0\).
The next obstruction is the actual Yoneda square
\[
 \beta^2\in\operatorname{Ext}^2_N(Q,Q).
 \tag{16}
\]

For connected \(Y\), (14) also gives \(\operatorname{End}(Q)=k\).
A useful elementary lemma then says that any flat deformation \(E_n\)
of \(Q\) over \(k[t]/t^n\) has only scalar endomorphisms:
\(\operatorname{End}_{k[t]/t^n}(E_n)=k[t]/t^n\).
It follows that, once a compatible formal deformation with \(e=1\)
exists, its period is \(p(t)=t+O(t^2)\). The substitution
\(t_{\rm new}=p(t)\) makes its period exactly \(t_{\rm new}\).
The remaining issue is existence of the deformation, not a further
normalization problem.

These conclusions concern the specified arithmetic \(Q\).
Identifying arbitrary local reductions with it compatibly is
additional data. In particular, one must not identify the first
class in (8) with \(\alpha\) without constructing that comparison.

## 5. Why the formal package alone cannot finish the argument

Here is a compact topological test, distinct from the spectral
cotangent problem. Let \(p:E\to T\) be the oriented circle bundle
of Euler number \(2\) over an elliptic curve. Then
\[
 \pi_1(E)=
 \langle a,b,z\mid z\text{ central},\ [a,b]=z^2\rangle.
 \tag{17}
\]
In derived local systems set \(\mu=Rp_*[1]\), \(G=p^*\), and
let geometric period be \(1-z\). The circle-bundle orientation
gives \(\mu\dashv G\). The central group-algebra resolution for
\(1-z\) gives
\[
 \operatorname{Cone}(1-z:F\to F)\simeq G\mu F.
 \tag{18}
\]
For \(Q=k_E=G(k_T)\), the corresponding two-term triangle has
connecting class \(2[T]\bmod2=0\).

There is a mixed-characteristic rank-one local system \(P\) with
\[
 a=b=1,\qquad z=-1.
 \tag{19}
\]
It satisfies \(P/2P=Q\), \(1-z=2\), and \(\mu_{\mathbf Z_2}P=k_T\).
There is also a normalized first-order characteristic-two deformation,
given by \(z=1+t\) over \(k[t]/t^2\).

Nevertheless it cannot lift to \(k[t]/t^3\). In a rank-one
representation the images of \(a,b\) commute, so (17) requires
\(z^2=1\). Every prospective lift has
\[
 z=1+t+c t^2,\qquad z^2=1+t^2\ne1\pmod{t^3}.
 \tag{20}
\]
Changing the holonomies of \(a,b\) does not change this calculation.
Thus the universal-object identity, the period triangle, an
arithmetic \(P\), and a split first triangle do not imply formal
integrability. The full verification and deformation ring
\(\mathbf Z_2[[x,y,u]]/(u^2-2u)\) are given in
[the deformation-algebra note](global_lattice_descent_algebra.md).

## 6. The geometric assertion still needed

An auxiliary generic angle can exclude a closed network whose
complex action is a positive multiple of \(e^{i\theta}\). It does
not, without an additional construction, identify the defects (8)
with such networks or produce solutions of (10). Even a flow with
no closed orbit can have recurrent trajectories: irrational
straight-line flow on an elliptic curve is an example within the
present compact holomorphic setting.

A completed argument in arbitrary degree would have to construct actual corrections
for the spectral atlas and prove their compatibility, or otherwise
show that a normalized deformation of the specified \(Q\) exists
to every order. No such geometric vanishing argument has been
established here.

This is consistent with the scope of
[Ike–Kuwagaki, Theorem 6.40](https://arxiv.org/html/2307.01561v3#S6.SS9):
their general realization theorem constructs sheaf quantizations
from solutions of a sheaf-theoretic Maurer–Cartan equation. It does
not assert that such a solution exists for the present holomorphic
data. The coefficient and ambient-space distinctions relevant to
using that theorem are recorded in
[the existence audit](global_constructible_existence_audit.md).

## 7. Constructing the generic fiber first

The subsequent [direct local-system analysis](direct_local_system_algebra.md)
separates this fixed-special-fiber deformation problem from constructing
a \(K\)-representation by another method. The obstructions for deforming
the specified \(Q\) should not, without a further comparison, be treated
as obstructions to an arbitrary construction over \(K\).
The useful target is a representation whose harmonic norm has the
prescribed spectral differential and phase; its norm balls would then
recover \(F\). An arbitrary rank-\(r\) local system does not impose that
condition.

The [branch calculation](direct_local_system_branch_analysis.md)
constructs an induced local system on the unramified locus and gives
an actual Airy correction through a simple branch. The
[source audit](direct_local_system_existence_audit.md) distinguishes
the available constructions of such transport from the remaining
global problem with prescribed spectrum.

## 8. Refinement and composition inside an actual Milnor neighborhood

The local compatibility problem has since been resolved in a more
intrinsic form. A regular strip in the complex value plane, parallel
to the chosen angle, has zero relative cohomology with respect to
the far-left real sublevel cap. Mayer--Vietoris therefore splits the
relative cohomology on its two sides. This splitting preserves every
level of the original real filtration. Its projector is defined by
restriction of pairs, rather than a choice of vector-space complement.

These projectors commute with holomorphic changes of coordinates,
the specified excision comparisons, and quadratic stabilization.
Several cuts give a single simultaneous restriction map, independent
of their order. Thus all refinements made inside one actual Milnor
neighborhood give strict comparison cocycles. The proof, including
the compatibility with the original real filtration under
stabilization, is in
[the value-cut construction](intrinsic_value_cut_projectors.md).

The algebra needed for several interacting inputs is also available.
For an acyclic transitive pattern of allowed matrix entries, every
unipotent matrix has a unique ordered factorization into the chosen
root subgroups. Multiplication of two inputs is implemented by
refactoring the middle pair of factors; this operation is associative.
Nested block refinements and changes of a whole block basis respect
the factorization. Both factors must be retained: keeping only the
factor assigned to one side of a cut loses terms needed in a later
composition. See
[the composition and refinement theorem](stokes_composition_and_refinement.md).

This does not yet compare arbitrary different Milnor neighborhoods.
On a chamber where all critical points are distinct, each model can
be split into its rank-one graph pieces, yielding preferred
comparisons. Across a wall, let \(S_i\) and \(S_j\) denote the two
models' actual changes of their preferred graph bases. A comparison
with matrices \(H_-\) and \(H_+\) on the two sides must satisfy
\[
 S_iH_-=H_+S_j.
 \tag{21}
\]
Choosing \(H_-=H_+=I\) does not solve this equation unless
\(S_i=S_j\). The Airy model and the direct sum of its two separated
graph models give an explicit example with
\(S_i=I+E_{12}\) and \(S_j=I\).
An actual common Milnor neighborhood supplies the correction, but
the local factorization theorem does not create that neighborhood
or its comparison data. This distinction is proved in
[the common-ancestor comparison](common_ancestor_refinement_and_stokes_descent.md).

## 9. Passing from finite wall systems to an ordinary sheaf

Recurrence of walls at action tending to infinity is compatible with
an ordinary \(B\)-sheaf. On a fixed local Milnor chart with comparison
space \(V\), normalize one period so that
\[
 tV_B\subset F_s\subset V_B.
\]
Every constant matrix in
\(1+t\operatorname{End}_B(V_B)\) is then an automorphism of the
entire local model, including its ramification strata. A wall with
action \(a e^{i\theta}\) has matrix exponent
\(n=a\cos\theta-h_i+h_j\). Bounded local phase lifts imply that
large action gives arbitrarily high \(t\)-adic order uniformly on
this one chart.

Suppose the finite reductions of a proposed wall construction are
already consistent local systems of torsors for the corresponding
finite matrix groups, including at the branch strata, with compatible
reduction maps. On a simply connected chart, compatible choices in
one fiber extend to compatible trivializations. The inverse limit is
therefore isomorphic to the original local Milnor model as an ordinary
sheaf, not just as an inverse system. A fixed cellular presentation
of the local model justifies this inverse-limit assertion without
interchanging arbitrary stalks and inverse limits. See
[the completion lemma](dense_wall_completion_lemma.md).

The input here is finite-order consistency. Large action alone does
not kill a nontrivial meridian, and completing inconsistent matrices
does not produce a sheaf. Likewise, finitely many low-action walls
must first be shown to give the prescribed local Milnor model.
These are geometric requirements preceding the completion lemma.

## 10. Relation to KPS

The construction produces the quantization directly from relative
cohomology and compatible changes of local models, in the finite
holomorphic surface setting. Its completed gluing argument is in
Sections 65--71.
In [Kuwagaki--Petr--Shende, Sections 7--9](https://arxiv.org/html/2406.08852v3),
the sheaf categories are defined intrinsically, while the comparison
that takes a Lagrangian to such an object uses pseudoholomorphic
quilts and the wrapped Fukaya--sheaf correspondence. Replacing that
existence argument by relative cohomology gives an alternative
construction in this setting. Identifying its object with one
obtained by KPS is a further comparison
statement, not a consequence of having the same local microstalks.

The rotation idea is already present in KPS, Remark 1.8: a holomorphic
Hitchin fiber is unobstructed for a generic complex structure from
the hyperkähler family. In the direct construction, the angle
organizes critical values and the relative-cohomology comparisons.
The alternative concerns how the global object is constructed;
the quantization framework and the rotation principle are shared.
Using the KPS Floer-to-sheaf functor for the final existence step would
remain an application of their construction.

There is already a sheaf-theoretic formulation of the
existence problem. [Ike--Kuwagaki, §§6.8--6.9](https://arxiv.org/html/2307.01561v3)
construct a curved differential graded algebra from sheaf objects;
a bounding cochain is a correction making its differential square
to zero. Their realization theorem turns such a correction into a
quantization. Here the actual finite-order corrections supply the
compatible gluing data directly. Rephrasing the obstruction in that
formalism alone would not supply those corrections.

The use of Stokes walls and Novikov coefficients also has a direct
precedent in [Kuwagaki's construction from exact WKB analysis](https://arxiv.org/abs/2006.14872),
which quantizes spectral curves under hypotheses on their Stokes
curves. Here the local replacements are topological relative
cohomology models over \(\mathbf F_2\), and Sections 65--71
assemble them over the surface, including its singular branch fibers.

## 11. Global gluing in degree two

For a smooth embedded degree-two cover the construction can be
completed, including recurrent walls. The proof is in
[the rank-two construction](rank_two_nonintersecting_wall_construction.md).
Here are the geometric reasons the general compatibility problem
simplifies in this case.

Let \(\iota\) be the deck involution and
\(\eta=\lambda-\iota^*\lambda\). Its zeros are exactly the
ramification divisor \(R\). Near each compact component of \(R\)
it has a global holomorphic primitive \(H\), with
\(\operatorname{div}(H)=3R\). A sufficiently small tube is proper
over a disk under \(H\), so its regular level sets are compact.

Choose \(\cos\theta>0\) so that no nonzero period of \(\lambda\)
lies on \(e^{i\theta}\mathbf R\). The negative gradient flow of
\(\operatorname{Re}(e^{-i\theta}H)\) is defined globally by
\(\eta\). Start it on the three local negative rays from \(R\).
A trajectory of finite total action would converge to \(R\): the
local cubic normal form gives a remaining-length bound proportional
to the cube root of the remaining action. Closing such a trajectory
by its involution image would give a forbidden nonzero period.
The same closing argument excludes two distinct flowouts meeting
each other after projection to \(X\). Thus every bounded-action
wall system is compact and its walls are disjoint away from the
branch divisor.

Transport of the phase-defined rank-one local system along the
detour through \(R\) gives the wall map
\[
 I+t^nE_{ij},\qquad n+h_i-h_j=A\cos\theta>0.
\]
The inequality makes this an automorphism of the full graph
lattice. At the branch, roots \(u^3=3H/4\) and \(z=u^2\) give
the polynomial \(zv-v^3/3\). Different root choices transform
\((z,v)\) to \((\zeta^2z,\zeta v)\), with \(\zeta^3=1\),
and preserve that polynomial exactly. Its relative cohomology
therefore glues around the entire branch component by actual
coordinate changes. Its three changes of thimble basis are the
three initial wall maps.

At each finite order, truncate walls only where their matrices are
already trivial in the relevant constant finite matrix groups.
There are no intersections requiring additional relations. The
branch relations hold in the actual cubic cohomology model.
The resulting finite sheaves and their reduction maps are compatible.
On a fixed small ball, absorb the finite low-action portion into
the graph or cubic model; all remaining matrices have uniformly
positive valuation. Section 9 then supplies an ordinary \(B\)-sheaf
with free rank-two stalks, the specified singular support, and
\(\mu F=k_Y\). Its localization is an ordinary rank-two
\(K\)-local system.

This settles the gluing problem in degree two. It does not supply
the maps needed where walls interact in higher degree. The generic
angle excludes closed positive-action configurations; identifying
and correcting every higher-rank descent defect remains the general
step that is not proved here.

## 12. Products and smooth pullbacks of constructed examples

Suppose periodic Milnor lattice quantizations \(F_i\subset E_i\)
of \(Y_i\subset T^*X_i\) are already given. Use the strict phase
convention
\[
 L_h(s)=t^{\lfloor s-h\rfloor+1}B.
\]
The geometric period map is multiplication by \(t\), and the
increasing-circle holonomy is \(t^{-1}\). Along the kernel circle
of addition \((s_1,s_2)\mapsto s_1+s_2\), the two holonomies
cancel. Consequently \(E_1\boxtimes_K E_2\) descends to a local
system \(E_\Sigma\) on \(X_1\times X_2\times S^1\).

Inside it define
\[
 L_\Sigma(s)=\sum_{u+v=s}L_1(u)\otimes_B L_2(v).
 \tag{22}
\]
This is independent of phase lifts. The floor identity
\[
 \min_{u+v=q}(\lfloor u\rfloor+\lfloor v\rfloor+2)
 =\lfloor q\rfloor+1
\]
shows that (22) has rank \(r_1r_2\), with phase weights equal to
the pairwise sums of the input weights. It defines an ordinary
subsheaf: the trace map from \(R^1a_*(F_1\boxtimes_B F_2)\) into
\(E_\Sigma\), where \(a\) is circle addition, is injective with
these stalks.

For a local residue model \(W_i\subset V_i\), real convolution
has the form
\[
 W_\Sigma=R^1b_!(W_1\boxtimes_k W_2),\qquad
 Rb_!(W_1\boxtimes_k W_2)=W_\Sigma[-1].
\]
Indeed, each pair of filtration weights gives an open bounded
interval on a fiber of real addition \(b\), whose compactly
supported cohomology is concentrated in degree one. The
microsupport estimate therefore applies to the ordinary sheaf
\(W_\Sigma\), without an additional truncation. It gives exactly
the product spectral Lagrangian with primitive \(f_1+f_2\).
Its normalized microstalk is \(k\), including at ramification.

In particular, the crossing of two double-cover branch divisors
is modeled by the genuine phase
\[
 z_1u-u^3/3+z_2v-v^3/3.
\]
The filtered Thom--Sebastiani comparison identifies its Milnor
lattice with (22). Actual transition maps tensor and satisfy
strict cocycles. The two wall operators commute; their common
product includes the mixed tensor term.

The construction is symmetric and associative, and descends over
free quotients with the corresponding coherent action. It also
pulls back along \(g\times\mathrm{id}_{S^1}\) when the
scheme-theoretic spectral fiber product is smooth and its pulled
back covectors embed it in \(T^*X\). The nonzero positive circle
covector makes this pullback noncharacteristic. These hypotheses
do not assert a factorization of every spectral surface.
See [the product construction](tensor_convolution_periodic_lattices.md)
for the full ordinary-sheaf and boundary calculations.

## 13. Actual action labels on local comparisons

The complex argument needed for the angle construction is not
recoverable from a matrix over \(B\) alone. There is a local
refinement retaining it on generating-family comparisons.

Write a Lagrangian chart as \((q(y),\eta(y))\), with primitive
\(h\), and choose a symmetric matrix \(A\) so that
\(r=\eta-Aq\) is a coordinate on the chart. Its adapted phase is
\[
 S_A(x,y)=h(y)+\eta(y)(x-q(y))
                   +\tfrac12(x-q(y))^TA(x-q(y)).
 \tag{23}
\]
Differentiating in \(y\) gives
\((d\eta-A\,dq)^T(x-q(y))\); hence its critical locus is exactly
\(q(y)=x\), including at ramification. For another phase
\(F(q,z)\), the master phase
\[
 K_A=F(q,z)-\tfrac12q^TAq-rq+rx+\tfrac12x^TAx
 \tag{24}
\]
reduces to \(F(x,z)-uv\) by an explicit coordinate change, and
to \(S_A\) plus a nondegenerate quadratic form by the holomorphic
Morse lemma with parameters. These are actual local stable
comparisons, not a replacement of a ramified cover by separate
graph stalks.

Let \(\mathcal U\) be the universal rank-one
\(k[H_1(Y,\mathbf Z)]\)-local system. The endpoint map
\(\rho_A(x,r)=y_A(r)\) pulls it back to the auxiliary phase
space. An explicit endpoint homotopy through (24) identifies
these coefficients across its quadratic comparisons on complete
admissible Milnor domains. In reference frames, transport along
a path from endpoint \(a\) to endpoint \(b\) has action
\[
 P(\gamma)+H_b-H_a,\qquad
 P(\gamma)=\int_\gamma\lambda_Y.
 \tag{25}
\]
The lifted phases obey the same quadratic identities. Thus both
the actual path label and its complex action survive these
comparisons. Specialization is made on finite free cochain
models, by \(T^\gamma\mapsto t^{\operatorname{Re}P(\gamma)}\),
and uses the real-action filtration to select the lattices.
See [the explicit phases](broken_path_generating_family_comparisons.md)
and [their universal coefficients](universal_action_labels_for_local_comparisons.md).

This construction does not yet extend the endpoint maps and
homotopies over all domains connecting different critical
clusters. A chosen algebraic correction matrix does not supply
such a geometric path or such a domain.

## 14. Completing by real action and factoring by complex argument

Put \(\Gamma=P(H_1(Y,\mathbf Z))+\mathbf Z\), so
\(\operatorname{Re}\Gamma\subset\mathbf Z\), and set
\(\Gamma_0=\ker\operatorname{Re}\). The coefficient ring
\[
 R=k[\Gamma_0]((T))
\]
retains all complex labels with only finitely many supported
labels below each real-action bound. It admits specialization
\(e^\gamma\mapsto t^{\operatorname{Re}\gamma}\); no
zero-real-action element \(1-e^\gamma\) is inverted.

At a fixed chart point give the matrix monomial
\(e^\gamma E_{ij}\) action \(Z=\gamma+H_i-H_j\). The complete
algebra \(A\) of positive-real-action monomials splits into
three complete subalgebras according to the sign of
\(\operatorname{Im}(e^{-i\theta}Z)\). Multiplication gives a
unique factorization
\[
 (1+A_-)\times(1+A_0)\times(1+A_+)\xrightarrow{\sim}1+A.
 \tag{26}
\]
Successive leading-weight corrections prove (26) without any
division. On a neighborhood, positivity must hold uniformly
for the matrices to preserve the whole lattice sheaf.

If \(\cos\theta>0\) and
\(\Gamma\cap e^{i\theta}\mathbf R=\{0\}\), there is at most
one aligned label for an ordered pair of sheets. A directed
cycle would sum to a nonzero period on this line, which is
excluded. Thus \(A_0^r=0\), even though the full algebra \(A\)
can contain positive-real-action cycles. The construction is
finite at each cutoff for its supplied inputs, and its full
factorization data compose associatively.

This gives a precise role for the angle in the algebra. It
does not say that an arbitrary gluing defect belongs to the
aligned factor, nor that factoring a nonidentity loop product
makes it the identity. Compatible geometric wall supports and
the intercluster comparisons of Section 13 are still needed.
The proof and the restrictions on block changes of basis are in
[the labelled factorization note](action_labelled_stokes_factorization.md).

## 15. Finite tangencies of a central correction wall

Consider a smooth joint \(J=\{p=q=0\}\), where \(dp,dq\)
are independent, and an outgoing carrier \(M=\{p+q=0\}\).
The outgoing field on \(M\) can be tangent to \(J\); an
everywhere transverse choice need not exist. This tangency does
not obstruct a central correction.

In a compact flow box \((v,\sigma)\) on \(M\), with field
\(\partial_v\), suppose the entry face avoids \(J\) and every
contact with it has finite order. Push forward the mod-two
fundamental chain of
\[
 \{(u,\sigma,v):p(u,\sigma)=0,\ u\le v\le v_+\}
 \longrightarrow M,
 \qquad (u,\sigma,v)\longmapsto(v,\sigma).
\]
Its local multiplicity is
\[
 N(v,\sigma)=\mathbf1_{\{p(v,\sigma)>0\}}
       +\mathbf1_{\{p(v_-,\sigma)>0\}}.
 \tag{27}
\]
At a regular value this counts the intervening crossings. Proper
mod-two degree extends the formula over every critical value of
the flowout. Even contacts cancel, and odd contacts contribute
one; there is no additional boundary on a caustic.

For constant incoming factors \(X=I+aE_{12}\) and
\(Y=I+bE_{23}\), the commutator correction is
\(Z=I+abE_{13}\). With negative entry sign, (27) places it on
\(M\cap\{p>0\}\). The five chamber gauges
\(I,Y,XY,X,XZ\), assigned as in
[the fold calculation](fold_tangency_chain_response.md), give
strict ordinary sheaf descent. This is unchanged for higher
finite contact, including the cusp \(p=v^3+av-b\).

For noncentral coefficients one must retain the commutators
with intervening transport. For example,
\[
 (I+cE_{13})(I+dE_{34})(I+cE_{13})
       =(I+dE_{34})(I+cdE_{14}).
\]
At order \(n\) of a multiplicative positive filtration,
\(G^n/G^{n+1}\) is central relative to \(G^1\); thus (27)
applies coefficientwise to the correction at that order.
Degree-zero monodromy is retained as a local coefficient system.
The result is proved in
[the finite-contact note](finite_contact_central_wall_response.md).

The remaining global input is a compatible collection of source
chains and their coefficient transport, with proper flowouts
through ramification. The local parity formula does not itself
construct this input or its action labels.

## 16. A supplied positive-action map through an unrelated fold

One ramification comparison can now be made on full relative
domains. Take the Airy phase \(P(x,z)=xz-z^3/3\) and an
external graph with phase \(S_E(x)=ax-c\), \(a\ne0\).
An incoming relative class supplies an actual connector in
\(Y\) and hence a label \(\gamma\). Suppose
\(\operatorname{Re}(c+\operatorname{per}(\gamma))>0\), where
\(\operatorname{per}(\gamma)=\int_\gamma\lambda\). After shrinking the base,
the shifted external height lies below both Airy critical
heights.

The finite external graph sheaf is extension by zero from
\(s<\operatorname{Re}(S_E-\operatorname{per}(\gamma))\). On that open set the
Airy relative-cohomology sheaf is its constant lower-collar
space \(V\). Adjunction therefore identifies the incoming
maps with vectors in \(V\). The actual incoming vector extends
in the fixed-end relative cohomology of the Airy disk, and the
restriction maps of pairs make this a morphism at every
original real height. With fixed label \(\gamma\), one
specializes to \(t^{\operatorname{Re}\operatorname{per}(\gamma)}v\); different
labels require their own height margins and projectors.

In dual thimble coordinates, the first Airy change sends
\((A,B)\) to \((A+B,B)\). The resulting joint identity is
\[
 (I+E_{12})(I+BE_{20})
  =(I+BE_{20})(I+BE_{10})(I+E_{12}),
\]
where \(0\) denotes the external sheet. It is an identity
with the original path coefficients. The outgoing term is
forced by the arc relation in the Airy disk. Actual value-cut
projectors give the comparisons on all neighboring pieces.

The [labelled fold continuation](airy_labelled_relative_continuation.md)
also constructs a compact full-space action domain using
\((H-c_\gamma,z)\) as coordinates, where
\(H=P-S_E+\operatorname{per}(\gamma)\). Its fixed-end cohomology is constant.
This alone would not compute the required action-filtered
Hom: the fixed ends are not negative sublevels of \(H\)
on its action fibers. The positive-height-margin adjunction
above is the step identifying an actual filtered morphism.
Without that margin the morphism space can change even when
\(dH\ne0\). Thus this is a continuation theorem for a
supplied map through a fold, not yet the global obstruction
complex required in Section 6.

## 17. Positive-action continuation through arbitrary ramification

Fix a branch value \(x_0\), and group the nearby critical points
by the distinct points of \(\pi^{-1}(x_0)\) to which they converge.
Give these clusters calibrated primitives \(H_a\). An aligned
incoming action has the form
\[
 Z=\gamma+H_a(y_t)-H_b(y_s),\qquad
 Z(x_0)=Ae^{i\theta},\quad A>0.
\]
The generic-angle condition forces \(a\ne b\): for \(a=b\)
the limiting action would be a nonzero period on the forbidden
line. After shrinking the base, continuity gives
\[
 \operatorname{Re}\gamma+\min h_a-\max h_b
       >\tfrac12 A\cos\theta>0.
 \tag{28}
\]
This argument uses no classification of the ramification. See
[the separation lemma](positive_action_branch_separation.md).

Let \(\mathcal W_s^\gamma\) and \(\mathcal W_t\) be the finite
relative-cohomology sheaves of the two clusters, with the source
height shifted by \(-\operatorname{Re}\gamma\). The margin (28)
separates the closure of the source support from the support of
the cone of \(\mathcal W_t\to V_t\). Compactly supported
cohomology in the real-height direction gives
\(Rp_!\mathcal W_s^\gamma=V_s[-1]\). Relative duality therefore
identifies the full derived morphism space on a contractible base:
\[
 R\operatorname{Hom}(\mathcal W_s^\gamma,\mathcal W_t)
       =\operatorname{Hom}_k(V_s,V_t)[0].
 \tag{29}
\]
A supplied map extends uniquely in this constant Hom space.
After restoring its coefficient it is
\(t^{\operatorname{Re}\gamma}M\), preserving every periodic lattice.

There is also a canonical projector selecting the negative
rotated-imaginary differences. Off the external walls, partition
the two finite sets of imaginary critical values into regular
intervals \(I,J\), fine enough that the sign of
\(b-a+\operatorname{Im}(e^{-i\theta}\gamma)\) is constant on
each occupied rectangle \(J\times I\). If \(E_{s,I},E_{t,J}\)
are the actual projectors from
[relative value cuts](intrinsic_value_cut_projectors.md), put
\[
 \Pi_\gamma(M)=
 \sum_{\text{negative rectangles}}E_{t,J}ME_{s,I}.
 \tag{30}
\]
Common refinement of the intervals proves independence of the
cuts. Actual stable comparisons intertwine the projectors, and
arbitrary internal collisions within a bin leave them unchanged.
The chamber gauges \(I+t^{\operatorname{Re}\gamma}\Pi_\gamma(M)\)
give actual filtered maps whose ratios satisfy all local joint
relations by telescoping. Different labels are treated termwise
with their own margins.

The [two-block proof](two_block_positive_action_continuation.md)
uses only full relative pairs and their restriction maps. It does
not need an identification of a single difference-phase Milnor
pair with \(V_t\otimes V_s^\vee\). In particular, that unproved
boundary comparison is no longer needed for this local response.
The incoming maps and their compatibility with other incoming
data are still required; (29)--(30) do not manufacture them.

## 18. Arbitrary degree with simple ramification over a curve

For a compact complex curve \(X\), the construction can be
completed when every ramification point of the smooth embedded
spectral curve has index two. Distinct simple ramification points
may lie over the same branch value. The argument is given in
[the curve construction](curve_simple_ramification_scattering_construction.md).

The main additional geometric fact is that a generic angle makes
all positive intersections of noncommuting wall carriers transverse,
and prevents positive-action walls from hitting a branch value.
On a connected Galois normalization the sheet one-forms form a
finite orbit. An invariant Hermitian inner product gives them equal
norms, so three distinct forms cannot be affinely collinear over
\(\mathbf R\). This rules out the persistent degeneracy in the
angle-transversality argument. Countably many labels can then be
handled by a single generic angle.

At a fixed action bound, the bounded-homotopy-class result gives
finitely many possible carrier functions. Their finite analytic
graph supports an explicit recursion. At each intersection the
aligned roots form an acyclic matrix algebra. The incoming factors
determine unique outgoing factors by solving the joint identity
in increasing root distance. Every nonlinear output has action
equal to the sum of strictly smaller positive input actions.
Along a carrier the action strictly increases. Hence these
dependencies are acyclic on the finite event graph.

The only nonzero initial data are the actual Airy comparisons in
the branch disks. All other zero-action starts have coefficient
zero. Every active coefficient acquires a finite tree history,
so a new root below the bound belongs to the already determined
finite set. One solves each joint in its full finite root algebra
and then discards outputs above the action bound; positivity
prevents those outputs from affecting lower-action coefficients.

This produces compatible finite ordinary lattice sheaves. At a
fixed point there is at most one positive aligned label for each
ordered endpoint pair. A baseline above all of these finitely
many actions gives an actual local Milnor or graph model. The
remaining higher-action corrections form the constant congruence
torsors required by the fixed-neighborhood completion lemma.
Their inverse limit is therefore an ordinary locally free
\(k[[t]]\)-lattice sheaf with the required microstalks, and its
localization is a rank-\(r\) \(k((t))\)-local system.

The finite event-graph recursion uses the real dimension two of
the base. In a complex surface the intersections have positive
dimension and their flowouts can be tangent. Sections 15--17
provide the local repairs, but the corresponding global assembly
has not yet been proved.

## 19. Real-action filtration and a uniform initial gap

The powers of the ideal in Section 2 are convenient for abstract
descent but need not be preserved by increasing-action transport.
For example, a matrix entry can belong to its square because its
action factors through an intermediate critical value, then leave
the square when that intermediate value moves past an endpoint.
Its own action can increase throughout this motion.

There is an intrinsic replacement. If \(a\ge0\), translate the
circle coordinate forward by \(a\), using ambient parallel transport
to compare the resulting lattices. On the universal cover of the
circle write this as
\[
 (T_aF)_s=F_{s+a},\qquad
 I_a(F)=\{A:A(F)\subset T_aF\}.
 \tag{31}
\]
The definition on the circle includes its actual holonomy and is
independent of a chosen phase cut. Actual comparisons conjugate
these sheaves of operators, and
\[
 I_aI_b\subset I_{a+b},\qquad
 I_{a+1}=tI_a,\qquad I_N=t^NI_0\quad(N\in\mathbb Z_{\ge0}).
 \tag{32}
\]
For graph branches, \(t^mE_{ab}\in I_d\) means exactly
\(m+h_a-h_b\ge d\), on the whole neighborhood under discussion.

The [positive-gap lemma](microlocal_kernel_positive_gain.md) proves
the equality of sheaf germs
\[
 \mathscr J=\bigcup_{\varepsilon>0}I_\varepsilon.
 \tag{33}
\]
Its substantive case is a zero-gain entry between two distinct
central source points. Their cotangent vectors are different, so
one can move the base in a direction that puts all target critical
heights below all source heights. Such an entry cannot preserve the
actual lattices and must vanish. A zero-gain entry within one
central cluster vanishes by the zero-stalk microlocal uniqueness
argument. The remaining gains belong to finitely many translates
of the integers and have a strictly positive minimum after shrinking.

For a finite collection of actual normalized comparison maps,
compactly contained cover refinements therefore give one
\(\varepsilon>0\) such that every triple defect lies in
\(1+I_\varepsilon\). At the ordinary cutoff \(F/t^NF\), use
\[
 J_n=(I_{n\varepsilon}+I_N)/I_N.
 \tag{34}
\]
These are zero once \(n\varepsilon\ge N\); their successive
quotients are central relative to \(1+J_1\). Actual comparison
maps preserve them, so the coefficient sheaves and Bianchi
equations descend just as in Sections 2--3. This gives finitely
many correction layers at each cutoff, with a filtration that
increasing-action transport can preserve. The details are in
[the intrinsic filtration note](intrinsic_real_gain_filtration.md).

On an unramified graph chart, a generic angle also makes
specialization of aligned complex-period labels faithful, including
on the valuation quotients used in a finite-order Bianchi identity.
This recovers complex periods, not a full homology class when the
period map has a kernel. Nor does it assign aligned labels to
arbitrary unlabelled coefficients. See
[the specialization audit](aligned_specialization_and_bianchi.md).

## 20. Complete incoming packets determine local branch responses

The maps in Section 17 can be assembled simultaneously for several
clusters. For the finitely many aligned positive actions at a
central point, the allowed block maps form a nilpotent algebra:
an oriented cycle would give a nonzero period on the forbidden ray.
Ordering the central action potentials makes the algebra strictly
triangular.

In each neighboring chamber, the actual value-cut projectors split
this algebra into its negative and positive imaginary-action
subalgebras. Multiplication gives a bijection between the two
corresponding unipotent groups and the full group. It can be
inverted successively by block distance. Thus a single group element
has definite chamber factors, and their ratios are actual lattice
maps satisfying all local joint relations.

More specifically, take a sufficiently small transverse complex
disc through the branch value. Each intercluster pair has a nonzero
linear critical-value difference on that disc. Its inward crossings
on the boundary circle form one arc. At each crossing, use the whole
packet of critical values that coincide there, rather than assigning
independent matrices to coincident roots. The actual projectors for
all inward crossings partition each block Hom space. The map from
one triangular group element to all its inward packet factors is
triangular by block distance, with an invertible linear part.

It follows that complete incoming data on that circle determine a
unique group element and hence all outgoing factors. This includes
arbitrary internal ramification. The proofs are in
[the packet construction](finite_branch_packet_completion.md) and
[the inward-circle construction](inward_circle_packet_completion.md).
Prescribing additional outgoing factors independently can violate
the joint equations. Also, a transverse circle is not the whole
boundary of a branch neighborhood in a complex surface; identifying
its data with all relevant boundary data is a separate step.

## 21. Constant base fields continue the full filtered Hom space

For distinct central clusters \(a,b\), choose a constant real base
vector \(Q\) satisfying
\[
 (\xi_a^0-\xi_b^0)(Q)=ce^{i\theta},\qquad c>0.
 \tag{35}
\]
After shrinking, there are real numbers \(\beta<\alpha\) such that
\[
 \operatorname{Re}\xi_b(Q)<\beta<\alpha
                      <\operatorname{Re}\xi_a(Q)
 \tag{36}
\]
for every nearby spectral point in the two clusters, including
ramification points. Their actual finite Milnor sheaves, as subspaces
of fixed lower relative cohomology, satisfy
\[
 F^b_{s+\beta r}(x+rQ)\subset F^b_s(x),\qquad
 F^a_s(x)\subset F^a_{s+\alpha r}(x+rQ).
 \tag{37}
\]
One proof uses sublevel restriction maps and a phase-domain isotopy
fixing the lower comparison cap. Another pulls the sheaves back to
the indicated base-height curves: the strict inequalities make
these curves noncharacteristic and give the stated monotonicity.

Consequently a constant map \(M:V_b\otimes K\to V_a\otimes K\)
has the transport property
\[
 M\in I_d\text{ at }x
 \quad\Longrightarrow\quad
 M\in I_{d+(\alpha-\beta)r}\text{ at }x+rQ.
 \tag{38}
\]
This holds on whole flow boxes and terminal collars. It concerns
the actual cohomology spaces, so internal Picard--Lefschetz changes
do not lower the gain. See
[the constant-field proof](intercluster_constant_field_gain_transport.md).

Such a common field need not preserve exact angle alignment for
every branch pair. At a fixed action cutoff, however, the existing
tree estimates are uniform for velocities whose complex increments
lie in a sufficiently small cone about the chosen ray, with fixed
speed bounds. First apply those estimates in a fixed larger cone
to obtain finitely many relevant geometric path classes. Then shrink
the cone to exclude the nonzero periods of those classes. This
order of choices avoids a circular finiteness argument. It does
not assert that an open cone avoids the entire period group. See
[the finite-action angular argument](finite_action_angular_thickening.md).

The common fields provide local continuation through branch
neighborhoods. Their compatibility on a global collection of
packets, retaining actual complex labels, still has to be supplied.

## 22. Proper local flowouts and the remaining global obstruction

On a compact region away from ramification, increasing-action
flows have a uniform bound on their time and length at each cutoff.
For supplied finite source chains, analytic short-time flow charts
give proper finite constructible flowouts, including finite
tangencies. These assertions are proved in
[the compact-flowout audit](compact_unramified_central_flowout.md).

Removing branch neighborhoods does not by itself make a closed
correction chain fillable. The class of that chain can remain in
relative homology with its actual coefficient system. The audit
gives a compact example with a nonvanishing action differential
and uniformly bounded flow segments, but nonzero relative second
homology. Thus these estimates and the Bianchi identity alone do
not prove the required contraction. Re-entry through a removed
branch neighborhood requires the matching incoming and outgoing
cohomology data.

There is a useful local sheaf recording the difference action.
Given the two actual finite Milnor sheaves \(W_s,W_t\) for
\(\eta=\operatorname{Im}(e^{-i\theta}\,cdot)\), reverse the
height coordinate of the Verdier dual of \(W_s\), tensor with
\(W_t\), and push forward with compact supports under addition
of heights. With the dualizing shift removed, graph inputs give
the ordinary sheaf
\[
 \operatorname{Hom}(V_s,V_t)\otimes
 k_{[\eta(S_t-S_s+\gamma),\infty)}.
 \tag{39}
\]
The same construction is an ordinary sheaf through ramification.
Its nonzero covectors have spatial component
\(\tau\eta(\xi_s-\xi_t)\), \(\tau>0\). Therefore an interior
vertical stationary covector requires equal endpoint covectors;
the false branch critical point from the finite endpoint map in
Section 6 is absent. Actual corner-cap comparisons identify its
quotient at height zero with the bin projectors of Section 17.
See [the local convolution construction](local_difference_sheaf_convolution.md).

This is a real difference-height sheaf. Spatial boundary terms,
global complex-action descent, and the comparison with the actual
obstruction class are not consequences of its local microsupport
calculation. A raw two-coordinate quadrant version also has edge
singularities, so it cannot justify propagation past all periods
off the chosen ray. The global alternatives remain: construct
compatible branch-inclusive correction flowouts, or construct a
global complex-value obstruction object with controlled boundaries
and its specified zero initial term. Neither has yet been assembled
for an arbitrary complex surface.

## 23. The complex-value object and its actual stabilization maps

Let \(S:M\to U\times D\) be an admissible proper Milnor value tube,
with \(m\) complex auxiliary variables. Write \(r:M\to U\) and
\(p:U\times D\to U\). There is one normalized value complex
\[
 C_S=\operatorname{Cone}\bigl(p^{-1}Rr_*k_M\longrightarrow
                                      RS_*k_M\bigr)[m-1].
 \tag{40}
\]
It has zero direct image to \(U\). For a nonempty contractible
closed left cap \(A\subset D\), its cap sections are the actual
relative cohomology
\[
 R\Gamma(A,C_{S,x})=R\Gamma(M_x,S_x^{-1}A;k)[m].
 \tag{41}
\]
The maps for nested caps are the restriction maps of relative
cochains. Thus (40) retains the comparisons for all real-linear
value coordinates, rather than specifying unrelated real filtrations.

Over \(\mathbf F_2\), adding one quadratic variable has a specified
comparison. For the double cover \(v^2=w-S\), the diagonal and trace
maps give the short exact sequence with quotient the constant sheaf
off the branch graph, extended by zero. Its connecting map shifts
the unreduced relative complex by \(-1\), canceled by the extra
auxiliary variable in (40). Repeated quadratic stabilizations commute;
the possible interchange sign is one over \(\mathbf F_2\).
These are family maps compatible with the caps in (41).

Restriction to a smaller value disc must be followed by normalization
again. Raw restriction retains cohomology from the omitted critical
points. After this normalization, ordinary relative
Mayer--Vietoris and the vanishing of regular annuli give excision
into the actual disjoint critical-point tubes. The maps commute
with all the regular value cuts used for packet projectors.

See [the value-complex construction](reduced_gauss_manin_and_quadratic_stabilization.md)
and [central-cluster excision](central_cluster_value_excision_and_uniform_comparisons.md).
The controlled Milnor boundary is part of these statements.

## 24. Uniform comparison of the packet diagrams

Fix a center \(x\) of a pair overlap. The original-real phase
windows have constant gap lattices and active quotients
\(\Delta_a\). Re-reduction and excision in Section 23 identify each
whole active quotient, with its complex-cap diagrams, with the
small critical-point models. The zero central stalk and normalized
microstalks make its ordinary comparison unique.

Consequently every preferred fine-chamber comparison \(h_C\)
induces this same map on every central active quotient. For any
supplied normalized ordinary comparison \(g\), every coefficient of
\(gh_C^{-1}-1\) therefore has strictly positive CENTRAL gain.
The central gains are a finite union of integer translates. Their
least positive value \(d_0\) is positive, independently of \(C\).
Keeping nearby phase variations below \(d_0/8\) gives
\[
 gh_C^{-1}-1\in I_{d_0/2}
 \tag{42}
\]
on the entire center neighborhood. This includes chambers
approaching ramification; no compactness of the individual open
chambers is required.

A relatively compact finite refinement gives a common
\(\epsilon>0\) for (42) and the triple defects. On
\[
 C_n=(I_{n\epsilon}+I_N)/(I_{(n+1)\epsilon}+I_N),
 \qquad n\ge1,
 \tag{43}
\]
conjugation by \(g\) equals conjugation by \(h_C\). Actual coarse
bin projectors preserve every \(I_d\), and their identities are
identities of constant operators on a whole packet neighborhood.
Thus these projectors and their refinement maps descend on (43),
including branch and gain-threshold stalks.

For a FINITE supplied diagram of genuine action labels, let
\(\mathcal K_n\) be the subsheaf of sections of \(C_n\) killed by
all its packet restrictions. Then
\[
 \mathcal A_n=C_n/\mathcal K_n
 \tag{44}
\]
and the finite diagram of packet images are global ordinary sheaves.
Preferred comparisons identify the selected action labels, and
strict aligned specialization identifies their ordinary cocycle
with the labelled one. This does not give descent of the entire
complex-value objects (40).

The uniform pairwise estimate is essential. An internal Airy shear
of gain \(\delta<\epsilon\) can change an external packet projector
on (43), even when all actual triple defects are one. Decreasing
\(\epsilon\) using (42) removes this discrepancy. See
[the full descent statement](central_layer_packet_descent.md).

## 25. Complex differences and a varying gain parameter

The local complexes (40) admit a normalized dual: take Verdier duality,
remove the base/value dualizing shift, and normalize the value direct
image again. Denote it by \(\delta C\). Reflection in the value
coordinate and ordinary addition convolution give
\[
 C_{\mathrm{diff},\gamma}
 =T_\gamma\bigl((\mathrm{rev}^{-1}\delta C_s)*_{\mathbf C}C_t\bigr)[1].
 \tag{45}
\]
For graph inputs this is
\(\operatorname{Hom}(V_s,V_t)\otimes
  j_!k_{\mathbf C\setminus\{S_t-S_s+\gamma\}}\).
The actual cap comparisons identify its original-real cap transform
with the finite difference kernel of the two real Milnor sheaves.

This has the full complex microsupport estimate
\[
 z=Z=S_t-S_s+\gamma,\qquad
 \xi=-\ell(\lambda_t-\lambda_s),\qquad
 \ell\in(\mathbf C_{\mathbf R})^*\setminus\{0\}.
 \tag{46}
\]
The regular end collars give no additional finite output covectors.
In particular the quadrant-edge terms of Section 22 are absent.
See [the difference construction](local_complex_difference_convolution.md).

To compare this with the actual gain ideals, allow the gain \(d\)
to vary. For a fixed connector \(\gamma\), put
\(m=\operatorname{Re}\gamma\) and \(H=\operatorname{Hom}(V_s,V_t)\).
Let \(\mathscr I^\gamma\subset\underline H\) on
\(U\times\mathbf R_d\) consist of locally constant matrices satisfying
\[
 t^m M F^s_q(x)\subset F^t_{q+d}(x)
 \quad\text{for every }q
 \tag{47}
\]
on their WHOLE open domain. Then
\[
 \mathscr I^\gamma=W_{\operatorname{Re}}
                              (C_{\mathrm{diff},\gamma})
                         \quad\text{inside }\underline H.
 \tag{48}
\]
An open neighborhood in \(d\) forces strict central gain. Conversely
a strict central margin implies (47) on a whole neighborhood:
above a source cluster's highest nearby critical value its entire
projection is zero; below a target cluster's lowest nearby critical
value its entire fixed gap summand is present. This argument uses
fixed gap splittings only, and allows arbitrary internal ramification.

The fixed slice of (48) can differ from the fixed-gain ideal at an
equal-endpoint term of constant gain. Such a term is a scalar
normalized identification, and its genuinely calibrated action is
a period. A generic angle excludes it from positive aligned
packets. See [the parameter comparison](universal_gain_parameter_and_difference_caps.md).

## 26. The actual aligned image has no vertical gain covector

For two separated central source points, let
\(\mathscr A=\underline H/\mathscr K\) be the full packet sheaf:
\(\mathscr K_x=\ker D_x\), where \(D_x\) is the sum of the actual
source/target bin projections with \(\eta Z=0\).
Set
\[
 \mathscr B=\operatorname{im}
       (\mathscr I^\gamma\longrightarrow p^{-1}\mathscr A).
 \tag{49}
\]
This requires one gain-preserving matrix germ. It does not assign
independent matrices to different crossings.

Let \(i(x,d)=(x,de^{i\theta}/\cos\theta)\), the line \(\eta=0\),
and put
\(P_{\mathbf R}(G)=\operatorname{Cone}(p^{-1}Rp_*G\to G)\).
There is an equality of actual ordinary sheaves
\[
 \mathscr B=
 \bigl(P_{\mathbf R}(i^{-1}C_{\mathrm{diff},\gamma})\bigr)
                         *_{\mathbf R}k_{[0,\infty)}.
 \tag{50}
\]
The proof cuts the value plane into regular \(\eta\)-bins. Relative
Mayer--Vietoris splits the entire real cap complex into its bin
summands. A thin central strip has the same cohomology as its
central line, also for a closed cap ending at a critical value.
Restriction identifies the central summand with (50). The specified
map into its lower end is precisely the image map (49).

The inclusion \(i\) is noncharacteristic: a nonzero complex-linear
covector difference cannot vanish after composition with the real
functional \(\eta\). Formula (46), normalization, and the closed
half-line convolution therefore give
\[
 \xi=-\tau\operatorname{Re}(\lambda_t-\lambda_s)
             +\sigma\eta(\lambda_t-\lambda_s),
 \qquad \tau\ge0.
 \tag{51}
\]
For \(\tau>0\), one also has \(d=\operatorname{Re}Z\).
Since \(\operatorname{Re}\) and \(\eta\) are independent,
\(\xi=0,\tau\ne0\) is impossible for separated endpoints.
This is a statement about the actual image (49), including
ramification, and hence does not require the auxiliary complexes
(45) themselves to descend.

For graphs, (50) is exactly
\[
 k_{\{\eta Z=0,\ d<\operatorname{Re}Z\}}.
 \tag{52}
\]
The endpoint in (52) matters: naive direct image from a moving OPEN
ray has a base-change failure at equality. Formula (50) uses closed
relative caps and has the required stalk there. See
[the aligned image proof](aligned_gain_packet_microsupport.md).

There is also a compatible branch continuation statement. Choose a
constant base direction \(Q\) and its complex multiple \(iQ\)
near a separated pair of critical clusters. The external alignment
walls are all transverse to \(iQ\). In a small rectangular normal
box their actual jump projectors are orthogonal and sum to the
identity on \(H\). Thus complete normal incoming data reconstruct
one \(H\)-valued datum. Along \(Q\), the gain estimate (38) extends
that datum, or an additive gain-layer torsor, and the product-prism
identity accounts for its outgoing and lateral boundaries.
See [the normal coefficient calculation](intercluster_boundary_coefficient_sheaf.md)
and [the prism calculation](intercluster_flow_box_central_transport.md).

## 27. What these comparisons still do not prove

Two global interfaces remain. First, the original correction is an
actual class in \(H^2(X,C_n)\). The quotient (44) is not known to
detect it. Killing its image in \(H^2(X,\mathcal A_n)\) leaves a
possible class coming from \(H^2(X,\mathcal K_n)\). A usable aligned
source construction must therefore supply a cochain comparison and
a specified cycle representing the original defect, including its
seams and boundary terms. The finite-order wall-repair lemma
assumes exactly such complete source data; the ordinary Bianchi
identity proves closure once they are supplied.

Second, the local continuation in Section 26 must be assembled for
the labels actually generated by that source cycle. A finite
selected packet diagram descends, but the entire period group can
have a dense imaginary subgroup. Taking all labels at once need
not give a locally finite sheaf with the same nonstationary
microsupport estimate. Taking only an arbitrarily selected finite
family need not be closed under continuation. The bounded-history
estimates control admissible increasing-action paths from finite
data; an actual compatible continuation must use those paths and
account for all side terms.

In particular, a hard finite-model cutoff is not a substitute for
proper continuation. Moving a gain band into that artificial cutoff
can create new vertical boundary covectors. One can apply ordinary
noncharacteristic propagation between interior thresholds only
after specifying the descended coefficient family and controlling
its spatial/label boundary. These remaining interfaces are not
consequences of (51) alone.

## 28. Finite gain bands have an identity-to-zero continuation

For a finite supplied aligned packet system which actually descends
over the whole compact base, let \(\mathscr B\) denote its local
gain image (49), and put
\[
 \mathscr Q_h=\mathscr B/T_h^{-1}\mathscr B,
 \qquad T_h(x,d)=(x,d+h),\quad 0<h\le\epsilon.
 \tag{53}
\]
The individual \(\mathscr B\)'s need not descend. Their bands and
all gain-inclusion maps do descend: conjugation errors gain at
least \(\epsilon\), so vanish in a band of width at most
\(\epsilon\).

Monotonicity supplies one morphism of sheaves on
\(X\times\mathbf R_d\times[0,h]_u\),
\[
 \Phi:b^{-1}\mathscr Q_h\longrightarrow q^{-1}\mathscr Q_h,
 \quad b(x,d,u)=(x,d+u),\quad q(x,d,u)=(x,d),
 \qquad \Phi_0=1,\quad\Phi_h=0.
 \tag{54}
\]
This is an actual morphism on the closed parameter strip, not a
collection of unrelated stalk maps. At \(u=h\) the source
numerator lies in the target denominator.

For positive aligned gains, (51) excludes vertical nonzero gain
covectors. Compactness of \(X\) therefore makes
\(Rp_*\mathscr Q_h\) locally constant in \(d\). Pushing (54)
forward gives a morphism between locally constant complexes on a
connected strip. Its cone is zero at \(u=0\), hence everywhere;
the same morphism is zero at \(u=h\). Thus its fibers vanish:
\[
 R\Gamma(X,\mathscr Q_h|_{d=a})=0\qquad(a>0).
 \tag{55}
\]
Only a buffered interval containing \([a,a+2h]\) is needed. No
continuation to infinity and no artificial terminal cutoff occurs.
The full fixed-slice comparison identifies this fiber with
\[
 I_a\big/\bigl(I_{a+h}+(I_a\cap\mathscr K)\bigr).
\]
See [the band comparison](gain_band_packet_comparison.md) and
[the acyclicity proof](finite_packet_band_acyclicity.md).
Equation (55) assumes a genuinely descended finite packet family;
it does not construct one from the entire period group.

## 29. Bounded weighted length gives finitely many genuine labels

There is now a finiteness theorem which includes ramification.
Put \(P=(Y\times_XY)_{\mathrm{red}}\), and for a pair
\(p=(y_s,y_t)\) set
\[
 a(p)=\|\operatorname{Re}(\xi_t-\xi_s)\|,
 \qquad L(p_\bullet)=\int a(p_\bullet)\,|dx|.
 \tag{56}
\]
Embeddedness makes the zero set of \(a\) exactly the diagonal.
In a neighborhood of the diagonal the two endpoint maps to \(Y\)
are homotopic through short connectors. Their induced maps on
\(H_1(Y;\mathbf Z)\) agree there, not merely after applying the
period homomorphism.

Outside a smaller diagonal neighborhood, \(a\) has a positive
lower bound. Finiteness of \(P\to X\) gives a uniform positive
projected distance for an excursion from that neighborhood to
the complement of a larger one. Consequently each such excursion
has a fixed positive cost in (56). The number of excursions and
the projected length of the remaining pieces are bounded by
\(C_0+C_1L\). A finite cover by primitive charts, with finitely
many overlap components, then gives only finitely many possible
endpoint connector classes from finite initial data and bounded
\(L\).

In particular, a rootwise continuation satisfying
\(a|dx|\le C\,du\) reaches only finitely many labels in bounded
continuation time. One can first obtain those labels using a
fixed action cone, then shrink the cone to exclude their nonzero
periods. This order of choices is essential.

The estimate does not construct compatible ramified continuation
maps. A cone field defined using the smallest norm among unrelated
root pairs need not bound (56) for the coefficient being moved.
Also, excision at the two moving band endpoints retains constant
interior contributions and their extensions. See
[the finiteness theorem](finite_source_weighted_period_compactness.md).
Taking every period label at once is invalid: the
[Airy example](airy_infinite_label_microsupport_accumulation.md)
has infinitely many labels at one real power of \(t\), with
microsupport accumulating to a nonzero vertical covector.

## 30. The obstruction comparison is a relative complex

For one genuine connector label and two separated critical
clusters, write \(C=I_a/I_b\). The actual negative and positive
\(\eta\)-bin projectors give subsheaves \(C_-,C_+\) with
\(C_-\cap C_+=0\) and sum \(K\). Setting
\(E_+=C/C_-\), \(E_-=C/C_+\), \(A=C/K\) gives an exact
sequence of ordinary sheaves
\[
 0\longrightarrow C\xrightarrow{j}E_+\oplus E_-
      \xrightarrow{p}A\longrightarrow0.
 \tag{57}
\]
Thus its relative complex is \(A[-1]\), and it has a specified
extension map \(A[-1]\to C\). For a single graph mode, (57)
is the two-sided local-cohomology sequence at \(\eta Z=0\).
For several modes, it keeps only the mode aligning at the given
wall; ordinary local cohomology on the union of all walls would
keep unrelated coefficients too.

Let \(c\) be the actual Čech two-cocycle. The additional data
needed are actual one-cochains \(\beta_\pm\) in \(E_\pm\) such
that
\[
 \delta(\beta_+,\beta_-)=j(c).
 \tag{58}
\]
Then \(v=p(\beta_+,\beta_-)\) is a one-cocycle in \(A\), and
the connecting map sends \([v]\) to \([c]\). If
\(v=\delta d\), choose a genuine local lift \(\widetilde d\)
of \(d\); after refinement if necessary,
\[
 j(b)=(\beta_+,\beta_-)-\delta\widetilde d
 \quad\Longrightarrow\quad\delta b=c.
 \tag{59}
\]
The relevant aligned class has degree one. Merely projecting
\(c\) to \(H^2(X,A)\) loses the extension information.

The sequence (57) is proved for a fixed genuine label and for
supplied finite labelled systems. Two off-ray labels with the
same real part can specialize to the same ordinary matrix.
Consequently the two strict-sign subspaces can intersect after
forgetting complex labels. One must supply a labelled realization
of the actual cocycle and its side cochains before applying (57)
globally to ordinary comparisons. See
[the mode-specific construction](mode_specific_angular_relative_complex.md).

## 31. Compatible side choices cannot be omitted

The uniform estimate (42) only controls the first gain layer.
At each subsequent order the actual comparisons must retain
specified identifications with honest reference cocycles on both
sides of the alignment walls. These identifications provide
(58). Correcting the curvature alone does not preserve them.

A compact rank-one example shows the distinction. Let \(X\) be
an Enriques surface, \(Y\) its zero section, and
\(\alpha\ne0\) in \(H^1(X,\mathbf F_2)\). The global standard
lattice exists. Nevertheless the actual normalized comparisons
\(g_{ij}=1+t\alpha_{ij}\) are flat modulo \(t^2\) and have
next obstruction
\[
 c_2=\alpha\smile\alpha\ne0\in H^2(X,\mathbf F_2).
 \tag{60}
\]
Indeed \(\pi_1(X)=\mathbf Z/2\), and every lift
\(1+t+bt^2\) of its proposed monodromy has square
\(1+t^2\ne1\) modulo \(t^3\). The aligned quotient for this
integer action is zero at a generic nonreal angle. Thus vanishing
of the aligned quotient cannot repair this initialized torsor.

The correct initialization removes \(\alpha\) at order one,
even though its curvature is then zero. The relative induction
must keep this choice while performing (59) at later orders.
See [the defect calculation and examples](angular_descent_defect_and_heisenberg_countermodel.md).
This example concerns a bad choice of lower-order data, not
nonexistence of the desired global sheaf.

## 32. Full ordinary bands vanish between integer gains

There is also an acyclicity result which avoids complex labels
and packet quotients altogether. Let \(\mathscr I\) be the
universal actual matrix gain sheaf of Section 25, and set
\(\mathscr C_h=\mathscr I/T_h^{-1}\mathscr I\).
On a bounded gain interval, quotienting a common constant
high-power matrix tail leaves only finitely many powers of
\(t\). The real difference microsupport calculation therefore
applies to this actual ordinary quotient.

A nonzero vertical gain covector requires
\(\operatorname{Re}(\xi_t-\xi_s)=0\). The covectors are
complex-linear, so their real parts determine them; embeddedness
then gives identical endpoints. Their gain is an integer.
It follows that
\[
 SS(\mathscr C_h)\cap\{(x,d;0,\tau):\tau\ne0\}
 \subset\{d\in\mathbf Z\}\cup\{d+h\in\mathbf Z\}.
 \tag{61}
\]
These bands descend through the actual approximate atlas when
\(h\le\epsilon\). They have the same morphism (54), and
their fixed slices equal \(I_a/I_{a+h}\) when both endpoints
are nonintegral.

If \([a,a+2h]\) lies between consecutive integers, proper
pushforward and (54) give acyclicity exactly as in Section 28.
Subdividing a longer band into such buffered bands proves
\[
 \boxed{R\Gamma(X,\mathcal C_{a,b})=0
 \quad\text{if }n<a<b<n+1,\ b-a\le\epsilon,}
 \qquad \mathcal C_{a,b}=I_a/I_b.
 \tag{62}
\]
Here the sheaf is the full descended ordinary matrix quotient.
In particular its actual obstruction group \(H^2\) vanishes;
there is no kernel of a packet projection left to address.

The integer layers remain. Already for a constant rank-one
phase, \(I_c=t^{\lceil c\rceil}B\), and
\(I_m/I_{m+h}=k_X\) for \(m\in\mathbf Z\), \(0<h<1\).
Equation (60) is an actual obstruction in such a layer. Thus
(62) isolates the remaining integer-action problem without
proving its vanishing. The proof, including removal of the
formal matrix tail and the fixed-slice comparison at ramification,
is in [the ordinary-band note](ordinary_gain_bands_away_from_integers.md).

## 33. The integer obstruction has coefficients in the cohomology of Y

Write \(I_{m+}=\bigcup_{\delta>0}I_{m+\delta}\). The
positive-gain theorem and the scalar microlocal endomorphism of
each central source cluster give a canonical quotient
\[
 I_m/I_{m+}\simeq\pi_*k_Y.
 \tag{63}
\]
All these statements are local before taking the indicated
quotients; they do not require a global unquotiented \(I_m\).
For \(0<h\le\epsilon<1\), the quotients descend and give
\[
 0\longrightarrow I_{m+}/I_{m+h}
 \longrightarrow\mathcal C_{m,m+h}
 \xrightarrow{\operatorname{res}_m}\pi_*k_Y
 \longrightarrow0.
 \tag{64}
\]
The first term is the universal-band slice at \(d=m\). The
universal band's gain covectors have \(\tau\ge0\), so its
proper direct image has the same stalk at \(m\) as its right
germ. That germ vanishes by (62). Hence (64) gives
\[
 R\Gamma(X,\mathcal C_{m,m+h})
       \xrightarrow{\sim}R\Gamma(Y,k).
 \tag{65}
\]
There is no cohomological shift in this residue isomorphism.

A short band ending at \(m\), instead, is acyclic:
\[
 R\Gamma(X,\mathcal C_{a,m})=0,
 \qquad m-1<a<m,\quad m-a\le\epsilon.
 \tag{66}
\]
The endpoint proof uses derived left continuity of the actual
finite matrix Hom sheaves. For a finite Milnor model \(W\),
\(Rp_*R\mathcal Hom(W,T_cW)\) is the ordinary fixed-gain
matrix sheaf. At \(c=0\), its absence of higher cohomology
follows from the derived Sato triangle at each central
zero-stalk model. Noncharacteristic small-ball sections prove
\(W\simeq R\varprojlim_{\delta\downarrow0}T_{-\delta}W\).
The two right adjoints therefore give left continuity for
the matrix Hom sheaves. Removing a common formal tail then
proves (66) by a derived inverse limit of offinteger bands.
It is not a stalkwise intersection argument.

In particular, the universal pushforward, with its continuation
maps, is
\[
 Rp_*\mathscr C_h\simeq
 \bigoplus_{m\in\mathbf Z}
      R\Gamma(Y,k)\otimes k_{[m-h,m)}.
 \tag{67}
\]
The sum is locally finite in the gain parameter. The fixed
integer obstruction is thus a class in \(H^2(Y,k)\).
These computations identify its group and its residue map;
they do not show that the particular class is zero.
See [the integer-layer proof](integer_diagonal_gain_layers.md).

## 34. Full complex-value descent needs more than central reductions

The missing comparison cannot be filled by simply gluing the
normalized critical germs as full value sheaves. At a nonzero
Airy parameter the normalized degree-three value sheaf is
\(C_{\mathrm A}=S_*k/k\), with regular fiber
\(k^3/k(1,1,1)\). Its monodromies about the two critical
values are two nontrivial transvections generating
\(\operatorname{GL}_2(\mathbf F_2)\).

The sum of the two separately normalized Morse value models
has the same critical reductions and stalk dimensions but
trivial regular monodromy. On a small disc \(D_i\) about
one critical value, the distinction is the extension
\[
 0\longrightarrow k_{D_i}
 \longrightarrow C_{\mathrm A}|_{D_i}
 \longrightarrow j_!k_{D_i\setminus\{c_i\}}
 \longrightarrow0.
 \tag{68}
\]
It is nonsplit for Airy and split for the sum of the Morse
models. Re-reduction kills the constant subobject and forgets
this distinction. Thus the full overlap equivalence needed
for that proposed globalization does not follow from coherent
quadratic comparisons and central excision.

Likewise one must retain labels until after solving the
relative equations. On a rectangular elliptic curve with
periods \(\mathbf Z+iT\mathbf Z\), the genuine labels
\(1+iT\) and \(1-iT\) lie on opposite sides of a suitable
generic ray but both specialize to \(t\). Their ordinary
sign images intersect. A labelled cocycle and labelled
side neutralizations satisfying (58) would suffice: solve
there and then specialize the resulting equation \(\delta b=c\).
Neither a termwise labelling nor the reduced critical germs
alone supplies those neutralizations.
See [the two explicit failures](labelled_neutralization_value_descent_obstruction.md).

## 35. A stronger microlocal normalization shifts the lifting problem

The usual normalized microstalk cannot rule out the bad choices
in Section 31: multiplication by \(1+t\alpha\) acts trivially
on \(k\). One can ask for stronger derived data on the finite
truncations, but these data themselves contain a lifting
obstruction.

For example, put \(R_n=k[t]/(t^n)\) and let
\(P_n=[R_n\xrightarrow{t}R_n]\), in degrees \(-1,0\).
For a scalar unit local system \(L_n\) congruent to one
modulo \(t\), its periodic lattice model has microlocal
complex \(L_n\otimes_{R_n}P_n\). Prescribing a global
normalized identification with the constant \(P_n\) is
equivalent to lifting that scalar unit local system to
\(R_{n+1}\).

Indeed, a scalar transition \(u\) acts by a map homotopic
to one, using \((u-1)/t\). The failure of these homotopies
to compose on triple overlaps is exactly the central
extension cocycle for
\[
 1\longrightarrow k\longrightarrow1+tR_{n+1}
 \longrightarrow1+tR_n\longrightarrow1.
 \tag{69}
\]
Both a microlocal normalization and a next-order lift require
the same correcting Čech cochain. In particular, the Enriques
example gives the same nonzero class \(\alpha^2\) by either
description.

For the arithmetic sheaf \(Q\) in the original square-root
argument, the requested initial derived normalization is
precisely a splitting of
\[
 k_Y[1]\longrightarrow\mu Q\longrightarrow k_Y
 \xrightarrow{c_1(\omega_{Y/X})\bmod2}k_Y[2].
 \tag{70}
\]
It cannot be introduced as free auxiliary data in a proof
that aims to establish that splitting. Nor does matching
local models identify an arbitrary first truncation globally
with this particular \(Q\); their overlap data must also be
compared.

Thus neither ordinary microstalk normalization nor the stronger
derived normalization completes the missing integer step by
itself. See [the normalization calculation](formal_microlocal_normalization_and_integer_obstructions.md).

## 36. The first global quotient is Q, and its next obstruction is the square-root class

The preceding results give a precise comparison in the original
arithmetic setting, using the global universal property of \(Q\)
from the short note.

First, the actual local comparisons can always be corrected to
glue their first quotient. If their defect has gain \(a\), with
\(0<a<1\), set \(b=\min(2a,1)\). The width \(b-a\le a\)
makes \(I_a/I_b\) a descended coefficient sheaf, and (62) or
(66) gives its acyclicity. Correct the defect by actual overlap
maps, after a finite spatial refinement. Finitely many such
steps reach \(I_1=tI_0\), so the quotients \(F_i/tF_i\) glue
to an ordinary global sheaf \(F_1\). This reaches the first
integer; it does not cross its obstruction.

Write \(p_1:\mu F_1\to k_Y\) for its degree-zero projection.
The GLOBAL universal property gives a unique map
\[
 g:F_1\longrightarrow Q,
 \qquad p\mu g=p_1.
 \tag{71}
\]
On a generic unramified chart both sheaves are sums of
one-jump rank-one circle sheaves. An endomorphism of such a
circle sheaf acts by the same scalar on its two microlocal
cohomology groups: its front stalk and its complementary arc
are joined by an identity generization. Off-diagonal maps
have zero microlocal action at a given spectral sheet.
Consequently (71) acts by one in both degrees. The resulting
maps of local systems extend as identities on all of smooth
\(Y\), so \(\mu g\) is an equivalence.

In fact \(g\) is an ordinary isomorphism. Its cone has zero
nonzero microsupport and is locally constant. At a generic
base point, order the circle phases after a regular cut.
The stalk matrix of \(g\) at that cut is triangular with
diagonal entries one, because the off-diagonal one-jump maps
are supported on their prescribed oriented arcs. Thus the
cone vanishes at that point, and hence on each connected
component. We obtain a canonical identification
\[
 F_1\simeq Q.
 \tag{72}
\]
This argument does not restrict the global adjunction to a
small base chart. Such a restriction is false: already for
two graph phases, a positive-gain off-diagonal map has zero
microlocal action but nonzero reduction on a circle arc.

Finally write the corrected triple defect as \(1+t c_{ijk}\).
The residue isomorphism (65) sends its first integer class
to \([\mu_B c]\) in \(H^2(Y,k)\). In the local resolution
\([F_i\xrightarrow{t}F_i]\) of \(F_i/tF_i\), the comparison
homotopy is \(c_{ijk}\). After microlocalization this is
exactly the two-extension class of \(\mu F_1\). Combining
(70) and (72) therefore gives
\[
 \boxed{[\text{first integer obstruction}]
       \longleftrightarrow c_1(\omega_{Y/X})\bmod2.}
 \tag{73}
\]
The direct construction now reaches and identifies the
original square-root obstruction. A construction of its
vanishing, and of compatible lifts at later integers, is
still required to glue the full \(B\)-lattice.
See [the first-quotient proof](arithmetic_first_truncation_and_integer_obstruction.md).

## 37. Exact covers, finite coefficients, and the arithmetic scope

Two proposed shortcuts can be tested without making further descent
choices. Neither constructs the missing integer lift.

First, a cover of the base cannot exactify a ramified component. For
a connected smooth compact embedded spectral variety finite over a
projective base, write
\[
 \chi(\gamma)=\int_\gamma\operatorname{Re}\lambda_Y.
\]
Then
\[
 \chi|_{\ker(\pi_1Y\to\pi_1X)}=0
 \quad\Longleftrightarrow\quad \pi\text{ is étale}.
 \tag{74}
\]
Indeed, the cover of \(X\) associated with the image of \(\pi_1Y\)
is finite: the lifted finite map from compact \(Y\) is both open
and proper, hence surjective. If \(\chi\) descends to this cover,
Kähler Hodge theory represents it by the real part of a holomorphic
form \(\beta\). The form \(\lambda_Y-\pi^*\beta\) has exact real
part and is zero. The embedded spectral variety then lies in the
graph of \(\beta\), forcing the lifted finite map to have degree
one. This proves (74); the converse is immediate.

The source period cover does have a proper real primitive, but its
cotangent projection repeats the same compact Lagrangian infinitely
many times. It is a nonproper immersion, so the checked exact
realization theorems do not apply to it directly. A one-sided lattice
and compatible deck comparisons remain additional data. See
[the exact-cover audit](exact_period_cover_quantization_scope.md).

Second, finite-dimensional coefficient operations cannot produce
the requested single microstalk. If \(H\) is a bounded constructible
\(k\)-sheaf on \(X\times S^1\) with finite-dimensional stalk
cohomology and only the prescribed positive front as nonzero
microsupport, then, for connected \(Y\),
\[
                        \chi(\mu H)=0.
 \tag{75}
\]
At a generic circle fiber, the Euler characteristic of each
microstalk is the difference between the Euler characteristics on
its adjacent arcs. The sum telescopes to zero, while all root
microstalks have the same Euler characteristic on connected \(Y\).
The desired \(B\)-lattice avoids (75) because its ordinary
\(k\)-stalks are infinite dimensional. The finite arithmetic tower
does not provide a shortcut: its Bockstein is a morphism in the
mixed-characteristic derived category, not the \(k\)-linear
unit self-extension needed to split \(\mu Q\). See
[the coefficient calculation](finite_coefficient_operations_and_microlocal_euler.md).

Finally, compact holomorphic spectral geometry and integral real
periods alone do not force even ramification. The existing degree-two
example has an integral phase and a section \(\delta:T\to Y\) with
\[
                         R_\pi\cdot\delta(T)=1.
 \tag{76}
\]
It also has a characteristic-two quantization; it does not supply
the mixed-characteristic arithmetic \(P\) and universal \(Q\) of
Section 36. Thus (76) does not contradict that section's implication.
It shows why its arithmetic comparison cannot be replaced by a
claim about all finite holomorphic Lagrangians. The general tangent
identity gives only
\(2([TY_{\mathbf R}]-\pi^*[TX_{\mathbf R}])=0\) in real
\(K\)-theory, and finite duality makes only
\(\operatorname{Nm}(\omega_{Y/X})\) a square. See
[the geometric verification](geometric_square_root_shortcut_audit.md).

## 38. Finite action coordinates give complete root paths

There is a way to continue individual roots through the apparent
critical points encountered in Section 29. It uses a finite analytic
map, rather than a smooth vector field on the normalized source.

On the ordered-pair space \(P=Y\times_XY\), let
\(p=(y_t,y_s)\) have distinct endpoints. Write the actual local
complex action and covector difference as
\[
 dZ=b_1\,dx_1+b_2\,dx_2,
 \qquad (b_1,b_2)=\xi_t-\xi_s.
\]
Choose a coordinate with \(b_1(p)\ne0\) and shrink until it is a
unit. Then
\[
                  (Z,x_2):P\longrightarrow\mathbf C^2
 \tag{77}
\]
has finite flat local representatives. To prove finiteness, a curve
in a fiber of (77) would satisfy \(0=dZ=b_1dx_1\), hence would lie
in a fiber of the finite map to \(X\). This is impossible. The
fiber product is reduced and Cohen--Macaulay because it is finite
flat over the smooth base and generically étale; flatness of (77)
then follows from the same dimension and Cohen--Macaulay property.

Normalize the reduced inverse image of a line with fixed \(x_2\).
Every straight action segment
\(Z(u)=Z(0)+e^{i\theta}u\) in a compact target window lifts from
every prescribed source branch. Although the source lift can have
a Puiseux parameter at ramification, its base projection is \(C^1\):
\[
 \frac{dx_1}{du}=\frac{e^{i\theta}}{b_1},
 \qquad \frac{dx_2}{du}=0.
 \tag{78}
\]
This includes a target line contained in the discriminant of (77).
It does not require the two-dimensional map to be generically étale
on that particular line. See
[the local proof](finite_action_coordinate_lifts.md).

Choosing a covector component comparable to
\(a=\|\operatorname{Re}(\xi_t-\xi_s)\|\) in a finite base atlas
gives a constant \(C\), independent of the pair, such that each
chosen segment satisfies
\[
                         a\,\|x'(u)\|\le C.
 \tag{79}
\]
The permissible local step size need not be uniform near the
diagonal. The uniform cost estimate is enough to recover it after
the angle condition is used.

Indeed, start with a compact finite collection of genuine connector
labels whose actions lie on a positive compact interval of
\(e^{i\theta}\mathbf R_{>0}\). Fix \(T\ge0\), and form the
endpoints of **all finite prefixes** of the local paths (78) of
action time at most \(T\). Their weighted length is at most \(CT\).
Section 29 therefore places their closure in a compact part of the
connector cover, before any assumption of continuation to time
\(T\).

At a diagonal limit the action would be a genuine element of
\(\Gamma=\operatorname{Per}(\lambda_Y)+\mathbf Z\). But its value
would still lie on the positive chosen ray, contrary to
\(\Gamma\cap e^{i\theta}\mathbf R=\{0\}\). Thus the compact
closure avoids the diagonal and has \(a\ge a_*>0\). Cover it by
finitely many inner proper representatives of (77), with positive
target margins inside outer representatives. The minimum margin
supplies one positive next-step size. Every prefix can consequently
be extended to time \(T\) using finitely many segments.

This proves global finite-time existence of exact-ray root paths
through arbitrary ramification, retaining the actual connector
labels. An incoming normalization branch can be retained by making
the same construction after the finite normalization of \(P\).
The projected paths have bounded speed on each fixed finite-time
reachable set. See
[the global path theorem](global_exact_ray_rootwise_continuation.md).

These maps are still ramified: locally
\(\Omega_{P/X}=\Omega_{P/(Z,x_2)}\). In particular (78) does not
choose the outgoing branch or give a continuous choice of paths
from all starting points. The theorem removes a geometric
continuation obstruction. Constructing compatible maps on the
full Milnor coefficient packets, and realizing the actual descent
defect with its labelled side neutralizations, remain separate
steps.

## 39. Proper action packets have coherent local continuation

The finite coordinate (77) also supplies a genuine local cochain
construction. Retain the supplied complex difference object
\(C=C_{\mathrm{diff},\gamma}\) and its complete normalization.
After shrinking the parameter neighborhood
\(B\subset\mathbf C_z\times\mathbf C_{x_2}\), choose a fixed
closed disc \(D\) in the \(x_1\)-plane containing the entire
critical packet, and a contractible cap \(E\subset D\) disjoint
from it. Both sets have regular boundary collars. Set
\[
 \mathcal V=
 \operatorname{Cone}\left(
 Rp_{D*}(C|_{D\times B})\longrightarrow
 Rp_{E*}(C|_{E\times B})\right),
 \qquad
 \mathcal V_b=R\Gamma(D,E;C_b)[1].
 \tag{80}
\]
Then \(\mathcal V\) is a local system of finite complexes on
\(B\), including its ramified parameters. Indeed, every nonzero
stationary covector of \(C\) has \(x_1\)-component
\(-\ell\circ b_1\ne0\). It cannot be a pullback of a parameter
covector. The projections in (80) are proper and the boundary
collars contribute only \(x_1\)-normal covectors, so their direct
images have zero nonzero microsupport. The usual complete-packet
Morse calculation places (80) in degree zero with rank
\(\dim V_s\dim V_t\).

Relative cochain restrictions from \((D\times I,E\times I)\)
to the two endpoints of a parameter interval \(I\) are
quasi-isomorphisms. Their span gives derived continuation; a
parameter square supplies the coherent prism homotopy. This uses
one proper family and the full packet, so it requires no choice
among outgoing Puiseux branches. Actual coefficient and ancestor
comparisons already defined on these domains commute with it.

There is also a common-domain identity for full generating-family
value objects. For a difference phase \(H(x_1,x_2,q)\) with \(H_{x_1}\)
a unit on its entire small auxiliary domain, solve
\[
 H(x_1,x_2,q)=z
 \quad\Longleftrightarrow\quad x_1=T(z,x_2,q).
 \tag{81}
\]
On a common proper auxiliary domain the two incidence
hypersurfaces, their fiber cochains, and their normalization arrows
are identical. One must carry the same normalization through this
identity. Replacing it by a fresh critical-value reduction can
discard a regular background extension.
Applying this identity to the convolution object
\(C_{\mathrm{diff},\gamma}\) requires an actual comparison with
the full phase object, including its end maps. The direct proof of
(80) uses the supplied difference object itself and requires no
such identification.

Moreover, (80) is not yet a continuation theorem for the actual
gain coefficients. Even for \(H=x_1\), \(\theta=0\), and a disc
of radius \(R\), the aligned gain sheaf is
\[
 B_a=k_{\{\operatorname{Im}x_1=0,\ a<\operatorname{Re}x_1\}}|_D.
 \tag{82}
\]
A cap \(E\) near \(iR\) gives \(\mathcal V_0=k\) in (80)
but \(R\Gamma(D,E;B_a)[1]=0\) for \(|a|\ll R\). A forward
cap near \(+R\) instead gives \(k\). Thus an arbitrary regular
cap gives the local system (80), while the comparison with (82)
requires the correct forward boundary condition.

There is also no simultaneous completeness assertion hidden in
(81). For \(H=x_1\), independent discs of radii \(R\) for
\(x_1\) and \(S\) for \(z\) would need \(R<S\) to contain all
original critical values, and \(S<R\) to contain all exchanged
critical values. Local comparisons therefore use nested windows.
They do not replace the original whole-value-line normalization by
constancy on a small action-parameter disc.

The boundary comparison has an exact functorial form. Let
\(\mathfrak R_{D,E}\) denote relative \(x_1\)-cochains, let \(i\)
include the original aligned value line, and retain all its end
collars in
\(K_{\mathrm{all}}=\mathfrak R_{D,E}(i^{-1}C)[1]\).
Write \(P_{\mathbf R}(F)=\operatorname{Cone}(p^{-1}Rp_*F\to F)\)
for removal of the whole-line constant part, and
\(\mathsf L(F)=F*k_{[0,\infty)}\) for the original closed-cap
projector. Proper Fubini with the retained collars gives
\[
 \mathfrak R_{D,E}(\mathscr B)[1]
       \simeq \mathsf L P_{\mathbf R}(K_{\mathrm{all}}).
 \tag{83}
\]
If \(K_{\mathrm{all}}\) has only nonnegative action covectors and
vanishes on both distant ends, the right side is
\(K_{\mathrm{all}}\). For the top cap in the linear example it
is instead necessary to keep the projector:
\(K_{\mathrm{all}}=k_{[-R,R]}\) has the wrong right boundary
direction. The forward cap gives \(k_{[-R,r)}\), which has the
required directions. See
[the common-domain and action-cap audit](proper_phase_exchange_and_action_caps_audit.md).

The proper packet (80) and its coherent continuation are constructed
in [the local packet proof and cap test](local_action_packet_relative_continuation.md).
The required forward comparison, including the actual gain maps
and their quotients, is proved in the next section. The arbitrary
cap counterexample above explains its boundary hypothesis.

## 40. Forward collars preserve the actual gain maps

For a separated pair of whole endpoint blocks, choose a complex
base coordinate \(w=u+iv\) and transverse coordinate \(y\) with
\[
 dZ=e^{i\theta}\beta\,dw+b_2\,dy,
 \qquad |\beta-1|<1/8,
 \qquad \operatorname{Im}(e^{-i\theta}z_0)=0.
 \tag{84}
\]
The hypotheses concern every pair in the chosen blocks. They allow
arbitrary ramification within either block. Normalize the reduced
finite curve over each fixed \(y\), and lift radial segments of the
\(w\)-plane. Integration on these lifts gives, uniformly over all
branches,
\[
 |Z-z_0-e^{i\theta}w|\le\delta+\varepsilon|w|,
 \qquad \delta\le R/8,\quad\varepsilon<1/8.
 \tag{85}
\]
Consequently the aligned critical locus misses the horizontal
faces of the square \(D=[-R,R]^2\), at every real action value.
Use its full forward collar
\(E=D\cap\{u\ge r\}\), where \(R/2\le r\le3R/4\).

The relative kernel is
\(k_{[-R,r)}\boxtimes k_{[-R,R]}\). Its two vertical boundary
conormals are both \(\nu\,du\), \(\nu\ge0\). In the proper
microsupport calculation for \(K_{\rm all}\) of Section 39, a
stationary contribution at either vertical face therefore has
\[
 \tau_a=\frac{\nu\operatorname{Re}(1/\beta)}{\cos\theta}\ge0.
 \tag{86}
\]
The horizontal faces contribute none because of (85). The remaining
parameter covectors satisfy \(\|\xi_y\|\le C\tau_a\), so fixed
parameter restrictions are also noncharacteristic. On each distant
action end the input is a local system on the contractible pair
\((D,E)\), and its relative cohomology vanishes. Thus (83) gives
the canonical comparison
\[
 \mathfrak R_{D,E}(\mathscr B)[1]\simeq K_{\rm all}.
 \tag{87}
\]
This uses the original whole-line normalization and its actual cap
maps. On a smaller central action interval \(J\), both sides are
the complete-packet local system of Section 39. See
[the forward-rectangle proof](forward_rectangle_gain_packet_criterion.md).

The persistence maps in (87) can also be identified, rather than
merely the objects. For \([\ell,u]\subset J\), use the closed
triangle \(\Sigma=\{\ell\le a\le a+h\le u\}\). The two
pullbacks of \(\mathscr B\) embed in the same pullback of the
ambient coefficient sheaf. Gain monotonicity gives one actual
family of inclusions
\[
 \mathscr B(a+h)\longrightarrow\mathscr B(a),
 \qquad \Phi|_{h=0}=\mathrm{id}.
 \tag{88}
\]
Proper relative cochains turn this into a morphism between local
systems on \(\Sigma\). Restriction to its zero-width edge
determines that morphism: it is the canonical transport from
\(a+h\) to \(a\). Its cone is zero on the entire triangle.
Therefore
\[
 \mathfrak R_{D,E}
   (\mathscr B/T_h^{-1}\mathscr B)=0
 \quad\text{whenever }[a,a+h]\subset J.
 \tag{89}
\]
This is the actual quotient sheaf, with its actual inclusion, and
the statement holds in families through ramification. Higher
increment simplices give the composition coherences. A literal
cochain primitive still requires a cochain model; no neutralization
of an arbitrary global obstruction is being inferred. See
[the gain-band contraction](forward_packet_gain_band_contraction.md).

## 41. Reduced input comparisons determine extracted difference packets

The full-value ancestor mismatch of Section 34 does not prevent
comparison of these proper relative packets. There are two reasons.
First, if an outer value disc contains all critical values over a
compact base pair and its boundary is regular, then
\(Rp_{z*}C\) on that disc is locally constant in the base. Hence
the background removed by the actual reduction arrow
\[
 C\longrightarrow
 \operatorname{red}_{D_z}C
   =\operatorname{Cone}(p_z^{-1}Rp_{z*}C\longrightarrow C)
 \tag{90}
\]
has zero relative cohomology on the contractible forward pair.
The arrow (90) induces an equivalence after \(\mathfrak R_{D,E}\).
This is a canonical equivalence from an actual map, not a rank
calculation.

Second, the reduced difference convolution can be recovered from
the full reduced critical-value objects of its inputs. At the base
center, write their distinct critical values as \(c_i,d_j\).
Choose disjoint source discs of radius \(r\) and target discs of
radius \(3r\), with all critical values within \(r/100\) of their
centers. Make \(r\) smaller than the nonzero input and output
separations. Cut off each input by extension by zero from these
discs. The actual cutoff convolution maps to the original ordinary
convolution.

Near a chosen output \(z_0\), the cone of this map is locally
constant. Any new finite stationary pair must use a cutoff circle.
For pairs whose central difference is \(z_0\), the source-circle,
target-circle, and two-circle contributions stay respectively at
least \(r-r/100\), \(3r-r/100\), and \(2r\) away from \(z_0\).
Other pairs are excluded by their center gap. The original radial
collars control ordinary convolution at infinity. Replacing either
cutoff input by its actual central reduction also has locally
constant cone after convolution, by the same estimates. For the
source, apply Verdier duality to the reduction map before its
specified normalization; its arrow reverses.

This constructs actual zigzags with locally constant cones from
the original difference object to the finite convolution sum of
the reduced inputs. Every pair with
\(d_j-c_i+\gamma=z_0\) must be retained, even when several pairs
have the same output. Output reduction, or the proper relative
functor directly, kills the cones. Thus actual comparisons of the
full reduced input sheaves on common value discs induce comparisons
of the extracted difference packets. No full Thom--Sebastiani
identification is used. See
[the stationary-excision proof](stationary_excision_for_reduced_difference_packets.md).

Coincidence of output values does not imply that one forward
direction works for all summands. The actions \(z_0+w\) and
\(z_0-w\) illustrate this. Apply Section 40 to the entire sum only
when (84) holds for it. Otherwise use actual critical-point excision
of the reduced inputs, retain every resulting pair summand, and
extract each separated-block packet with its own forward pair.

Common small value discs, the actual stable generating-family
comparisons, and the functorial zigzags give compatible maps for
finitely many ancestors. For a fixed packet, forward directions
vary in a small convex admissible family; different rectangle and
collar choices compare through common refinements on a smaller
central action window. Proper parameter families give the higher
homotopies. All maps retain the full complex primitive translations
and genuine endpoint labels. See
[the overlap and refinement proof](forward_packet_overlap_and_refinement.md).

These statements compare extracted coefficient packets. They do
not identify arbitrary unreduced value sheaves, produce a
pointwise map of every original lattice stalk, or manufacture the
labelled side cochains of the obstruction comparison.

## 42. What an integer-order side neutralization must accomplish

There is a useful precise test for the remaining source data.
Retain the genuine period group \(\Gamma\), put
\(\Gamma_0=\ker(\operatorname{Re}:\Gamma\to\mathbf Z)\), and
work first over \(A=\mathbf F_2[\Gamma_0]\), with
\(T=e^1\). Supplied genuine labelled initial comparisons can be
corrected through the noninteger layers without specializing these
labels. At the first integer, the actual obstruction coefficient
sheaf has a residue map
\[
 \rho:\widetilde C\longrightarrow
       D=\pi_*A_Y\,T
 \quad\text{inducing }R\Gamma(\widetilde C)\simeq R\Gamma(D).
 \tag{91}
\]
As a \(k\)-sheaf, \(D\) splits into the monomials \(e^\gamma\)
with \(\operatorname{Re}\gamma=1\). Genericity of the angle means
none has \(\operatorname{Im}(e^{-i\theta}\gamma)=0\), so
\(D=D_+\oplus D_-\). This splitting is \(k\)-linear; it is not
in general a splitting into \(A\)-submodules.

For an actual angular side sequence
\(0\to\widetilde C\xrightarrow{\iota}E_+\oplus E_-
\to\widetilde{\mathcal A}\to0\), the side residues fit into
the split sequence \(0\to D\to D_+\oplus D_-\to0\).
Consequently the connecting map
\(H^1(\widetilde{\mathcal A})\to H^2(\widetilde C)\) is zero.
Explicitly, actual side cochains satisfying
\(\delta\beta=\iota\widetilde c\) would give
\[
 d=\rho_+\beta_++\rho_-\beta_-,
 \qquad \delta d=\rho(\widetilde c).
 \tag{92}
\]
After specializing the labels, this is a primitive for the first
integer obstruction \(\alpha\) of Section 36. Thus producing
these side cochains already supplies the difficult diagonal
cancellation; it does not follow just from (89).

Nor does angular matrix factorization supply (92). At an
unramified point with phase gap \(0<u<1\), the two positive-gain
matrices \(1+E_{12}\) and \(1+TE_{21}\) have commutator
\[
 [1+E_{12},1+TE_{21}]
   =1+T(E_{11}+E_{22})\pmod{I_{1+h}},
 \qquad 0<h<\min(u,1-u).
 \tag{93}
\]
Their diagonal defect survives refactorization. This is an
algebraic test for the missing homotopy, not a counterexample
arising from the spectral atlas. See
[the labelled integer-residue calculation](labelled_first_integer_side_residue.md).

The direct construction therefore now has proper, filtered,
coherent local target-packet comparisons through arbitrary
ramification. The remaining global task is to construct the
actual labelled obstruction-source neutralizations, including
(92), and to make their choices compatible at every integer order.

## 43. Composition must retain the diagonal value objects

There is a multiplicative distinction between the two reductions
used above. For \(p:U\times\mathbf C\to U\), a value-constant
background \(p^{-1}L\) satisfies
\[
 (p^{-1}L)*C=p^{-1}(L\otimes Rp_*C),\qquad
 (p^{-1}L)*_!C=p^{-1}(L\otimes Rp_!C).
 \tag{94}
\]
Thus value-constant backgrounds form a convolution ideal. For the
supplied Milnor objects, the cone of the actual comparison
\(C*_!D\to C*D\) is also value-constant: its radial infinity
collar is locally constant in both the base and output value.
After value normalization the two convolutions agree.

On normalized objects use
\(C\odot D=(C*D)[1]\), with unit
\(J_0=j_!k_{\mathbf C\setminus0}\). Set
\(C^\vee=\operatorname{rev}^{-1}\delta C\). The ordinary
Verdier pairing, proper trace in the value variable, and the
\(!\)-to-\(*\) comparison give actual evaluation and
coevaluation maps
\[
 C^\vee\odot C\longrightarrow J_0,
 \qquad J_0\longrightarrow C\odot C^\vee.
 \tag{95}
\]
Their two-convolution adjunction identities become the triangle
identities after the value-constant backgrounds are killed.
In particular the genuine difference objects have associative,
unital composition
\[
 C_{tu,\gamma_2}\odot C_{st,\gamma_1}
       \longrightarrow C_{su,\gamma_1+\gamma_2}.
 \tag{96}
\]
It is contraction of the common middle factor, and retains the
full complex labels. A diagonal return of label \(\gamma\)
remains the value-singular object \(J_\gamma\).

Stationary excision can be applied to an entire finite composition
diagram. Choose the cutoff radii of its input occurrences to be
superincreasing: each radius exceeds the sum of its predecessors,
the total critical-value variation, and the output radius. Then
no tuple involving an artificial cutoff circle has the selected
output sum. Both parenthesizations use one proper multiple-input
diagram. For a repeated middle block, use the same actual full-disc
comparison \(q:C\to R\); the pairing identity
\[
 \operatorname{ev}_C(Dq\otimes1)
          =\operatorname{ev}_R(1\otimes q)
 \tag{97}
\]
compares the evaluations on their common anti-diagonal before
taking proper trace. Thus the existing reduced input comparisons
provide coherent value-germ composition diagrams, including units,
for finitely many ancestors and genuine labels. This is stronger
than comparing the separate extracted packets. See
[the value-composition construction](value_composition_and_relative_packet_failure.md).

In contrast, spatial relative extraction kills every complex
pulled back from the value plane, including \(J_0\) and every
\(J_\gamma\). Its kernel is not an ideal. For a separated linear
action \(Z\),
\[
 \mathfrak R(J_0)=0,
 \qquad
 \mathfrak R(J_0\odot J_Z)=\mathfrak R(J_Z)\ne0.
 \tag{98}
\]
The failure occurs in genuine positive lattice gains as well.
For \(0<\operatorname{Re}Z<1\), take
\(M=E_{12}\), \(N=TE_{21}\). Then
\[
 MN=TE_{11},\qquad (MN)M=TE_{12}.
 \tag{99}
\]
The intermediate value kernel is \(J_1\), killed by spatial
relative cohomology, whereas the last one is \(J_{1+Z}\), whose
separated packet is nonzero. A diagonal contribution discarded
in an earlier product can therefore return in a later one.

Consequently (89) is a propagation result for supplied additive
packet classes. It does not supply a multiplicative quotient in
which the global gluing calculation can be completed. Equations
(95)--(97) retain the missing information, but constructing an
actual global module or the scalar homotopy (92) is still required.

## 44. A splitting gives the first coefficient lift, not a full tower

The global adjunction of Section 36 gives a precise alternate
formulation of the higher problem. Suppose a framed splitting
\(\mu Q=k_Y[1]\oplus k_Y\) has been supplied, with projections
\(q,p\). It determines a class
\[
 \beta\in\operatorname{Ext}^1_N(Q,Q),
 \qquad p[1]\mu\beta=q.
 \tag{100}
\]
Its ordinary extension \(0\to Q\xrightarrow iF_2\xrightarrow jQ
\to0\), with \(t=ij\), has free \(k[t]/t^2\)-stalks and
the required first local microlocal coefficient model. The next
obstruction is the Yoneda square \(\beta^2\), not merely the
existence of the splitting in (100).

More precisely, in the chosen splitting write
\[
 \mu\beta=
 \begin{pmatrix}\eta&\kappa\\1&0\end{pmatrix},
 \qquad \eta\in H^1(Y,k),\quad\kappa\in H^2(Y,k).
 \tag{101}
\]
Adjunction identifies the residues of \(\beta^2\) with
\((\kappa,\eta)\). The local exterior-algebra model fixes the
unit entry in (101); it does not determine its upper row.
Changing a splitting can change the square, but for arbitrary
classes of \(H^1(Y,k)\) this also depends on their commutator
with \(\beta\). It cannot be computed from the additive
adjunction alone.

This distinction persists even when the first splitting is
unique. For the oriented circle bundle
\(p:E=\mathbf{RP}^3\to S^2\) of Euler class two, take
\(Q=k_E\) and \(\mu=Rp_*[1]\). Relative duality gives the
same form of global adjunction. Its microlocal triangle splits
uniquely over \(k=\mathbf F_2\), but the class (100) is
\(u\in H^1(E,k)\), with \(u^2\ne0\). Equivalently the
monodromy \(1+t\) of the first lift cannot lift past \(t^2\):
an order-two group element cannot act by
\(1+t+b t^2\) over \(k[t]/t^3\). This is a topological
countermodel to a formal inference, not a spectral counterexample.

There is nevertheless an explicit construction from the full
coherent datum. In a finite cellular dg model choose a projective
complex \(P^\bullet\) representing \(Q\). Degree-one global
endomorphisms \(a_n\), with \([a_1]=\beta\), satisfying
\[
 d a_n+\sum_{i+j=n}a_i a_j=0\qquad(n\ge1)
 \tag{102}
\]
give the completed sheaf complex
\[
 \mathcal F=
 \left(P^\bullet[[t]],\ d_P+\sum_{n\ge1}t^n a_n\right).
 \tag{103}
\]
These equations specify a coherent action of the exterior algebra
with a degree-one generator, rather than only its first cohomology
class. At a stalk, cancellation of unit differential entries over
the local coefficient ring makes every finite quotient of (103)
a free module in degree zero. The same finite cellular model makes
the limit an ordinary sheaf with free \(k[[t]]\)-stalks. Its
microlocal differential is \(t\) times a unit by (100); thus it
has microstalk \(k\), and its localization is a \(k((t))\)-local
system. The precise period normalization is discussed in
[the splitting and completed-construction note](first_splitting_and_higher_koszul_obstructions.md).

Equations (102) provide a concrete sufficient algebraic target for
global gluing. Neither the splitting itself nor the local circle
calculation supplies their higher solutions for the actual \(Q\).

## 45. Complex contactification reduces to the correct real front

There is also a geometric route to the same realization problem.
Choose a tubular open neighborhood \(U\) of \(Y\) in \(T^*X\),
with \(Y\hookrightarrow U\) a homotopy equivalence. Let
\(P:\pi_1(U)\to\mathbf C\) be the period character from \(Y\),
and form the holomorphic affine-line torsor
\[
 V=(\widetilde U\times\mathbf C)/\pi_1(U),
 \qquad\gamma(u,z)=(\gamma u,z+P(\gamma)),
 \qquad\alpha=dz-\lambda.
 \tag{104}
\]
The deck action on \(\widetilde U\) makes this quotient Hausdorff
even when the period image is nondiscrete. A primitive on the
lifted \(Y\) gives a compact complex Legendrian section
\(\Lambda\subset V\).

Integral real periods give the actual reduction
\[
 r:V/\mathbf Z\longrightarrow U\times S^1,
 \qquad [u,z]\longmapsto(u,[\operatorname{Re}z]),
 \qquad
 \operatorname{Re}\alpha=r^*(ds-\operatorname{Re}\lambda).
 \tag{105}
\]
The fibers are imaginary Reeb orbits, and the image of
\(\Lambda\) is exactly the prescribed real lift \((y,f(y))\).
Thus a wrong choice of contactification is not the issue.

For \(0<|\theta|<\pi/2\), translation by \(ue^{i\theta}\)
is disjoint from the original section upstairs. On a fixed compact
sector of complex symplectization covectors \(\tau\) about the
positive real direction, its real contact Hamiltonian
\(\operatorname{Re}(\tau e^{i\theta})\) is uniformly positive.
Compactness gives a compactly supported contact isotopy agreeing
with this translation near any specified finite trace.

After (105), however, the translation is the real Reeb motion
\(s\mapsto s+u\cos\theta\). It returns to the original lift at
\[
                         u=n/\cos\theta,
                         \qquad n=1,2,\ldots.
 \tag{106}
\]
The established complex microsheaf construction supplies the
rank-one microlocal object upstairs, but not an ordinary
\(B\)-lattice realization across (106). An infinite imaginary
escape cannot replace this step: ordinary direct image need not
commute with that limit. Uniform increasing real-action weights
can control an escaping tail modulo each \(t^N\), but its actual
weighted maps must first be constructed.

A sufficient version of this route would therefore construct
compatible ordinary reductions identified locally with
\(F_i/t^NF_i\), retaining their full maps at every finite order.
Their microstalks must include the Tor contribution
\(k\oplus k[1]\); deleting the returned microstalk is not such
a construction. See
[the contactification and realization audit](complex_contact_reduction_and_periodic_realization.md)
for the finite positive motion, the elementary limit test, and
the precise scope of the checked complex-contact results.

At finite order the elementary reduction itself has a correct
one-sheet model: the proper direct image of \(k_{[0,n)}\) under
\(\mathbf R\to S^1\) has maps \((\mathrm{id},J_n)\), where
\(J_n\) is one nilpotent Jordan block. Its canonical period map
is \(J_n\), so both stalks are free rank one over \(k[t]/t^n\).
A tilted finite complex interval has the same reduction. Extending
this by taking constant sheaves directly on a branched source fails
even in the Airy chart: it loses a sheet at the branch point away
from the front. The global construction must retain the relative
Milnor cohomology. This finite test and the precise first extension
required at \(n=2\) are recorded in
[the finite complex-double calculation](finite_complex_double_jordan_test.md).

## 46. Independent finite-order realizations suffice

The coefficient field \(k=\mathbf F_2\) gives a useful reduction
of the remaining existence problem. Fix one finite triangulation of
\(N\) adapted to the local Milnor lattices and a finite cover by
spatial charts times the full circle. For each \(n\), let \(S_n\)
be the set of ordinary \(R_n=k[t]/t^n\)-sheaf diagrams, with a
basis at each cell and actual local identifications with
\(F_i/t^nF_i\). These identifications retain the entire local
diagram and its geometric period.

Each \(S_n\) is finite: all its data are finitely many matrices
over the finite ring \(R_n\). Ordinary coefficient reduction gives
\[
                         S_{n+1}\longrightarrow S_n.
 \tag{107}
\]
The maps need not be surjective. Nevertheless, if \(S_n\) is
nonempty for arbitrarily large \(n\), the finite-branching tree of
successive reductions has an infinite path. This produces compatible
diagrams and compatible local identifications. Their entrywise limits
give a finite cellular \(B\)-sheaf diagram, and the limits of the
local identifications are invertible over \(B\). Thus the result
is an ordinary sheaf locally isomorphic to each \(F_i\), with the
required rank, microstalk, localization, and exact period.

In particular, a finite-order geometric construction may choose its
angle and auxiliary comparison data separately for every \(n\).
Its final output must still be an ordinary sheaf with the fixed
local Milnor models. A microsheaf in a quotient category, or a
partial wall diagram with additional singular support, does not
meet that requirement. The remaining task can therefore be stated
as separate finite-order existence; it is not necessary first to
construct comparison homotopies compatible at all orders. See
[the finite-coefficient compactness proof](finite_order_existence_and_adic_compactness.md).

## 47. The enhanced period eliminates the second obstruction's H¹ component

The actual geometric period gives more information than the additive
adjunction used in Section 44. Write \(G=\mu^r\), and let \(u,v\)
be the unit and counit of \(\mu\dashv G\). The natural period
triangle \(\mathrm{id}\xrightarrow T\mathrm{id}\xrightarrow uG\mu\)
contains a specified homotopy \(uT\simeq0\). Composing its
restriction to \(G\) with \(Gv\) gives a natural nullhomotopy
\(T_G\simeq0\), by the adjunction triangle identity.

On \(E=R\operatorname{Hom}_N(Q,Q)\), the period is a degree-zero
Hochschild cocycle. Kill its zeroth component using that
\(T_Q=0\). Its first component induces a degree-minus-one
derivation \(\mathscr D\) of \(H^*(E)\); the second component
supplies its Leibniz homotopy. The construction is independent of
the chosen nullhomotopy because \(\operatorname{Ext}^{-1}(Q,Q)=0\).
The natural nullhomotopy on \(G\) and the normalized period
derivative of the first extension give
\[
 \mathscr D(\iota a)=0,\qquad \mathscr D(\beta)=1,
 \qquad \iota=G_*:H^*(Y,k)\longrightarrow H^*(E).
 \tag{108}
\]

For a supplied first splitting, adjunction decomposes
\(H^j(E)=\iota H^j(Y,k)\oplus\iota H^{j-1}(Y,k)\beta\).
Since \(\mathscr D(\beta^2)=\beta+\beta=0\), the square is
\(\iota\kappa\) for a unique \(\kappa\in H^2(Y,k)\).
Thus \(\eta=0\) in (101). The commutator with \(\beta\)
induces a degree-one derivation \(\Delta\) of \(H^*(Y,k)\),
with \(\Delta^2=0\) and \(\Delta\kappa=0\), and the exact
change under \(\beta\mapsto\beta+\iota a\) is
\[
                    \kappa\longmapsto\kappa+\Delta a+a^2.
 \tag{109}
\]
In the earlier matrix notation this proves \(r(a)=a\) and
\(s(a)=\Delta a\), without asserting that all spectral
cohomology acts centrally.

The integral circle phase supplies a concrete homotopy for its
own mod-two square: if \(n_{ij}\) is its integral Čech cocycle,
then \(\delta\binom{n_{ij}}2=(n\bmod2)^2\). Its action is
ambient and hence central, so this change leaves \(\kappa\)
unchanged. The period calculation likewise supplies a homotopy
for the derivative of \(\beta^2\), not for \(\beta^2\) itself.
The first splitting and the remaining \(H^2\) class have not been
constructed away. See
[the geometric-period calculation](geometric_period_derivation_and_second_obstruction.md)
for the enhanced natural transformations and the explicit cochain
identity.

## 48. An angular boundary quotient does not provide a period lift

Before spatial packet extraction there is a valid multiplicative
angular construction. For the full finite constructible value
objects, let \(\Sigma(C)\) denote their relative critical-value
support, including all genuine labels. Proper stationary addition
gives \(\Sigma(C\odot D)\subset\Sigma(C)+\Sigma(D)\).
Consequently, with \(\eta(z)=\operatorname{Im}(e^{-i\theta}z)\),
the objects supported in \(\eta\ge0\) form a unital monoidal
category and those supported in \(\eta>0\) form a tensor ideal
inside it. Their quotient
\[
                    \mathscr V_{\ge0}/\mathscr V_{>0}
 \tag{110}
\]
is a unital monoidal boundary category. There is an analogous
negative-side quotient. This uses whole supplied value objects,
not a projection of their selected critical stalks.

The restriction to one side is essential:
\(J_c\odot J_{-c}=J_0\), so killing \(J_c\) by a monoidal
quotient defined on both sides would kill the unit. The positive
real-gain example \(M=E_{12}\), \(N=tE_{21}\) also shows the
failure after truncation: a side projection can discard an input
while retaining \(MN=tE_{11}\), or discard this diagonal while
retaining \((MN)M=tE_{12}\).

Moreover the generic-angle diagonal period \(J_1\) is strictly
on one side. Its side's boundary quotient kills it. Thus (110)
retains the zero-action unit but removes the circle parameter
whose first integer layer carries the obstruction. A flat object
in this boundary category does not supply an ordinary
\(k[t]/t^n\)-lift. Such a lift still needs actual same-side
comparison data and primitives of their successive degree-two
defects. Across a holomorphic wall the original nonconstant
critical-value graph itself meets both sides, so these comparison
data are not already supplied by (110). The proof and finite
positive-gain calculations are in
[the one-sided angular quotient note](one_sided_angular_quotient_and_rectification.md).

## 49. Whole branch-tube models with arbitrary ramification

There is now an actual branch object beyond the Airy case. Let a
compact smooth reduced branch component be disjoint from the other
branch components. A finite étale cover of its tube labels the cycles
of its meridian monodromy. Each labeled ramified block is a cyclic
cover \(\pi:Y_T\to T\) of degree \(m\), with deck generator
\(\iota\), ramification curve \(R\), and normal action
\(\zeta=\exp(2\pi i/m)\).

Average the holomorphic forms, in characteristic zero, to obtain
\[
 \pi^*\alpha=\frac1m\sum_{j=0}^{m-1}\iota^{j*}\lambda.
\]
Since the tube retracts onto \(R\), the closed form
\(\lambda-\pi^*\alpha\), which restricts to zero there, has a
single-valued holomorphic primitive \(H\) with \(H|_R=0\).
In local coordinates \(\pi(z,w)=(z^m,w)\), cotangent embeddedness
gives \(H=c(w)z^{m+1}+O(z^{m+2})\), with \(c\) a unit.
The first Fourier component
\[
 H_1=\frac1m\sum_{j=0}^{m-1}\zeta^{-j}H\circ\iota^j
\]
therefore has divisor \((m+1)R\) and satisfies
\(H_1\circ\iota=\zeta H_1\).

Local roots \(u^{m+1}=H_1\) differ by constant roots of unity;
\(u\circ\iota=\zeta u\), so \(x=u^m\) is a local base coordinate.
These base roots form an actual finite étale torsor across the branch.
After trivializing it, \(x\) and \(u=H_1/x\) are global functions
with \(u^m=x\). Shrinking gives proper submersions to disks, with
compact connected fibers and central fibers the branch curves.
Consequently the complete holomorphic function \(H\), not just its
leading term, is constant on the \(u\)-fibers:
\[
                       H=h(u),\qquad
                       h(u)=u^{m+1}+O(u^{m+2}).
 \tag{111}
\]

Put \(p(u)=h'(u)/(m u^{m-1})\) and let \(U=p^{-1}\), which exists
because \(p'(0)=(m+1)/m\). The actual one-variable generating family
\[
                 \Phi(x;v)=xv+h(U(v))-vU(v)^m
 \tag{112}
\]
has \(\Phi_v=x-U(v)^m\), critical values \(h(u)\), and critical
covectors \(p(u)dx\). The original phase is restored by the
circle-valued center \(g=f-\operatorname{Re}h(u)\), which descends
smoothly to the base tube. Thus there is no division of the given
integral phase by \(m\).

The finite coordinate changes preserve (112) literally. For
\(x'=\epsilon x\), \(\epsilon^{m+1}=1\), one has
\(u'=\epsilon^{-1}u\), \(v'=\epsilon^{-1}v\), and
\(h_{\mathrm{new}}(s)=h_{\mathrm{old}}(\epsilon s)\). Substitution
gives \(\Phi_{\mathrm{new}}(x';v')=\Phi_{\mathrm{old}}(x;v)\).
Therefore actual Milnor pairs and their relative-cohomology lattices
descend, including their whole circle and period map.

For the outgoing wall data, the critical differences have leading
terms
\[
 h(\zeta^i u)-h(\zeta^j u)
          =(\zeta^i-\zeta^j)u^{m+1}+O(u^{m+2}).
\]
No three vertices of a regular polygon are collinear. Hence
noncommuting primary roots do not meet positively in a sufficiently
small punctured disk; each carrier consists of finitely many outward
germs. Parallel vanishing paths give bases of the same full Milnor
relative cohomology, and their elementary changes supply the actual
coefficients \(c_{ij}\in\mathbf F_2\). For \(m>2\), some are zero;
they are not assigned uniformly by analogy with Airy. Their product
with the sheet permutation is the identity because they are changes
of basis of one ambient cohomology space.

This proves an ordinary whole-tube model and a finite outgoing
presentation for every ramification index. The projected speed of a
primary in action parametrization is bounded by
\(C a^{-1/(m+1)}\), so it has a limiting endpoint on the ramification
curve. See
[the whole branch-tube proof](smooth_branch_higher_ramification_milnor_tube.md)
for the root-torsor normalization, properness, phase descent, and
literal cohomology maps. Singular or intersecting reduced branch
components are outside this tube construction.

## 50. Global gluing when the reduced branch divisor is smooth

Assume that the reduced branch divisor of \(Y\to X\) is a disjoint
union of smooth curves. There is no restriction on the degree or
on the ramification indices. The construction in
[the smooth-branch surface note](smooth_branch_surface_scattering_construction.md)
now supplies the global ordinary \(B\)-lattice with the given phase,
normalized microstalk \(k_Y\), and exact geometric period \(t\).

On the smooth Galois closure \(p:Z\to X\), let \(\omega_i\) be the
labeled pullbacks of \(\lambda_Y\), and let \(I\) be the subgroup
generated by divisorial inertia. The
[smooth-branch fibration theorem](smooth_branch_fibration.tex)
gives a \(G\)-equivariant proper map \(q:Z\to C\) to a smooth
projective curve, with connected fibers, such that every ramification
curve supports an entire multiple fiber and
\[
 \omega_i-\omega_j=q^*\eta_{ij}
 \quad\text{if }i,j\text{ lie in the same }I\text{-orbit}.
 \tag{113}
\]
All roots generated from branch seeds stay in one such orbit.
Cotangent embeddedness makes \(q\) a submersion away from the
finitely many branch fibers.

Only root Hom lines are descended to \(C\). Their characters are
the real periods of (113); surjectivity of
\(\pi_1(Z)\to\pi_1(C)\) proves that the curve periods are integral.
Their compositions and \(G\)-action descend as well. The original
sheet local system and its circle phase remain on \(X\), so no
global trace phase is divided.

A generic angle avoids every nonzero genuine charge at the finitely
many branch values and makes noncommuting carrier intersections
transverse. Every finite curve tree lifts to an actual surface
gradient tree using \((\ker dq)^\perp\); the integrable leaf speed
\(a^{-1/(m+1)}\) from Section 49 gives its branch endpoints. The
bounded-history theorem therefore gives finitely many genuine charge
germs at each action cutoff, and their carriers form a finite graph.

Section 49 supplies the actual initial coefficients on this graph.
Different local ramification cycles have disjoint index sets; extra
zero-charge germs between them receive coefficient zero. Generic-angle
transversality and the analytic-germ argument separate noncommuting
zero germs in a sufficiently small punctured disk. The primary maps
are constant along \(q\)-fibers: a same-cycle critical difference is
a function of both \(u\) and \(q\), with nonzero \(u\)-derivative
off the center, so \(dq=0\) implies \(du=0\). The full generating
family (112) depends only on \(x=u^m\), and its literal coordinate
changes preserve the cohomology maps. Connected fibers descend these
maps to the root Hom lines.

At every graph event the finite triangular matrix equation uniquely
determines outgoing factors. Propagation increases action, while a
nonlinear factor has strictly smaller input actions; hence this is
a finite recursion. Uniqueness gives equivariance and chart
compatibility. Pullback by the submersion \(q\) turns the unramified
surface checks into products of curve checks, and the whole-tube
objects give the remaining branch extensions.

At order \(n\), a cutoff with \(M\cos\theta>n+2\) makes terminal
maps lie in \(1+t^{n+1}\operatorname{End}_B(V_B)\), which acts
trivially on the whole local quotient \(L/t^nL\). Thus the finite
graph gives an actual ordinary \(k[t]/t^n\)-sheaf. The fixed-neighborhood
argument retains a complete low-action local model and expresses
higher changes as a torsor in one constant group acting on that
model. Its extension across the branch comes from the actual Milnor
object, and it trivializes on a fixed small spatial ball. This
proves admissibility on one finite cover independent of \(n\).

Section 46 completes these finite outputs to the required ordinary
lattice. Thus global gluing is proved under the smooth reduced
branch hypothesis. The argument supplies neither the corresponding
curve fibration nor the required surface compatibilities when
reduced branch components meet or are singular; the original
unrestricted goal remains unresolved.

## 51. Actual cusp transfer and periods around the singular branch

The quartic generating family
\[
 \Phi(w;x,y)=w^4/4+xw^2/2+yw
 \tag{114}
\]
has a smooth critical locus with cusp branch curve
\(4x^3+27y^2=0\). Its full relative cohomology is one fixed space
\(V=k^4/k\), of dimension three, with the actual sublevel lattice
\(W_{x,y}(s)\otimes B+tV_B\). Individual thimble coordinates may
change while this ambient space remains constant.

Suppose an actual positive-action map enters from an external graph,
with a strict real-action gap from the whole cusp cluster. It is a
vector \(v\in V\), giving an ordinary lattice automorphism
\(1+t^nve_0^*\) on a whole small cusp neighborhood. For a complete
incoming transverse semicircle, the relative value cuts give
orthogonal projectors \(D_\nu^{\rm in}\) whose sum is the identity.
Actual incoming coefficients
\(v_\nu\in\operatorname{im}D_\nu^{\rm in}\) determine
\[
 v=\sum_\nu v_\nu,\qquad
 v_\mu^{\rm out}=D_\mu^{\rm out}\sum_\nu v_\nu.
 \tag{115}
\]
The inverse cut recovers the input, and the transfer operators obey
\(T_{32}T_{21}=T_{31}\). The comparisons are the actual
relative-cohomology maps and preserve the original real filtration.
For two whole ramified clusters one replaces \(V\) by their full
Hom space. Triangular factorization treats interacting orientations.

For example, two explicit quartic vanishing-path presentations give
the coordinate change
\[
                (a,b,c)\longmapsto(c,b+c,a+b+c).
 \tag{116}
\]
One incoming coefficient can thus give three outgoing coefficients.
The calculation and its fold restrictions are in
[the cusp transfer note](cusp_incoming_outgoing_cohomological_transfer.md).
This supplies the response to actual incoming data. It does not
construct their global agreement between different neighborhoods.

There is also a positive whole-tube action construction at a singular
branch. On the degree-three Galois cover a compact reflection curve
\(F_{12}\) has a tubular neighborhood with a unique primitive
\[
 dH_{12}=\omega_1-\omega_2,
 \qquad H_{12}|_{F_{12}}=0.
 \tag{117}
\]
In standard cusp coordinates it is \(H_{12}=z^3w/4\).
The residual zero \(w=0\) is equality of critical values at distinct
critical points, so taking a cube root introduces new ramification.
Two differences nevertheless give a finite local map
\((H_{12},H_{13})\) of degree sixteen.

The same primitive cannot extend around the entire compact
ramification cycle: on an adjacent compact reflection curve,
\((\omega_1-\omega_2)|_{F_{13}}\) is a nonzero holomorphic
one-form and has a nonzero period. Thus a global construction there
has to retain affine period transitions. A single-valued phase with
more auxiliary variables does not remove this exactness obstruction.
See [the singular branch primitive note](singular_branch_tube_primitives_and_period_obstruction.md).

## 52. Proper finite-action flow on a resolved cover

Let \(Z\to X\) now be a smooth projective equivariant resolution
of the Galois closure, with sheet maps \(s_i:Z\to Y\), and put
\(\alpha_{ij}=s_i^*\lambda-s_j^*\lambda\). Choose a real analytic
invariant Hermitian metric on \(Z\). On the discrete cover recording
genuine endpoint connectors, the developed action \(\mathcal Z_{ij}\)
satisfies \(d\mathcal Z_{ij}=\alpha_{ij}\).

In addition to nonzero periods, exclude the nonzero developed
critical values of every \(\alpha_{ij}\), and the values over
singular branch points, when choosing the ray \(e^{i\theta}\mathbf
R_{>0}\). This is still a countable exclusion: each analytic critical
locus has finitely many connected components, and the action on its
lifts is constant modulo the countable period group.

If \(V_{ij}=\operatorname{Re}(e^{-i\theta}\alpha_{ij})^\sharp\)
and \(a_{ij}=\|V_{ij}\|\), then
\[
 Q_{ij}=V_{ij}/a_{ij}^2,
 \qquad d\mathcal Z_{ij}(Q_{ij})=e^{i\theta}.
 \tag{118}
\]
Every compact positively aligned source has a compact flow trace for
each finite action interval. The proof uses the analytic gradient
inequality: an infinite ordinary-time trajectory with bounded action
has a finite-length tail trapped near a critical point. Its positive
limiting action would be one of the excluded values. Thus the trace
is away from critical points, with finitely many genuine label charts.
For subanalytic input its finite-time trace is subanalytic.

Over a smooth branch point, write \(p(z,w)=(z^\ell,w)\).
Every pulled-back sheet form has zero normal component at \(z=0\).
The invariant metric makes the normal and tangent directions
orthogonal, so every \(V_{ij}\) is tangent to this divisor.
The flow theorem consequently prevents a compact off-branch positive
source from hitting ramification at finite action. Invariance of the
unnormalized field alone would not suffice; the critical-value
exclusion is essential for the infinite ordinary-time possibility.

The all-pairs local analytic gradient inequality also proves
zero-input and one-input small-tree localization in this metric.
Mass-threshold compression gives finitely many genuine complex
connector labels for finite trees of bounded total mass. It gives
neither finitely many actual trees nor a rule for summing their
coefficients. Proofs are in
[the flow note](resolved_galois_positive_action_flow.md) and
[the tree estimate](resolved_galois_tree_label_finiteness.md).

Two interfaces remain. Zero-action cusp packets can have trajectories
contained in a branch divisor, so they are not supplied by the
off-branch theorem. Moreover, ordinary thimble changes still act on
the full cohomology away from ramification. An actual Airy comparison
\(C=1+E_{21}\) gives
\[
 C^{-1}(t^nE_{10})C=t^n(E_{10}+E_{20}),
 \tag{119}
\]
with the corresponding three-factor scattering identity. Following
the original sheet root alone loses the second summand. The proper
scalar flow must therefore be combined with actual packet transfer
and its noncommutative composition to obtain a global coefficient
construction. That combination remains to be established.

## 53. Calibrated rotation with controlled behavior at infinity

There is a useful precise version of the analytic rotation input.
On the holomorphic cotangent bundle, write \(I\) for its complex
structure, \(\Omega=d\lambda\), and \(\omega=\operatorname{Re}\Omega\).
One can choose a global almost-complex structure \(J_0\) that
anticommutes with \(I\), with
\(g=\omega(\cdot,J_0\cdot)\) positive symmetric, and whose rotation
\[
 J_\theta=\cos\theta J_0+\sin\theta IJ_0
 \tag{120}
\]
satisfies both
\[
 \Omega(v,J_\theta v)=e^{i\theta}g(v,v),\qquad
 dd^c_{J_\theta}r=\operatorname{Re}(e^{-i\theta}\Omega)
 \quad\text{outside a compact set}.
 \tag{121}
\]
Here \(r\) is a Hermitian cotangent norm and \(d^c_Jr=-dr\circ J\).
The second identity makes \(r\) strictly plurisubharmonic for
\(J_\theta\). The construction specifies \(J_0\) on the radial
field, its \(I\)-rotation, and the Hamiltonian field of \(r\),
then extends over their complex symplectic orthogonal complement.

For a generic angle with \(\cos\theta>0\), the first identity and
Stokes' theorem exclude nonconstant disks with boundary on \(Y\).
The second supplies a common base no-escape barrier for compactly
supported contact perturbations. This requires no global hyperkähler
metric and does not rotate the fixed circle phase. See
[the radial rotation proof](calibrated_rotation_with_radial_barrier.md).

The structures in (120) are tame for the fixed \(\omega\), while
they are compatible with its rotated form. This distinction matters
for a proposed direct Chekanov--Eliashberg augmentation: a compatible
contact-form compactness theorem does not apply verbatim to their
tame lifts. Action conservation excludes one-positive/no-negative
disks in the unperturbed vertical model, but transporting that
calculation to the ordinary contact algebra needs its own analytic
comparison. This route would still use holomorphic-curve theory; it
does not supply the missing direct constructible gluing in Section 52.
[The augmentation note](disc_free_prequantization_zero_augmentation.md)
records the action calculation, the finite-field algebra argument,
and this precise analytic interface separately.

## 54. A global small-action cohomological seed

The finite Milnor atlas and central excision supply actual comparisons
\(g_{ij}\) and one \(\varepsilon>0\), with \(\varepsilon<1\), such that
\[
 g_{ij}g_{jk}g_{ik}^{-1}\in 1+I_\varepsilon.
 \tag{122}
\]
The same bound compares these maps with the preferred
\(\theta\)-cut comparisons, uniformly up to ramification. Define
\[
 \mathscr A_i=I_0(F_i)/I_\varepsilon(F_i).
 \tag{123}
\]
Conjugation by \(1+I_\varepsilon\) is the identity on (123).
Consequently the maps \(\operatorname{Ad}(g_{ij})\) are a strict
cocycle on these finite constructible coefficient algebras. They
give an ordinary global coefficient sheaf before an ordinary global
lattice has been constructed. Equivalently, the local models and
their morphisms descend in the category in which morphisms of gain
at least \(\varepsilon\) are set to zero. This is a quotient of
morphisms, not an asserted sheaf \(F/t^nF\).

The actual Stokes maps descend in the same quotient. To check this,
write \(B_{i,\pm}\) for the preferred graph-to-Milnor comparisons on
the sides of a wall and put
\[
 S_i=B_{i,+}^{-1}B_{i,-},\qquad
 H_\pm=B_{i,\pm}^{-1}g_{ij}B_{j,\pm}.
\]
Actual composition gives \(S_iH_-=H_+S_j\). Since \(H_\pm=1\)
modulo \(I_\varepsilon\), one obtains \(S_i=S_j\) there. The
argument applies to complete simultaneous packets and their
generizations toward a ramification stratum.

Choose \(A_0>0\) below the small-tree localization threshold of
Section 52, with \(A_0\cos\theta<\varepsilon/2\). Every zero-input
history of mass at most \(A_0\) lies in one common ancestor and has
its genuine endpoint connector in one source ball. Its aggregate
Milnor-cohomological packet, truncated by the actual gain
subquotients, is independent of that ancestor. A coarse packet that
straddles the cutoff is retained with those subquotient maps; it is
not replaced by an arbitrarily selected list of Morse summands.

For example, in the cusp expression \(H_{12}=z^3w/4\), the points
with \(w=0,\ z\ne0\) have distinct Morse critical points at a common
critical value. Critical-ball excision makes their mutual preferred
Stokes coefficient zero on a neighborhood. They are not extra
branch seeds. At the cusp one retains the full three-dimensional
cohomology. Its restrictions include the small trajectories lying
in an adjacent ramification curve.

Thus the initial singular data now have a global truncated
cohomological meaning. The construction does not assign weights to
individual bare gradient trees. Nor does it identify the aggregate
packet with a finite geometric chain carried by the chosen root
flows. That realization is still needed to start a wall algorithm.
The proof and its precise cutoff statement are in
[the small-action seed note](uniform_small_action_cohomological_seed.md).

## 55. Finite control of cohomological switches away from branch

There is a uniform positive lower bound for nonzero preferred
Picard--Lefschetz conversions on a compact unramified set. Indeed,
if their actions tended to zero, two critical values would coincide
at a limit point. All the critical points there remain distinct
Morse points. Reduce to the entire equal-value cluster and excise
disjoint critical balls: its value and cap diagrams become a direct
sum of quadratic graph diagrams. Their internal preferred Stokes
packet is the identity on a neighborhood. This excludes the proposed
sequence, including sequences inside simultaneous Maxwell packets.
Compactness and the finite ancestor atlas give a common positive
bound \(\delta\), with a spare margin on the actual comparison
collars.

In particular, for source and target primary comparisons \(C_s,C_t\),
\[
 C_tMC_s^{-1}-M\in I_{a+\delta}
 \quad\text{if }M\in I_a.
 \tag{124}
\]
On a gain band of width less than \(\delta\), the remaining
coefficient transport is rootwise, including the specified sheet
permutations and phase-frame transports. This is an assertion about
the actual coefficient sheaves and their threshold maps.
See [the conversion-gap proof](unramified_compact_primary_conversion_gap.md).

A further estimate makes the compact region uniform for all finite
switched histories from one compact unramified source. In a small
primitive chart write \(h_{ij}=F_i-F_j\), with \(F_i(z_0)=0\).
Central excision shows that a sufficiently small nonzero primary
switch changes an endpoint only within one central \(Y\)-cluster.
Its full added complex charge is \(F_k-F_i\), or \(F_j-F_\ell\);
there is no unrecorded constant offset. Thus
\(\operatorname{Re}(e^{-i\theta}h_{ij})\) increases along each root
flow and also jumps upward at a switch. The all-pairs analytic
gradient inequality gives
\[
 \operatorname{length}(\text{a small switched history of mass }B)
       \le C B^{1-\beta},\qquad 0<\beta<1.
 \tag{125}
\]
The bound is independent of the number of switches. Small-cost
pieces stay in one primitive chart and retain one primitive
constant. Compression by a mass threshold therefore gives only
finitely many genuine complex labels at each bounded total mass.
This argument uses the actual cohomological switches; it does not
need a representation of each switch by a gradient tree.

Those finitely many labels and the angle exclusions define one
compact allowed-mode set, away from all active critical loci and
from the fibers over singular branch points. The normalized root
fields and their derivatives are uniformly bounded there. If
\(\rho\) is squared normal distance to the remaining smooth
ramification divisors, their tangency gives
\[
 |Q_{ij}\rho|\le C\rho,\qquad
 \rho(z_{\rm end})\ge \rho(z_{\rm start})e^{-CM}.
 \tag{126}
\]
A switch does not move \(z\), so the same estimate holds through
arbitrarily many switches of total mass at most \(M\). A compact
unramified source consequently has one compact unramified reachable
region. Applying (124) there bounds the number of nontrivial primary
conversions below a fixed cutoff. The proof is in
[the switched-history note](finite_switched_history_compactness.md).

Actual cohomology also gives the first codimension-three
consistency identity. For successive maps \(A,B,P\), transporting
the secondary term \(BA\) through the primary comparison \(1+P\)
produces \(P(BA)\); transporting \(B\) first produces \((PB)A\).
These are the same map with the same concatenated connector.
The corresponding common face has the same final root field, so
its two flow prisms agree. Complete value-cut decompositions give
the analogous equalities for whole packets and refinements.

These facts lead to an explicit finite cochain formula once the
actual coefficient complex has been realized. Suppose it has
differential \(D=d_0+\Delta\), where \(d_0\) is the root differential
contracted by proper forward prisms, and each nonzero term of
\(\Delta\) is one of the action-raising packet incidence maps.
Normalize the root contraction to \(h_0^2=0\). In a finite band put
\[
 H=h_0\sum_{j\ge0}(\Delta h_0)^j.
 \tag{127}
\]
The preceding bounds make this a finite sum for a compact
unramified source. If \(D^2=0\), then \(DH+HD=1\). A faithfully
represented degree-two defect \(c\) is corrected by the actual
finite cochain \(Hc\), and its collar maps give ordinary descent
at that stage. The algebraic proof and the common-face calculation
are in [the finite perturbation note](secondary_wall_prisms_and_filtered_transfer.md).

The qualification about the coefficient complex is substantive.
The root-carrier complex naturally computes cohomology with an
off-wall trivialization; it is not the entire ordinary gain
coefficient complex. An arbitrary absolute descent defect cannot
be placed in it just by projecting to aligned roots. In addition,
a source meeting ramification can have zero-cost internal packet
changes. Although (125) still controls its complex labels, (126)
does not supply positive distance from branch or a positive
conversion cost. Such a source needs a coherent whole-block
continuation in the unperturbed complex. Neither of these remaining
realization steps follows from the finite formula (127) alone.

## 56. Extension across an isolated base point

Let \(U\subset\mathbf C^2\) be a small ball and
\(j:(U\setminus\{0\})\times S^1\hookrightarrow U\times S^1\).
Suppose an actual ordinary \(B\)-lattice sheaf \(F\) has already
been constructed on the entire punctured product, with the fixed
full-period convention, prescribed positive spectral microsupport,
and local identifications with the Milnor models of a smooth
embedded \(Y\to U\). Then it extends uniquely in this class, and
the extension is the ordinary sheaf
\[
                         \overline F=j_*F.
 \tag{128}
\]
This statement applies equally at an isolated singular point of the
reduced branch divisor. It requires an actual free \(B\)-lattice;
it is not an extension theorem for a torsion approximation alone.

Here is the mechanism. The punctured four-ball is simply connected,
so the localized system becomes one constant \(K^r\) after unwrapping
the circle. The periodic lattice flags define splittable norms
\[
 \nu_x(v)=\sup\{s:v\in F_{(x,s)}\},\qquad
 F_{(x,s)}=\{v:\nu_x(v)>s\}.
 \tag{129}
\]
Clean microsupport forces opposite flags at a generic real phase
collision: for successive slopes \(c_j<c<c_{j+1}\), the forbidden
intermediate Morse direction has complex
\([P_{q-j}\oplus Q_j\to V]\), which must be acyclic. A single
constant lattice basis therefore puts both adjacent chambers in one
apartment. Off a fixed subanalytic set of real codimension at least
two, the norm map is locally an apartment map with holomorphic
spectral weights and is energy minimizing.

The covectors of the finite spectral variety are uniformly bounded.
Integrating the resulting derivative bound along paths avoiding
that exceptional set gives a uniform Lipschitz bound on the norm
map. Completeness of the building supplies its unique limit at
zero. Comparing the extended map with the Dirichlet minimizer,
the distance between them is subharmonic off the exceptional set.
Cutoffs of arbitrarily small Dirichlet energy remove this set from
the weak inequality; the zero boundary trace then makes the
distance zero. Thus the completed map is energy minimizing.

The local flat-factor splitting and derivative estimate for
harmonic maps to buildings imply the full spectral microsupport
at the center, not just a bound on its slopes. After subtracting
each flat height, the residual Lipschitz cone shrinks to the
positive vertical ray. Smooth microlocal propagation gives the
same microline \(k\), and the zero-stalk comparison identifies each
central residue with its actual Milnor residue. These analytic
inputs are the local results of
[Gromov--Schoen, §§2, 4--6](https://www.numdam.org/item/PMIHES_1992__76__165_0.pdf);
the norm and finite-residue arguments work over
\(\mathbf F_2((t))\).

Strict membership in the limiting norms identifies the resulting
sheaf with (128), including at a critical height. This is not a
derived direct image: on a constant collar, the punctured spatial
ball already has nonzero third cohomology, so \(R^3j_*F\) can be
nonzero. Uniqueness follows from uniqueness of the norm limit and
the injection into the extended localized system.

The detailed proof is in
[the isolated-point extension note](isolated_branch_point_lattice_extension.md).
It leaves a specific construction problem: obtain the ordinary
lattice on the whole complement of the finitely many singular
branch points, with the actual local models there. Data on
transverse circles, or on only selected incoming wall sectors,
do not supply that input.

## 57. The actual wall obstruction and its relative representative

An actual finite wall presentation includes more information than
an approximate atlas: it has a specified lift on the complement
of its walls. This information determines which relative class
has to be corrected. Here work in an unramified region \(U\),
with all the prescribed spatial and gain-cutoff faces retained,
and put
\[
 \mathcal C=I_a/I_b,\qquad
 0<a<b\le\min(2a,a+\varepsilon).
 \tag{130}
\]
The preceding corrections have gain at least \(\varepsilon\),
so their conjugation on this layer is trivial. Other specified
frame changes still act by their actual conjugations.

Let \(W\) be the finite wall diagram, \(g\) its chosen next-order
lift, and \(r\) the honest reference lift on \(O=U\setminus W\).
Their first surviving defect and comparison satisfy
\[
 \delta c=0,\qquad \delta u=c|_O,
 \qquad u=[gr^{-1}].
 \tag{131}
\]
Thus \((c,u)\) is a degree-two cocycle in
\[
 \operatorname{Cone}\bigl(
    R\Gamma(U,\mathcal C)\longrightarrow
    R\Gamma(O,\mathcal C|_O)\bigr)[-1].
 \tag{132}
\]
Its image in ordinary degree-two cohomology is the original
lifting obstruction. The reference is retained after each
correction; it is not replaced by an arbitrary identification
with a graph object at the next order.

For a small dual two-cell about a joint or seam panel \(\sigma\),
let \(H_\sigma\) be the ordered product of the actual crossing
maps, and put \(c_\sigma=[H_\sigma-1]\). Every surviving term
has positive aligned total action at that panel. Two aligned
labels with the same ordered endpoints would differ by an
element of \(\Gamma\cap e^{i\theta}\mathbf R\), so their
complex labels agree. A positive directed cycle is impossible
for the same reason. The aligned algebra is therefore
unitriangular, and specialization of its genuine labels to
their integral real exponents is faithful on this actual gain
layer. The Bianchi identity for the original meridian products
then proves closedness of the complete labelled source
\(\sum_\sigma c_\sigma[\sigma]\). This includes the seam
and cutoff contributions.

The comparison with (132) has a degree shift. For one root,
write \(Z=\gamma+S_i-S_j\), \(w=\operatorname{Re}Z\),
and \(v=\operatorname{Im}(e^{-i\theta}Z)\). Distinct
unramified endpoints give independent real coordinates \(w,v\).
In its flat root coefficient line \(L\), the actual gain layer is
\(\mathcal C_\rho=L\otimes k_{\{a<w\le b\}}\).
For the inclusion \(i:\{v=0\}\hookrightarrow U\),
the two closed-side extensions give
\[
 0\longrightarrow\mathcal C_\rho
 \longrightarrow
 Rj_{+*}j_+^{-1}\mathcal C_\rho
 \oplus Rj_{-*}j_-^{-1}\mathcal C_\rho
 \longrightarrow i_*i^{-1}\mathcal C_\rho
 \longrightarrow0,
 \tag{133}
\]
where \(j_\pm\) are the open sides. Its connecting map is
\[
 i_*i^{-1}\mathcal C_\rho[-1]
       =i_*i^!\mathcal C_\rho
       \longrightarrow\mathcal C_\rho.
 \tag{134}
\]
Evaluating (134) on each dual two-cell gives exactly the
meridian product defining \(c_\sigma\). On chamber cells
the comparison uses the specified reference \(r\); on seam
cells it uses the actual seam product. This identifies the
distinguished wall cocycle with (131), rather than projecting
an arbitrary absolute class to an aligned quotient.

If a carrier primitive gives a correction \(b_e\) on an
oriented overlap edge, the actual maps change by
\[
 g'_e=(1+b_e)g_e,\qquad
 b_{\bar e}=-\operatorname{Ad}_{g_e^{-1}}b_e,
 \qquad c'=c+\delta b.
 \tag{135}
\]
All these are collar maps. A terminal face can be removed
only after its map is the identity on a whole collar in the
current quotient. Once the working group acts on actual
finite-stage sheaf models, vanishing of all these meridians
gives their ordinary descent.

This result is proved in
[the actual relative-defect bridge](actual_wall_presentation_relative_defect_bridge.md).
It requires the actual wall presentation and its current
off-wall reference. A small-action coefficient seed alone
does not supply them, and the unramified calculation (134)
does not itself identify spatial faces of a ramified source
with complete forward Milnor rectangles.

## 58. Whole Milnor models on a noncompact smooth branch stratum

Let \(D^\circ\) be a noncompact connected smooth branch
stratum, after removing the finitely many singular and
intersection points of the reduced branch divisor. There
is an actual ordinary full-period lattice on a sufficiently
thin, variable-radius tube of \(D^\circ\). This extends
the compact-component construction of Section 49, and
retains the monodromy of each entire normal Milnor space.

Here are the geometric coordinates making the construction
possible. Pass to a finite unramified cover labelling the
normal ramification cycles. For a cycle of length \(m\),
subtract the holomorphic mean form \(\alpha\). The
remaining Liouville form has a primitive \(H\), uniquely
normalized to vanish on the ramification curve. In local
coordinates \((z,w)\), with \(x=z^m\), embeddedness gives
\[
 H(z,w)=\frac{m}{m+1}p_z(0,w)z^{m+1}
               +O(z^{m+2}),\qquad p_z(0,w)\ne0.
 \tag{136}
\]
The character-one part of \(H\) under the cyclic deck
group has divisor \((m+1)R\). Taking its normalized root
requires only a further finite unramified cover. It gives
coordinates \(u,x\) with \(u^m=x\) and
\(H=u^{m+1}+O(u^{m+2})\). These are complex geometric
operations, before any choice of sheaf coefficients.

The curve \(D^\circ\) is Stein. A Stein neighborhood,
followed by Cartan's theorem for the equation \(dx(Z)=1\),
gives a holomorphic vector field transverse to it. The
finite deck group can be accommodated by averaging this
complex vector field with the appropriate character.
Its local flow gives a holomorphic retraction on a
variable-radius tube. The neighborhood input is
[Siu's Stein-neighborhood theorem](https://people.math.harvard.edu/~siu/siu_reprints/siu_stein_neighborhood_invent1976.pdf).

Writing \(v=H_u/(mu^{m-1})\), let \(u=U(v,w)\) be
the local inverse. An actual generating family on the
tube is
\[
 \Phi(x,w;v)=xv+H(U(v,w),w)-vU(v,w)^m.
 \tag{137}
\]
Indeed \(\Phi_v=x-U^m\), and its critical values and
critical covectors are precisely those of \(H\).
The common circle-valued center is \(g=f-\operatorname{Re}H\).
Relative cohomology of the sublevel sets of
\(g+\operatorname{Re}\Phi\), with all \(m+1\) negative
ends retained, gives the ordinary periodic lattice.
Changing the disk radius uses actual pair restrictions
acting as the identity on the bottom space
\(V_m=k^{m+1}/k\). Deck transformations preserve the
full generating families and their cochain diagrams,
so ordinary finite-cover descent constructs the tube
object. There is no averaging over \(k=\mathbf F_2\).

On the branch curve itself the block is the scalar
staircase
\[
 F_a(s)=t^{\lfloor s-g_a\rfloor+1}(V_a\otimes B).
 \tag{138}
\]
Consequently, finitely many flat whole-block maps
\(t^n M_{ab}\), of uniformly positive central gain
\(n+g_a-g_b\), extend to genuine lattice maps on a
common thin tube. Pull back their coefficient local
systems and matrices by one tubular retraction.
The internal critical-height spread tends to zero
toward the curve, so the same strict gain inequality
holds for all the full Milnor filtrations after
shrinking. Every specified matrix identity extends
literally. Positive-gain inverses converge in \(B\).
This also extends a supplied finite whole-block
cochain or cocycle, not just individual vectors.

There is a concrete reason this reference object
does not by itself settle the singular branch case.
For the quartic family
\(v^4/4+xv^2/2+yv\), parametrize a pair of critical
points by \((-w\pm z)/2\), and the third by \(w\).
Their paired critical-value difference is \(wz^3/4\).
Along the smooth discriminant \(z=0,w\ne0\), the
normalized cubic coordinate contains \(w^{1/3}\).
Going once around \(w=0\) permutes the three negative
ends of this normal block. On \(V_2\) its monodromy is
\[
 M_3=\begin{pmatrix}0&1\\1&1\end{pmatrix},
 \qquad M_3^3=1,\quad M_3\ne1.
 \tag{139}
\]
The reference tube therefore has ambient monodromy
\(M_3\oplus1\). The full quartic model on the ball
has constant bottom space \(k^4/k\), so its ambient
monodromy around the same loop is the identity.
These two ambient local systems cannot be identified
without changing the tube's gluing. The correction
must come from the actual inter-block Stokes data.

The construction, equivariance, finite thickening
lemma, and this annulus calculation are in
[the smooth-stratum tube note](stein_smooth_branch_milnor_tube.md).
They provide actual block and side models for a
supplied source; they do not prescribe the correction
matching the singular-point models.

## 59. A ramified Thom map from the full value diagram

There is now an actual cochain version of (134) through
ramification, for two separated endpoint blocks. Let
\(C=C_{\mathrm{diff},\gamma}\) be their normalized complex
difference object from Section 23, with its genuine connector
\(\gamma\), bottom space \(H=\operatorname{Hom}_k(V_s,V_t)\),
and all its regular end collars. In particular \(Rp_*C=0\)
for projection from the complex value plane. Put
\[
 H_a=\{\operatorname{Re}z\le a\},\qquad
 H_\pm=\{\pm\operatorname{Im}(e^{-i\theta}z)\ge0\},
 \qquad \ell=H_+\cap H_-.
 \tag{140}
\]
All regions are used as actual closed families over the
base and the real parameter \(a\). Uniform compactifications
come from the specified end collars.

Form the relative cones
\[
 \begin{aligned}
 \mathcal F(a)&=R\Gamma(H_a;C),\\
 \mathcal Q_\pm(a)&=\operatorname{Cone}\bigl(
    R\Gamma(H_\pm;C)\longrightarrow
    R\Gamma(H_a\cap H_\pm;C)\bigr),\\
 \mathcal B(a)&=\operatorname{Cone}\bigl(
    R\Gamma(\ell;C)\longrightarrow
    R\Gamma(H_a\cap\ell;C)\bigr).
 \end{aligned}
 \tag{141}
\]
Use the closed-cover sequence for
\(\mathbf C=H_+\cup H_-\), the corresponding sequence
on \(H_a\), and their restriction map. Taking vertical
cones in this one cochain diagram gives
\[
 \mathcal F\longrightarrow\mathcal Q_+\oplus\mathcal Q_-
       \longrightarrow\mathcal B\longrightarrow\mathcal F[1].
 \tag{142}
\]
The closed-cover sequence is stalkwise exact before
taking sections. Thus critical values on either cut
cause no exception to (142).

The real-cap comparison of Sections 23--25 identifies
\(\mathcal F\) with the universal actual gain sheaf
\(\mathscr I\subset H\). The line-cap comparison
identifies \(\mathcal B\) with the image of \(\mathscr I\)
in the actual alignment-packet coefficient sheaf.
Both are ordinary sheaves, so (142) is a short exact
sequence of ordinary sheaves. Let \(\mathscr H_\pm\subset H\)
denote the strict-sign subsheaves defined by the complete
value-cap projectors. The actual cap restriction maps give
\(\mathcal Q_\pm=\mathscr I/(\mathscr I\cap\mathscr H_\mp)\).

For separated endpoints, fixed real slices of \(\mathscr I\)
are the actual fixed-gain sheaves \(I_a\). All maps
from gain \(b\) to gain \(a<b\) in (142) are
monomorphisms. Taking their quotients therefore gives
\[
 0\longrightarrow I_a/I_b
  \longrightarrow\mathcal E_{+,a,b}\oplus\mathcal E_{-,a,b}
  \longrightarrow\mathcal A_{a,b}\longrightarrow0,
 \tag{143}
\]
where
\[
 \mathcal E_{\pm,a,b}
   =I_a/\bigl(I_b+(I_a\cap\mathscr H_\mp)\bigr),
 \qquad
 \mathcal A_{a,b}=\mathcal B(a)/\mathcal B(b).
 \tag{144}
\]
The first term is the full homogeneous gain layer for
this pair of blocks. It has not been replaced by
its image in the aligned quotient. Its relation to
that image is the connecting morphism
\[
                 \mathcal A_{a,b}[-1]\longrightarrow I_a/I_b.
 \tag{145}
\]
For a single unramified graph difference, (145) is
exactly (134), with lower gain endpoint open and
upper endpoint closed.

This specifies precisely the input to the forward
contraction. In a relative spatial cochain model,
write \(\mathcal C=I_a/I_b\). Suppose an actual
degree-two defect is supplied together with side
cochains satisfying
\[
 dc=0,\qquad d(\beta_+,\beta_-)=\iota(c),
 \qquad
 \beta_\pm\in C^1(\mathcal E_{\pm,a,b}).
 \tag{146}
\]
Every prescribed forward, transverse, seam, and
cutoff face is part of this relative equation.
Then \(v=\partial(\beta_+,\beta_-)\) is a
degree-one cocycle of \(\mathcal A_{a,b}\), whose
connecting image is the original class of \(c\).
On a complete forward rectangle the latter packet
has zero relative cohomology by Section 40.
Proper relative Fubini preserves this vanishing
with all the specified transverse faces. Solving
\(v=d\alpha\), lifting \(\alpha\) through (143),
and subtracting its differential from \(\beta\)
therefore gives a primitive of the original
cochain \(c\). This can be done in a functorial
cochain resolution; it is not a rank comparison.

The complete statement and its cochain naturality
are in
[the ramified Mayer--Vietoris note](ramified_angular_mayer_vietoris_triangle.md).
It also assembles finite complete-packet conveyors
when their common transverse collar models are
supplied. A map of complete value diagrams gives
a map of (142); a comparison only after relative
packet extraction does not determine its raw
side cochains on an arbitrary spatial face.
In particular, neither compact support of \(c\)
nor an unspecified off-wall trivialization implies
(146). Whole-block collar maps extend an already
specified side cochain, but their existence alone
does not establish its differential equation.
Diagonal period terms are outside the separated-
endpoint statement and have not been discarded.

## 60. An actual finite initial wall presentation

The seed of Section 54 can now be given an actual finite
presentation, before performing the higher corrections.
Use a finite retained ancestor atlas, actual affine
primitive calibrations, and the common positive bound
\(\varepsilon_0\) for the preferred comparisons.
On a matched source block the change of primitive is
a genuine complex translation \(\delta_{ij,p}\in\Gamma\),
whose real part is an integer. Its imaginary part is
retained when forming the ancestor's Stokes walls;
no interpolation of arbitrary imaginary offsets is used.

The new point is the comparison across a branch seam.
Where regular rotated-imaginary cuts separate whole
central source blocks, relative Mayer--Vietoris gives
simultaneous restriction isomorphisms
\[
 W_i(s)\simeq\bigoplus_p W_{i,p}(s),\qquad
 V_i\simeq\bigoplus_p V_{i,p}
 \tag{147}
\]
for the original real sublevel filtration and its
bottom space. These are the same maps for every
\(s\). Actual regular lower corridors compare the
old and new bottom caps. The normalized zero-stalk
comparison of each complete central block gives
finite \(k\)-maps \(a_{ij,p}\) with strict triple
identities. Periodizing (147) therefore gives the
actual full-period comparison
\[
 h_{ij}=\rho_i^{-1}
   \left(\bigoplus_p t^{-\operatorname{Re}\delta_{ij,p}}
                          a_{ij,p}\right)\rho_j.
 \tag{148}
\]
On every fine chamber this is the preferred graph
comparison. All internal branch changes cancel
through this whole-block map. Equal complex values
at distinct source points are handled by complete
critical-ball excision, with the same conclusion.

At an inter-block alignment, the finitely many
preferred chamber matrices each extend as an
actual isomorphism on a common smaller star.
For one common chamber \(C\),
\(r_{ij,C}=B_{i,C}B_{j,C}^{-1}\) satisfies strict
triples there. Across adjacent chambers, its change is
\[
 h_{ij,+}^{-1}h_{ij,-}
   =B_{j,+}S_iS_j^{-1}B_{j,+}^{-1},
 \qquad S_i=B_{i,+}^{-1}B_{i,-}.
 \tag{149}
\]
This is a product of actual finite cohomology maps.
Its discrepancy has gain at least \(\varepsilon_0\)
on the whole comparison collar. Arbitrary higher
terms of an unrelated normalized \(B\)-comparison
are not being labelled as Stokes factors.

Choose a finite subdivision subordinate to the
ancestors, their actual alignment sets, branch
strata, and all required seam and cutoff faces.
Assign an owner ancestor to each piece. Use its
actual Stokes maps and Milnor generization maps,
the comparisons (148)--(149) at seams, and the
honest graph object off the walls. These maps give
a strict presentation modulo \(I_{\varepsilon_0}\),
since they agree there with the coefficient seed.
The underlying maps themselves are retained in
full, including portions invisible at this first
precision. This is still a quotient of morphisms,
not an asserted ordinary \(F/t^nF\).

The next relative sources are the complete seam
and joint meridian discrepancies. Their surviving
genuine aligned entries have
\[
 Z=e^{i\theta}A,\qquad
 \operatorname{Re}Z\ge\varepsilon_0,
 \qquad A\ge\varepsilon_0/\cos\theta.
 \tag{150}
\]
If the endpoints of such an entry coalesced to
one point of \(Y\), its limiting action would be
a nonzero period on the chosen ray. This is
excluded by the choice of angle. Thus a surviving
source at branch has distinct central endpoints,
and its coefficients belong to the full Milnor
blocks required in Section 59.

On one initial packet star the exact reference
\(r_C\) also supplies the actual cochain
\(u_C=[\widetilde g r_C^{-1}-1]\), with
\(\delta u_C=c\), at the initial precision.
This gives local side representatives and their
actual Stokes seam changes. It does not by itself
prove their spatial descent or their prescribed
relative boundary equations. In particular, if
both side representatives come from the same
whole-star cochain \(u_C\), their angular residue
is zero; the nontrivial relative class is carried
by the differing side and boundary references.
At higher precision the current references must
be carried forward with the corrections.

The full construction and its threshold convention
are in
[the initial Stokes-presentation note](initial_finite_stokes_presentation.md).
It supplies the finite initial wall data needed
in Section 57. The remaining task is to continue
and contract its actual relative sources through
complete ramified packets, with spatial overlap
and boundary comparisons, and then iterate the
ordinary realization and completion.

## 61. One complete domain along a smooth branch action arc

The tube object of Section 58 gives more than flat cohomology
along the branch curve. Fix two distinct central blocks and
one genuine connector. On the developed action cover, a
compact positive-action arc is noncritical and has a compact
trace by Section 52. Its projection to the curve with the
ordered blocks labelled is embedded: a return would give
a nonzero period on the chosen ray. The holomorphic action
\(Z_{ab}\) is therefore injective on a small neighborhood
of the compact arc and gives one inverse branch on a thin
complex rectangle. Put \(\zeta=Z_{ab}\) there.

Pull the actual tube generating families onto a common
normal product \(\Omega_\zeta\times\Delta_n\). The different
block coordinates can simply be substituted in those
families. Their common one-form terms have actual calibrated
primitives on this contractible product. Consequently there
is one full normalized difference object \(C_{\rm diff}\)
on this entire domain, with common phase ends and all its
normal-face restrictions. Its critical difference values
satisfy
\[
 \mathcal Z(\zeta,0)=\zeta,\qquad
 |\mathcal Z-\zeta|\le C|n|,
 \qquad |b_\zeta-1|<\varepsilon<1/8.
 \tag{151}
\]
The value estimate follows by integrating the bounded
normal covector along a lifted radial normal segment.
It is uniform for every constituent of the two blocks,
and has no error proportional to the arc's length.

Write \(\zeta=e^{i\theta}(u+iv)\). A long rectangle
\(D=[u_-,u_+]\times[-V,V]\), with forward collar
\(E=[r,u_+]\times[-V,V]\), can have its longitudinal
ends buffered beyond a given gain band \((a,b]\).
Then shrink the common normal disk. Equation (151)
puts every aligned critical value away from the
horizontal faces, every critical real value below
\(a\) on the left face, and every critical real value
above \(b\) on the full forward collar. The original
gain band and its side quotients vanish on both
longitudinal end collars.

The proper-cap proof of Section 40 applies to this
rectangle without an equal-side-length requirement.
It gives
\[
 \mathfrak R_{D,E}(\mathcal A_{a,b})=0
             \quad\hbox{on the common normal parameter disk}.
 \tag{152}
\]
Proper Fubini retains any specified transverse pair
\((T,T_0)\) in that disk. Thus (152), together with
(143), contracts a supplied actual relative cocycle
\((c,\beta_+,\beta_-)\) on one common domain along
the whole arc. No comparison of unrelated extracted
short packets has been used. The detailed construction
is in [the long-strip note](long_branch_strip_packet_contraction.md).

For actual finite coefficient maps there is also a
useful precision check. A homogeneous map in \(I_a\)
between separated blocks has locally some extra gain,
by the fixed-slice lemma. A fixed finite collection
defined on neighborhoods of compact closed stars
therefore has a uniform spare margin \(\eta>0\).
Its normal thickening can be chosen to remain in
\(I_a\), rather than merely preserve positivity.
This applies to honest lifted meridian coefficients;
it is not a statement about arbitrary costalk values
or half-open band classes. On the curve itself,
whole-block coefficients are flat, and the direct
forward-interval prism contracts a sufficiently
narrow band. The finite-source statement, normal
precision check, and necessary inflow-collar
condition are proved in
[the branch-curve contraction note](smooth_branch_curve_block_contraction.md).

Finitely many compact arcs give finitely many such
domains. Comparing their different block directions
and their incoming spatial data remains a separate
assembly step; (152) alone does not choose an
identification with a singular-point model.

## 62. Prescribed side references and their closed-side extensions

The side references determine the actual meridian class.
On one complete packet star, let \(r^+,r^-\) be the
prescribed exact reference cocycles agreeing with
the lifted maps \(g\) modulo the current \(I_a\).
Put \(u^\pm=[g(r^\pm)^{-1}-1]\). Then
\[
 du^+=c=du^-,\qquad
 \beta=(q_+u^+,q_-u^-),\qquad
 v=\partial\beta
   =\pi\bigl([r^-(r^+)^{-1}-1]\bigr).
 \tag{153}
\]
In fine graph frames the last term is the actual
seam meridian \(S_iS_j^{-1}\), with its prescribed
conjugation. If the two references are equal,
the displayed residue is zero; a single shared
local primitive has not solved a different relative
boundary problem.

For a fixed spatial face \(P_0\), the actual boundary
datum is \((b,\lambda)\) satisfying
\[
 c|_{P_0}=db,\qquad
 \beta|_{P_0}=\iota b+d\lambda.
 \tag{154}
\]
The relative packet class is
\((v,\partial\lambda)\). On a collar where
\(\mathcal A_{a,b}=0\), the boundary primitive
\(b=\iota^{-1}\beta\) is canonical; the side
terms need not vanish individually. The full
calculation is in
[the prescribed-meridian note](initial_ramified_meridian_relative_representative.md).

Spatial changes of reference retain an additional
term. If \(a^{ts}\) is the normalized coefficient
of an actual reference comparison on two stars,
then on triples
\[
                   k^{uts}=a^{ut}+a^{ts}-a^{us}
 \tag{155}
\]
need not vanish. A common anchor gives strict
identities within one star, but does not erase
(155) for a spatial cover. The explicit equations
are recorded in
[the current-reference calculation](current_sector_neutralizations_and_packet_defect.md).

There is now a local extension procedure for the
actual current side data. Suppose the inter-block
crossings are supplied as genuine root words in
matched current frames, with gain at least
\(\delta>0\), and choose \(b-a<\delta\),
\(b\le2a\). Across a panel,
\(r_+=S_i r_-S_j^{-1}\). The exact product
identity gives, in the current layer,
\[
 u_+-u_-=[r_-S_jr_-^{-1}S_i^{-1}-1].
 \tag{156}
\]
The right side is retained. Every one of its
monomials has the aligned action of that panel,
so a specified mode has no inhomogeneous jump
away from its own alignment locus. The small
band also makes inter-block conjugation trivial.

For an active central pair choose a constant
direction \(V\) with
\(\eta(b_0V)>0\) and \(\operatorname{Re}(b_0V)<0\).
In its actual whole-block model, both the
negative cap spaces and every original gain
ideal decrease along the flow:
\[
 \mathscr H_-(x+r_2V)\subset\mathscr H_-(x+r_1V),
 \quad I_d(x+r_2V)\subset I_d(x+r_1V)
                     \quad(r_1<r_2).
 \tag{157}
\]
These are actual Milnor inclusions. A sufficiently
short complete terminal face has all its critical
differences in \(\eta>0\) and \(a<\operatorname{Re}Z<b\).
There the current coefficient is an honest
constant \(M_+\in H\). Transporting its comparison
backwards, (156)--(157) give
\[
 M_+-u(x)\in I_b(x)+(I_a(x)\cap\mathscr H_-(x)).
 \tag{158}
\]
Thus \(q_+M_+\) is the required closed positive
side section. A new direction with negative
\(\eta\)-derivative and negative real derivative
gives the other side. All actual higher-gain
relations are transported backwards, in the
direction that preserves their gain.

These extensions are detected on complete strict
side test cones. Consequently identities between
the given side references extend through
ramification, including their cochain and triple
identities. Applied to actual spatial side
comparisons, they supply the terms accounting
for the images of (155) in the two side sheaves.
The full collar hypotheses and proof are in
[the closed-side extension note](bandwise_closed_side_extension_for_complete_wall_data.md).
They include finite actual coefficient and
relation lifts; arbitrary partial incoming values
are not being extended by this argument.

## 63. A packet primitive gives actual current wall maps

The primitive in (152) has a local realization
which retains the required form of the wall
presentation. Let \(\alpha\) be a section germ
of the actual packet band for a separated
homogeneous source-target pair. Lift it locally
to \(M\in I_a\). If its central germ is nonzero,
its central gain \(g_0\) satisfies \(a<g_0\le b\).
After shrinking, every constant map in this
whole \(\operatorname{Hom}(V_s,V_t)\) space has
gain greater than \(a\).

Let \(P_\sigma^+\) be the actual positive
value-cut projector in a chamber. On the
oriented off-diagonal block put
\[
 G_\sigma=1+t^nP_\sigma^+M,
 \qquad
 R_{\tau\sigma}=G_\tau G_\sigma^{-1}
   =1+t^n(P_\tau^+-P_\sigma^+)M.
 \tag{159}
\]
These are actual full-period maps on their
retained collars. Maps in this single oriented
block have square-zero products, so the
equalities are exact. At a regular external
alignment wall the projector difference is
\(E_{t,i}ME_{s,j}\). In the matched fine graph
frames this is
\[
                  (B_t^{-1}MB_s)_{ij}E_{ij}.
 \tag{160}
\]
It is a genuine matrix root, with the action
of its own alignment carrier. The identification
uses the source-target rectangle cap maps,
not a comparison of ranks. At simultaneous
crossings, (159) is the complete whole-block
map and its factors telescope. Primitive recuts
change its connector and integral exponent
together, leaving the full complex action
unchanged.

The cochain represented by (159) is precisely
\(\lambda=(q_+M,0)\), with
\(\partial\lambda=\alpha\). Away from alignment,
its common preimage in the acting sheaf is
\(P_\sigma^+M\). Thus a primitive
\(d\alpha=v\) changes the side cochain to
\(\beta-d\lambda\), whose common preimage
is a primitive of the original defect \(c\).
The resulting maps retain their explicit wall
words and updated reference frames. Across an
old panel away from the new carrier, the same
\(G_\sigma\) occurs on both sides, so the old
word is retained exactly. At a simultaneous
panel the actual products, including their
higher terms, are kept.

Different local lifts of \(\alpha\) differ by
\[
                  N_b+N_++N_-,\qquad
 N_b\in I_b,\quad N_\pm\in I_a\cap\mathscr H_\pm.
 \tag{161}
\]
The common coarse-bin projectors give actual
local representatives of (161) and preserve
the gain ideals. The resulting changes are
higher-gain terms and actual side gauges with
zero angular residue. Finite refinement therefore
retains the required coefficient and relation
collars for the next band. The proof, threshold
convention, and boundary scope are in
[the current primitive realization note](current_packet_primitive_wall_realization.md).

These are local realizations of a supplied
primitive, not a construction of its global
spatial compatibility. Once the exterior and
branch contractions act on a common actual
relative source complex, an additional patching
step is elementary: for a cellular exterior
cutoff \(P\), set
\[
 b_E=H_EPc,\qquad
 c_B=c-db_E=(1-P)c+H_EdPc,
 \qquad b=b_E+H_Bc_B.
 \tag{162}
\]
Then \(db=c\). The term \(H_EdPc\) retains
the artificial cutoff face. The normal-distance
estimate (126) places it inside a larger branch
tube if the initial cutoff is sufficiently
small. This avoids requiring the two homotopies
to agree on their overlap, but it requires a
common actual augmented source complex. The
precise hypothesis and support estimate are in
[the cutoff homotopy note](exterior_branch_cutoff_homotopy.md).

## 64. Completion from local germs and one period fiber

The completion step in Section 46 does not require the original
finite-order constructions to come with a common local-model
cover. Choose a fixed finite triangulation of
\(N=X_{\mathbf R}\times S^1\), adapted to the fixed subanalytic
singular-support bound and the finitely many reference models.
Ordinary sheaves with that bound and free rank-\(r\) stalks
are represented by finite cellular diagrams of matrices.

There is a useful fixed-neighborhood observation. After a
barycentric subdivision, a prescribed subcomplex \(A\) is
full. Let \(y_A\) be the sum of barycentric coordinates at
its vertices. Then
\[
 \operatorname{St}(A)=\{y_A>0\},\qquad
 A=\{y_A=1\},\qquad V_\delta=\{y_A>1-\delta\}.
 \tag{163}
\]
The sets \(V_\delta\) form a neighborhood basis of \(A\).
Every retained open simplex meets each \(V_\delta\) in one
connected convex set, with the same face incidences as in
\(\operatorname{St}(A)\). Consequently restriction from the
star to \(V_\delta\) is an equivalence on cellular sheaves.
A specified isomorphism of germs along \(A\) therefore
extends uniquely to the fixed star. This retains the full
monodromy along \(A\). Fullness is necessary: two separate
corners of one simplex would allow incompatible germ maps.

Put \(R_n=B/(t^n)\). Suppose that for arbitrarily large
\(n\) there is an actual ordinary \(R_n\)-sheaf \(F_n\)
with free rank-\(r\) stalks, singular support in
\(0_N\cup\Lambda\), and normalized derived microstalk
\[
                  [R_n\xrightarrow{t}R_n]
                  \quad\text{in degrees }-1,0.
 \tag{164}
\]
Also prescribe its germ along one whole circle fiber
\(A_j=\{x_j\}\times S^1\) in each connected component
of the base: it agrees there with the reduction of a
fixed full-period local Milnor lattice \(L_j\).

Refine the triangulation so that these fibers are full
subcomplexes and their stars lie in the model domains.
The germ observation supplies isomorphisms on the fixed
stars. Include their matrices as witnesses in the framed
cellular diagrams. There are finitely many diagrams and
witnesses at each level because \(R_n\) is finite.
The stated conditions and the chosen witnesses survive
reduction. The finite-branching tree argument therefore
selects a compatible tower. The inverse limits of its
finitely many matrices define an ordinary \(B\)-sheaf
\(F\), with free rank-\(r\) stalks and
\(F|_{\operatorname{St}(A_j)}\simeq L_j\).
No exchange of an arbitrary stalk with an inverse limit
is required.

For completeness, the singular-support and microstalk
checks use only the first two reductions. Each local
Morse test of the limiting finite diagram is a bounded
complex \(C\) of finite free \(B\)-modules, commuting
with coefficient reduction. If \(C/tC\) is acyclic,
canceling unit differentials shows that \(C\) is acyclic.
Thus \(SS(F)\subset SS(F_1)\). At a point of
\(\Lambda\), the minimal complex has precisely one
term in each of degrees \(-1,0\), by its reduction
modulo \(t\). It is
\[
                  [B\xrightarrow{a(t)}B],
                  \qquad a(t)\in tB.
 \tag{165}
\]
Its reduction modulo \(t^2\) has one-dimensional
cohomology in both degrees, so \(a(t)\notin t^2B\).
Hence \(a(t)=t u(t)\) for a unit \(u(t)\), and
\(C\simeq k\) in the normalized degree. These
microstalks give \(k_Y\), since a rank-one
\(\mathbf F_2\)-local system has trivial monodromy.
After inverting \(t\), all nonzero microstalks vanish.
It follows that \(E=F[1/t]\) is a rank-\(r\)
\(K\)-local system, and the free stalks make
\(F\hookrightarrow E\) an actual lattice inclusion.

The whole-fiber witness is needed for the exact period.
The rank-one circle diagrams \((\mathrm{id},t)\) and
\((\mathrm{id},t u(t))\), with \(u(t)\in1+tB\), have
the same point germs and microstalks but different
localized holonomy. The prescribed model on \(A_j\)
fixes this holonomy to \(t^{-1}\mathrm{id}\).
Once \(E\) is known to be a local system, its circle
holonomies on the connected base are conjugate; the
specified scalar is therefore the holonomy everywhere.
In a flat frame on the real-time cover this gives
\[
                         F_{s+1}=tF_s.
 \tag{166}
\]

If full local-model isomorphisms are desired, include
the analogous fixed-star witnesses at finitely many
vertices. The same compactness argument preserves
them. The proof and the weaker sufficient hypotheses
are in [the germ compactness note](finite_diagram_compactness_from_germs.md).
This removes a completion issue; it does not produce
the finite-order sheaves assumed in (164).

## 65. The angular coefficient sequence descends

Let \(0<a<b\le2a\), and retain the actual genuine expressions
for the current comparison maps. On each fine chamber suppose
\(g_{ij}h_{ij,C}^{-1}\in1+I_a\), where the preferred maps
use matched graph and primitive frames. Every additional change
from those current frames to the actual cap frames must either
be a whole-block cap comparison or have gain at least
\(\delta>b-a\). This bound includes prior side gauges as
well as physical wall words.

For any such positive change \(P=1+R\), with \(R\in I_e\),
\[
             \operatorname{Ad}_P(M)-M=[R,M]P^{-1}
                           \in I_{a+e}\qquad(M\in I_a).
 \tag{167}
\]
Consequently the current transport on \(I_a/I_b\) agrees
with its matched graph/cap transport. The same assertion holds
for current gauges of gain \(a\), by \(b\le2a\).

To see that this transport preserves an angular kernel, compose
the source negative kernel with the actual comparison and the
target closed positive-side quotient. This is an already defined
local sheaf map. On every complete positive-side graph test cone
it is zero: matched genuine recuts preserve the full complex
action of a root. The strict-side detection of Section 62 makes
it zero at the ramified and threshold stalks too. The inverse
comparison gives equality of the kernels. Do the same on the
other side.

Current central flatness, or equivalently the strict matched
graph triples and the same detection, then descends the quotient
maps and their triples. Thus the actual labelled coefficient
atlas has the exact sequence
\[
 0\longrightarrow\mathcal C^{\rm src}
 \xrightarrow{\iota}\mathcal E_+\oplus\mathcal E_-
 \xrightarrow{\partial}\mathcal A\longrightarrow0.
 \tag{168}
\]
Its specialization maps to the original acting coefficient
sheaf. Equation (168) is not replaced by a sequence of the
ordinary images of differently labelled summands: that would
identify different imaginary periods. Nor was an equivalence
of different ancestors' full value-plane complexes assumed.
The proof and an actual low-gain gauge counterexample are in
[the angular descent note](global_angular_band_descent_from_current_walls.md).

## 66. One graph reference supplies the initial global side cochains

There is an intrinsic graph reference on the unramified locus
with which all the local models can be compared. Put
\(\Gamma_0=\ker(\operatorname{Re}:\Gamma\to\mathbf Z)\) and
\(B_\Gamma=k[\Gamma_0][[t]]\). The primitive/time cover of
\(Y\times S^1\) carries the staircase lattice
\(t^{\lfloor s-\operatorname{Re}H\rfloor+1}B_\Gamma\).
Under the deck transformation given by \((\ell,m)\), identify
fibers by \(T^{m-\operatorname{Per}_\lambda(\ell)}\).
The conventional ambient holonomy is the inverse; in particular
the increasing-circle holonomy is \(t^{-1}\). The finite sum
of the sheet lines defines the graph reference over
\(X\setminus D\). No extension through branch is asserted
by that definition.

The residual imaginary-period line is trivial on each of the
contractible source balls used by the finite Milnor atlas.
The original finite cohomology comparisons therefore apply
with these coefficients, with their prescribed endpoint
monomials. On a common fine chamber let \(B_i\) be its
actual graph-to-Milnor map. Then
\[
                        h_{ij}=B_iB_j^{-1},\qquad
                        h_{ij}h_{jk}=h_{ik}
 \tag{169}
\]
hold before forgetting the genuine labels. With local graph
trivializations the actual reference transport is inserted
between the two factors; its own triple identity gives (169).

Choose the initial actual \(g_{ij}\) from the preferred
whole-star extensions. The normalized central-residue identities
hold with the coefficient line, not just after its augmentation
to \(k\). The same finite height-gap argument therefore gives
the initial gain estimate with genuine coefficients. On the
common graph-wall complement the single indexed cochain
\[
                 u_{ij}=[g_{ij}h_{ij}^{-1}-1]
 \tag{170}
\]
has \(\delta u=c\), where \(c\) is the actual current
triple defect. There is no independently chosen spatial anchor
in this formula.

Take the first band below one. All active source-target pairs
are then separated, since a same-endpoint period has integral
real action. The physical panel identity and complete collar
maps supply the actual closed-side extensions of (170).
Their uniqueness on strict-side test cones makes them agree
on overlaps. Applying the same detection to the triple identity
gives the global equations
\[
                   \delta\beta=\iota(c),\qquad
                   v=\partial\beta\in Z^1(\mathcal A).
 \tag{171}
\]
In the older independent-anchor notation, comparison with this
single reference supplies the missing cochains \(z_\pm\)
with \(\delta_{\rm spatial}z_\pm=-q_\pm k\). The anchor
loop was not zero; it now has its specified cancelling side
homotopy. The construction is in
[the initial global side-cochain note](initial_global_side_cochains_from_graph_reference.md).

For completeness, (168) also supplies the actual relative source
complex which was required in Section 63:
\[
 \mathcal R^{\rm src}
  =[\mathcal C^{\rm src}\xrightarrow{\iota}
                     \mathcal E_+\oplus\mathcal E_-]
  \simeq\mathcal A[-1].
 \tag{172}
\]
Its projection to \(\mathcal C^{\rm src}\), followed by
specialization, is the specified map to the ordinary acting
coefficient sheaf. The pair \((c,\beta)\) is a degree-two
source cocycle. A finite cellular or functorial Cech model
retains every prescribed boundary nullhomotopy and actual
recut. Thus no additional full-value inter-chart equivalence
is needed to define this complex. See
[the actual source-complex construction](physical_wall_relative_source_complex.md).

## 67. A packet correction preserves the common reference

The reference in (169) can be retained at later orders.
Suppose the current actual data have (170)--(171), and solve
the actual labelled packet equation
\(\delta\alpha=v\) after finite refinement. Choose local
side lifts \(\lambda\) of \(\alpha\), and let
\[
                   \iota(b)=\beta-\delta\lambda.
 \tag{173}
\]
Then \(\delta b=c\). Off the alignment walls, \(\iota\)
is an isomorphism. Write \(\lambda=\iota(\ell)\) there.
The stronger relation retained by (173) is
\[
                              b=u-\delta\ell.
 \tag{174}
\]
Choose actual chamber gauges \(G_i\equiv1+\ell_i\pmod{I_b}\).
This is the only property needed for the following algebraic
calculation. For actual lifts
\(\widetilde b_{ij}\), put
\[
 g'_{ij}=(1-\widetilde b_{ij})g_{ij},\qquad
 B'_i=G_iB_i,
 \qquad h'_{ij}=B'_i(B'_j)^{-1}.
 \tag{175}
\]
Equation (174) gives \(g'_{ij}\equiv h'_{ij}\pmod{I_b}\).
The new \(h'\) is strictly flat as an actual labelled
pointwise cocycle, and \(g'\) is flat to the new precision.
The gain bound in Section 65 includes all the prior positive
and side gauges. It controls their action on the next narrow
coefficient band, but does not prove exact physical wall purity
at higher orders. In fact the additive current-projector gauge
can acquire a diagonal wall jump; Section 6 of the preferred-frame
note gives a two-graph determinant counterexample. Iteration of
the side-extension argument requires a multiplicative wall
realization with its actual whole-block collars in addition to
the algebraic identities (173)--(175).

At a same-endpoint positive period \(\gamma\), the generic
angle gives \(\eta\gamma\ne0\). On a small whole source
block all the constituent actions have that same sign, so
(168) is simply the isomorphism from the actual \(\mathcal C\)
to its one nonzero side term, and \(\mathcal A=0\). This
keeps the true integer threshold stalks and the diagonal
period coefficients. The actual whole-block/no-internal-jump
reference provides their side germ; the separated-endpoint
fixed-slice formula is not used there.

The proof of (173)--(175), including this period case, is in
[the preferred-frame induction note](pointwise_preferred_frame_induction.md).
It retains the stronger initialization required by Section 31.
It does not itself solve \(\delta\alpha=v\). With (171)
now available, that remaining problem can be posed directly in
the actual packet sheaf \(\mathcal A\), using its specified
connecting map to the original obstruction. A projected
degree-two matrix class is no longer being substituted for
that degree-one packet cocycle.

## 68. Multiplicative angular factorization preserves the walls

The higher-order problem identified in Section 67 has a local
multiplicative repair. Work in the current graph frame \(B\),
with genuine action labels, and let \(M\in I_a\) be an actual
lift of a separated-block packet coefficient. Put
\[
                  U=B^{-1}(1+M)B.
 \tag{176}
\]
The real gain and the angular degree of a labelled matrix entry
are additive under composition. At a point, the strictly positive,
zero, and strictly negative angular pieces therefore give three
positive-real-gain groups. Recursion in the real gain gives a unique
factorization
\[
                     U=U_{\rm pos}U_{\rm zero}U_{\rm neg}.
 \tag{177}
\]
To construct it, split the leading error into the three pieces,
insert the corresponding corrections in that order, and repeat.
Moving a correction past an earlier factor raises its gain.
This uses ordinary multiplication over \(k\), without logarithms
or division by integers. The three leading pieces are a direct
sum, so the same argument proves uniqueness and functoriality.

Off alignment, write \(U=U_+U_-\) and set \(B'=BU_+\).
This gives the prescribed additive side lift in \(I_a/I_b\)
when \(b\le2a\). At a regular new wall the positive factors
on the two sides are \(U_{\rm pos}\) and
\(U_{\rm pos}U_{\rm zero}\). Hence the new matched wall ratio is
\[
                       (B'_+)^{-1}B'_-=U_{\rm zero}^{-1}.
 \tag{178}
\]
At a multiple wall the ratio belongs to the whole zero-bin group.
The generic period exclusion makes its directed block graph
acyclic: a directed cycle would give a positive aligned period.
Thus (178) is a finite word of the genuine aligned block roots.
For an old matched wall \(B_\tau=B_\sigma S\), angular
factorization is equivariant under conjugation by its zero-angle
word \(S\); away from a new joint this gives
\(B'_\tau=B'_\sigma S\). At a joint retain the whole zero bin.

These are actual lattice gauges through ramification. The current
frame and its inverse preserve the limiting real flag at the star
center. In its weighted operator order \(\nu_0\), the separated
packet lift has a strict margin \(\nu_0(M)\ge g>a\). Angular
projection in the current graph frame preserves that order.
Every term of degree \(l\) in (177) has order at least \(lg\).
For sufficiently small movement of the critical heights,
\[
             F^0_{s+\epsilon}\subset F^x_s
                              \subset F^0_{s-\epsilon}.
 \tag{179}
\]
Consequently a constant matrix of central order \(c\) has actual
gain at least \(c-2\epsilon\) on the whole smaller star. Choosing
\(2\epsilon<g-a\) proves convergence and actual lattice
preservation for the factors and their inverses. Whole central
blocks, rather than individual ramified eigenlines, are used.

For a fixed target \(I_N\), retain the recursion with a spare
central cutoff above \(N+2\epsilon\). Only finitely many input
monomials and their products occur below that cutoff. Their
walls have a finite common refinement, and (177)--(178) hold
modulo the actual \(I_N\), including threshold and branch stalks.
Keep these factorization data throughout the finite-precision
induction; an arbitrary higher-order lift would lose the property.
No finite chamber decomposition for all orders at once is needed.
The proof and the exact repair of the determinant counterexample
are in [the nonlinear factorization note](nonlinear_current_angular_factorization.md).

## 69. A finite current packet can be contracted

Fix a supplied finite current wall presentation, with the physical
wall property through the working precision, and a coarse positive
action window around \(a\). The true angular sequence (168) and
the global side cochains give the specified cocycle
\(v=\partial\beta\in Z^1(\mathcal A_{a,b})\).
The complete abstract \(\Gamma\)-label sheaf can be used to define
this sequence; only the finitely many supplied and continued
coefficient copies are used in the following chain calculation.

Resolve the finite root cover and saturate the compact supplied
source through the coarse action window. The positive and negative
root flows give a compact trace in the discrete action cover.
It has finitely many label branches and misses the excluded
critical and singular-branch fibers. Its smooth-branch part lies
in finitely many complete inverse-action arcs. For each ordered
central pair, intersecting arcs with the same genuine action are
merged; distinct retained arcs have disjoint smaller strips.
Use the whole Milnor difference object on each strip.

Choose the complete branch cylinders and their outer normal collars
first, then an inner spatial cutoff. Flow continuity and the normal
distance estimate put the propagated cutoff faces inside those
cylinders. The exterior trace is now compact and unramified.
Only after these choices take \(b-a\) smaller than all the relevant
primary and prior-gauge gaps. The coefficient identifications
of Section 65 then identify the actual exterior angular terms with
the graph-line sheaves
\[
                    \mathcal L_\gamma
                       k_{\{\eta Z_\gamma=0,\ a<\operatorname{Re}Z_\gamma\le b\}}.
 \tag{180}
\]
The relative Borel--Moore chain model uses the closed pair
\((\{w\ge a\},\{w\ge b\})\), with its dualizing shift.
This gives the open lower and closed upper stalks in (180).
Proper forward prisms, ending on a full collar above \(b\),
give an actual contraction \(H_E\) on the retained exterior
source and its faces. Its coefficient maps are the actual gain
inclusions, transported by inverse time.

On a common realized cellular diagram let \(P\) be the exterior
mask. Its commutator with the differential records every cutoff
incidence. Set
\[
 \alpha_E=H_E Pv,\qquad
 v_B=v-d\alpha_E=(1-P)v+H_EdPv.
 \tag{181}
\]
Then \(dv_B=0\), and its full support lies in the branch
cylinders. On each actual pair/label summand the long-strip
relative cohomology vanishes, including the outer normal face.
Use a thick outer collar as a cellular relative subcomplex.
The kernel model of relative cochains gives a primitive literally
zero on that collar, so its extension by zero is a cochain map
into the global angular complex. Finitely many whole-block
summands and their actual recuts give
\[
                   \alpha=H_E Pv+H_Bv_B,\qquad d\alpha=v.
 \tag{182}
\]
No matching of independently chosen exterior and branch
homotopies is required: their mismatch is the retained second
term of (181). A finite étale block cover can be handled by
transporting choices along the free orbit of a labelled inverse
arc, without averaging in characteristic two.

This proves the fixed-current-source statement. It does not
triangulate the entire possibly accumulating infinite label sheaf.
The finite realized source, its prisms, and its faces map to the
actual global coefficient complex, and (182) holds there.
See [the exterior contraction](exterior_actual_angular_band_contraction.md)
and [the complete branch assembly](compact_current_packet_contraction.md).

## 70. A uniform bound for the complete correction process

The prescribed lifts in
[the full-update construction](full_update_lifts_and_label_provenance.md)
and the [mixed-transport estimate](mixed_branch_transport_label_compactness.md)
give a uniform precision increment below each fixed target.
In particular the steps of Sections 67--69 cannot accumulate
at a finite precision without reaching the target.

Fix a nonintegral initial precision \(a_0>0\) below the initial
comparison bound, a terminal precision \(T\), an auxiliary actual
wall precision \(H>T\), and a larger fixed action ceiling \(M\).
The original ancestor models remain fixed. Smooth-branch tubes
are auxiliary cohomology charts, with a fixed finite alphabet of
source primitive calibrations. Restricting one along a later long
action strip adds its actual central continuation, with its action
cost; it introduces no independent primitive calibration.

The branch primitive in Section 69 has a quantitative support
property. The finite map \((\mathcal Z,n)\) lifts
\((z,(1-s)n)\), joining an active constituent to the central
curve with its complex action unchanged. A nonzero output in one
pair/label strip has a nonzero input there. Their central points
can be joined with absolute action cost at most
\((b-a)/\cos\theta\). The normal parts remain in fibers of a
fixed action-preserving retraction and in specified exact source
neighborhoods. These neighborhoods and the complete relative
collars are chosen before the band width.

The mixed-transport estimate controls arbitrary successions of
these transfers, positive exterior continuations, and the specified
primary changes of endpoints. Buffered retraction neighborhoods
give a positive cost for leaving one primitive chart. Near a zero
of a branch one-form, a primitive annulus and the analytic gradient
inequality give the same first-exit bound. This bounds the number
of letters in the fixed primitive-transition alphabet by the total
charged transport cost, including direct small endpoint changes.
It does not allow free motion along arbitrary level sets.

For a tube output \(M_0\), the return to the original atlas uses
the actual central cohomology maps \(a_s,a_t\):
\[
                         M_{\rm orig}=a_tM_0a_s^{-1}.
\tag{183}
\]
Realize this in the original adapted central chains. An active
central order \(g>a\) and the flag sandwich give actual gain
at least \(g-2\varepsilon>a\) on a smaller star. The resulting
band class is the specified coefficient comparison. No full
tube-to-ancestor lattice discrepancy is inserted in the current
frames.

The common-preimage correction also has a prescribed actual lift.
If \(m_+,m_-\) are its supplied side representatives and
\(P_+,P_0,P_-\) are their common central cohomological bin maps,
take
\[
              \widetilde b=(P_++P_0)m_++P_-m_-.
\tag{184}
\]
It belongs to the actual \(I_a\) and has the required two side
images. Together with the nonlinear factorization of Section 68,
it makes the complete update an expression in supplied maps,
positive products, and positive inverses. Old higher linear
residuals keep their expressions. Nonlinear tails remain words
in their positive factors; they are not assigned new smaller
birth weights. No arbitrary higher-order term is added to (184).

Give a positive atom born at precision \(e\ge a_0\) weight \(e\).
If an acting word also contains native positive primary increments
\(p_\mu\), the actual gain filtration gives
\[
                   \sum_\nu e_\nu+\sum_\mu p_\mu\le b.
\tag{185}
\]
The native increments are counted as geometric costs, including
arbitrarily small internal changes; they are not fictitious
weight-\(a_0\) atoms. If existing atom complexity is at most
\(K e\), with \(K\) also bounding the native cost constant,
the input complexity is at most \(Kb\).

The complete linear transfer adds at most \(C(b-a)+\epsilon_j\).
Here \(\epsilon_j\) is a summable per-output-lineage collar cost.
Choose direct common-star representatives with radii at most
\(2^{-2^j}\), also satisfying every actual gain requirement.
This estimate counts the bounded number of local operations in
the update formula, not the number of cells in a changing cover.
Assign the fresh active output birth weight \(a\). Thus
\[
 K_{j+1}\le K_j\frac{b}{a}
               +C\frac{b-a}{a}+\frac{\epsilon_j}{a},\qquad
 \frac{K_{j+1}+C}{b}
       \le\frac{K_j+C}{a}+\frac{\epsilon_j}{ab}.
\tag{186}
\]
The ratios telescope over consecutive bands. Below \(M\),
\[
 K_j+C\le\frac{M}{a_0}(K_0+C)
                   +\frac{M}{a_0^2}\sum_j\epsilon_j.
\tag{187}
\]
After cutting an expression at its product vertices, the mixed
transport bound applies to all its one-input portions. Equations
(185)--(187) therefore give finitely many genuine complex labels
for the fully expanded expressions, independently of the number
of precision steps.

Only now take the compact set of allowed aligned modes with those
labels. The angle excludes its critical and bad branch fibers.
Sufficiently small primary conversions are internal to complete
Milnor blocks. All remaining conversions, including the finitely
many needed auxiliary coefficient comparisons, have one positive
lower gap \(\delta_M\). Earlier inserted gauges have gain at least
\(a_0\). A fixed width smaller than \(a_0\), the initial
comparison bound, and \(\delta_M\) consequently works at every
stage up to \(T\). This order of choices proves finite termination.

See [the full update](full_update_lifts_and_label_provenance.md),
[the mixed bound](mixed_branch_transport_label_compactness.md), and
[the uniform precision conclusion](uniform_finite_precision_step_size.md).

## 71. Global ordinary quantization

Let \(X\) and \(Y\) have the hypotheses of Section 1, with no
restriction on the reduced branch divisor. There is an ordinary
\(B=\mathbf F_2[[t]]\)-sheaf \(F\) on \(X_{\mathbf R}\times S^1\)
with the local Milnor models, free rank-\(r\) stalks, normalized
microstalk \(k_Y\), and geometric period \(t\). Its localization
is a rank-\(r\) \(K=\mathbf F_2((t))\)-local system.

For an integer \(n\ge1\), apply Section 70 with
\[
                         T=n+\tfrac12,\qquad H>T.
\tag{188}
\]
Choose the fixed width \(h>0\) below the established bounds and
outside the countable set
\(\{(m-a_0)/j:m\in\mathbf Z,\ j\ge1\}\).
Use successive widths \(h\), followed by a shortened step to
\(T\). Every band endpoint is nonintegral. A same-source period
has integer real action, so an active such copy lies strictly
inside its band and has an actual constant whole-block lift.
All other active central copies have the strict lower margin
used in (183)--(184). This avoids any exact-integer lift in the
finite-order construction.

At each step Sections 65--69 and the prescriptions in Section 70
give actual comparison maps on a finite refinement, with the new
curvature in \(I_b\). The physical wall words are maintained
modulo the fixed auxiliary actual \(I_H\) throughout. Computations
in central coordinates use a larger cutoff, so their discarded
tails lie in this actual ideal on the whole retained collars.
The process ends with curvature in \(I_T\).

For a whole-period local lattice, the definition of the gain ideals
and \(F_{s+n}=t^nF_s\) give
\[
                   I_n=t^n\operatorname{End}(F_i).
\tag{189}
\]
Since \(I_T\subset I_n\), the final comparisons satisfy their
ordinary cocycle identity on \(F_i/t^nF_i\). Specialize the
genuine period coefficients to \(k\). These actual isomorphisms
then glue to an ordinary sheaf \(F_n\), locally the original
Milnor quotient, with free rank-\(r\) \(B/(t^n)\)-stalks.

For arbitrary \(n\), the resulting \(F_n\) are constructible for
one finite stratification of the fixed analytic front. Apply
Section 64: finite coefficient rings give a finitely branching
tree of framed diagrams and local-model witnesses. It has a
compatible infinite path. Taking the inverse limit of its
finitely many matrix entries gives \(F\), with the local models
and their normalized microlocal degree. The full-circle witnesses
retain the period. In the convention \(F_{s+1}=tF_s\), increasing
circle holonomy of \(F[1/t]\) is \(t^{-1}\mathrm{id}\).

The local maps become isomorphisms after inverting \(t\), so
\(F[1/t]\) is an ordinary local system. The normalized microline
is constant: its scalar automorphism group is
\(\mathbf F_2^\times=\{1\}\). This completes the global gluing
in the surface setup. The proof uses the actual relative
cohomology models and their maps throughout.

A shorter proof overview is in
[the global construction](global_constructible_gluing.md).
The interfaces are checked in
[the dependency audit](global_constructible_dependency_audit.md).
Identification with a particular KPS quantization is a further
comparison and is not needed for this existence construction.
