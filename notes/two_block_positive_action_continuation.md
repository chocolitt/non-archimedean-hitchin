# Positive-action continuation between arbitrary Milnor blocks

September 2, 2026.

This extends the labelled Airy continuation to two arbitrary finite
Milnor blocks. A strict real-action gap makes their entire finite
Hom space constant through ramification. A canonical projector on
this Hom space is constructed from actual relative-cohomology cuts
in the two value planes. Thus the local response does not require an
unproved identification with one compact difference-phase pair.

## 1. The finite models and their genuine action labels

Let \(S_b(x,z_b)\), \(b=s,t\), be two holomorphic generating families
on a sufficiently small contractible parameter neighborhood \(U\).
Write \(m_b\) for their numbers of complex phase variables. Use the
admissible Milnor tubes of
[the value-cut construction](intrinsic_value_cut_projectors.md):
the value maps are proper, and their restrictions to every
phase-boundary stratum are locally trivial away from the critical
values. The critical values form finite clusters of constant total
Milnor number; they may collide arbitrarily.

Let \(\mathcal W_b\) be the normalized finite relative-cohomology
sheaf on \(U\times\mathbb R\). Its stalks in its admissible window are
\[
 W_b(x,u)=H^{m_b}
 \bigl(M_{b,x},\{\operatorname{Re}S_b\le u\};k\bigr)
 \subset V_{b,x},\qquad k=\mathbf F_2.
 \tag{1}
\]
These are the natural relative restriction inclusions. The bottom
spaces \(V_b\) are constant local systems on \(U\).
Extend (1) constantly below the window and by zero above it.
These collar extensions are part of the finite model; the raw pair
on a fixed compact domain is not used at arbitrarily low heights.

All endpoint maps \(\rho_b(x,z_b)\to Y\) are required on the full
chosen domains, with images in contractible source charts of \(Y\).
Put \(R=k[H_1(Y;\mathbb Z)]\) and let \(\mathcal U\) have monodromy
\(T^\gamma\) along \(\gamma\). The coefficient system for a
comparison on the product of the phase domains is
\[
 \rho_t^*\mathcal U\otimes_R(\rho_s^*\mathcal U)^\vee.
 \tag{2}
\]
An incoming map comes with an actual connector in \(Y\) between
the source and target charts. Moving its endpoints inside those
charts extends it over the whole product domain, as in
[the labelled Airy proof, §1](airy_labelled_relative_continuation.md).
This trivializes (2) by specified geometric transport.

First treat one homogeneous incoming term \(T^\gamma M\), where
\[
 M\in\operatorname{Hom}_k(V_s,V_t),\qquad
 P_\gamma=\int_\gamma\lambda_Y,\qquad
 n_\gamma=\operatorname{Re}P_\gamma\in\mathbb Z.
 \tag{3}
\]
This notation includes the chosen endpoint frames and connector.
It does not identify an arbitrary \(R\)-linear matrix with one
action label.

Let \(h_{b,\alpha}(x)\) be the real parts of the critical values
of \(S_b(x,-)\). The positive-gap assumption is
\[
 n_\gamma+\min_\alpha h_{t,\alpha}(x)
              -\max_\beta h_{s,\beta}(x)>0
 \quad(x\in U).
 \tag{4}
\]
A strict inequality at the central parameter gives (4), with a
uniform margin, after shrinking \(U\).

## 2. The complete finite Hom space

Calibrate the source by its action label:
\[
 S_s^\gamma=S_s-P_\gamma,\qquad
 \mathcal W_s^\gamma(x,u)=\mathcal W_s(x,u+n_\gamma).
 \tag{5}
\]
The homogeneous coefficient is then \(M\), and its source critical
heights are \(h_{s,\beta}-n_\gamma\).

**Proposition.** Under (4), restriction to the constant lower
collars gives a canonical identification
\[
 R\operatorname{Hom}_{U\times\mathbb R}
       (\mathcal W_s^\gamma,\mathcal W_t)
 \simeq R\operatorname{Hom}_U(V_s,V_t)
 =\operatorname{Hom}_k(V_s,V_t)[0].
 \tag{6}
\]
In particular, every supplied degree-zero incoming map extends
uniquely over \(U\), through arbitrary ramification in either
block, preserving every original real-height filtration.

Here is a proof including the boundary behavior. Let
\(p:U\times\mathbb R\to U\). The natural inclusion
\(\mathcal W_b\to p^{-1}V_b\) induces
\[
 Rp_!\mathcal W_b\xrightarrow{\sim}V_b[-1].
 \tag{7}
\]
To check it, use proper base change for \(p_!\) and work on a real
fiber. A finite decreasing filtration splits, for this check only,
into sheaves \(k_{\{u<a\}}\). The compactly supported cohomology of
each open half-line is \(k[-1]\), and its inclusion into \(k_\mathbb R\)
induces the canonical isomorphism on this cohomology. Thus the
canonical map (7) is an isomorphism independently of the temporary
splitting. The constant lower and zero upper collars are essential.

The cone of \(\mathcal W_t\to p^{-1}V_t\) is supported at or above
the smallest target critical height. The closure of the support of
\(\mathcal W_s^\gamma\) lies below the largest calibrated source
height. These supports are disjoint by (4). Consequently the cone
has zero derived Hom from \(\mathcal W_s^\gamma\), and
\[
 R\operatorname{Hom}(\mathcal W_s^\gamma,\mathcal W_t)
 \simeq R\operatorname{Hom}(\mathcal W_s^\gamma,p^{-1}V_t).
\]
Relative duality for the oriented real line gives
\(p^!V_t=p^{-1}V_t[1]\). Adjunction and (7) identify the last
expression with \(R\operatorname{Hom}_U(V_s,V_t)\).
Since \(U\) is contractible and the two local systems are constant
finite-dimensional vector spaces, it is concentrated in degree zero.

Explicitly, choose a real level between the two ranges in (4).
Below it, the target is its entire bottom space \(V_t\), and \(M\)
acts on the source subspace in \(V_s\). Above it, the source is
zero. These maps commute with every real relative restriction.

After restoring the frame and specializing \(T^\gamma\mapsto
t^{n_\gamma}\), the map is \(t^{n_\gamma}M\) on the ambient
\(k((t))\)-spaces and preserves every periodic \(k[[t]]\)-lattice.
The block map \(I+t^{n_\gamma}M\), on \(V_s\oplus V_t\), is
invertible because its off-diagonal part squares to zero.

Over ordinary, unfiltered \(R\)-coefficients, (6) instead has
\(\operatorname{Hom}_R(V_s\otimes R,V_t\otimes R)\) on the right.
The fixed-label slice in the original frames is
\(T^\gamma\operatorname{Hom}_k(V_s,V_t)\). Extra monomials require
their own action inequalities.

## 3. A canonical projector for differences of imaginary values

Fix \(-\pi/2<\theta<\pi/2\), and set
\[
 \eta(z)=\operatorname{Im}(e^{-i\theta}z),\qquad
 q_\gamma=\eta(P_\gamma).
\]
Let \(c_{b,\alpha}(x)\) denote the complex critical values.
At a parameter away from the external walls, assume
\[
 \eta(c_{t,\alpha}(x))-\eta(c_{s,\beta}(x))+q_\gamma\ne0
 \quad\text{for every }\alpha,\beta.
 \tag{8}
\]
Individual critical values within either block need not be
distinct. After shrinking around this parameter, choose finite
partitions of the source and target imaginary-value ranges into
intervals \(I,J\), such that:

- their endpoints avoid all the corresponding critical values;
- on every occupied rectangle \(J\times I\), the sign of
  \(b-a+q_\gamma\), \(b\in J,a\in I\), is constant.

Such partitions exist by the strict, finite set of inequalities
(8). Repeated critical values are kept together in one interval.

Actual relative Mayer--Vietoris restriction in each value plane
gives canonical direct sums
\[
 V_s\simeq\bigoplus_I V_{s,I},\qquad
 V_t\simeq\bigoplus_J V_{t,J}.
 \tag{9}
\]
Write \(E_{s,I},E_{t,J}\) for their idempotent projections on the
whole bottom spaces. They are the projectors constructed in
[the value-cut note, §§1--2 and 5](intrinsic_value_cut_projectors.md).
In particular they are maps of the entire original-real-height
finite sheaves, not just maps of an associated graded space.

Define
\[
 \boxed{\displaystyle
 \Pi_\gamma(M)=
 \sum_{\substack{I,J\\ b-a+q_\gamma<0\text{ on }J\times I}}
       E_{t,J}M E_{s,I}.}
 \tag{10}
\]
This is an idempotent on \(\operatorname{Hom}_k(V_s,V_t)\).
Equivalently, (9) gives an actual direct sum
\[
 \operatorname{Hom}(V_s,V_t)
 \simeq\bigoplus_{I,J}\operatorname{Hom}(V_{s,I},V_{t,J}),
 \tag{11}
\]
and (10) retains the indicated summands. On
\(V_t\otimes V_s^\vee\), the source projection is the literal
dual \(E_{s,I}^\vee(\ell)=\ell E_{s,I}\).

**Independence and continuation.** Two permissible partitions
have a common refinement. Under refinement each \(E_{b,I}\) is the
sum of the projectors for its subintervals, by functoriality of
simultaneous relative restriction. Every occupied subrectangle has
the sign of its parent. Expanding (10) therefore gives the same map.
The construction is independent of the cuts, their strip widths,
and auxiliary choices of inverse restriction maps.

The partitions can be retained while (8) holds nearby. The proper
isotopies of their relative pairs make all maps in (9) locally
constant. Ramification or collisions inside a bin change none of
these pair maps. Hence (10) is a canonical locally constant
projector on the Hom local system off the external walls.

This is a relative-cohomology construction of the
imaginary-difference projector. It does not define it by first
choosing thimble bases. At a Morse parameter the temporary
parallel-thimble bases simply show that its individual matrix
entries are selected by the sign in (8).

## 4. Stable comparisons, labelled wall maps, and joints

Suppose \(C_b:V_b\to V'_b\) are actual stable generating-family
comparisons with their full admissible domains and endpoint
homotopies. These are the coordinate and Thom maps of
[the universal-action comparison note](universal_action_labels_for_local_comparisons.md).
Match the full complex additive constants in the two descriptions.
The value-cut construction proves
\[
 E'_{b,I}C_b=C_bE_{b,I}
\]
for each regular cut and its transported normalization. Substitution
in (10) gives
\[
 \Pi'_\gamma(C_tMC_s^{-1})
   =C_t\Pi_\gamma(M)C_s^{-1}.
 \tag{12}
\]
Thus the projector respects the actual comparisons, including
quadratic stabilization and Picard--Lefschetz changes of thimble
coordinates. Its construction uses their established full-pair
naturality. Equality of ranks alone would not prove (12).

The endpoint coefficient maps in these operations stay in the
two contractible source charts and carry the supplied connector
along the specified homotopies. Thus (12) retains its actual path
label before specialization. No new connector or coefficient is
chosen when taking a summand of \(M\).

For an external chamber \(C\), put
\[
 G_C=I+t^{n_\gamma}\Pi_{\gamma,C}(M).
 \tag{13}
\]
Every (13) is an actual filtered automorphism by §2. The transition
between two adjacent chambers is their ratio. Across a simple
wall for one Morse source-target pair, only
\(E_{t,\alpha}M E_{s,\beta}\) changes in (10), so the ratio is the
single corresponding root shear. At a joint, including a
ramification point, the ordered ratios telescope to the identity.
This is an identity of the actual labelled maps; a chosen
thimble-coordinate expression changes by (12).

For a finite sum \(\sum_\gamma T^\gamma M_\gamma\), use each
label's own gap and projector, and replace (13) by
\[
 I+\sum_\gamma t^{n_\gamma}\Pi_{\gamma,C}(M_\gamma).
 \tag{14}
\]
Real Novikov sums are also permitted when only finitely many
supported labels occur below each real-action bound. Strictly
positive central gaps then give a common shrinking and
order-by-order convergence. All these maps have source in \(V_s\)
and target in \(V_t\), so the off-diagonal summands have zero
pairwise product. No mixed products are hidden in (14).

## 5. What identifying one full difference-phase pair would add

The phase
\[
 H_\gamma(x,z_t,z_s)
    =S_t(x,z_t)-S_s(x,z_s)+P_\gamma
 \tag{15}
\]
has precisely the expected *relative* critical pairs. A single
proper Milnor tube for (15), with its own original-real lower cap,
also has the value-cut projector of the earlier note. To identify
it with (10) by a full-pair argument, one must supply a comparison
\[
 H^{m_t+m_s}(M_H,A_H^-;k)
       \longrightarrow V_t\otimes V_s^\vee
 \tag{16}
\]
that intertwines all the relevant value-region restrictions.

There are two genuine boundary tasks in such a proof. First the
negative-end cohomology of \(-S_s\) must be identified with the
dual of that of \(S_s\), using complementary incoming and outgoing
boundary data. Second a Thom--Sebastiani comparison must identify
the resulting product pair with the whole difference-phase pair.
The product exit set
\[
 (A_t^-\times M_s)\cup(M_t\times A_s^+)
\]
is not literally a negative sublevel of (15). On a boundary face
one summand of (15) can cancel the other. A Künneth calculation for
this product pair alone therefore does not prove (16), or
intertwining with a cut in the difference-value plane.

[Massey's Thom--Sebastiani theorem, §0 and Lemma 1.2](https://arxiv.org/pdf/math/9908101)
gives a natural comparison of vanishing-cycle germs. Its proof
does construct controlled product neighborhoods and moves a wall
between a quadrant and a half-plane; the restrictions to the
common zero locus are part of the theorem. Applying that argument
to a full moving cluster requires retaining the lower-collar and
value-region comparisons in (16).

[Massey's duality theorem, Theorem 3.1 and its proof](https://arxiv.org/pdf/0908.2799)
gives the corresponding natural duality of vanishing cycles.
Its opposite-half-space step is relevant to the first boundary
task; transporting between the opposite directions is part of
the construction, rather than an arbitrary identification of two
equal-dimensional spaces. Both results apply directly over \(k\).
For the universal group ring, the local finite free comparisons
can be extended from \(k\); one should not silently assume that
\(k[H_1(Y;\mathbb Z)]\) is regular when \(H_1(Y;\mathbb Z)\)
has \(2\)-primary torsion.

This note does not assert the additional full-pair identification
(16). Sections 2--4 already construct the required finite
filtered continuation, its canonical difference-value projector,
and the local labelled joint relations without it. They start with
supplied positive-action comparisons and their endpoint connectors;
they do not construct those incoming global comparisons or a
global action-filtered obstruction complex.
