# A positive gap for primary conversions on a compact unramified trace

September 2, 2026.

On a fixed compact unramified set, the nonzero elementary
Picard--Lefschetz conversions in the actual preferred Milnor bases
have a uniformly positive real gain. Maxwell collisions do not
produce arbitrarily small nonzero conversions: their whole
coincident-value packet splits by critical-ball excision.

This gives a concrete coefficient input for the finite perturbation
argument. It is not a uniform assertion for sets approaching
ramification, or a compactness theorem for arbitrarily many
converted flow histories.

## 1. The precise conversions

Let \(K\) be a compact subset of \(X\setminus D\), where \(D\) is
the branch divisor of the smooth finite spectral variety. A
compact unramified trace upstairs can be used by taking its image
in \(X\). Choose finitely many actual admissible Milnor ancestors
defined on neighborhoods of retained compact subsets covering \(K\).
Keep their specified complex primitives and endpoint connectors.

Fix \(\cos\theta>0\). On the fine chambers use the preferred
relative-cohomology bases obtained from regular
\(\operatorname{Im}(e^{-i\theta}z)\)-cuts. These are the bases of
[the intrinsic projector construction](intrinsic_value_cut_projectors.md).

An elementary primary conversion means an actual adjacent
Picard--Lefschetz change of those preferred bases, with critical
point labels tracked. After separating a possible permutation of
the ordered labels, it is
\[
 C=1+T^\gamma aE_{ij},\qquad a\in k=\mathbf F_2.
 \tag{1}
\]
Its full complex action is
\[
 Z_{ij}=\gamma+c_i-c_j\in e^{i\theta}\mathbf R_{>0},
 \qquad
 g_{ij}=\operatorname{Re}Z_{ij}.
 \tag{2}
\]
The notation allows the calibrated phase and connector frames:
in the ancestor's original value coordinates \(Z_{ij}\) is the
actual difference of the two critical values. Recutting the
circle or changing a phase lift changes the displayed monomial
and phase coordinates in opposite directions, leaving (2)
unchanged.

No arbitrary winding is added to a vanishing path in this
definition. An arbitrary distinguished-path basis, or an
arbitrary unipotent change of a real filtration, is not one of
the primary comparisons under consideration. Nor is a zero-gain
permutation or diagonal phase-frame transport included in (1).

Since the base is unramified on a neighborhood of \(K\), every
phase critical point is Morse and the critical points can be
labelled holomorphically after a finite local refinement. Their
critical values may nevertheless coincide.

## 2. A whole Maxwell cluster has trivial internal primary transport

Fix \(x_0\in K\) and one of the finitely many ancestors. Group its
critical points by their complex critical values at \(x_0\).
Consider one group with common value \(c\).

Choose a small value disc around \(c\), excluding the other
central critical values, and disjoint phase balls around all
the critical points in this group. All these critical points
are Morse; they remain distinct after shrinking the base.
Central reduction and critical-ball excision give an actual
value-sheaf isomorphism
\[
 \operatorname{red}_{D_c}(C_S|_{D_c})
       \xrightarrow{\sim}\bigoplus_{i\in J_c} C_{S,p_i}.
 \tag{3}
\]
The maps in (3) are restrictions of absolute and fiber cochains
with the same normalization. In particular they commute with
all original-real caps and regular rotated-imaginary cuts.

The actual quadratic stabilization comparison over \(\mathbf F_2\)
identifies each summand with its graph value model:
\[
 C_{S,p_i}\simeq j_!k_{\{z\ne c_i(x)\}}.
 \tag{4}
\]
Consequently the right side of (3) has a fixed labelled direct
sum of graph models, independently of their rotated-imaginary
ordering. Its internal primary conversions are the identity.

These are isomorphisms of the entire local value/cap diagrams,
not just of groups at \(x_0\). Therefore this assertion holds
on a neighborhood of \(x_0\), including all fine chambers where
the critical values in this group separate and all their
simultaneous alignments.

To pass from the reduced object to its place inside the ancestor,
use the actual central real-phase residue. The map induced by
(3) is the canonical zero-stalk comparison on that residue and
intertwines the preferred graph projectors. This is proved in
[central value excision, §§5--6](central_cluster_value_excision_and_uniform_comparisons.md).

Thus an elementary conversion between two members of \(J_c\)
has zero coefficient in the ancestor as well. Its scalar is
visible on that central residue, so it cannot be hidden in a
regular background. If a simultaneous packet also contains
critical values from other central groups, its induced map on
this residue is still the identity. The positive triangular
order prevents a composite through other height blocks from
returning with a smaller or zero total gain.

Equivalently, in the canonical positive factorization of such
a simultaneous packet, every factor internal to \(J_c\) is
identity. One can verify this by increasing root distance:
the corresponding packet entries vanish, and each correction
term is a product of smaller positive roots. A root of gain
less than a given threshold can only involve smaller roots
below the same threshold.

This proves the needed local vanishing for an arbitrary
simultaneous Maxwell cluster, rather than only a collision
of two isolated critical values.

## 3. Uniformity on the compact set

**Proposition.** There are a neighborhood of \(K\) in the chosen
finite chart system and a number \(\delta>0\) such that every
nonzero primary elementary conversion occurring there has real
gain at least \(2\delta\). Its actual matrix term, on a sufficiently
small comparison collar, belongs to \(I_\delta\).

For a direct proof, fix \(x_0\) and an ancestor as above.
Conversions internal to an equal-value group vanish on a
neighborhood, by §2. The finitely many remaining central
critical-value differences are nonzero. Their absolute values
have a positive minimum; after shrinking, all these differences
have at least half that minimum. On a positive alignment,
\[
 \operatorname{Re}Z_{ij}=\cos\theta\,|Z_{ij}|.
 \tag{5}
\]
They therefore have a uniform positive lower bound near \(x_0\).
If no such differences exist, all primary conversions vanish
there and any sufficiently small positive bound can be used.

Take finitely many of these neighborhoods for each retained
ancestor on \(K\), and take the minimum of their positive
bounds. The finite cover uses only ancestors actually defined
on neighborhoods of the retained compact subsets. This
prevents a split chart with a missing branch center from
invalidating the compactness argument.

This also gives a useful contradiction formulation. A sequence
of nonzero primary conversions with gain tending to zero has,
after passing to a subsequence, one ancestor, one pair of
critical labels, and a limit in \(K\). By (5) the critical
values coincide there, but the critical points remain
distinct Morse points. Section 2 says that the coefficient is
zero on a neighborhood, contradicting the sequence.

Finally, shrink the comparison collars so that their ordinary
real-height gains remain larger than \(\delta\). The root
matrix is then a morphism of the entire original periodic
lattice with gain at least \(\delta\), namely an actual member
of \(I_\delta\). The strict spare margin avoids all threshold
stalk issues.

The same bound works for every complete simultaneous packet.
Each nonidentity elementary factor has gain at least \(2\delta\);
products add positive gains. Thus a packet comparison is
\(1+P\) with \(P\in I_\delta\).

## 4. Genuine labels and what finiteness is used

The proof keeps the critical values of the actual ancestor
throughout. Changing an integral phase lift changes the
coefficient exponent \(n\) and the height difference oppositely:
\[
 g=n+h_i-h_j
\]
is invariant. The full connector calibration is retained in
the analogous complex equality (2). Actual stable comparisons
intertwine the cap maps in (3), so they preserve this vanishing
and the resulting gap.

A compact trace in the discrete genuine-action cover meets
only finitely many label charts, by the resolved-cover flow
theorem. Thus a finite family of such actual calibrated
presentations can be included in the preceding minimum.
No compactness of the period subgroup as a subset of
\(\mathbf C\) is being asserted.

In particular, this is not a lower bound on all possible
numbers \(\operatorname{Re}(\gamma+c_i-c_j)>0\) obtained by
inserting arbitrary period labels. The lower bound concerns
the nonzero primary coefficients selected by the actual
preferred cohomology comparisons. Secondary root labels do
not change the gain of the primary conversion acting on them.

## 5. Consequence for actual gain-band coefficients

Let \(C_t=1+P_t\) and \(C_s=1+P_s\) be primary comparisons on
target and source spaces, respectively. By the proposition,
their nonidentity parts and those of their inverses have
gain at least \(\delta\). For an actual matrix
\(M\in I_a(F_s,F_t)\),
\[
 C_tMC_s^{-1}-M\in I_{a+\delta}(F_s,F_t).
 \tag{6}
\]
This follows by expanding with \(C_s^{-1}=1+Q_s\):
the difference is \(P_tM+MQ_s+P_tMQ_s\), and the gain
inequality holds for each actual sheaf composition.

Hence on a band of width
\[
                         b-a<\delta
 \tag{7}
\]
the primary comparisons induce the identity on
\(I_a/I_b\). This is an identity of the actual gain-band
sheaves, with their threshold maps; it is not only an
associated-graded calculation at one ordinary flag.

Off the primary walls the preferred graph decomposition
identifies these coefficient sheaves with their ordered
root components. Equation (6) shows that these decompositions
glue across the primary walls in this narrow band. The
remaining degree-zero transitions are the genuine sheet
permutations and diagonal phase/connector local systems.
Thus the coefficient transport in the band is rootwise
after those specified transitions are retained.

This verifies the positive-gain condition used in
[the finite perturbation argument](secondary_wall_prisms_and_filtered_transfer.md)
on a fixed compact unramified region. For a wider finite band,
every insertion of a primary conversion raises the gain by
at least \(\delta\); only finitely many such insertions can
survive that band.

It does not establish that all converted histories needed
for an iterated perturbation stay in one such compact region.
That is a separate geometric compactness requirement.
Nor does it construct a carrier complex or its degree-zero
contraction merely from the gap estimate.

## 6. The ramification boundary of the assertion

There is no such conclusion for compact sets allowed to
meet ramification. In the Airy model the nonzero primary
coefficient remains one while its gain
\[
 \operatorname{Re}\bigl(4z^{3/2}/3\bigr)
\]
tends to zero along a positive alignment approaching \(z=0\).
At that point the critical points themselves coalesce, so
(3) does not split the block into distinct quadratic models.

Whole ramified packets or the uniform small-action seed
must be used there. The present proposition intentionally
starts with a compact set contained in the unramified locus.

## 7. A weaker small-switch statement valid at ramification

There is nevertheless a useful local conclusion at any point
\(z_0\) of the resolved Galois cover. Fix a finite collection of
the actual preferred primary presentations, with their genuine
complex action frames. Let \(F_i\) be local primitives of
\(\omega_i\), normalized by \(F_i(z_0)=0\).

After shrinking around \(z_0\), there is \(\epsilon_{z_0}>0\)
such that every nonzero primary conversion there with positive
action less than \(\epsilon_{z_0}\) changes a sheet only within
one central source cluster
\[
                         s_i(z_0)=s_j(z_0),
\]
and its developed complex action is exactly
\[
                         Z_{ij}=F_i-F_j.
 \tag{8}
\]

Here is the proof. There are finitely many central action
constants in the specified presentations. Shrink to exclude
arbitrarily small actions for those constants which are nonzero.
For a presentation with central action zero but distinct
central source points, central value reduction and critical-ball
excision split the whole coincident-value group into the Milnor
models of those distinct source points. The summands can now
be ramified; they are not replaced by quadratic models. Their
mutual preferred primary conversions vanish because this is
an actual direct-sum decomposition compatible with the cuts.
Thus a remaining small nonzero conversion lies in one central
source cluster and has central action zero. Since
\(dZ_{ij}=\omega_i-\omega_j=d(F_i-F_j)\), its zero constant
gives (8).

This allows nonzero conversions of arbitrarily small action
*inside* the retained ramified block. It does not extend the
positive gap of §3 across ramification. Nor does it concern
arbitrary new vanishing-path windings or an infinite collection
of independently inserted period offsets. It provides the
local charge identity needed when applying the all-pairs
analytic gradient estimate to finitely presented switched
histories.
