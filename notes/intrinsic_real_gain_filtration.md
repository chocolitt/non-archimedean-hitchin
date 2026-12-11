# An intrinsic real-gain filtration for periodic lattice sheaves

September 2, 2026.

The filtration by real gain has two advantages over powers of the
positive-gain radical: it is preserved by actual local-model
isomorphisms, and its cutoff levels are preserved by action-increasing
pair flows. Both statements are exact, including at ramification.
They provide a suitable filtration for the
[finite-order repair lemma](finite_order_central_wall_repair.md).
For a finite atlas of actual microlocally normalized Milnor
comparisons on a compact base, the required positive lower bound
follows from the
[microlocal-kernel theorem](microlocal_kernel_positive_gain.md).

## 1. Real translation inside the ambient local system

Let \(F\subset E\) be an ordinary periodic \(B=k[[t]]\)-lattice
sheaf, where \(E\) is its \(K=k((t))\)-localization and is a local
system. Use the given group circle \(S^1=\mathbf R/\mathbf Z\)
with its orientation and period one. The circle monodromy
of \(E\) is the scalar \(t^{-1}\).

Assume \(F\) is decreasing in the circle coordinate after parallel
identification on its real universal cover. This is the monotonicity
of the local periodic Milnor lattice models. Write \(F_s\) for the
lattice in this parallel trivialization. Then
\[
 F_{s+a}\subset F_s\quad(a\ge0),\qquad F_{s+1}=tF_s.
 \tag{1}
\]
All inclusions are sheaf inclusions, including the stalks on fronts.

For \(a\in\mathbf R\), let \(P_a(s):E_s\to E_{s+a}\) be parallel
transport along the circle path \(u\mapsto s+ua\), \(0\le u\le1\).
Define a translated subsheaf of \(E\) by
\[
 (T_aF)_s=P_a(s)^{-1}(F_{s+a}).
 \tag{2}
\]
Thus \(T_aT_b=T_{a+b}\) and \(T_1F=tF\). In the real parallel
trivialization, \(T_aF\) simply has lattice \(F_{s+a}\) at \(s\).

This construction uses the real number \(a\), including its winding,
not just its image in \(S^1\). It requires no choice of a circle
origin, a lift of an individual phase, a metric, or a Hamiltonian
continuation map. The oriented period-one circle and the ambient
local system already specify the transport. Translating the choice
of origin does not change any condition imposed for all \(s\).

For local flat \(K\)-linear ambient maps define
\[
 I_a(F)=\{A:A(F)\subset T_aF\}.
 \tag{3}
\]
Over a base open set the condition is imposed on its entire product
with the circle. Thus (3) defines a sheaf of modules of ambient maps,
and its membership as a germ means membership on a whole sufficiently
small neighborhood.

## 2. Algebra and invariance under actual comparisons

The following identities follow directly from (1)--(3):
\[
 \begin{gathered}
 I_b\subset I_a\quad(b\ge a),\qquad
 I_aI_b\subset I_{a+b},\\
 I_{a+1}=tI_a,\qquad I_N=t^NI_0\quad(N\in\mathbf Z_{\ge0}).
 \tag{4}
 \end{gathered}
\]
Here \(I_0\) is the algebra of flat ambient maps preserving \(F\),
and \(I_a\) is a two-sided ideal of \(I_0\) when \(a\ge0\).

For multiplication, if \(B(F_s)\subset F_{s+b}\) and
\(A(F_u)\subset F_{u+a}\) for every \(u\), then
\(AB(F_s)\subset F_{s+a+b}\). Flat ambient maps commute with the
parallel transports in (2), so the same calculation is intrinsic.
The ideal assertion follows by taking one of the shifts equal to
zero. The integer identities follow from \(F_{s+1}=tF_s\).

Let \(g:F\to F'\) be an actual \(B\)-linear lattice-sheaf
isomorphism. Its localization is a morphism of local systems, hence
commutes with the circle parallel transport. Consequently
\[
 g(T_aF)=T_aF',\qquad
 gI_a(F)g^{-1}=I_a(F').
 \tag{5}
\]
No splitting into individual sheets is used here. In particular,
(5) applies to genuine comparisons of ramified Milnor lattice
models. A mere identification of microstalks would not suffice.

The kernel of the constant-ambient-map action on the actual finite
sheaf \(F/t^NF\) is exactly
\[
 \ker\bigl(I_0\longrightarrow\operatorname{End}(F/t^NF)\bigr)
       =I_N=t^NI_0.
 \tag{6}
\]
Indeed the action is zero exactly when \(A(F)\subset t^NF\).
This is an equality of sheaves of maps, not just a test on one fiber.

## 3. Exact threshold on split graphs

On an unramified chart write
\[
 F_s=\bigoplus_i t^{\lfloor s-h_i\rfloor+1}Be_i,
 \qquad h_i=\operatorname{Re}S_i.
 \tag{7}
\]
For a monomial \(t^mE_{ij}\), the condition \(A(F_s)\subset F_{s+a}\)
for every real \(s\) is
\[
 m+\lfloor s-h_j\rfloor
   \ge \lfloor s+a-h_i\rfloor\quad\text{for all }s.
 \tag{8}
\]
The maximum of the difference of the two floor functions is
\(\lceil a-h_i+h_j\rceil\). Hence (8) is equivalent to
\[
 m\ge\lceil a-h_i+h_j\rceil
 \quad\Longleftrightarrow\quad
 m+h_i-h_j\ge a.
 \tag{9}
\]
Equality is allowed, despite the strict convention
\(F_s=\{\nu>s\}\): a gain exactly \(a\) sends a vector of norm
strictly greater than \(s\) to one of norm strictly greater than
\(s+a\). There is no missing endpoint correction.

For a general constant matrix,
\[
 I_a=\{A:v_t(A_{ij})+h_i-h_j\ge a
             \text{ for every }i,j\}.
 \tag{10}
\]
For a germ of a map, the inequalities must hold throughout a
neighborhood. An inequality true only at its central point is not
the germ condition.

Fix finitely many shifts \(a\), a finite action cutoff, and a compact
unramified chart. Only finitely many integers can occur in the
threshold equations
\[
 h_i-h_j=a-q,\qquad q\in\mathbf Z.
 \tag{11}
\]
A finite compatible real analytic stratification of these loci and
their local incidence data makes the valuation conditions and
finite coefficient layers locally constant on each stratum.
At threshold strata one must retain the restriction data of the
actual map sheaves. These are constructible layers, not a single
flat local system across a threshold.

## 4. A finite central induction with a fixed positive step

Fix \(\epsilon>0\) and an integer finite-model precision \(N\).
In the actual acting matrix algebra \(R_N=I_0/I_N\), put
\[
 J_m=(I_{m\epsilon}+I_N)/I_N,\qquad G_m=1+J_m
 \quad(m\ge1).
 \tag{12}
\]
Then
\[
 J_aJ_b\subset J_{a+b},\qquad
 [G_a,G_b]\subset G_{a+b},\qquad
 G_m/G_{m+1}\simeq J_m/J_{m+1}.
 \tag{13}
\]
The last group is additive over \(k=\mathbf F_2\), and is central
relative to \(G_1\). Inverses exist by a finite geometric series.
If \(M\epsilon\ge N\), then \(J_M=0\), so this induction has only
finitely many levels.

Actual automorphisms of \(F\), and actual comparisons between local
models, preserve every \(I_a\) by (5). They can therefore be treated
as degree-zero transport, even when they contain primary factors
of arbitrarily small positive gain. Their action on
\(J_m/J_{m+1}\) need not be trivial and must be retained as the
coefficient transport in the repair lemma.

For a calibrated root transported along its fixed unramified pair
flow, suppose its original real action \(w\) is nondecreasing.
Formula (9) shows that membership in \(I_{m\epsilon}\) is preserved.
Once the root belongs to \(I_{(m+1)\epsilon}\), it stays discarded
in that layer. Thus this filtration avoids the transport failure
for powers of the positive-gain radical exhibited in
[the aligned-specialization note, §3](aligned_specialization_and_bianchi.md).

One can run a wall slightly beyond the next cutoff before
terminating it. A strict lower bound
\(w>(m+1)\epsilon\) on the whole compact terminal panel gives a
collar on which its class in \(J_m/J_{m+1}\) is zero. At the final
precision, a strict bound \(w>N\) gives identity on the actual
finite model by (6). Stopping at a pointwise equality would not
justify this collar assertion.

Intermediate quotients of \(R_N^\times\) need not themselves act
on an ordinary sheaf. The induction can be performed on the finite
matrix transition data. At its final level all cocycle defects lie
in \(I_N\), which acts as zero on \(F/t^NF\); ordinary sheaf descent
then applies to those actual finite models.

## 5. What small-tree localization supplies

There is a concrete uniform bound away from ramification. Let
\(D\subset X\) be the branch locus and \(K\subset X\setminus D\)
compact, with \(\delta=\operatorname{dist}(K,D)>0\).
Use the small-tree estimate from
[bounded_energy_scattering_lemma.md, §4](bounded_energy_scattering_lemma.md):
there are \(\eta,C,\alpha>0\) such that every finite positive
branch-leaf tree of mass \(A<\eta\) has diameter at most \(CA^\alpha\).

A tree rooted in \(K\) has a branch leaf in \(D\), so its diameter
is at least \(\delta\). It follows, for example, that no such tree
has mass below
\[
 \eta_K=\min\{\eta/2,\;(\delta/(2C))^{1/\alpha}\}.
 \tag{14}
\]
Its original-real action is \(\cos\theta\,A\). Thus all wall terms
known to come from these trees on \(K\) have the uniform lower bound
\[
 \epsilon_K=\cos\theta\,\eta_K>0.
 \tag{15}
\]
This uses the total tree action and is independent of the number
of vertices. If the branch locus is empty, there are no such
branch-leaf trees.

Close to \(D\), primary actions can approach zero and (15) cannot
hold. They can be incorporated in actual local Milnor models and
their genuine comparisons, which preserve the filtration by (5).
The one-input and bounded-multiple-input localization results show
that sufficiently small added-action pieces lie in such primitive
charts. They do not identify their operators with the chosen
cohomological model or prove compatibility between different charts.

In particular (15) applies to tree-labelled terms. It says nothing
about arbitrary small coefficients in a comparison map unless their
tree provenance, or another lower-bound argument, has been supplied.
Small one-input continuations can have arbitrarily small added mass;
they must be represented by the actual degree-zero local transport
if their own small gain is not to enter the positive-step induction.

## 6. Actual comparisons and the uniform approximate atlas

For a finite-precision construction, the needed starting data can
be stated without referring to individual small trees:

1. A finite collection of actual local Milnor lattice models
   \(F_i\subset E_i\), and genuine full lattice comparisons \(g_{ij}\)
   on their overlaps, are supplied. Their microlocal maps identify
   the given normalized rank-one local system.
2. After shrinking the atlas on the compact base, there is one
   uniform \(\epsilon>0\) for which their triple defects lie in
   \(1+I_\epsilon\) on the whole overlap neighborhoods.
   This follows from item 1 by the
   [microlocal-kernel theorem](microlocal_kernel_positive_gain.md);
   it is not a separate geometric hypothesis.
3. The remaining correction data admit the finite, proper,
   allowable flowouts and terminal collars required by the repair
   lemma. The source coefficients retain their complex action
   labels; for ray-supported unramified matrix data the labelled
   Bianchi condition follows from aligned specialization.

Given these data, (12)--(13) supply a finite central induction up
to each fixed \(N\), and (6) supplies the final ordinary sheaf
descent. Compatibility of the corrections with the real filtration
is intrinsic, including under the primary Milnor comparisons.

Here is the reason for item 2. As germs of actual maps of a minimal
Milnor model, the kernel of microlocalization is
\(\bigcup_{\epsilon>0}I_\epsilon\). Homogeneous matrix coefficients
of negative gain vanish; zero-gain cross-block coefficients vanish
by varying the base to reverse the central height ordering; the
zero-gain intrablock coefficient vanishes by the zero-stalk Sato
injection. The remaining gains have a positive minimum after
shrinking. Every normalized triple defect is in this kernel.
Compact overlap refinements give a common positive minimum for
the finite family of defects.

Thus no tree-provenance argument is needed for the real-gain
estimate once actual full normalized comparisons are supplied.
The existence of those comparisons, the complex action labels of
their remaining corrections, and the allowable relative boundary
data for item 3 remain separate requirements. The estimate alone
does not make the approximate cocycle exact.
