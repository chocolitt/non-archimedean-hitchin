# Recovering complex action labels from ray-supported matrix identities

September 2, 2026.

On the unramified locus, generic-angle uniqueness removes an extra
ambiguity in the source-cycle condition of the
[finite-order repair lemma](finite_order_central_wall_repair.md).
An ordinary matrix cancellation among visible roots on one positive
ray already cancels their complex action labels. The statement holds
for the concrete valuation filtrations and finite graph-lattice
reductions described below.

The labels here are complex periods. They are not homotopy classes
or classes in a group on which the period map has a kernel.

## 1. Strict injectivity on the aligned algebra

Put \(k=\mathbf F_2\) and
\[
 \Gamma=\operatorname{Per}_\lambda(H_1(Y;\mathbf Z))+\mathbf Z
 \subset\mathbf C,\qquad \operatorname{Re}\Gamma\subset\mathbf Z.
 \tag{1}
\]
Choose
\[
 \cos\theta>0,\qquad
 \Gamma\cap e^{i\theta}\mathbf R=\{0\}.
 \tag{2}
\]
Work near an unramified point \(x\), with calibrated holomorphic
primitives \(S_1,\ldots,S_r\). Write \(H_i=S_i(x)\) and
\(h_i=\operatorname{Re}H_i\). The root \(e^\gamma E_{ij}\) has action
\[
 Z_{\gamma ij}=\gamma+H_i-H_j.
 \tag{3}
\]
Let \(A_\theta(x)\) be the \(k\)-span of roots for which (3) lies in
\(e^{i\theta}\mathbf R_{>0}\).

For each ordered pair \((i,j)\), at most one \(\gamma\in\Gamma\)
occurs. Indeed, two choices differ by an element of
\(\Gamma\cap e^{i\theta}\mathbf R\). No diagonal root occurs, and
there is no directed cycle: its sum would be a nonzero period on
the forbidden line. Thus \(A_\theta(x)\) is a finite nilpotent
algebra, with \(A_\theta(x)^r=0\).

Use the real Novikov ring
\[
 R=k[\Gamma_0]((T)),\qquad
 \Gamma_0=\ker(\operatorname{Re}:\Gamma\to\mathbf Z),
 \tag{4}
\]
and its specialization
\[
 \operatorname{sp}(e^\gamma E_{ij})
       =t^{\operatorname{Re}\gamma}E_{ij}.
 \tag{5}
\]
The ring and specialization are described in
[the action-labelled factorization note](action_labelled_stokes_factorization.md).

**Strict injection.** Specialization is injective on \(A_\theta(x)\).
It remains injective on every induced subquotient defined by
entrywise valuation bounds.

For the second assertion, let \(d_{ij}\) be integer bounds and
let \(\mathcal F_R(d)\), respectively \(\mathcal F_K(d)\), be the
matrix subspaces with entry valuations at least \(d_{ij}\) over
\(R\), respectively \(K=k((t))\). Then
\[
 a\in A_\theta(x),\qquad
 \operatorname{sp}(a)\in\mathcal F_K(d)
 \quad\Longleftrightarrow\quad
 a\in\mathcal F_R(d).
 \tag{6}
\]
Every nonzero entry of \(a\) is a single monomial \(e^\gamma\),
so its specialization has exactly the same real valuation.
Different entries cannot cancel. This proves both assertions,
including the version for two nested bounds and their quotient.

The same argument applies to germs of actual collar maps. Fix the
finite labels aligned at \(x\), and retain their analytic action
germs; they need not remain aligned away from \(x\). There is still
at most one label per matrix entry. Consequently the labelled and
ordinary matrices satisfy the same valuation inequalities on every
whole neighborhood. Strictness therefore holds for germ submodules
defined by those inequalities as well. This is the version relevant
to sheaf-map identities; it must not be replaced by a test only on
the fiber at \(x\).

For example, the real-action filtration \(w_{\gamma ij}\ge a\),
where \(w_{\gamma ij}=\operatorname{Re}\gamma+h_i-h_j\), is given by
\[
 d_{ij}=\lceil a-h_i+h_j\rceil.
 \tag{7}
\]
Thus discarded higher-real-action terms cause precisely the same
quotient on both sides of (5). There is no additional kernel coming
from imaginary periods.

## 2. The exact kernel on a finite graph-lattice model

At \(x\), take the full periodic lattice
\[
 L_s=\bigoplus_i t^{q_i(s)}Be_i,\qquad
 q_i(s)=\lfloor s-h_i\rfloor+1,\qquad B=k[[t]].
 \tag{8}
\]
The root \(t^mE_{ij}\), in the adapted basis of \(L_s\), has exponent
\[
 m+q_j(s)-q_i(s).
 \tag{9}
\]
As \(s\) ranges through a whole period, the minimum of (9) is
\[
 m+\lfloor h_i-h_j\rfloor.
 \tag{10}
\]
Indeed \(\lfloor u+d\rfloor-\lfloor u\rfloor\) has minimum
\(\lfloor d\rfloor\).

Consequently an allowed root acts trivially on every
\(L_s/t^NL_s\) if and only if
\[
 m+\lfloor h_i-h_j\rfloor\ge N
 \quad\Longleftrightarrow\quad
 m+h_i-h_j\ge N.
 \tag{11}
\]
For a sum of roots, this test is entrywise. Since a sheaf map is zero
exactly when all its stalk maps are zero, (11) is also the kernel
of the constant-matrix action on the whole periodic sheaf.

Thus, on the aligned algebra, the kernel of specialization followed
by this finite-model action consists exactly of the roots with real
action at least \(N\). Every remaining aligned coefficient is detected.
Testing only one chosen height \(s\), or only microstalks, would not
give this conclusion.

Let \(\mathcal O_K\) be the matrix order preserving all \(L_s\).
Its entries are
\[
 (\mathcal O_K)_{ij}
   =t^{o_{ij}}B,\qquad o_{ij}=\lceil h_j-h_i\rceil.
 \tag{12}
\]
The action kernel on the whole finite model is exactly
\(t^N\mathcal O_K\). Define \(\mathcal O_R\) by the same entry
bounds with \(T\) and \(k[\Gamma_0][[T]]\). Formula (6) is therefore
strict also for the finite quotient by this kernel.

These statements concern the actual constant-matrix action on the
full finite graph-lattice model. They do not apply to an arbitrary
further quotient that kills additional visible matrix directions.

## 3. Powers of the positive-gain radical

The positive-gain ideal \(\mathcal J_K\subset\mathcal O_K\) has entries
\[
 (\mathcal J_K)_{ij}=t^{j_{ij}}B,\qquad
 j_{ij}=\lfloor h_j-h_i\rfloor+1.
 \tag{13}
\]
Use the same entry bounds to define \(\mathcal J_R\). These are
two-sided ideals in their respective orders.

For \(a\ge1\), matrix multiplication gives
\[
 (\mathcal J_K^a)_{ij}=t^{d^{(a)}_{ij}}B,\qquad
 d^{(a)}_{ij}
   =\min_{\substack{i=i_0,\ i_a=j\\i_1,\ldots,i_{a-1}}}
      \sum_{\nu=0}^{a-1}j_{i_\nu i_{\nu+1}}.
 \tag{14}
\]
The identical formula holds over \(R\). A product along a path
generates its valuation ideal; the sum of these ideals is the ideal
with the smallest exponent. Their membership therefore depends only
on the real exponent, not on an imaginary-period label.

For a fixed finite model, set
\[
 \mathcal F_R^a=\mathcal J_R^a+T^N\mathcal O_R,\qquad
 \mathcal F_K^a=\mathcal J_K^a+t^N\mathcal O_K.
 \tag{15}
\]
These again have entrywise bounds, namely
\(\min(d^{(a)}_{ij},N+o_{ij})\). Hence
\[
 \frac{A_\theta(x)\cap\mathcal F_R^a}
      {A_\theta(x)\cap\mathcal F_R^{a+1}}
 \ \lhook\joinrel\longrightarrow\
 \frac{\mathcal F_K^a}{\mathcal F_K^{a+1}}.
 \tag{16}
\]
This covers the successive central layers used to correct a finite
matrix presentation: \([\mathcal J^a,\mathcal J^b]\subset
\mathcal J^{a+b}\), and the group layers have the corresponding
additive matrix layers. Again, only the specified higher-order or
finite-model kernel is discarded.

There is a separate issue concerning transport along a wall.
Increasing real action preserves the cutoff ideals in (7) and (11).
It need not preserve an individual \(\mathcal J^a\)-level as the
other sheet phases move.

For example, with three phases in one unit interval, set
\[
 h_j=0,\qquad h_i=0.4+0.1s,\qquad h_k=0.2+0.6s
 \quad(0\le s\le1).
 \tag{17}
\]
Initially \(E_{ij}=E_{ik}E_{kj}\) belongs to \(\mathcal J^2\).
After \(h_k\) passes \(h_i\), no intermediate phase lies between
\(h_j\) and \(h_i\), and (14) shows that \(E_{ij}\notin\mathcal J^2\).
Its real action \(h_i-h_j\) has increased throughout.
Thus (16) proves pointwise filtered injectivity; a
\(\mathcal J\)-filtered flowout must still preserve the required
layers, as stipulated in the repair lemma.
This example can occur along an actual pair-gradient trajectory:
on a complex coordinate \(z\), take
\(S_j=0\), \(S_i=e^{i\theta}(0.4+0.1z)/\cos\theta\), and
\(S_k=e^{i\theta}(0.2+0.6z)/\cos\theta\).
The real axis is a positive \(ij\)-trajectory and has precisely
the real phases (17).

## 4. Ordinary Bianchi identities determine the labelled source cycle

Consider a codimension-three defect face in an unramified chart.
Assume all incident factors retained at the working precision,
including the factors used to transport the face holonomies to a
common frame, are supported on the same positive \(\theta\)-ray at
the point under consideration. Higher-order terms outside that
precision can be discarded using one of the strict filtrations above.

Products and inverses of the retained aligned factors remain in
\(1+A_\theta(x)\). Indeed actions add under matrix multiplication,
and the inverse is a finite nilpotent series. Specialization is an
injective group homomorphism on this group as well as a strict
filtered injection on its algebra.

It follows that the ordinary matrix Bianchi identity lifts uniquely
to the complex-action-labelled algebra. At the associated layer,
write its transported source coefficients as \(c_\sigma\). Then
\[
 \sum_{\sigma\supset\rho}
       \operatorname{tr}_{\sigma\rho}(c_\sigma)=0
 \tag{18}
\]
already in the action-labelled layer, not merely after
specialization. Equivalently, for each surviving ordered matrix
entry, the coefficient sum is zero and all its terms have the same
\(\gamma\). No identification of distinct imaginary periods is
needed. Labels killed by the stated higher-order or cutoff ideal
are absent from this layer on both sides.

Use common calibrated primitives on a neighborhood of the face.
Equality of \((\gamma,i,j)\) at the point identifies the entire
analytic action germs
\[
 \gamma+S_i-S_j.
 \tag{19}
\]
Thus the cancelling source faces have the same carrier germ. If
the outgoing rule is the fixed pair-gradient rule for a fixed
background metric, they have the same flow germ as well. In
particular, a separate hypothesis of cancellation before forgetting
*complex action labels* is unnecessary for such ray-supported
matrix data. The usual source-cycle condition in the working
filtered layer follows from ordinary Bianchi.

This statement is compatible with degree-zero sheet permutations
and changes of calibration. If
\[
 e_i'=e^{\delta_i}e_i,\qquad
 H_i'=H_i+\delta_i,\qquad
 \gamma'=\gamma-\delta_i+\delta_j,
 \tag{20}
\]
then (3) is invariant. All entry bounds change by the same integer
\(-\operatorname{Re}\delta_i+\operatorname{Re}\delta_j\), so (6),
(11), and (16) are unchanged. A sheet permutation merely reindexes
the entries. These are precisely the corresponding local-coefficient
identifications in (18).

Two limitations remain relevant to using (18).

* A pointwise root killed at the threshold need not be identity on a
  neighborhood: its real action can drop below that threshold nearby.
  A terminal collar still requires a uniform bound, as in the repair
  lemma. One may refine into strata of constant visibility for the
  coefficient calculation; this does not turn pointwise vanishing
  into a collar identity.
* Bianchi gives a cycle in the selected associated layer.
  Transport of discarded terms must respect that layer. Real-action
  cutoff transport has this property when the action increases;
  arbitrary changing \(\mathcal J\)-power filtrations need the
  separate check illustrated by (17).

The argument intentionally does not recover homotopy labels.
Distinct homology classes with the same complex period have the
same element of \(\Gamma\). They can cancel in (18). Using the full
homology group algebra instead would destroy the claimed injection
whenever the period map has a kernel. Their complex actions,
carrier germs, and prescribed pair-gradient flows are nevertheless
identical, which is exactly the information used here.

## 5. The block version and the limit at ramification

There is an immediate algebraic block version. Suppose a source
block \(V_b\) and a target block \(V_a\) have one common action
\[
 Z_{\gamma ab}=\gamma+H_a-H_b
 \tag{21}
\]
for their entire \(\operatorname{Hom}_k(V_b,V_a)\)-block. Generic
\(\theta\) gives at most one aligned \(\gamma\) per ordered block
pair. Specialization on that block is
\[
 e^\gamma M\longmapsto t^{\operatorname{Re}\gamma}M,
 \qquad M\in\operatorname{Hom}_k(V_b,V_a),
 \tag{22}
\]
which is injective. Valuation bounds constant on each Hom block
give the same strict quotient statements. Degree-zero changes
\(S_a,S_b\) send \(M\) to \(S_a^{-1}MS_b\), preserving (21).

If (21) is a common action *germ* on a neighborhood, the carrier
and flow conclusion follows there too. If the critical values
only coincide at the center of a ramified Milnor block, this proves
only the fiberwise algebraic statement. Distinct critical-value
branches can have different unfolding carrier germs. Extending
the source-cycle/flow comparison across that ramification still
requires the actual Milnor-block comparisons; equality of the
central critical values alone does not supply them.
