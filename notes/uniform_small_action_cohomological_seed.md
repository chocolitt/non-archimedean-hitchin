# A uniform small-action cohomological seed

September 2, 2026.

Small-tree localization can be combined with central value excision to
obtain a global *truncated cohomological packet*. The resulting object
has actual constructible coefficient sheaves and chart-independent
low-action Stokes maps. It is not a global ordinary lattice sheaf.

There is a further distinction: this construction defines the aggregate
Milnor-cohomological packet. It does not assign a numerical weight to
each bare source-metric gradient tree, or identify a sum over such trees
with that packet.

## 1. The available finite atlas

Write \(k=\mathbf F_2\), \(B=k[[t]]\). Fix the finite cover by admissible
Milnor ancestors and smaller relatively compact chart domains used in
[central value excision, §§7--8](central_cluster_value_excision_and_uniform_comparisons.md).
Each ancestor supplies an actual periodic lattice \(F_i\), with the
prescribed real phase, and an actual finite \(k\)-cohomology model.

After finite refinement there are actual microlocally normalized
comparisons \(g_{ij}:F_j\to F_i\) on the overlaps. There is one
\(\varepsilon>0\), which we decrease so that \(\varepsilon<1\), with
\[
 g_{ij}g_{jk}g_{ik}^{-1}\in1+I_\varepsilon(F_i).
 \tag{1}
\]
Here, using canonical transport in the localized circle local system,
\[
 I_a(F_j,F_i)=
 \{M:\ M(F_{j,s})\subset F_{i,s+a}\text{ for every }s\}
 \tag{2}
\]
is a sheaf of actual constant ambient maps on the base. Conditions
are required on neighborhoods, not just at a single flag. Put
\(I_a(F)=I_a(F,F)\). These are the intrinsic real-gain ideals.

The same excision theorem gives a second uniform property. On every
fine \(\theta\)-chamber \(C\), let \(h_{ij,C}\) be the preferred
comparison obtained by cutting both ancestors to the same labelled
Morse graph models. Then
\[
 g_{ij}h_{ij,C}^{-1}-1\in I_\varepsilon(F_i).
 \tag{3}
\]
This holds uniformly as chambers approach ramification. The proof
uses the canonical maps on entire central real-phase residues, not
a positive minimum taken over an open split chamber.

The relative compactness requirement matters. An independently
split pair of Morse charts defined only on a punctured Airy disk
cannot be used at the missing branch center. Retained chart closures
lie inside their actual ancestor domains. Whole central blocks,
with the zero-stalk normalization, are used at branch centers.

No exact global cocycle for the \(g_{ij}\) is assumed.

## 2. An honest global coefficient sheaf

Composition and actual comparisons satisfy
\[
 I_a(F_k,F_i)I_b(F_j,F_k)\subset I_{a+b}(F_j,F_i),
 \qquad
 g I_a(F)g^{-1}=I_a(F').
 \tag{4}
\]
In particular \(I_\varepsilon(F_i)\) is a two-sided ideal in
\(I_0(F_i)\). Set
\[
 \mathscr A_i=I_0(F_i)/I_\varepsilon(F_i).
 \tag{5}
\]
Conjugation by \(g_{ij}\) identifies these sheaves of \(k\)-algebras.
On a triple overlap its discrepancy is conjugation by \(1+R\),
\(R\in I_\varepsilon\), which acts trivially on (5). Thus
\[
 \operatorname{Ad}(\bar g_{ij})
 \operatorname{Ad}(\bar g_{jk})
 =\operatorname{Ad}(\bar g_{ik})
 \tag{6}
\]
exactly. Ordinary sheaf descent gives a global sheaf of coefficient
algebras \(\mathscr A_\varepsilon\).

These are finite constructible coefficient objects. Locally the
gain conditions are morphism conditions between the actual finite
Milnor diagrams and their real translations. A finite common
stratification computes them using finitely generated \(B\)-modules.
Also \(I_1=tI_0\subset I_\varepsilon\), so (5) is a quotient of the
finite constructible \(k\)-module \(I_0/tI_0\).

One can retain the local objects and their morphisms, rather than
only their endomorphism algebras: quotient the sheaves of actual
morphisms by \(I_\varepsilon(F_j,F_i)\). By (1), the classes
\(\bar g_{ij}\) are then a strict cocycle. This specifies a globally
compatible object in the corresponding quotient sheaf category.

It is essential that this is a quotient of the *morphism category*.
There is no asserted globally glued \(B\)-module \(F/t^nF\), and no
asserted global ordinary \(F\).

## 3. The actual Stokes maps descend below the cutoff

Here is a direct matrix verification that retains the cohomological
maps. On an unramified fine chamber let
\[
 B_{i,C}:M_C\longrightarrow F_i|_C
\]
be the actual relative-cohomology comparison from the common direct
sum \(M_C\) of graph models. Near a wall, track the spectral labels
on its two sides. Write
\[
 S_i=B_{i,+}^{-1}B_{i,-},\qquad
 H_\pm=B_{i,\pm}^{-1}g_{ij}B_{j,\pm}.
 \tag{7}
\]
Since \(g_{ij}\) is an actual comparison defined across the wall,
\[
 S_iH_-=H_+S_j.
 \tag{8}
\]
Equation (3) says \(H_\pm=1\) modulo the same gain ideal, transported
to the graph models. Hence
\[
                       S_i=S_j\pmod {I_\varepsilon}.
 \tag{9}
\]
This also applies to complete simultaneous Stokes packets; it does
not compare an unordered list of scalar roots. At a ramification
stratum, use the entire Milnor object and its actual generization
maps in the quotient category of §2. A list of separate Morse
stalks is not substituted there.

The maps \(B_{i,C}\), the wall maps \(S_i\), and their refinements
come from actual value restriction, central reduction, critical-ball
excision, and quadratic stabilization. These operations commute with
the original-real cap maps and the rotated-imaginary cuts. Their
coherence inside an ancestor is literal composition of these maps.
Equations (8)--(9) give the comparison between the different
ancestors.

For a homogeneous root with distinct unramified endpoints, the real
gain is
\[
 a=\operatorname{Re}\gamma+h_t-h_s.
 \tag{10}
\]
If \(0<a<\varepsilon\), its nonzero scalar coefficient is detected
exactly by the quotient (5): that matrix is not in
\(I_\varepsilon\). The same holds for an entire homogeneous
ramified packet when all its source-to-target gains lie strictly
between \(0\) and \(\varepsilon\); use the common central source
and target cohomology blocks and then shrink.

On a positive aligned stratum there is at most one complex period
label for a fixed ordered endpoint pair, by
\(\Gamma\cap e^{i\theta}\mathbf R=\{0\}\). Consequently (9) identifies
the coefficients of finitely many *genuinely labelled aligned*
low-action roots, without losing their complex labels. This does
not infer a complex label for an arbitrary unlabelled matrix, or
identify a full Novikov algebra with its \(B\)-specialization.

Every product of positive root terms has the sum of their real
gains. Thus changing a comparison by a term of gain at least
\(\varepsilon\) cannot change any coefficient whose total real
gain is smaller than \(\varepsilon\). This is why full packet
products and the noncommutative relations are retained below
the cutoff.

## 4. Incorporating the uniform small-tree estimate

Refine the finite cover on the compact resolved Galois cover so
that every outer source chart maps inside one of the Milnor base
charts just used, and so that each sheet image lies in a specified
small convex source ball in \(Y\). This is a permissible finite
refinement in
[the source-metric localization theorem](resolved_galois_tree_label_finiteness.md).

Let \(\delta_{\mathrm{tree}}>0\) be its localization threshold.
Choose a mass cutoff \(A_0>0\) so small that
\[
 A_0<\delta_{\mathrm{tree}},\qquad
 A_0\cos\theta<\varepsilon/2.
 \tag{11}
\]
Every zero-input finite tree of mass at most \(A_0\) then lies in one
of these common-model neighborhoods. Its concatenated endpoint
connector lies in one source ball. Its action is the local
primitive difference, without an independently chosen period
correction.

In that ancestor, compute the full initial Stokes presentation
using its actual relative cohomology. Retain its actual gain-cutoff
diagram through action \(A_0\), including the threshold
generizations and the actual branch-stratum diagrams. Equivalently,
keep the whole packet in (5) together with the subquotients supplied
by its intrinsic gain filtration. If a coarse simultaneous packet
has some gains on either side of \(A_0\), one uses these actual
subquotient maps, not an arbitrarily selected sum of its Morse
root lines. By §§2--3 these local presentations
agree in the global coefficient object, and their labelled root
coefficients of positive action at most \(A_0\) agree exactly.
They therefore give globally compatible *locally presented
cohomological seed data* through this uniform positive cutoff.

This gives the following useful statement.

**Small-action seed lemma.** Under the available finite-ancestor,
central-excision, and source-metric localization hypotheses, the
zero-action Milnor data have a global truncated cohomological
packet through some uniform positive action \(A_0\). It can be
computed in any retained ancestor containing a small zero-input
history. Its full packet maps and all their low-action
compositions are independent of that choice. At singular or
intersecting branch it retains the ordinary finite Milnor
cohomology, rather than replacing it by scalar sheet data.

If a given history has been enriched by specified cohomological
leaf and joining operations, its resulting low-action operation
is consequently independent of the ancestor. Localization alone
does not provide such an enrichment for an arbitrary bare binary
gradient tree.

The cutoff depends on the finite atlas. Comparing two finite
choices on a common refinement and decreasing the cutoff gives
the same data: all normalized comparisons have the same central
residue maps and their remaining discrepancies have a common
positive gain. Thus the construction gives a canonical germ of
cohomological seed data as the action cutoff tends to zero; a
preferred numerical cutoff is not part of the claim.

## 5. What happens for H=z^3w

The cusp is included without extracting a transverse root
coordinate. For the quartic generating family, use ordered roots
\[
 t_1=(-w+z)/2,\qquad t_2=(-w-z)/2,\qquad t_3=w.
\]
The pair difference is
\[
 H_{12}=z^3w/4.
 \tag{12}
\]
The whole cusp model has
\(V=k^4/k(1,1,1,1)\). Its cap maps and Stokes projectors are the
ones in [the cusp transfer note](cusp_incoming_outgoing_cohomological_transfer.md).

At \(w=0,\ z\ne0\), the first two critical points are distinct Morse
points with equal critical value. The full value germ around that
value reduces and excises to the direct sum of their two quadratic
Milnor models. The preferred graph frames therefore have no
mutual Stokes jump on a sufficiently small neighborhood of this
point. In particular this regular zero of \(H_{12}\) is not a new
branch seed with coefficient automatically equal to one.

At the cusp \(z=w=0\), one retains the full rank-three cohomology.
Along an adjacent reflection curve, for example \(z=3w\),
\[
 H_{12}=27w^4/4.
\]
The corresponding small trajectories may be contained in the
branch divisor. The seed lemma does not remove them or pretend
that the off-branch flow theorem applies. Their aggregate local
data are included in the same cusp cohomology diagram and its
Airy restrictions. Actual central excision supplies its overlap
comparisons.

Thus neither the extra Maxwell zero nor the loss of a cube-root
coordinate obstructs this truncated cohomological construction.
They do obstruct replacing the packet by a uniform recipe that
puts a scalar one on every zero of a pair difference.

## 6. The remaining source-to-flow comparison

The lemma gives an actual global coefficient object and its local
cohomological Stokes presentations. It does not yet prove that the
aggregate coefficient equals a sum over the chosen resolved-cover
gradient trees. Finitely many labels do not make that a finite sum,
and localization does not define the weights or a subdivision rule.

Even within one common ancestor, a decomposition into contributions
of individual trees is not intrinsic without further choices.
For three roots the same packet can be presented by
\[
 x_{12}(a)x_{13}(c+ab)x_{23}(b)
       =x_{23}(b)x_{13}(c)x_{12}(a).
\]
One presentation places \(ab\) in the explicit composite
contribution, while another includes it in the middle factor.
The total cohomological map is the invariant datum.

To use the seed directly in the source-metric flow algorithm, one
still needs a finite constructible carrier/cochain realization of
this packet whose restrictions and compositions are carried by
the prescribed rootwise flow prisms. It must include the
branch-contained pieces of §5. The seed lemma removes the
chart-dependence and low-action coefficient ambiguity from this
interface; it does not establish that geometric realization or
solve the later integer-gain lattice gluing.
