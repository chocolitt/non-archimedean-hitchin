# The coefficient sheaf of an intercluster packet

September 2, 2026.

For one fixed positive-action comparison between two Milnor blocks,
complete entrance data on a suitable flow box are exactly one map
between the bottom cohomology spaces. This follows from a sheaf built
from the actual value-cut projections. In particular it is a statement
about the relative-cohomology data, not just about formal wall matrices.

For a round three-sphere, the same construction isolates a precise
possible obstruction supported near the glancing directions. The
argument below does not prove that this last obstruction vanishes.

## 1. The actual local coefficient system

Use the two admissible Milnor models and a genuine fixed connector of
[the two-block continuation note](two_block_positive_action_continuation.md).
Write
\[
 H=\operatorname{Hom}_k(V_b,V_a),\qquad
 Z_{\alpha\beta}(x)=P_\gamma+c_{a,\alpha}(x)-c_{b,\beta}(x),
 \qquad \eta(z)=\operatorname{Im}(e^{-i\theta}z).
 \tag{1}
\]
Assume \(-\pi/2<\theta<\pi/2\) and that the common central action
lies in \(e^{i\theta}\mathbb R_{>0}\). The real-action gap is
uniformly positive on the parameter ball. Thus
every element of this fixed-label copy of \(H\) is an actual morphism
of the original real-filtered sheaves. Restore the factor
\(T^\gamma\), or specialize it to \(t^{\operatorname{Re}P_\gamma}\),
only after performing the following \(k\)-linear constructions.

At a point \(x\), group the critical values in each block by their
rotated imaginary value. Small disjoint intervals around these finitely
many values give actual cohomology projections \(E_{a,J},E_{b,I}\).
They are the relative Mayer--Vietoris idempotents of
[the value-cut note](intrinsic_value_cut_projectors.md), in the fixed
bottom spaces. Put
\[
 D_x(M)=\sum_{\eta(c_{a,J})-\eta(c_{b,I})+\eta(P_\gamma)=0}
                  E_{a,J}M E_{b,I}.
 \tag{2}
\]
An equal-value group is kept whole. In particular (2) does not choose
individual thimbles at a degenerate critical point. Changing the small
intervals gives the same operator by regular-cut refinement.

The operator \(D_x\) is a projection. Moreover, after shrinking a
neighborhood of \(x\), its fixed coarse bins contain every matching
bin pair at any neighboring \(y\). Common refinement consequently gives
\[
 D_yD_x=D_xD_y=D_y.
 \tag{3}
\]
Here the coarse projections at \(x\) are transported by their actual
relative-cohomology comparisons; they are constant operators on that
neighborhood. New equalities cannot arise between two coarse bins
whose imaginary difference at \(x\) is nonzero.

Define a subsheaf of the constant sheaf \(\underline H\) by
\[
 \mathscr K(O)=
 \{M\in\Gamma(O,\underline H):D_xM(x)=0\text{ for all }x\in O\},
 \qquad
 \mathscr A=\underline H/\mathscr K.
 \tag{4}
\]
Equation (3) gives
\[
 \mathscr K_x=\ker D_x,
 \qquad \mathscr A_x\simeq\operatorname{im}D_x.
 \tag{5}
\]
Indeed a vector in \(\ker D_x\) is killed by all nearby \(D_y\),
and the converse follows by evaluating at \(x\).

This is the coefficient sheaf on the alignment diagram. It is zero
off that diagram. On a simple wall its stalk is the appropriate root
Hom space. At a packet it is the whole matching-bin Hom space; its
generizations to resolved faces are the projections (2). A section is
therefore locally constant face coefficients satisfying exactly these
relative-cohomology projection relations. Picard--Lefschetz coordinate
changes express these same relations in different bases. They do not
supply extra arbitrary identifications.

All this is constructible after a finite subanalytic stratification of
the compact local models. The critical-value multiset is finite and
the pairs and projections are locally constant on its regular-cut
strata. Actual stable generating-family comparisons conjugate
\(D_x,\mathscr K,\mathscr A\) and preserve the supplied connector.

## 2. A complete normal sweep gives a direct sum, not just a filtration

The central cotangent difference \(\ell_0=\xi_a^0-\xi_b^0\) is
nonzero. Choose a constant real vector \(Q\) with
\[
 \ell_0(Q)=e^{i\theta}c,\qquad c>0.
 \tag{6}
\]
Take real coordinates \((u,v,z)\), with \(z\in\mathbb R^2\),
such that \(\partial_u=Q\) and \(\partial_v=iQ\). Shrink a
closed product box
\[
 C=[-l,l]_u\times[-h,h]_v\times D_z
 \tag{7}
\]
inside the parameter neighborhood. For every critical pair,
\[
 \frac{d}{dv}\eta(Z_{\alpha\beta})
 =\operatorname{Re}\bigl(e^{-i\theta}
               (\xi_{a,\alpha}-\xi_{b,\beta})(Q)\bigr)>c/2.
 \tag{8}
\]
The formula is applied on the smooth pieces of a tracked critical
value. The values extend continuously across ramification. Their
derivatives are uniformly bounded, so integrating (8) across the
finitely many strata gives the same strict inequality there. A
degenerate value is counted with its constant Milnor multiplicity.

At the center all the imaginary actions are zero. The first-order
estimate, with the tangential dimensions of (7) chosen sufficiently
small, ensures that all are negative at \(v=-h\) and positive at
\(v=h\). On each normal fiber there are finitely many crossing
parameters \(v_1<\cdots<v_m\).

Let \(\Pi(v)\) be the intrinsic negative-imaginary projector on
\(H\). At \(v_j\), choose the fixed coarse bins from (2).
Every fine pair in a matching coarse rectangle is negative just
before \(v_j\) and positive just after it, by (8). Every unmatched
coarse rectangle retains its sign. In this ONE actual coarse-bin
decomposition of \(H\), therefore,
\[
 \Pi(v_j^-)=Q_j+D_{v_j},\qquad
 \Pi(v_j^+)=Q_j,
 \qquad Q_jD_{v_j}=D_{v_j}Q_j=0.
 \tag{9}
\]
The notation \(Q_j\) in (9) denotes a projection, unrelated to the
base vector \(Q\).

Between external crossing parameters \(\Pi\) is constant. This
includes internal Picard--Lefschetz changes: the external sign is
constant on every coarse rectangle involved in such a change, and
the regular-cut comparison is an actual identity in \(H\).

It follows successively from (9) that the chamber projectors form a
commuting decreasing chain:
\[
 \Pi_i\Pi_j=\Pi_j\Pi_i=\Pi_j\quad(i<j).
 \tag{10}
\]
For example, transitivity follows from
\(\Pi_i\Pi_{i+1}=\Pi_{i+1}\) and
\(\Pi_{i+1}\Pi_j=\Pi_j\), and similarly in the reverse order.
Since the endpoint projectors are \(1\) and \(0\),
\[
 D_{v_i}D_{v_j}=0\quad(i\ne j),\qquad
 \sum_jD_{v_j}=1_H.
 \tag{11}
\]
Thus these are canonical complementary summands of the fixed bottom
Hom space. Monotone noncharacteristic propagation alone would give
only a filtration; the common relative-value-bin calculation (9) is
the additional splitting argument.

## 3. The coefficient theorem for a flow box

Project away the normal coordinate:
\[
 p:C\longrightarrow T=[-l,l]_u\times D_z.
\]
The support of \(\mathscr A\) is away from the two normal end faces.
It is proper over \(T\) and has finite fibers. On a fiber over \(t\),
(5) identifies the restriction of \(\mathscr A\) with the direct sum
of skyscraper sheaves with stalks \(\operatorname{im}D_{v_j}\).
Proper base change and (11) give the canonical isomorphism
\[
 \boxed{\quad
 \underline H_T\xrightarrow{\sim}Rp_*\mathscr A.
 \quad}
 \tag{12}
\]
On each stalk, this is explicitly
\[
 M\longmapsto(D_{v_1}M,\ldots,D_{v_m}M),
 \qquad (M_1,\ldots,M_m)\longmapsto\sum_j M_j.
\]
The higher direct images vanish because the support on each fiber is
finite. This identifies the family of sums, not just their ranks.

The fibers of \(p\) are closed intervals, so
\(Rp_*\underline H_C=\underline H_T\). Applying \(Rp_*\) to
(4) and using (12) also gives
\[
 Rp_*\mathscr K=0.                                      \tag{13}
\]

Let \(E=\{-l\}\times[-h,h]\times D_z\) be the complete entrance
face for the constant field \(Q\). The same proof on \(E\) gives
\[
 R\Gamma(C,\mathscr A)
       \xrightarrow{\sim}R\Gamma(E,\mathscr A)
       \simeq H[0],
 \qquad
 R\Gamma(C,E;\mathscr A)=0.
 \tag{14}
\]
The tangential bases here are contractible. In particular every
compatible complete entrance datum is the projection system of a
unique \(M\in H\), and it extends uniquely to the whole box as
coefficient data. There is no additional boundary cohomology class.
All the reconstructed coefficients are actual ordinary sheaf maps,
by the positive-action gap.

The constant \(Q\)-transport of this \(M\) is exactly the transport
in [the real-gain lemma](intercluster_constant_field_gain_transport.md).
That lemma supplies the gain estimate through the box; (12)--(14)
supply the coefficient reconstruction. These are separate facts.
This statement concerns the full fixed-label space \(H\). For an
additional gain filtration or its quotient, the corresponding gain
condition must still hold on the complete entrance diagram. It does
not follow merely from conditions on isolated wall values at different
normal parameters.
The entrance must include the complete normal sweep \([-h,h]_v\).
Prescribing coefficients on just some of its walls is incomplete
entrance data. Also, \(Q\) need not preserve the exact alignment
equation. Using its flow geometrically requires the allowed angular
thickening, rather than a claim that it follows every original wall.

## 4. What remains for a round three-sphere

On a small round sphere \(S\simeq S^3\), a resolved wall root is
strictly inward when
\[
 r_{\alpha\beta}(x)=
 \operatorname{Re}\bigl(e^{-i\theta}
       (\xi_{a,\alpha}-\xi_{b,\beta})(x-x_0)\bigr)<0.
 \tag{15}
\]
Define the incoming data by locally constant coefficients on these
faces and their actual local projection relations. More precisely,
on a small star of any boundary stratum, take the image of \(H\) in
the finite collection of inward face and packet coefficient spaces.
The relations are all the linear relations of this image, with the
actual Milnor comparisons. Sheafify these local images. Equivalently,
let \(\mathscr K_{\rm in}\subset\underline H_S\) consist of local
constant maps killed by every nearby inward coefficient projection,
and put
\[
 \mathscr A_{\rm in}=\underline H_S/\mathscr K_{\rm in}.
 \tag{16}
\]
This convention includes the relations at the closure of the inward
faces, including glancing strata. If one prescribes data only on the
open faces without these limiting local relations, that is a weaker
boundary problem and can have an additional local extension issue.

The sphere's genuine incoming-data classification has the exact
obstruction group
\[
 0\longrightarrow H
   \longrightarrow\Gamma(S,\mathscr A_{\rm in})
   \longrightarrow H^1(S,\mathscr K_{\rm in})
   \longrightarrow0.
 \tag{17}
\]
Indeed a generic transverse circle sees every block Hom summand,
so \(H^0(S,\mathscr K_{\rm in})=0\). Now apply cohomology to
(16), using \(H^1(S^3,\underline H)=0\).
For supplied data with local lifts \(M_i\in H\), the final arrow
is explicitly the Čech class of
\(M_i-M_j\in\mathscr K_{\rm in}\) on overlaps. It vanishes
exactly when the datum is the projection system of one global \(M\).

This group can be confined to the glancing region. Put
\(\zeta=e^{-i\theta}(\xi_a^0-\xi_b^0)\), and use the Hopf map
from the sphere to the complex lines through its center. Choose a
closed disc of line directions disjoint from a small neighborhood of
\(\ker\zeta\). On its inverse image the first-order estimate is uniform:
every critical pair has exactly one inward crossing on each Hopf
circle. The local calculation (9) applies on its uniformly inward
arc, even if there is internal ramification. Proper pushforward along
these circles gives the constant sheaf \(\underline H\) on the disc,
with no higher direct images. Take \(O\) to be the inverse image of
its interior. It is open and connected, and
\(R\Gamma(O,\mathscr A_{\rm in})\simeq H[0]\).

Let \(T_0=S\setminus O\), a small closed solid torus around the
complex kernel directions. Subtract from a global datum the unique
\(M\) reconstructed on \(O\). The remainder is supported in
\(T_0\), and
\[
 \Gamma(S,\mathscr A_{\rm in})/H
 \simeq H^0_{T_0}(S,\mathscr A_{\rm in})
 \simeq H^1_{T_0}(S,\mathscr K_{\rm in}).
 \tag{18}
\]
For the last isomorphism use (16) with supports: since \(O\) is
connected, both \(H^0_{T_0}(S,\underline H)\) and
\(H^1_{T_0}(S,\underline H)\) vanish.

Thus the unproved full-sphere assertion is a concrete vanishing
statement for the sheaf (16), not freedom to prescribe unrelated
root coefficients. The first-order estimate alone does not give a
uniform transverse-circle decomposition inside \(T_0\); the linear
normal amplitude tends to zero there. No example with a nonzero
group in (18) is asserted here. For the flow-convex box with complete
entrance data, (13)--(14) prove the corresponding vanishing directly.
