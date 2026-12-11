# An actual finite initial Stokes presentation

September 2, 2026.

The small-action seed can be presented using actual chamber maps,
actual Stokes maps, and actual ramified Milnor models. At the initial
precision this is a strict finite descent presentation in the quotient
of morphisms by a uniform positive-gain ideal. It is not an ordinary
sheaf \(F/t^nF\).

The additional point is the branch seam. A regular imaginary-value
cut splits the *whole finite cohomology sheaf*, including its constant
bottom, before periodization. The normalized finite comparisons then
give actual preferred overlap maps through internal branch walls.
The remaining changes of preferred overlap map are actual Stokes
packets between distinct central source points. Their first
nonzero discrepancy has a uniform positive action.

We retain all the finite ancestor wall maps as actual lifts. We do not
stop a lifted wall at the point where its class first vanishes in the
initial quotient.

## 1. Finite ancestors and genuine primitive calibrations

Use the relatively compact finite ancestor atlas in
[central value excision](central_cluster_value_excision_and_uniform_comparisons.md).
Write \(k=\mathbf F_2\), \(B=k[[t]]\). Its ordinary local objects are
the periodicizations of the finite, degree-normalized Milnor sheaves
\[
                         W_i(s)\subset V_i.
\tag{1}
\]
The \(V_i\) are finite-dimensional \(k\)-spaces. Where several source
points lie above a chart center, one initially takes the direct sum
of their source-centered Milnor models. Each finite phase window can
be placed inside one common circle period after shrinking and making
the prescribed integer recuts.

Fix the actual affine torsor of primitives of \(\lambda|_Y\).
Choose a primitive on each of the finitely many retained source
balls, with real part the selected lift of the circle phase.
On a matched source germ the difference of two such chosen
primitives is a fixed genuine complex translation
\[
           \delta_{ij,p}\in\Gamma,\qquad
 \Gamma=\operatorname{Per}_{\lambda}(H_1(Y;\mathbf Z))+\mathbf Z,
                    \qquad n_{ij,p}=\operatorname{Re}\delta_{ij,p}
                                      \in\mathbf Z.
\tag{2}
\]
They satisfy the additive overlap identities. These are choices of
sections of the given primitive torsor, not arbitrary independent
imaginary offsets introduced during the comparison.

An ancestor's critical-value functions and its relative paths are
kept in their actual calibrated frames. Imaginary translations in
(2) do change the order of critical values under
\[
                   \eta(z)=\operatorname{Im}(e^{-i\theta}z).
\]
We compare a whole source block after its prescribed translation;
we do not interpolate the different ancestors' imaginary
translations. The wall list is the union of their actual finite
calibrated Stokes lists. Its factors consequently have genuine
actions and genuine connector labels.

Choose
\[
        \cos\theta>0,\qquad
                    \Gamma\cap e^{i\theta}\mathbf R=\{0\}.
\tag{3}
\]
Only the finitely many ancestor labels and the finite compositions
used in this initial presentation are involved. This is not the
infinite diagram of every \(\Gamma\)-translated candidate wall.

The available finite-atlas comparison theorem supplies actual
normalized comparisons \(g_{ij}\) and a number \(\epsilon_0>0\)
such that, on actual neighborhoods of the retained closed overlaps,
\[
 g_{ij}g_{jk}g_{ik}^{-1}\in1+I_{\epsilon_0},\qquad
             g_{ij}h_{ij,C}^{-1}-1\in I_{\epsilon_0}.
\tag{4}
\]
Here \(h_{ij,C}\) is the preferred comparison on a fine
\(\theta\)-chamber. The estimate is uniform through ramification
and for all such chambers. Shrink \(\epsilon_0<1\) if necessary.
We use \(g_{ij}\) to establish this bound and the existence of
ordinary comparison neighborhoods. Arbitrary higher coefficients of
\(g_{ij}\) will not be used as labelled Stokes factors.

## 2. Full-period preferred comparisons through internal branch walls

Fix a center \(x_0\), several ancestors defined near it, and the
finite source points \(p\in Y_{x_0}\). Suppose first that, in each
relevant calibrated ancestor, distinct central source blocks are
separated by regular \(\eta\)-cuts. Internal critical points of
one block are allowed to coalesce at \(p\).

Choose common lower real collars. Relative Mayer--Vietoris for the
regular separator strips gives actual restriction isomorphisms
\[
           \rho_i(s):W_i(s)\xrightarrow{\sim}
                                \bigoplus_p W_{i,p}(s)
                   \quad\text{for every original real level }s,
\qquad
           \rho_i^-:V_i\xrightarrow{\sim}\bigoplus_p V_{i,p}.
\tag{5}
\]
The same restriction maps give all of (5); in particular the bottom
map is not an independently chosen splitting of a lattice flag.
The overlap strip is a regular value fibration and meets the
common lower cap. Its relative cohomology is zero at every \(s\),
which proves (5). The proof and its boundary conditions are in
[the intrinsic cut construction](intrinsic_value_cut_projectors.md),
§§1--2 and 5.

The piece \(W_{i,p}\) has exactly one central source critical point,
although its Milnor number can exceed one. Its central stalk at
its critical phase is zero. Actual complete-window restriction,
critical-ball excision, and stable phase comparison identify it
with the source-centered finite Milnor model for \(p\).
For this step the smaller value window contains *all* critical
values of the piece. The discarded regular collar has an actual
isotopy comparison, so it does not leave an unrecorded constant
bottom summand.

More explicitly, choose a smaller real interval containing all
the critical heights of this piece and regular lower and upper
collars. Between the old lower collar and the new lower collar
there is no critical height in this piece; the actual sublevel
restriction maps identify their constant cohomology spaces.
The analogous upper space is zero. The local comparison in the
critical interval therefore extends uniquely along these actual
lower-tail maps and the zero upper tail. One must not replace
the old lower cap by an empty cap outside a smaller value disc:
the connecting regular corridor, or equivalently these explicit
lower-tail restriction isomorphisms, is retained. Outside the
chosen finite height window the usual constant/zero extensions
of the finite Milnor model are understood.

After the translation (2), the finite normalized zero-stalk
comparison therefore gives a distinguished \(k\)-map
\[
                       a_{ij,p}:V_{j,p}\longrightarrow V_{i,p}
\tag{6}
\]
identifying the whole finite sheaves \(W_{j,p},W_{i,p}\).
Its germ is unique with the given normalized microline map.
On triples,
\[
                         a_{ij,p}a_{jk,p}=a_{ik,p}.
\tag{7}
\]
These are finite \(k\)-cohomology comparisons. Uniqueness is not
being asserted for all periodic \(B\)-linear automorphisms with
the same microstalk.

Now periodize (5)--(7). Periodization commutes with the displayed
direct sums and the actual bottom maps. If the target phase is
higher by \(n_{ij,p}\), the comparison of the full periodic
lattices is
\[
                              t^{-n_{ij,p}}a_{ij,p}.
\tag{8}
\]
Indeed \(L_i(s)=a_{ij,p}L_j(s-n_{ij,p})
=t^{-n_{ij,p}}a_{ij,p}L_j(s)\). Hence
\[
 h_{ij}
  =(\rho_i)^{-1}\!
       \left(\bigoplus_p t^{-n_{ij,p}}a_{ij,p}\right)\rho_j
\tag{9}
\]
is an actual full-period sheaf isomorphism, and
\[
                              h_{ij}h_{jk}=h_{ik}
\tag{10}
\]
on the common neighborhood. Formula (9) did not require lifting a
map on \(\Lambda/t\Lambda\) to a \(B\)-matrix.

Actual value comparisons commute with cuts inside each source
block. Thus on every fine Morse chamber the map (9) is exactly
\[
                         h_{ij,C}=B_{i,C}B_{j,C}^{-1},
\tag{11}
\]
where \(B_{i,C}\) is the preferred graph-to-Milnor comparison.
Consequently the preferred maps extend through all internal
branch-wall changes in this neighborhood, and those changes
introduce no branch seam discrepancy.

There are two useful qualifications.

* Different ancestors may order the *distinct* source blocks
  differently because of the genuine translations (2). The
  direct sums in (9) are indexed by source points, not by a
  chosen common ordering. Each ancestor uses its own actual
  regular cuts.
* If different central source points have the same full complex
  value, take the whole equal-value group and use disjoint
  critical-ball excision in a complete value window. This is a
  direct sum of the source-point models, including their caps
  and bottom maps. It gives the same conclusion. Its internal
  preferred Stokes conversion is zero near that Maxwell
  coincidence. An equality of critical values at distinct
  source points is not itself a new seed with coefficient one.

The case excluded from this direct splitting is a nonzero
\(\theta\)-alignment between distinct central source points.
That is the actual inter-block Stokes case treated next.

## 3. Full-star sector lifts at an inter-block alignment

Fix a common packet star about \(x_0\), with the complete Milnor
models of all relevant ancestors. A fine sector \(C\) determines
the preferred matrix (11). The central real-residue argument
underlying (4) proves more than existence of a map on \(C\):
each of these constant matrices extends individually as an
actual full-period isomorphism on a smaller whole star.
The extension preserves every intermediate lattice, since it
identifies the constant endpoint lattices and their entire
central active residue diagrams.

There are only finitely many such matrices in this finite
presentation, so a common star works for all the sector choices.
For a **single common sector** \(C\) used for every pair of
ancestor indices, set
\[
                              r_{ij,C}=h_{ij,C}.
\tag{12}
\]
These whole-star extensions satisfy
\[
                              r_{ij,C}r_{jk,C}=r_{ik,C}
\tag{13}
\]
exactly: the equality on \(C\) is an equality of constant ambient
matrices. Thus they give honest sector-reference cocycles on the
whole star, including the ramified central models.

Their changes have a precise cohomological source. For adjacent
fine sectors use actual labelled Stokes matrices
\[
                   S_i=B_{i,+}^{-1}B_{i,-}.
\]
Then
\[
 h_{ij,+}^{-1}h_{ij,-}
         =B_{j,+}\,S_iS_j^{-1}\,B_{j,+}^{-1}.
\tag{14}
\]
Every factor on the right comes from the actual finite relative
cohomology of an ancestor. At a simultaneous crossing use the
complete packet and its actual refinement maps. Internal
zero-action changes are compared by the whole-source-block
maps of §2. No arbitrary \(1+tM+\cdots\) comparison is inserted
in (14).

At a central inter-block alignment, the relevant nonzero actions
are positive on the chosen ray after orienting the elementary
root factors. They are full genuine differences of the
calibrated primitives in §1. Actual restriction to smaller
blocks and its inverse commute with composition, so different
fine descriptions of (14) retain the same full cohomology map.
One need not choose a separate scalar continuation for each
newly split Morse point.

The uniform comparison estimate also gives
\[
                     h_{ij,+}^{-1}h_{ij,-}-1
                                      \in I_{\epsilon_0}
\tag{15}
\]
on the whole star. For example write each \(h_{ij,\pm}\) as
\(g_{ij}\) times an actual automorphism in \(1+I_{\epsilon_0}\)
and use invariance of the gain ideals under full lattice
isomorphisms. This use of \(g_{ij}\) proves the bound; the
chosen change in (14) remains the actual Stokes change.

## 4. The finite initial presentation

Here is a concrete finite presentation, rather than an inference
from finite-dimensional coefficient spaces.

Take a finite subanalytic subdivision subordinate to the retained
ancestor cover and to their finite critical-value alignment loci.
Include the branch stratification, changes of circle-phase frame,
all actual gain-threshold strata being used, and the chart seams.
A cell and its required local incidences lie in an actual ancestor
neighborhood. Choose one owner ancestor on each piece.

On \(X\setminus D\) use the honest direct sum of rank-one graph
models as the off-wall reference. Locally it has lattices
\[
       M_{(x,s)}
           =\bigoplus_{p\in Y_x}
                 t^{\lfloor s-h_p(x)\rfloor+1}B e_p .
\tag{16}
\]
A change \(h_p\mapsto h_p+n\) uses \(e_p\mapsto t^n e_p\);
sheet permutations and these prescribed changes define the
reference globally. Its restriction off the finite wall diagram
is an actual lift at every precision.

Use the following maps.

* On a chamber owned by \(i\), the map to the actual model is
  \(B_{i,C}\). Across an owner-\(i\) Stokes wall use \(S_i\),
  with its actual inverse for the reverse crossing.
* On a chart seam off the walls use (11). It is identity in the
  common graph frames. Near ramification use (9) wherever whole
  central blocks separate, and use the full-star sector maps
  (12) at an inter-block alignment.
* At a ramified stratum retain the actual finite Milnor model
  and its cohomological generization maps. The preceding maps
  identify it with the adjoining sectors. Individual Morse
  stalks are not used as its replacement.
* At a wall meeting a chart seam retain both Stokes matrices and
  the complete comparison square. Its possible failure is
  recorded as the meridian of that cell, rather than being
  discarded as an artificial chart boundary.

These are actual ordinary local models and actual local sheaf
maps. Their first compatibility statement is in the quotient
of morphisms by \(I_{\epsilon_0}\). There the preferred overlap
maps agree with the known strict descent datum \(\bar g_{ij}\).
In particular
\[
              \bar h_{ij}\bar h_{jk}=\bar h_{ik},
                  \qquad \bar S_i=\bar S_j
                       \quad\hbox{on a common wall}.
\tag{17}
\]
Every restriction and every simultaneous-packet relation is
the corresponding actual cohomology relation before taking
the quotient. Equations (17) therefore give a strict finite
constructible descent presentation at this initial precision.

One can equivalently encode the presentation using finite
cellular or exit-path diagrams of the supplied local sheaves.
The maps at the lower-dimensional cells are the actual Milnor
maps just specified. No assertion that an arbitrary
constructible sheaf is acyclic on a contractible star is used.

The finiteness comes from geometry. Each ancestor has a proper
finite critical-value map; its alignment sets are finite
subanalytic images of the corresponding finite critical-pair
spaces on retained compact domains. There are finitely many
ancestors, actual phase calibrations, and local cohomology
frames. Their finite refinement gives the wall and seam cells
above. We have not drawn a wall merely because a root
coefficient can be written down, and we have not included all
possible imaginary-period translates.

This constructs the initial *morphism-quotient presentation*.
It does not assert an ordinary globally glued \(B\)-lattice
or an ordinary globally glued \(F/t^nF\).

## 5. The next relative sources have uniformly positive action

Inside one owner ancestor all relations hold exactly. Off the
walls, the preferred reference maps (11) satisfy strict
triples. Through internal branch changes the same is true
by (9)--(10). Thus the nontrivial first relative sources are
the complete wall/seam discrepancies and their incidences.

At a simple wall/seam crossing the matrix in graph frames is
\[
                                 S_iS_j^{-1}.
\tag{18}
\]
At a joint it is the corresponding ordered product of the
actual wall and seam factors. Equations (4) and (15) show
that every such first discrepancy is in
\[
                                 1+I_{\epsilon_0}
\tag{19}
\]
on its actual comparison collar. This includes collars
meeting branch. Hence no defect is introduced in the
small-action seed below this bound.

There is also a genuine action statement, stronger than (19).
At an unramified joint, all composing root labels are aligned
on the same positive \(\theta\)-ray. Their actions add. By (3)
there is at most one aligned complex label for each ordered
pair of fine sheets, and no positive aligned diagonal label.
At a ramified joint first retain the whole internal source
models and their exact comparisons from §2. Those internal
changes are not counted as positive-action factors. The
remaining factors are inter-block Hom maps with a positive
central action; internal block basis changes preserve it.
There is again at most one aligned label per ordered central
block pair. Specialization of these finite aligned algebras
is strict for the actual gain filtration. It follows that
each nonzero surviving labelled entry of the relative
discrepancy has
\[
              \operatorname{Re}Z\ge\epsilon_0,
        \qquad Z=e^{i\theta}A,\qquad
                        A\ge\epsilon_0/\cos\theta>0.
\tag{20}
\]
The endpoint and collar interpretation is the actual gain
sheaf interpretation; it is not a test on one selected flag.

For a source whose closure meets ramification, take the
whole central source blocks. Suppose its source and target
converged to the same point \(p\in Y\). Its limiting
primitive difference would then be a genuine period
\(\gamma\in\Gamma\). The action would still satisfy (20),
so \(\gamma\) would be a nonzero element of
\(\Gamma\cap e^{i\theta}\mathbf R\), contradicting (3).
Thus any nonzero positive-action source at branch has
**distinct central source points**.

The internal changes within a single central point were
already identified by the actual finite maps in §2.
One does not deduce their cancellation by choosing independent
Morse bases at the ramified point. The remaining branch
sources lie in actual Hom spaces between distinct full
Milnor blocks. At their centers they have a positive
common action and uniform original-real gain; near the
center one retains the complete unfolding packet and its
gain restrictions.

Distinct source points can themselves both be ramified.
Equation (20) does not imply that the projected source
panel avoids the branch divisor. It supplies exactly the
positive-action separated-block input needed for a
whole-packet continuation, not a scalar off-branch flow.

The complete next defect list includes the wall/seam squares,
their joint faces, and every newly visible cutoff face.
Bianchi is an equality of their actual cohomology maps.
On unramified faces the strict aligned-label injection
lifts that equality to the genuine labelled incidence
list, as in
[the supplied-wall bridge](actual_wall_presentation_relative_defect_bridge.md).
At a ramified face one retains the actual complete packet
incidence maps. A further realization of those packet
incidences by a chosen family of flow prisms is not asserted
by this initial construction.

## 6. Actual initial sector-side cochains

The presentation supplies more than numerical wall coefficients.
It also supplies whole-star representatives for the side data
needed by an angular relative construction.

Fix an initial central correction band
\[
        \mathcal C_{a,b}=I_a/I_b,\qquad
       0<a\le\epsilon_0,\quad a<b,\quad b\le 2a,
\tag{21}
\]
with the required centrality against the preceding
corrections. In an overlap star choose actual lifted maps
\(\widetilde g_{ij}\) representing the initial datum.
They can be chosen among the preferred full-star extensions
(12). In particular they and the sector reference \(r_{ij,C}\)
agree modulo \(I_{\epsilon_0}\). Set
\[
       u_{ij,C}
       =[\widetilde g_{ij}r_{ij,C}^{-1}-1]
                                    \in\mathcal C_{a,b}.
\tag{22}
\]
This is an actual coefficient map on the **whole packet
star**, not just a list of coefficients in its open Morse
sectors. The reference cocycle (13) gives
\[
                         \delta_\rho u_C=c,
\tag{23}
\]
where \(c\) is the current defect of the lifted maps.

For two sector choices,
\[
 u_{ij,C'}-u_{ij,C}
\]
is, with the indicated frame transport, the first surviving
part of their actual Stokes change (14). These differences
satisfy their seam and refinement identities because they
are differences of the whole-star maps (22). For multiple
simultaneous groups the changes are taken in the full
cohomology spaces.

Consequently (22) may be sent through actual half-plane/cap
quotient maps to produce genuine local side sections. In
particular it is suitable input for the local
\(\mathcal Q_+\), \(\mathcal Q_-\) maps of
[the ramified angular Mayer--Vietoris construction](ramified_angular_mayer_vietoris_triangle.md).
Their compatibility must be computed using these sector
changes and the actual cap maps. No assertion is made that
arbitrary graph values on the complement of a union of
walls extend to every mode-specific side quotient.

The current-order restriction in (21) matters. At a later
lifting stage, mere congruence modulo \(I_{\epsilon_0}\)
does not imply that
\(\widetilde g_{ij}r_{ij,C}^{-1}-1\) lies in its new
current ideal \(I_a\). Later stages must carry their
updated honest side references. This note supplies the
initial references and their explicit Stokes seam data;
it does not discard that invariant after the first
curvature vanishes.

## 7. Cutoffs and the precise remaining construction

All ancestor Stokes maps are retained as actual lifts, even
where their classes are zero in the initial quotient.
At a regular locus with gain equal to \(\epsilon_0\), the
class of a root can still be visible as a sheaf germ,
because arbitrarily nearby points have smaller gain.
Therefore stopping its geometric wall exactly at that
level would not give an actual terminal identity.

If a bounded presentation is shortened, use a buffer:
terminate only where the whole relevant packet has gain
strictly larger than the working cutoff on a neighborhood.
Keep the terminal face and its actual map for the next
precision. A simultaneous packet crossing a threshold is
handled by its actual gain subquotient and generization
maps, not by discarding selected Morse columns. The same
rule retains the owner-chart boundary and spatial seam
faces. At any allowed termination the newly recorded
source still has a uniform positive gain.

We have obtained a finite actual initial wall presentation
in the stated morphism quotient, an honest off-wall graph
reference, actual preferred branch seam maps, and a finite
list of next *relative* packet sources with the positive
bound (20). The scalar \(1+t\) ambiguities of arbitrary
higher comparisons have not been treated as aligned walls;
they were avoided by choosing the preferred finite
cohomological maps and retaining the sector references.

What remains is propagation and repair of this supplied
relative source. Sources meeting branch require a coherent
whole-block carrier/forward-packet comparison. The
construction here does not identify them with independent
scalar root flows, and it does not perform the subsequent
infinite lifting and completion.
