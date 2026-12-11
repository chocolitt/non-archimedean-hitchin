# Central value excision and uniform comparisons near ramification

September 2, 2026.

An ancestor Milnor tube can be recentered at any of its critical
points by a value-preserving construction. One first removes the
regular background on a small value disc, then excises the regular
part of the phase domain. The resulting value sheaf is the local
Milnor value sheaf. Actual stable generating-family comparisons
identify these objects, including their cap maps.

It follows that preferred cap comparisons between two ancestor
models induce the canonical maps on every central real-phase
residue. Their discrepancy from any actual microlocally normalized
comparison has a uniform positive real gain on a sufficiently small
neighborhood of the center, including ramification. Compact
refinement gives one bound for a finite atlas.

The result concerns the local value comparisons and this real-gain
bound. It does not assert global descent of the full value complexes
or assign complex path labels to an arbitrary matrix.

## 1. Models and the precise statement

Write \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\).
An ancestor is an admissible proper holomorphic Milnor value tube
\[
 S:\mathcal M\longrightarrow U\times D,
 \qquad r:\mathcal M\longrightarrow U,\qquad
 p:U\times D\longrightarrow U,
 \tag{1}
\]
with \(m\) phase variables. The compact convex value domain \(D\)
contains the critical values in its interior. On the phase
boundary, the value map is a submersion over the values being
used. The critical locus is the prescribed smooth finite
Lagrangian, cut out regularly by the phase derivatives. Thus its
central phase critical points are isolated.

The value complex and its cap description are
\[
 C_S=\operatorname{Cone}(p^{-1}T\longrightarrow RS_*k)[m-1],
 \qquad T=Rr_*k,
 \tag{2}
\]
and, for a nonempty contractible admissible cap \(A\),
\[
 R\Gamma(A,C_S)
   =R\Gamma(M_x,S_x^{-1}A;k)[m].
 \tag{3}
\]
These are the complexes in
[the reduced Gauss--Manin note](reduced_gauss_manin_and_quadratic_stabilization.md).
All cone calculations below can be made on the actual relative
cochain complexes. Restrictions and the displayed compositions
therefore give specified maps, not unspecified isomorphisms of
groups.

Fix finitely many such ancestors near \(x_0\). Match their full
critical primitives on each common source germ. The required
additive constant can differ from one source germ to another;
the comparison of value coordinates includes that translation.
Its real part is the integer dictated by the common circle
phase. We do not presume that one translation identifies two
entire ancestor value planes.

The local claim is:

1. The normalized value sheaves of their recentered critical-point
   models admit actual value-sheaf comparisons, obtained by
   restrictions, excision, coordinate changes, and quadratic
   stabilization.
2. These comparisons commute with original-real cap maps and
   regular rotated-imaginary value cuts.
3. In each central real-phase residue, the resulting map is the
   unique normalized Sato comparison. Every preferred graph
   comparison obtained from the ancestor cap decompositions induces
   precisely this map, including for chambers accumulating at a
   branch point.

The assertions apply to the whole local critical block when its
critical points split. No Morse splitting is extended through the
ramification point.

## 2. Removing the regular background is necessary

Let \(D_0\Subset D\) be a small contractible closed value domain,
and put
\[
 G_0=C_S|_{U\times D_0},\qquad p_0:U\times D_0\to U.
\]
Define its reduction by
\[
 \operatorname{red}_{D_0}(G_0)
  =\operatorname{Cone}
    \bigl(p_0^{-1}Rp_{0*}G_0\longrightarrow G_0\bigr).
 \tag{4}
\]
There is no extra shift in (4).

Write \(\mathcal M_0=S^{-1}(U\times D_0)\), \(T_0=Rr_*k_{\mathcal M_0}\),
and \(F_0=R(S|_{\mathcal M_0})_*k\). Proper base change gives
\[
 G_0=\operatorname{Cone}(p_0^{-1}T\to F_0)[m-1],
 \qquad
 Rp_{0*}G_0=\operatorname{Cone}(T\to T_0)[m-1].
 \tag{5}
\]
The cone-of-cones identity for \(T\to T_0\to F_0\) yields
\[
 \boxed{\quad
 \operatorname{red}_{D_0}(C_S|_{D_0})
   \simeq
 C_{S,D_0}:=\operatorname{Cone}(p_0^{-1}T_0\to F_0)[m-1].
 \quad}
 \tag{6}
\]

Equivalently, restriction of absolute and fiber cochains gives an
actual map
\[
 C_S|_{D_0}\longrightarrow C_{S,D_0}.
 \tag{7}
\]
Its fiber is the complex pulled back from
\(\operatorname{Cone}(T\to T_0)[m-1]\). This is exactly the regular
background removed in (4).

For nested contractible regions \(D_1\subset D_0\subset D\), the
maps (7) compose. This is literal transitivity of restriction on
the absolute-cohomology terms and the fiber-cohomology terms.
Alternatively, reduction kills complexes pulled back from the
base, so reducing successively gives the same final normalization.
The same statements hold for compatible cap and strip intersections.

For example, a small disc about one simple critical value of a
morsified cubic still has a rank-two regular stalk in the raw
restriction of the cubic value sheaf. Reduction removes its
regular background and leaves the rank-one local quadratic value
sheaf. Raw restriction is therefore not the claimed excision map.

## 3. Value-preserving excision at all critical points over one value

Choose \(D_0\) about one central complex critical value \(c\),
containing no other central critical values. After shrinking \(U\),
its critical points are exactly the deformations of finitely many
central points \(z_1,\ldots,z_q\) in the ancestor phase domain.
The points \(z_a\) need not merge with one another; each can itself
be a ramified critical block.

Choose disjoint small phase balls about the \(z_a\), with smaller
concentric balls inside them. Choose both radii to be Milnor
radii, and then shrink \(D_0\) and \(U\). The value map on both
boundary spheres is a submersion over \(D_0\). The same holds on
the annular regions between them. All deformed critical points
remain in the smaller balls.

These choices are uniform over \(U\). At the central parameter
they follow from the Milnor sphere condition; compactness of the
chosen boundary strata preserves the condition after shrinking
the parameter and value domains. The old phase boundary is
regular by admissibility. The complement of the smaller balls,
and each overlap annulus, is consequently a proper submersion
over \(U\times D_0\), respecting its boundary strata.
Its Gauss--Manin complex is locally constant in the value
coordinate. Normalization over the contractible domain \(D_0\)
therefore kills that complex.

Here is the full cohomological calculation. Cover \(\mathcal M_0\)
by the union \(N\) of the larger critical balls intersected with
\(\mathcal M_0\), and the regular complement \(P\) of the smaller
balls. Use collars to make this an excisive cover. Apply relative
Mayer--Vietoris to both the absolute-cohomology and fiber-cohomology
diagrams defining (2). Their cones give a triangle
\[
 C_{S,D_0}\longrightarrow C_N\oplus C_P
                 \longrightarrow C_{N\cap P}\xrightarrow{+1}.
 \tag{8}
\]
The last two regular-region terms \(C_P,C_{N\cap P}\) vanish.
Thus restriction gives the actual isomorphism
\[
 \boxed{\quad
 C_{S,D_0}\xrightarrow{\sim}
       \bigoplus_{a=1}^q C_{S,z_a}.
 \quad}
 \tag{9}
\]
The summands are the normalized value sheaves of the small local
Milnor tubes. Every map preserves the complex value variable.
Taking derived sections over any cap therefore gives compatible
maps for all those caps and all their inclusions.

The underlying regular-complement excision is the usual
localization of vanishing cohomology at isolated critical points;
see [Siersma--Tibăr, Sections 1.3--1.6](https://webspace.science.uu.nl/~siers101/Kiev_lecturesFINAL.pdf).
Equations (4)--(9) keep its normalization and its maps over the
whole value domain.

The construction also compares independently chosen local Milnor
tubes for the same phase germ. Put a smaller critical ball in their
common germ neighborhood and apply (9) to each. The regular
complements disappear; one does not need a coordinate change
defined over both originally chosen large tubes.

## 4. Stable comparisons of the recentered value models

Let two recentered phase germs generate the same parametrized
Lagrangian and the same critical primitive. They admit an explicit
common stabilization. In cotangent coordinates \((q,\xi)\), choose
a symmetric matrix \(A\) such that
\[
 \rho=\xi-Aq
\]
is a coordinate on the Lagrangian germ. One choice works at any
finite set of central source points. If the old phase is \(F(q,z)\),
use
\[
 \mathcal K_A(x;\rho,q,z)
   =F(q,z)-\tfrac12q^TAq-\rho q+\rho x+\tfrac12x^TAx.
 \tag{10}
\]
The explicit divided-difference coordinate change gives
\(\mathcal K_A=F(x,z)-u\cdot v\). Eliminating \((q,z)\) instead
has an invertible phase Hessian, since \(\rho\) is a coordinate on
the critical locus. The holomorphic Morse lemma with parameters
therefore gives a stabilization of the common Legendre phase
determined by \(Y\) and its primitive. The details are in
[the common-ancestor formulas, Section 3](broken_path_generating_family_comparisons.md).

These are identities and coordinate equivalences of holomorphic
functions, including their values. Restrict to sufficiently small
critical Milnor tubes inside their coordinate domains. The
comparison between any previously chosen local tubes and these
ones is supplied by (9).

For the quadratic factors, use the actual value-sheaf comparison
\[
 C_{F+v^2}\xrightarrow{\sim}C_F
 \tag{11}
\]
from the finite double-cover trace sequence over \(k=\mathbf F_2\),
as proved in
[the quadratic-stabilization note, Sections 4--5](reduced_gauss_manin_and_quadratic_stabilization.md).
It commutes with value restriction and with cap sections. Product
stabilizations are coherent over \(k\). The compact quadratic
domains can be chosen inside the coordinate neighborhoods:
first shrink the original value window, then choose the quadratic
radius whose square exceeds the remaining value oscillation.
An additional common critical-ball restriction compares these
domains whenever necessary.

We obtain an actual isomorphism of the recentered normalized
value complexes, not merely an isomorphism of their vanishing
groups or original-real filtrations. For a finite collection,
choose a common local model at each source point and one such
comparison from every ancestor to it. Their pairwise comparisons
then compose through that same common model.

## 5. The induced map on a central real-phase residue

For the moment work in one original real-height window of an
ancestor. Let \(h\) be a central real critical height. Choose
\(a<h<b\), with no other central heights in \([a,b]\), and shrink
the base so that all heights belonging to this cluster lie
strictly between the endpoint collars.

Use small convex complex value domains about the central critical
values having real part \(h\). The domains can be chosen as thin
rectangles in rotated coordinates. Make their whole left edge
lie to the left of \(a\), and their whole right edge to the right
of \(b\). Then shrink the base again so the relevant critical
values lie in their central interiors. Every cap used for
\(a\le s\le b\) is nonempty and contractible.

Write \(W_S(s)\subset V_S\) for the original-real cohomology
model. Restriction to these value domains, followed by (7) and
(9), gives actual cap maps
\[
 W_S(s)\longrightarrow\bigoplus_z W_{S,z}(s),
 \qquad a\le s\le b.
 \tag{12}
\]
At \(s=b\), every local cap contains all critical values of its
local block, and its complement is a regular collar. Its reduced
cap sections vanish. Therefore (12) factors through
\[
 R_{S,h}(s)=W_S(s)/W_S(b)
 \longrightarrow\bigoplus_z W_{S,z}(s).
 \tag{13}
\]
One can equivalently form the quotient as the cofiber of the
upper-to-current cap map; all maps then remain the specified
relative cochain maps.

Both sides of (13) are ordinary sheaves in the normalized
cohomological degree. At \((x_0,h)\) they have zero stalk.
Their nonzero microsupport is precisely the same finite
collection of smooth positive spectral germs. The map (13)
induces the identity on each normalized microstalk: in a
neighborhood of its critical point it is the restriction map
on the identical local relative pair. Over \(k\), that is the
unique nonzero scalar.

The zero-stalk Sato comparison now proves that (13) is an
isomorphism on a whole smaller neighborhood of \((x_0,h)\).
On a common lower collar it is a constant vector-space
isomorphism
\[
 R_{S,h}(a)\xrightarrow{\sim}\bigoplus_z V_{S,z}.
 \tag{14}
\]
Its germ is the canonical normalized one. This proves that
the actual value-excision maps induce the canonical Sato
comparison on the entire active residue, including its
constant bottom.

Combining (14) with the stable comparisons of Section 4 gives
the canonical residue map between any two ancestors. The
argument is made with a whole central source block; it remains
valid as that block splits into Morse points.

## 6. Compatibility with the preferred cap decompositions

The map (13) commutes with every regular rotated-imaginary
value-cut projector that is defined on the parameter region
under consideration.

To see this, write the two sides of a regular separator as
\(\Omega^-,\Omega^+\). The projector is defined by the
Mayer--Vietoris restriction isomorphism to these regions.
Its overlap strip has zero relative cohomology because it is
regular and meets the common far-left cap.

Intersect this cover with each small value domain and with
each critical phase ball used above. The restriction maps of
the absolute and fiber cochains commute. Their normalized
cone maps (7) therefore commute as well. This is exactly the
nested-region transitivity of Section 2. Both ways around
the resulting Mayer--Vietoris diagram are restriction to
the same region. Consequently (12), its quotient (13), and
the bottom map (14) commute with the induced projectors.

The small value rectangles are chosen with the same far-left
cap property. Thus whenever a cut passes through such a
rectangle, its regular overlap strip has the same relative
vanishing there. A cut missing the rectangle acts as zero
or identity on that local block. These statements include
fine cuts between newly separated critical values; the cut
need only be regular on the chamber where it is being used.

There is no persistent mixing between different central
complex values in one central real-phase group. If
\(c-c'=i\beta\ne0\), then
\[
 \operatorname{Im}(e^{-i\theta}(c-c'))
       =\cos\theta\,\beta\ne0.
 \tag{15}
\]
They are already separated by regular rotated-imaginary
cuts at the center. If the complex values are equal,
the critical-ball decomposition (9) is used instead.
Translations of the primitive translate the relevant cuts;
within each common source block the translation is constant.

On an étale chamber away from the cut walls, the fine
projectors give the preferred rank-one graph pieces.
The comparison of Section 4 sends each of their normalized
\(k\)-generators to the generator for the same spectral
point. Naturality just proved shows that the ancestor's
preferred graph comparison induces this same map on (14).
Hence on every central real residue it is exactly the
canonical Sato map, independently of the chamber.

## 7. Periodic recutting and the uniform local discrepancy

Choose a cut outside the phases over \(x_0\), and list them
in one period as
\[
 c<h_1<\cdots<h_q<c+1.
 \tag{16}
\]
For ancestor \(i\), its constant gap lattices on a small
neighborhood form a chain
\[
 \Lambda_i^0\supset\Lambda_i^1\supset\cdots
                  \supset\Lambda_i^q=t\Lambda_i^0,
 \qquad
 \Delta_{i,a}=\Lambda_i^{a-1}/\Lambda_i^a.
 \tag{17}
\]
Sections 5--6 apply to the active residue in each original
height window that contributes to (17). Multiplication by
the appropriate integer power of \(t\) identifies that
residue with its recut copy. Integer phase translations
and matrix valuations change in opposite ways, leaving
the real gain invariant.

Let \(g_{ij}\) be any actual full periodic comparison on a
neighborhood of \(x_0\), microlocally normalized. Its maps
on the active residues in (17) are the canonical maps
\(a_{ij,a}\), by the zero-stalk uniqueness theorem.
Let \(h_{ij,C}\) be the preferred graph comparison obtained
from the two ancestor cap decompositions on a fine chamber
\(C\). The preceding sections prove
\[
 h_{ij,C}|_{\Delta_{j,a}}=a_{ij,a}
       =g_{ij}|_{\Delta_{j,a}}\quad\text{for every }a.
 \tag{18}
\]
Here the left map on \(\Delta_{j,a}\) is induced by the
constant endpoint lattices, restricted to \(C\). All the
quotient maps in (18) are the fixed constant maps, not
point-dependent limiting identifications.

Consequently
\[
 u_C=g_{ij}h_{ij,C}^{-1}
\]
preserves the central chain for model \(i\) and acts as the
identity on every \(\Delta_{i,a}\).
Choose one adapted \(B\)-basis for this chain. In the
matrix \(u_C-1\), the central gain of a monomial in block
\((a,b)\) is
\[
 n+h_a-h_b.
 \tag{19}
\]
Every nonzero monomial has strictly positive central gain.
Indeed coefficients above the ordered block diagonal are
divisible by \(t\), diagonal blocks are the identity modulo
\(t\), and coefficients below the diagonal already have
positive height difference.

Let \(d_0\) be the least positive number in
\(\mathbf Z+\{h_a-h_b\}_{a,b}\). It is positive; for one
phase it is one. Shrink once so that every nearby critical
height is within \(d_0/8\) of its central height.
The min--max bounds of each active Milnor block then imply
\[
 \boxed{\qquad
 g_{ij}h_{ij,C}^{-1}-1\in I_{d_0/2}
 \quad\text{on the chamber and its actual map collars}.
 \qquad}
 \tag{20}
\]
For example a source coefficient can be nonzero only
below the largest source critical height, whereas its
target is the full bottom space below the smallest target
critical height. The two height errors cost at most
\(d_0/4\), strictly less than the spare margin in (20).
This verifies the inclusion for every matrix coefficient
and every circle height.

The bound is uniform over all the chambers \(C\). It uses
the central chain kernel, not a minimum of positive gains
over an open chamber. In fact each constant matrix \(u_C\)
extends as an actual automorphism of the whole smaller
neighborhood: the inverse-image description of each
active lattice uses only the endpoints in (17) and its
residue, both fixed by \(u_C\).

The algebraic implications of (18)--(20), including the
coarse packet restriction maps, are recorded in
[the central-layer descent note](central_layer_packet_descent.md).

## 8. A finite cover that retains the branch centers

The compactness step does not take closures of arbitrary
split charts at a point where those charts are undefined.

Start with a finite ancestor cover \(\{U_i\}\) of compact
\(X\), and choose open \(V_i\) with
\(\overline V_i\subset U_i\) that still cover \(X\).
For each \(x\), let
\[
 A(x)=\{i:x\in\overline V_i\}.
 \tag{21}
\]
All ancestors with indices in \(A(x)\) are defined on a
common neighborhood of \(x\). Choose a smaller neighborhood
\(N_x\) on which their central-cluster constructions and
actual normalized comparisons exist. Also make \(N_x\)
disjoint from every \(\overline V_j\) with \(j\notin A(x)\).
Only finitely many exclusions are needed.

Take a finite subcover by such \(N_x\). Choose a sufficiently
fine finite cover by metric balls \(O_\alpha\), with
\(\overline O_\alpha\subset V_{i(\alpha)}\), and so small
that the union of any two intersecting closed balls lies
inside one \(N_x\). A Lebesgue number for the two finite
covers gives this choice. On that \(N_x\), both assigned
ancestor indices belong to \(A(x)\).

For an intersecting pair, select one of the actual
comparisons on this \(N_x\) and restrict it to the overlap.
It remains defined on a neighborhood of the union of the
two closed balls. In particular it extends around every
point of their compact closed overlap
\[
 K_{\alpha\beta}
   =\overline O_\alpha\cap\overline O_\beta.
 \tag{22}
\]
Inverse comparisons are used in the other direction.

Apply Sections 2--7 at every point of (22). Each point
gives a neighborhood and a positive bound in (20) valid
for every preferred chamber comparison there. Finitely
many such neighborhoods cover (22). Taking their minimum,
then the minimum over the finitely many pairs, gives
one \(\epsilon>0\) for all the pairwise discrepancies.
One may decrease it further to include the finite
family of triple-defect bounds.

This bound includes sequences approaching ramification
inside these overlaps. A split Morse chart whose domain
omits a branch point cannot contribute its undefined model
at that limiting point: its retained closure is inside
its actual domain. The branch-containing ancestors instead
use their entire central critical blocks, where (18)
holds. Thus the small Airy transvection between independently
split charts is not used as a comparison across a missing
branch center.

## 9. Boundary and descent scope

The phase-boundary submersion in (1) is substantive. A
compact domain known only to have regular original-real
sublevel boundaries is not automatically a proper
complex-value tube. For the local Milnor constructions
one can arrange the value presentation by first restricting
to a smaller value region about the original critical
cluster. It misses the old outer value face, while its
spherical phase boundary satisfies the Milnor condition.
Shrinking the phase window keeps the straight cap paths
inside this region. The restriction comparison with the
original real model is its normalized zero-stalk Sato
comparison. Retaining this comparison equips that ordinary
model with the stated admissible value presentation.

No such adjustment is inferred for an arbitrary compact
domain with additional critical behavior at its boundary.
The proof applies to the Milnor ancestors and the
admissible comparisons just constructed.

The result supplies the local geometric input for uniform
pairwise real-gain control and its finite-cover version.
It does not turn every real-height comparison into a
value-sheaf isomorphism: that assertion is false already
for an arbitrary flag automorphism of the nonsingular
cubic. Nor does congruence modulo \(I_\epsilon\) imply
global descent of the full complex value complexes.
The value comparison is made on the recentered blocks;
the resulting uniform congruence controls the indicated
real filtered coefficient layers.
