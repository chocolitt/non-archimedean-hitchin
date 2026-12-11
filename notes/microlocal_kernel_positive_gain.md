# The microlocal kernel has locally positive real gain

September 2, 2026.

For the actual periodic Milnor lattice models, a flat ambient
endomorphism that acts trivially on the normalized microstalk has a
strictly positive real gain after shrinking the base. This is a
statement about germs of actual maps. It supplies a uniform
approximate cocycle for a finite family of actual, microlocally
normalized comparisons on a compact base.

The proof does not assign complex action labels to these maps and
does not construct the comparisons whose defects it estimates.

## 1. Local models and the statement

Fix a base point \(x_0\), and write its distinct inverse images as
\(y_1,\ldots,y_d\). A small source neighborhood of \(y_a\) has local
degree \(r_a\), a holomorphic primitive \(H_a\) of the Liouville form,
and a Milnor cohomology space \(V_a\) of dimension \(r_a\) over
\(k=\mathbb F_2\). Choose real lifts of the phases so that their
central values
\[
 h_a=\operatorname{Re}H_a(y_a)
\]
all lie in an interval of width strictly less than one.

The corresponding ordinary finite-dimensional sheaves
\[
 W_a\subset (V_a)_{U\times\mathbb R_s}
\]
are extended constantly below their local phase windows and by zero
above them. They decrease with \(s\), are \(V_a\) below every critical
height, and are zero at or above the highest critical height.
At \(x_0\) all critical heights in this source block equal \(h_a\), so
\[
 W_a(x_0,s)=
 \begin{cases}
 V_a,&s<h_a,\\
 0,&s\ge h_a.
 \end{cases}                                                   \tag{1}
\]
In particular \((W_a)_{(x_0,h_a)}=0\). Its positive microsupport is
the smooth lift of this source germ, and its normalized microstalk
is \(k\). At the central point its cosphere fiber is one point.
These are the properties of the models in
general_local_milnor_lattice_models.tex.

Set \(B=k[[t]]\), \(K=k((t))\), \(V=\bigoplus_aV_a\), and let
\(F=\bigoplus_aF_a\subset V\otimes_kK\) be the resulting periodic
ordinary lattice model. Thus \(F_{s+1}=tF_s\).
For a flat ambient matrix \(A\), write
\[
 I_\epsilon(F)=\{A:A(F_s)\subset F_{s+\epsilon}
                         \text{ for all }s\}.                 \tag{2}
\]
Membership is required on an entire sufficiently small base
neighborhood, not only at \(x_0\).
Let
\[
 \mathscr J(F)=
 \ker\bigl(I_0(F)\longrightarrow
                 \operatorname{End}(\mu F)\bigr).
\]

**Positive-gain theorem.** As sheaves of germs at \(x_0\),
\[
 \mathscr J(F)=\bigcup_{\epsilon>0} I_\epsilon(F).              \tag{3}
\]
The same assertion holds for any model actually isomorphic to this
one on a neighborhood. Both sides are invariant under conjugation
by a full lattice-sheaf comparison.

The equality does not assert that one \(\epsilon\) works for an
arbitrary infinite family of maps. A fixed finite family on compact
sets does admit a common positive \(\epsilon\), as proved below.

## 2. Homogeneity of the lattice condition

After shrinking so all the critical heights lie in a common
interval of width less than one, the lattice has the exact
coefficient description
\[
 F_{a,s}=
 \left\{\sum_{n\gg-\infty}t^nv_n:
                  v_n\in W_a(x,s-n)\text{ for every }n\right\}.
                                                               \tag{4}
\]
For sufficiently large \(n\) the coefficient space is all of
\(V_a\); for sufficiently negative \(n\) it is zero. Formula (4)
is the periodization of \(W_a\otimes B+t(V_a\otimes B)\), including
its stalks on critical fronts.

A common lower collar has \(F_s=V\otimes B\). Hence a flat ambient
map preserving \(F\) has a \(B\)-integral matrix there:
\[
 A=\sum_{m\ge0}t^mM^{(m)},\qquad
 M^{(m)}=(M^{(m)}_{ab})_{a,b},\quad
 M^{(m)}_{ab}:V_b\to V_a.                                    \tag{5}
\]
Testing on a homogeneous input \(t^nv\), with
\(v\in W_b(x,s-n)\), separates every output coefficient.
Consequently
\[
 A\in I_\epsilon(F)
 \quad\Longleftrightarrow\quad
 M^{(m)}_{ab}W_b(x,s)
       \subset W_a(x,s+\epsilon-m)
 \quad\text{for every }a,b,m,s.                              \tag{6}
\]
There is no cancellation between different powers of \(t\) in this
test. Conversely, (6) implies the condition for arbitrary inputs
by linearity, coefficientwise finite summation, and completeness.

Define the central gain of the indicated coefficient by
\[
 g_{abm}=m+h_a-h_b.                                          \tag{7}
\]
If \(g_{abm}<0\), choose \(s\) between \(h_a+m\) and \(h_b\).
At \(x_0\), the source of (6) with \(\epsilon=0\) is \(V_b\)
and its target is zero. Thus \(M^{(m)}_{ab}=0\).

The only remaining issue is a coefficient with \(g_{abm}=0\).

## 3. First-order critical values, including ramification

We need a uniform first-order statement; differentiating a selected
unramified branch is not enough.
The finite maps here are flat: the source is Cohen--Macaulay, the
base is smooth, and they have the same dimension.

**Critical-value lemma.** Let \(S\to U\) be a finite flat source germ
with one point \(y_0\) over \(x_0=0\), let \(H\) be holomorphic,
and suppose
\[
 dH=\xi\,d\pi.
 \]
Then, uniformly over all \(y\in S\) with \(\pi(y)=x\),
\[
 H(y)=H(y_0)+\xi(y_0)(x)+o(\|x\|).                            \tag{8}
\]

**Proof.** Take sufficiently small proper representatives. Since
the central fiber in this source block consists of \(y_0\),
\[
 \eta(r):=
 \sup_{\|\pi(y)\|\le r}\|\xi(y)-\xi(y_0)\|
 \longrightarrow0.
 \]
Lift the radial base segment from \(0\) to \(x\) to one ending at
the prescribed \(y\). Such a lift exists by pulling back to the
complex line through \(x\), taking the reduced finite curve, and
normalizing it. Its branches are finite maps of disks; radial
segments have continuous, piecewise Puiseux lifts. This also works
when the chosen base line lies in the discriminant.

Along the lift the identity for differentials gives
\[
 H(y)-H(y_0)-\xi(y_0)(x)
   =\int_0^1(\xi(y(r))-\xi(y_0))(x)\,dr .
 \]
One first integrates on intervals where the normalized curve map
is unramified and then takes endpoint limits. The absolute value
is at most \(\eta(\|x\|)\|x\|\). This proves (8).
\(\square\)

Now suppose \(a\ne b\) and \(g_{abm}=0\).
Embeddedness of the spectral variety implies
\(\xi(y_a)\ne\xi(y_b)\). Choose a real tangent direction \(v\) with
\[
 \operatorname{Re}(\xi(y_a)-\xi(y_b))(v)<0.
 \]
Apply (8) to all the critical values in both source blocks.
At \(x=x_0+rv\), for all sufficiently small \(r>0\), every target
height in block \(a\), shifted by \(m\), is strictly below every
source height in block \(b\). Choose \(s\) in this strict gap.
Then
\[
 W_b(x,s)=V_b,\qquad W_a(x,s-m)=0.
 \]
Equation (6) forces
\[
 M^{(m)}_{ab}=0.                                             \tag{9}
\]
The direction may be chosen separately for each coefficient.
Only constancy of the matrix coefficient, not one common
direction for all blocks, is used.

## 4. The zero-gain intrablock coefficient

For \(a=b\), zero gain means \(m=0\). Equation (6) says that
\[
 M^{(0)}_{aa}:W_a\longrightarrow W_a
\]
is an ordinary sheaf endomorphism.

Suppose \(\mu A=0\). On the common phase window there is an exact
sequence
\[
 0\longrightarrow t(V\otimes B)\longrightarrow F
                         \longrightarrow W\longrightarrow0,
 \qquad W=\bigoplus_aW_a.                                    \tag{10}
\]
The left term is locally constant, so \(\mu F\simeq\mu W\).
Because (5) is \(B\)-integral, the induced map on the quotient in
(10) is precisely \(M^{(0)}\). At the covector belonging to
\(y_a\), every other source block has zero microlocal stalk.
It follows that
\[
 \mu M^{(0)}_{aa}=0.                                        \tag{11}
\]

Here one uses the Sato argument for the finite-dimensional sheaf
\(W_a\), not for the infinite-dimensional underlying \(k\)-sheaf
of \(F\). Put \(m_a=(x_0,h_a)\).
The Sato triangle is
\[
 D'W_a\otimes_k^LW_a
 \longrightarrow R\mathcal Hom(W_a,W_a)
 \longrightarrow R\dot\pi_*
       \bigl(\mu hom(W_a,W_a)|_{\dot T^*(U\times\mathbb R)}\bigr)
 \xrightarrow{+1}.                                         \tag{12}
\]
The first term has zero stalk at \(m_a\), since
\((W_a)_{m_a}=0\). Conicity allows the third term to be computed
on the unit cosphere bundle. Its projection is proper, and its
support over \(m_a\) is the single covector of the source block.
Proper base change gives
\[
 H^0R\mathcal Hom(W_a,W_a)_{m_a}
   \xrightarrow{\ \sim\ }
 H^0\mu hom(W_a,W_a)_{p_a}\simeq k.                           \tag{13}
\]
This is an isomorphism of ordinary morphism germs with the
microlocal morphism space; it is not an identification with
\(\operatorname{Hom}_k((W_a)_{m_a},(W_a)_{m_a})\).
The details and references for (12)--(13) are in
actual_harmonic_milnor_local_comparison.tex, Lemma 1 and its
vanishing-stalk corollary.

By (11)--(13), \(M^{(0)}_{aa}\) is zero as an ordinary sheaf
morphism on a neighborhood of \(m_a\). Shrink the base and take a
lower collar within that neighborhood, below every nearby critical
height of block \(a\). There \(W_a=V_a\), so its constant matrix
is zero:
\[
 M^{(0)}_{aa}=0.                                             \tag{14}
\]

Thus every nonzero coefficient in (5) has strictly positive
central gain.

## 5. A uniform gap for the whole matrix

The possible gains (7) belong to a finite union of translates of
\(\mathbb Z_{\ge0}\). Their positive part has a smallest positive
element \(d_0>0\). Equivalently, only \(m=0,1\) need examination
below gain one; all larger powers are uniformly harmless.

Shrink \(U\) so that every critical height in block \(a\) differs
from \(h_a\) by less than \(d_0/8\).
Set \(\epsilon=d_0/2\). For a nonzero coefficient, (7) gives
\(g_{abm}\ge d_0\). If \(W_b(x,s)\ne0\), then
\(s<h_b+d_0/8\), and consequently
\[
 s+\epsilon-m<h_a-d_0/8.
 \]
The target in (6) is therefore all of \(V_a\). Equation (6)
holds for every coefficient, so \(A\in I_\epsilon(F)\).
This proves \(\mathscr J(F)\subset\bigcup_{\epsilon>0}I_\epsilon(F)\).

For the reverse inclusion, take \(A\in I_\epsilon(F)\) and choose
\(0<\delta<\min(\epsilon,1)\). The map factors through
\(T_\delta F\hookrightarrow F\). The positive microsupport of
\(T_\delta F\) is the phase translate by \(-\delta\).
At a covector of the original smooth spectral lift, an intersection
with this translate would require two spectral points with the same
base and cotangent vector. Embeddedness makes them the same point;
their phases then differ by an integer, contradicting
\(0<\delta<1\). Thus this factorization has zero microlocal map
along the original lift. Hence \(A\in\mathscr J(F)\), proving (3).

Conjugation by an actual full lattice comparison preserves
translations and every \(I_\epsilon\), as proved in
intrinsic_real_gain_filtration.md. It also preserves the
microlocal kernel. One may therefore apply the theorem after
recentring an existing Milnor model by an actual local comparison.

## 6. A finite atlas on a compact base

Suppose a finite collection of actual local models \(F_i\) on
\(U_i\times S^1\) and actual full comparisons
\[
 g_{ij}:F_j|_{U_i\cap U_j}\xrightarrow{\sim}
                       F_i|_{U_i\cap U_j}
\]
are supplied. Suppose their microlocal maps identify the given
normalized local system. Then the triple defect
\[
 d_{ijk}=g_{ij}g_{jk}g_{ik}^{-1}
 \quad\text{satisfies}\quad \mu(d_{ijk}-1)=0.                 \tag{15}
\]
For normalized rank-one microstalks over \(\mathbb F_2\), this
normalization is automatic for isomorphisms.

Shrink to \(V_i\Subset U_i\) still covering the compact base.
For each triple the compact set
\[
 K_{ijk}=\overline V_i\cap\overline V_j\cap\overline V_k
 \subset U_i\cap U_j\cap U_k
\]
lies in the domain of the actual defect. Apply (3) at its points,
using recentered models if necessary. A finite subcover of
\(K_{ijk}\), followed by the minimum over the finitely many
triples, gives one \(\epsilon>0\) such that
\[
 d_{ijk}\in1+I_\epsilon(F_i)
 \quad\text{on every }V_i\cap V_j\cap V_k.                    \tag{16}
\]
This is the required actual approximate atlas.

There is no claim that the defects themselves vanish, that arbitrary
microlocal maps lift to the required full comparisons, or that their
coefficients already carry compatible complex period/path labels.
Those are distinct questions. A separate small-tree provenance
argument is not needed for the real-gain bound (16).

## 7. Relation to a doubled low-energy object

There is an elementary exact comparison on our actual objects:
for \(0<u<1\), the ordinary sheaf
\[
 D_uF=F/T_uF
\]
has finite \(k\)-stalks and is killed by \(t\), since
\(tF=T_1F\subset T_uF\). For ambient maps,
\[
 \ker\bigl(I_0(F)\longrightarrow\operatorname{End}(D_uF)\bigr)
       =I_u(F).                                             \tag{17}
\]
Thus (17) identifies the translation kernel exactly. It does not
assert that all morphisms of doubled sheaves lift to ambient
lattice maps.

[Ike--Kuwagaki, Proposition 6.10 and (6.17)](https://arxiv.org/html/2307.01561v3#S6.SS3)
give the sheaf-theoretic low-energy object and a sheaf-germ
equivalence at the doubling origin. Their Section 6.8 constructs
a curved dg algebra. The direct proof above already supplies the
positive-gain estimate for actual comparisons, without converting
that dg algebra into ordinary transition matrices.
