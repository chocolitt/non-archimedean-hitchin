# Common-ancestor refinement and the remaining Stokes descent data

September 1, 2026.

Regular value cuts give strict common-refinement comparisons.
When the cuts cross a Stokes wall, a fixed ancestor Milnor tube
also supplies the required wall transitions. These assertions do
not say that the preferred chamber comparisons identify arbitrary
previously assembled sheaves across the wall. An overlapping Airy
and separate-Morse-chart example distinguishes the two statements.

Write \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\).
All real filtrations use the original real part of the generating
function. Complex constants in critical primitives are matched
before choosing a cut.

## 1. The strict common-refinement theorem

Fix an admissible ancestor Milnor family \(S\), with periodic lattice
sheaf \(F_A\). Its finite \(k\)-model is denoted \(W_A(s)\subset V_A\).
Fix an angle with \(\cos\theta>0\), and let \(C\) be an open parameter
region on which the value cuts under consideration avoid all
critical values.

Each cut has the relative-cohomology splitting proved in
[the value-cut note](intrinsic_value_cut_projectors.md).
The splitting is defined by restriction of pairs and holds at every
original real level \(s\).

Suppose a grouping \(\mathcal P\) is obtained from the ancestor by
such cuts, followed by sums of the resulting pieces. An actual
Milnor model for a piece may replace the restricted pair if it
comes with the value-preserving collar/excision or stable
comparison described in that note. Denote the resulting direct
sum model by \(F_{\mathcal P}\).

There is then a distinguished filtered isomorphism

\[
 A_{\mathcal P}:F_{\mathcal P}|_C\xrightarrow{\sim}F_A|_C.
 \tag{1}
\]

It is the inverse of simultaneous restriction, composed with the
specified local Milnor comparisons. If three groupings
\(\mathcal P,\mathcal Q,\mathcal R\) admit a common collection of
regular cuts, put

\[
 g_{\mathcal P\mathcal Q}
       =A_{\mathcal P}^{-1}A_{\mathcal Q}.
 \tag{2}
\]

Then, as actual sheaf maps,

\[
 g_{\mathcal P\mathcal Q}g_{\mathcal Q\mathcal R}
       =g_{\mathcal P\mathcal R}.
 \tag{3}
\]

This is not an equality only on microstalks. Introducing all cuts
at once gives one simultaneous restriction map. Introducing them
in any other order factors that same map, so common refinement and
coarsening commute before periodicization. Hence (3) holds for
the ordinary finite sheaves and for their \(B\)-lattices.

Noncontiguous groupings cause no difficulty on such a region.
For example, after cutting to pieces \(1,2,3\), the groupings
\(\{1,2\}|\{3\}\), \(\{1\}|\{2,3\}\), and
\(\{1,3\}|\{2\}\) simply join different summands of the same
three-piece restriction map.

The condition on actual pair comparisons matters. Merely observing
that two phase domains contain the same critical points does not
identify their entire relative pairs or their connections to the
far-left comparison region.

## 2. Arbitrary groupings on a Morse chamber

There is a useful extension of the preceding statement on a chamber
where all critical points are Morse and have distinct rotated
imaginary parts.

Every grouping chart can be cut to its individual critical points.
Each resulting rank-one finite \(k\)-model is canonically identified
with the graph model of that critical branch, after phase
calibration. This is the single-critical-point zero-stalk comparison;
over \(k\) its nonzero normalization is unique.

Let \(M_C\) be the direct sum of these graph models, with critical
labels matched. For any grouping chart \(F_i\), including the
ancestor, simultaneous restriction gives

\[
 B_{i,C}:M_C\xrightarrow{\sim}F_i|_C.
 \tag{4}
\]

These maps identify full real filtrations, not just their jumps.
Thus the preferred chamber comparison is

\[
 g_{ij,C}=B_{i,C}B_{j,C}^{-1}.
 \tag{5}
\]

For three arbitrary groupings this satisfies
\(g_{ij,C}g_{jk,C}=g_{ik,C}\) exactly. It agrees with (2) whenever
the groupings have already been realized inside a common ancestor.

The issue begins at a wall where two critical values have equal
rotated imaginary part: the common single-critical cuts cease to
be regular. Equation (5) alone does not assert extension through
that wall.

## 3. Keeping both Stokes factors

Consider a generic internal wall with chambers \(C_-,C_+\).
Track the critical labels continuously across it. In constant
ambient frames define

\[
 S_i=B_{i,+}^{-1}B_{i,-}.
 \tag{6}
\]

This is the wall transport of the actual sheaf \(F_i\), expressed
in its preferred fine graph frames. It includes its
Picard--Lefschetz basis change.

A morphism between two actual sheaves, written as \(H_\pm\) in
their fine graph frames, must satisfy

\[
 S_iH_-=H_+S_j.
 \tag{7}
\]

The preferred comparison (5) has \(H_-=H_+=I\). It extends in
these prescribed framings only if \(S_i=S_j\).
Recording both Stokes factors makes this condition visible; it
does not make it automatic.

With a fixed ancestor, there is nevertheless a canonical corrected
presentation. Define

\[
 A_{i,C}=B_{A,C}B_{i,C}^{-1}:F_i|_C\longrightarrow F_A|_C.
 \tag{8}
\]

The required transition from the minus copy of \(F_i\) to the plus
copy is

\[
 \begin{aligned}
 D_i
  &=A_{i,+}^{-1}A_{i,-}\\
  &=B_{i,+}S_A B_{i,-}^{-1}\\
  &=B_{i,+}(S_A S_i^{-1})B_{i,+}^{-1}.
 \end{aligned}
 \tag{9}
\]

The order of the two factors in the last expression matters.
In the fine graph frames the corrected wall transport is exactly
\(S_A\).

At a generic internal wall the two aligning critical values have
distinct original real parts, since their nonzero difference lies
on the \(\theta\)-line and \(\cos\theta>0\). Shrinking the wall
collar avoids all real-height coincidences. Both thimble frames
remain adapted to its same real filtration, so (9) is an actual
filtered lattice comparison there. One can reglue copies of
\(F_i\) by (9).

For a complete finite wall stratification, the ancestor supplies
the restrictions to the lower-dimensional strata as well.
Transporting those maps by (8) gives a strict constructible-sheaf
diagram and hence ordinary sheaf descent. All local joint
relations hold because the maps are restrictions of one given
sheaf \(F_A\). At a ramification stratum one retains the ancestor
cluster model there; one does not replace its stalk by a list of
separate graph stalks.

Equivalently, the resulting corrected object \(F_i^A\) is a
presentation of \(F_A\). Comparisons between different corrected
groupings are (2), on all pieces, and obey (3).
This is a canonical descent groupoid relative to the ancestor.
It is not a canonical isomorphism from the original, untwisted
\(F_i\) to \(F_A\) in every case.

## 4. Explicit Airy versus two graph charts

Take

\[
 S(z;u)=zu-u^3/3,\qquad c_\pm=\pm2z^{3/2}/3,
 \qquad\theta=0.
\]

Work on a small disk about a nonzero point on
\(\arg z=2\pi/3\), choosing a square-root branch there.
Track critical labels in the order \((-,+)\).
The preferred ancestor cohomology bases on the two sides are

\[
 B_{A,-}=(e_1,e_2),\qquad
 B_{A,+}=(e_1,e_1+e_2).
\]

Thus

\[
 S_A=
 \begin{pmatrix}1&1\\0&1\end{pmatrix}
 =I+E_{12}.
 \tag{10}
\]

These are the internal angle-alignment sectors calculated in
[the Airy response note, §5](airy_external_wall_response.md);
they are not the equal-original-real-height sectors.

Now take two separate graph charts for \(c_-\) and \(c_+\), or
equivalently two disjoint quadratic Morse charts with those
critical values. Each has one critical point, so its preferred
rank-one basis has no internal Picard--Lefschetz change.
For their direct sum,

\[
 B_{\mathrm{split},-}=B_{\mathrm{split},+}=I,
 \qquad S_{\mathrm{split}}=I.
 \tag{11}
\]

The preferred chamber comparisons to Airy are \(I\) and
\(I+E_{12}\). They do not glue as the same ambient constant map
across the wall.

This does not prevent an isomorphism of the actual sheaves on a
small neighborhood of the wall. There \(h_+<h_-\), and the
intermediate Airy filtration is \(ke_1\). Both \(I\) and
\(I+E_{12}\) preserve the whole filtration and induce the same
maps on its two jumps. In the intermediate lattice basis
\((e_1,te_2)\), their difference is \(I+tE_{12}\).
Either choice extends locally, but it is not the prescribed
theta comparison on both chambers.

Formula (9) supplies the canonical wall regluing relative to the
Airy ancestor:

\[
 D_{\mathrm{split}}=I+E_{12}.
\]

The disjoint graph/Morse charts do not by themselves contain the
information selecting this nonzero coefficient. That information
comes from how the two critical neighborhoods are connected in
the ancestor relative pair.

The distinction has a global effect on a punctured transverse
disk: the localized Airy model extends over the branch and has
identity meridian monodromy, whereas the directly induced two
sheet system has permutation meridian monodromy. This is
[the earlier branch calculation](direct_local_system_branch_analysis.md),
not an obstruction to the small-neighborhood isomorphisms above.

## 5. Where a change of ancestor enters

If two ancestor tubes are related by an actual stable comparison
for their whole common source cluster, the value-cut covariance
theorem intertwines their projectors. Their preferred chamber
frames are compatible with that comparison. All the constructions
above therefore transfer unchanged.

If only the individual critical germs are matched, there is no
such conclusion. The Airy tube and the disjoint pair of Morse
tubes on the preceding unramified disk already have those same
individual germs and critical-value functions, but different
Stokes factors. Comparing each critical germ after stabilization
does not identify the entire relative pair connecting them.

For two arbitrary ancestors \(A,B\), an unknown comparison written
in their fine graph frames must satisfy, at every wall,

\[
 S_B H_-=H_+ S_A.
 \tag{12}
\]

The chamberwise identification of normalized rank-one pieces
would set \(H_\pm=I\); it works only when the Stokes factors agree.
One must otherwise provide the unipotent extension or wall data
encoded by \(H_\pm\), with the corresponding joint and triple
relations.

For a fixed finite wall complex these are finitely many matrix
equations between finite-dimensional ambient \(K\)-spaces. This
does not bound the \(t\)-adic orders of unknown corrections or
prove that solutions exist. A common ancestor supplies the
matrices and their relations by actual cohomology. The value-cut
construction does not manufacture a common ancestor, identify all
possible connections to the comparison region, or prescribe
compatible incoming data when such ancestors change.

Thus the precise extension still needed for global induction is
transport of the whole relative-cohomology/Stokes presentation
between ancestor tubes. The obstruction is not transitivity of
regular common refinements, which is already exact. This example
does not rule out constructing that transport without Floer
theory; it shows why the individual critical germs and the angle
alone do not yet provide it.
