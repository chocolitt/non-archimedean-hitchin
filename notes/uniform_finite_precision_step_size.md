# A uniform precision step below a fixed action cutoff

September 2, 2026.

There is no Zeno problem for a fixed-ancestor construction whose
coefficients retain bounded positive histories from finitely many initial
sources. The relevant uniform gap is obtained **after** proving label
finiteness, by keeping every sufficiently small primary conversion inside
one complete Milnor block. New projector and side gauges already have the
fixed lower gain of the initial precision.

The history condition is substantial. Compactness of the support of each
successive primitive separately does not imply it. In particular, the
present long-strip acyclicity theorem does not yet specify a causal choice
of every branch primitive. Sections 5--6 isolate that issue from the
uniform-gap argument.

The subsequent
[mixed-transport estimate](mixed_branch_transport_label_compactness.md)
supplies a weaker sufficient replacement: fixed-profile branch transfers
of absolute action cost \(O(h)\), summably small direct collar certificates,
and a telescoping bound for their successive positive-word joins. Its
Section 1 also explains the fixed calibration alphabet for later long
tube restrictions; no causal choice of a branch cochain primitive is
required for that bound. Section 8 below applies the prescribed full
update to give the current finite-step conclusion.

## 1. Fix the inputs before choosing the step size

Fix an initial precision \(a_0>0\), a target \(N>a_0\), and one
larger action ceiling \(M>N\). Choose the angle with \(\cos\theta>0\)
and the existing exclusions of nonzero genuine periods, shifted critical
values, and values over singular branch points. Retain:

* the finite actual ancestor Milnor atlas, its compact inner charts, and
  its genuine primitive calibrations;
* the finite initial nonzero source expressions, each of real gain at
  least \(a_0\), on a compact set in their genuine action covers;
* the actual primary Picard--Lefschetz conversions of those ancestors;
* the whole endpoint Milnor blocks and their actual restriction and
  refinement maps.

Later spatial refinements restrict this data. They do not insert arbitrary
new generating families, new winding choices, or independent imaginary
decorations of ordinary matrices.

Preselected actual smooth-stratum tube families may be restricted to new
long inverse-action strips. The fixed datum in that case includes those
finitely many families and their finite source-primitive calibration
alphabet, as specified in Section 1 of the mixed-transport note. A strip
adds only its charged central continuation; it need not have been a member
of the initial spatial cover. After the allowed-mode set is compact,
finitely many restrictions of these same families suffice to fix all
comparison gaps for the target precision.

A **positive history expression** is a finite rooted expression with the
following operations. A linear segment follows one of the stipulated
positive continuation fields. A primary conversion changes one endpoint
by an actual positive primary factor. A binary join composes matching
endpoints; its action is the sum of the incoming actions. Initial source
expressions are its leaves. Pure changes of primitive frame are coordinate
changes of the same expression. Arbitrarily small internal block changes
are retained as whole-block transport, or resolved into the actual primary
changes for purposes of the estimate below.

Assume every homogeneous coefficient under consideration has such an
expression with real output action at most \(M\), including the needed
prefixes and face terms. Thus
\[
 g_{\rm out}=\sum_{\nu=1}^{q}g_\nu+
               \cos\theta\,A_{\rm added},
 \qquad g_\nu\ge a_0,\quad A_{\rm added}\ge0.
 \tag{1}
\]
Here \(A_{\rm added}\) includes the actions of all flow segments and
primary switches, summed over the entire expression. In particular
\[
 q\le \lfloor M/a_0\rfloor,
 \qquad A_{\rm added}\le M/\cos\theta.
 \tag{2}
\]
Repeated occurrences of one initial coefficient count repeatedly in
\(q\). Inverses of positive unipotent words are expanded only to the
given cutoff; their nonconstant terms are treated in the same way.

## 2. Combined trees have finitely many labels before any primary gap

The small-switch lemma in
[the primary-gap note](unramified_compact_primary_conversion_gap.md),
Section 7, is local at an arbitrary ramification point. In one of a fixed
finite collection of primitive charts, every sufficiently small nonzero
primary switch changes an endpoint inside the same central source ball.
Its complex action is exactly the difference of the normalized local
primitives; it has no additional constant period.

This statement uses critical-ball excision. If the two limiting source
points are distinct and their complex values coincide, their local value
objects split by actual excision and the purported small conversion is
zero. A nonzero constant central action has a positive lower modulus in
the retained finite presentation. No lower bound is asserted for genuine
internal Airy conversions.

For a one-input string, the proof in
[the switched-history note](finite_switched_history_compactness.md),
Sections 3--4, now applies without a bound on its switch count. Choose the
small mass threshold \(\eta>0\) from the fixed finite atlas. Mark switches
of mass at least \(\eta\), and cut the remaining strings into pieces of
mass below \(2\eta\). Each small piece stays in one normalized primitive
chart and introduces no new primitive constant. The number of pieces and
marked switches is at most
\[
                         C_0+C_1 A_{\rm string}.
 \tag{3}
\]
The constants depend on the fixed atlas, not on the later precision
partition or on a primary-conversion gap on a future trace.

For completeness, the combination with multiple initial inputs is
elementary. Remove the vertices where two input-bearing subexpressions
join. A tree with \(q\) initial inputs has at most \(q-1\) such vertices
and at most \(2q-1\) remaining one-input strings. Apply (3) on every
string. At a join the two primitive constants add, with the prescribed
finite chart recut if necessary. Consequently the output constant is a
sum of initial constants and at most
\[
                           C(q+A_{\rm added})
 \tag{4}
\]
letters in one fixed finite primitive-transition alphabet. The same bound
applies to every prefix or rooted subexpression. It is independent of the
number of small internal primary switches.

This proves a finite set of **genuine complex labels** for all expressions
in (1). It does not assert finiteness of individual trajectories, or of
arbitrarily decorated universal homotopy classes. The multiple-input
cutting argument is also recorded in
[the pseudogradient note](pseudogradient_refinement_geometry.md), Section 6.

The order is important: (3)--(4) precede the choice of the compact trace
gap below. Counting switches by a trace gap that has not yet been chosen
would be circular.

## 3. One compact allowed-mode set and one block gap

Use the finite label set from Section 2 on closed inner charts of the
resolved finite cover. Take the union of their compact lifted closures
and impose
\[
      \eta\mathcal Z=0,\qquad
                     a_0\le\operatorname{Re}\mathcal Z\le M.
 \tag{5}
\]
This gives one compact allowed-mode set \(\mathcal K_M\) containing all
the relevant positive histories and their limits. As in
[the switched-history note](finite_switched_history_compactness.md),
Section 5, the chosen generic angle excludes the active critical loci and
the fibers over the finitely many singular points of the reduced branch
curve. The argument takes a compact closure only after the finite label
list is obtained; no discreteness of the full period group is used.

Cover \(\mathcal K_M\) by finitely many retained complete endpoint-block
charts. At each center, sufficiently small primary switches stay inside
one of its source Milnor blocks, by Section 2. Absorb these changes in the
actual block cohomology, rather than treating them as small perturbative
frame changes. Every remaining primary conversion has a positive central
action bound. Choose compact smaller charts and actual collar
neighborhoods on which half that bound still holds. Taking a finite
minimum gives
\[
                \delta_{\rm prim,M}>0.
 \tag{6}
\]
Thus every conversion that has not been absorbed into an actual block
comparison belongs to \(1+I_{\delta_{\rm prim,M}}\) on its retained
collar. Complete simultaneous packets obey the same bound because their
nonconstant terms are products of the positive factors.

For a compact unramified part this is the compact primary-gap theorem.
On a compact smooth branch stratum it is the grouped conversion-gap
lemma in
[the branch-block note](smooth_branch_curve_block_contraction.md),
Section 3, extended to a fixed thin tube by continuity. The finite
cover above is an equivalent formulation using the local small-switch
lemma. Arbitrary ramification multiplicity is allowed inside a whole
block. Singular branch points have been excluded from (5), rather than
handled by pretending that one smooth-stratum block partition continues
through them.

Finite labels alone would not prove (6). The Airy conversion has one
fixed label, coefficient one, and gain tending to zero at the branch.
Its exclusion from the perturbative list is essential.

## 4. The numerical step size can now be fixed once

Let \(\epsilon_0>0\) be the uniform positive discrepancy bound of the
fixed initial ancestor comparisons. Every subsequently inserted
projector gauge, strict-side gauge, and relation gauge has gain at least
its birth precision, and hence at least \(a_0\). Finite products and
inverses retain this lower bound. Matched primitive recuts and genuine
cap-compatible block comparisons preserve the gain filtration exactly.

For an actual positive gauge \(P=1+R\), \(R\in I_e\), and
\(T\in I_a\),
\[
             \operatorname{Ad}_P(T)-T\in I_{a+e}.
 \tag{7}
\]
Therefore fix, for example,
\[
 h_M=\tfrac14\min\{a_0,\epsilon_0,\delta_{\rm prim,M}\}.
 \tag{8}
\]
At every later stage \(a\ge a_0\), use
\[
                        b=\min\{a+h_M,N\}.
 \tag{9}
\]
Then \(b\le2a\), and every non-cap-compatible frame change covered
above acts trivially on \(I_a/I_b\). At most
\[
                     \left\lceil\frac{N-a_0}{h_M}\right\rceil
 \tag{10}
\]
steps reach \(N\). No new minimum is taken after an adaptive spatial
refinement: one restricts the previously chosen actual neighborhoods.

The spare gain of an individual representative may tend to zero as
representatives vary. That affects how small its spatial collar must be;
it does not change its membership in \(I_a\), or the uniform lower
bound \(a_0\) used in (7). This numerical argument does not require a
uniform spare margin above every successive lower threshold. Likewise,
integer endpoint stalks are retained by the actual angular sequence;
they do not require shortening (9).

## 5. Off-ray gauges and action buffers

There is a useful bandwise check on the proposed history input. On a
physical panel suppose
\[
             g=(1+u_+)h_+=(1+u_-)h_-,\qquad u_\pm\in I_a.
\]
Put \(R=h_+h_-^{-1}-1\). Then
\[
                  R\in I_a,\qquad
                  u_--u_+\equiv R\pmod {I_{2a}}.
 \tag{11}
\]
The packet defect is thus the current-order physical mismatch. By (7),
conjugating this **collected order-\(a\) mismatch** by any prior gauge
in \(1+I_{a_0}\) changes nothing in a band of width less than \(a_0\).
One must not apply this argument separately to individual lower-order
factors before their cancellation has been established.

This excludes independent off-ray side gauges as source leaves at the
current acting order, provided the matched current physical words are
retained. It is a bandwise statement. For example, an intrinsic new root
\(1+t^nE_{23}\), expressed in a previously changed frame
\(1+t^pE_{12}\), acquires an additional \(t^{n+p}E_{13}\) term.
Exact purity in the current frame requires the corresponding transported
projector construction; it is stronger than ignoring this extra term in
the present thin band.

For a causal forward contraction the action buffer does not accumulate
once per precision step. Choose one final ceiling \(M\). A point on a
forward prism records the prefix ending at that point. The portion past
the current upper endpoint is zero in the current packet band; a retained
higher-order tail is still the same forward history, and only prefixes
below \(M\) are relevant below that ceiling. It is not a new excursion
that first travels past the endpoint and then returns.

The exterior contraction has precisely this support property: it appends
a forward root segment, while cutoff and face restrictions append no
path. For the branch part,
[the long-strip theorem](long_branch_strip_packet_contraction.md)
currently proves an actual relative acyclicity statement on one supplied
labelled strip. It does not by itself show that an arbitrary chosen
cochain primitive has the same causal support property. That conclusion
must be supplied by the chosen cochain contraction, not inferred solely
from vanishing relative cohomology.

## 6. A weaker quantitative replacement for positive provenance

Exact forward support is sufficient, but not logically necessary. Here
is a useful finite-step estimate for a proposed weaker transfer rule.

Assign to a retained generator its birth gain \(e\ge a_0\) and a
nonnegative geometric complexity \(L\). The complexity must control
the genuine label transport by an already valid finite-alphabet theorem;
merely counting the number of matrices written down is insufficient.
Suppose input generators satisfy \(L\le Ke\). At a stage \((a,b]\),
assume each output term is obtained from input generators of birth gains
\(e_j\) with
\[
                    \sum_j e_j\le b
\]
and the transfer adds complexity at most \(C(b-a)\), with one constant
\(C\) fixed independently of the stage and its spatial refinements.
The output is retained as a generator of birth gain \(a\). Then
\[
 K_{\rm new}\le K\frac ba+C\frac{b-a}{a},\qquad
 K_{\rm new}+C\le(K+C)\frac ba.
 \tag{12}
\]
For consecutive bands the product of the factors \(b/a\) telescopes.
Below \(N\),
\[
                       K+C\le(K_0+C)\frac N{a_0}.
 \tag{13}
\]
Thus bounded backward collar transfers of total size proportional to the
band width can also give a stage-independent complexity and label bound.
One need not insist on the sharper leaf count (2) in this version.

This criterion requires a bound for the **complete** transfer, including
all entry, cutoff, relation, and transverse-face operations. A separate
fixed-size collar allowance at every precision step is not such a bound.
Nor may the constant \(C\) be obtained only after selecting the very
compact reachable set whose existence the estimate is intended to prove.

Consequently the remaining issue is precise. The uniform-gap and finite
precision conclusions (6)--(10) are proved for bounded inherited
histories. To apply them to the full proposed construction, one must
verify either causal inherited support for the actual branch primitive,
or a uniform bounded-transfer rule such as (12) with a valid label
complexity. Stagewise finite strip supports and stagewise positive gaps
alone do not yet prove that interface.

## 7. Branch action length controls labels even without positivity

There is a useful independent input to the second alternative. Let \(C\)
be the compact normalization of one of the finite branch-pair curves,
with its two actual maps \(s,t:C\to Y\). The differential
\[
                            \omega=t^*\lambda-s^*\lambda
\]
is a holomorphic one-form on the compact curve. On a connected component
where it is nonzero it has finitely many zeros. Its length element
\(|\omega|\) gives a genuine compact length metric inducing the topology
of \(C\). Indeed, near a zero of order \(m\), its primitive is a local
coordinate to order \(m+1\), and the metric is the Euclidean cone metric
of angle \(2\pi(m+1)\). In particular the zero is not a zero-distance
shortcut between different points.

Choose a finite good cover of \(C\) by discs on which both endpoint
primitives are calibrated, with a Lebesgue number \(\ell>0\) for this
metric. Every path of total flat length at most \(L\) can be cut into
at most \(1+2L/\ell\) pieces lying in these discs. Replacement by fixed
reference paths records a word of this bounded length in a finite
transition alphabet. Consequently there are only finitely many genuine
complex period labels at bounded total \(|\omega|\)-length, with no
assumption that the path is positive or has no reversals.

Bad branch points and zeros of \(\omega\) can be filled in for this
counting argument. The form extends holomorphically across them, so a
peripheral loop has zero complex period. This statement concerns complex
labels, not arbitrary homotopy labels on the punctured curve. A component
with \(\omega\equiv0\) has constant action; the angle assumption excludes
its nonzero positive aligned copies from the active packet problem.

For one supplied inverse-action strip, a geometric transfer of length
\(O(b-a)\) would therefore suffice for its label bookkeeping even if
the chosen cochain primitive is not causal. There is a particularly
useful way to avoid shrinking the outer branch tube in proportion to
\(b-a\). In the proper whole-block representative the finite map
\[
                              (\mathcal Z,n)
\]
uses actual complex action and the normal coordinate. When its
\(\zeta\)-derivative is a unit, an incoming constituent can be continued
along \((\mathcal Z,(1-s)n)\). This normal path has constant complex
action and ends at the central point with \(\zeta=\mathcal Z\).
For two active points of one band on the same selected inverse strip,
their central endpoints are joined by an arc of flat length at most
\((b-a)/\cos\theta\). Their normal paths remain in the specified whole
source blocks and contribute zero action and no new complex period.

This geometric observation does not choose a cochain primitive. It
allows any linear primitive supported in that same labelled strip to be
given such a bounded geometric ancestry, provided the operator is zero
on a strip with zero input and the actual coefficient transport uses
those same primitive identifications. The proper representative and
the retention of the selected inverse strip are essential: arbitrary
free motion in a kernel of a complex one-form elsewhere is not covered
by this assertion.

For a construction alternating exterior paths and such branch transfers,
the remaining bookkeeping is to bound the **total** transport complexity
of the combined expression, not only each branch segment separately.
Equation (12) is one way to make that requirement independent of the
number of precision steps. The flat metric argument supplies its
branch-label estimate without a lower bound on \(|\omega|\) near the
filled zeros.

## 8. Application to the prescribed update and a nonintegral grid

The interface isolated in Sections 5--6 is now furnished by two actual
constructions. The
[mixed-transport theorem](mixed_branch_transport_label_compactness.md)
gives one finite calibration alphabet and a stage-independent bound
for successive exterior and branch transfers. The
[prescribed full update](full_update_lifts_and_label_provenance.md)
supplies its word invariant from the retained current cohomological
diagram. The following is the resulting finite-precision conclusion.

Start with the given actual finite Stokes presentation at any
nonintegral precision \(a_0>0\) below its initial positive gain bound.
Choose it below the terminal precision below as well.
The hypotheses on the current diagram are the actual labelled
relative source and face maps used by the exterior and complete
branch-strip contractions. Fix an integer \(n\) and put
\[
                         T=n+\tfrac12.
 \tag{14}
\]
Fix once an auxiliary ACTUAL wall precision \(H>T\), and a larger
positive action ceiling \(M>H\) for its retained working expressions
and the geometric buffers. The central computational cutoff is
chosen separately so that its discarded tails lie in actual \(I_H\)
on the retained collars. Wall identities are maintained through
\(I_H\), while the spatial cocycle is improved toward \(I_T\).

Here are the checks on the algebraic input. The full-update formula
\[
 1+R'_{ij}=(1-\widetilde b_{ij})(1+R_{ij})
             (1+\operatorname{Ad}_{h_{ij}}L_j)(1+L_i)^{-1}
 \tag{15}
\]
uses the specified common-bin lift of \(\beta-d\lambda\).
It makes no arbitrary choice of a higher formal coefficient. An old
higher linear residual keeps its expression and certificate; a
nonlinear term keeps all its positive atomic factors and their birth
weights. Actual reverse-edge inverses and the current nonlinear
angular factorization use the same expressions. Thus the physical
wall mismatch at the next stage has the required provenance through
the fixed \(I_H\).

Auxiliary branch tubes do not change the original atlas being glued.
Their outputs are returned as \(a_tMa_s^{-1}\) using the prescribed
finite central end maps. Strict central gain makes this an actual
\(I_a\)-map in the original adapted chains after shrinking its
representative star. This operation adds only its direct local
certificate. It does not replace the return map by an arbitrary
full-period tube comparison with an unspecified
\(I_{\varepsilon_T}\)-tail. Later long strips restrict the
preselected tube families of Section 1; their genuine continuation
is already charged by the mixed theorem.

Native positive primary conversions are charged too. A contributing
acting word has
\[
                  \sum e_\nu+\sum p_\mu\le b,
       \qquad K\sum e_\nu+C_0\sum p_\mu\le Kb
       \quad(K\ge C_0).
 \tag{16}
\]
They are not fictitious birth-\(a_0\) leaves. Internal block
refinements have their exact local certificates. New representative
and relation collars have a per-output error \(\varepsilon_j\),
with \(\sum_j\varepsilon_j<\infty\), independently of the number
of cells. A complete exterior/branch transfer adds at most
\(C_1(b-a)+\varepsilon_j\).

Consequently the complexity-per-birth bound satisfies
\[
 \frac{K_{j+1}+C_1}{a_{j+1}}
 \le \frac{K_j+C_1}{a_j}
           +\frac{\varepsilon_j}{a_ja_{j+1}},
                      \qquad a_{j+1}=b_j.
 \tag{17}
\]
Its bound below the fixed ceiling \(M\) is independent of the
number of stages. This bounds the fully expanded ancestry, including
the retained higher wall expressions, rather than only the length
of one current product. The mixed theorem therefore gives finitely
many genuine labels BEFORE taking the compact allowed-mode closure.

That closure avoids the forbidden critical and singular-branch
fibers. The fixed profiles have positive minima on its relevant
branch arcs. Its finite whole-block cover supplies a uniform
noninternal primary gap, together with the finite auxiliary
comparison gaps. All new positive changes have gain at least
\(a_0\). Thus choose one number \(\delta_M>0\) smaller than
these bounds. No later collar refinement changes this number; a
small individual strict margin changes only that representative's
spatial radius.

Choose a constant step
\[
 0<h<\min(a_0,\delta_M),\qquad
 h\notin\{(m-a_0)/j:m\in\mathbf Z,\ j\in\mathbf Z_{>0}\}.
 \tag{18}
\]
Use \(a_0,a_0+h,a_0+2h,\ldots\), with the last step shortened to
\(T\). Every endpoint is nonintegral; every band has
\(b<2a\) and width less than the common comparison gap. There are
at most \(\lceil(T-a_0)/h\rceil\) bands. The current cohomological
contraction and prescribed update apply successively on finite
refinements, preserving their actual face and wall expressions.

In a same-source period copy active in one of these bands, its
integer real action satisfies \(a<m<b\). Its one-sided angular
lift is the supplied whole-block constant map after shrinking; no
exact integer-endpoint lifting assertion is required. At the end,
periodicity gives
\[
                   I_T\subset I_n,
                         \qquad I_nF\subset t^nF.
 \tag{19}
\]
The actual original-atlas comparisons therefore give a strict
ordinary cocycle on the local \(F_i/t^nF_i\).

This proves finite progress to every specified ordinary quotient for
the retained actual current diagrams. The uniform-step and inherited
label requirements are now consequences of the stated transfer and
full-update prescriptions, rather than additional assumptions about
an unspecified primitive or formal lift. A compatible continuation
may start from the preceding nonintegral terminal precision and retain
its existing expressions; no reset of the current reference is needed.
