# A label bound for successive exterior and branch corrections

September 2, 2026.

The branch primitive need not be a positive flow tree. Its fixed-radius
constant-action collapse supplies a different sufficient estimate: a
same-pair transfer through a band of width \(h\) costs at most
\(h/\cos\theta\) in the flat action metric on the central curve.
Representative collars can be assigned a summable error. These estimates
give a bound for all successive expressions below a fixed precision,
independent of the number of intermediate bands.

Two restrictions matter. A free normal path must lie in a fiber of the
specified action-preserving collapse, with its actual primitive
identification. A newly extended representative must retain a direct
source-ball origin certificate; arbitrarily repeated, independently
chosen recuts are not free operations.

This note proves the geometric and numerical bound under the actual
positive-generator word invariant. It does not prove that invariant for
an arbitrary choice of nonlinear current frames.

## 1. Fix the collapse neighborhoods before the precision partition

Use the compact normalization \(C\) of each of the finitely many
branch-pair curves, and its endpoint maps \(s,t:C\to Y\). Put
\[
                         \omega=t^*\lambda-s^*\lambda.
 \tag{1}
\]
This is a holomorphic one-form on the compact curve. A nonzero component
has finitely many zeros. Let \(\Sigma\) include these zeros for all pairs,
the points over singular branch points, and the changes of the central
block partition. There are finitely many such points. Components on which
\(\omega\equiv0\) have no positive aligned central packet at the chosen
generic angle.

On the regular part of a central pair curve write \(f_C\) for a local
primitive of (1), and \(F\) for the corresponding primitive on the finite
whole pair space. There is a unique germ
\[
                       \rho=f_C^{-1}\circ F
 \tag{2}
\]
restricting to the identity on the central curve. Its local additive
calibrations cancel in (2), including a change of genuine connector.
Consequently these germs agree on overlaps after shrinking and define an
action-preserving retraction on a neighborhood of the regular central
curve. The finite pair space need not be smooth.

Choose a positive variable normal-radius profile on \(C\setminus\Sigma\).
Shrink it once so that a closed fiber of \(\rho\) is contained in one
saturated source calibration chart. Its two endpoint images lie in the
specified contractible source balls. Near \(\Sigma\) the radius may tend
to zero. This choice depends on the fixed geometric and primitive atlas,
not on a later precision width or a connector translate.

Every compact inverse-action strip avoids \(\Sigma\) and admits a
positive minimum of this profile. The proper representative in
[the fixed-radius collapse lemma](compact_current_packet_contraction.md),
Section 8, can therefore be restricted to it. The strip and its outer
normal radius are still chosen before the current \(h\). In particular,
this procedure does not impose the erroneous condition that the outer
Airy cutoff radius be \(O(h)\).

A **permitted free normal move** is a path supplied by this restricted
proper representative in one fiber of the same \(\rho\), with its
prescribed endpoint primitive identification. It has zero complex action.
Repeated moves in that fiber introduce no complex period. The definition
does not include arbitrary motion in the kernel foliation of a global
one-form.

### The alphabet is fixed even when a later strip is long

Preselect the actual smooth-stratum tube of
[the tube construction](stein_smooth_branch_milnor_tube.md), with its
finite étale descent, once for every smooth branch component. Use the
compact-component version when appropriate. These are finitely many
fixed parametric generating families on finite covers, not a new choice
of generating family at each precision stage. Fix their variable-radius
restrictions and the profiles above at the same time.

Independently choose a finite primitive cover of compact \(Y\), refined
into finitely many connected calibration cells, and the induced finite
cover of the compact branch-pair normalizations. On a regular cell the
two endpoint primitives are restrictions of the specified source
primitives. Near a missing branch point use the whole source-ball
vertex regions of Section 3. Their primitives remain single-valued
even when the resolved exceptional fiber is not contained in one
coordinate ball. Differences of the fixed primitives on a connected
overlap are constants. These finitely many constants, the finite
initial labels, and the prescribed circle-period recut give the
primitive-transition alphabet used below.

A later long inverse-action strip is a pullback and restriction of the
preselected tube family along its actual central continuation arc.
Its relative cochains, endpoint coefficient identifications, and finite
deck comparisons come from that same family. Cutting this arc among
the fixed calibration cells expresses its continuation by the letters
just specified. Its nonlocal action is already charged as branch-arc
length; a strip is not assigned an independent primitive constant.
Changing its inverse-coordinate origin translates the same calibrated
action function and likewise introduces no new letter. Arbitrarily
many restrictions inside one calibration cell retain its direct
identification rather than concatenate fresh recuts.

The local Milnor coefficient spaces have fixed finite ranks and are
over \(k=\mathbb F_2\). Each cohomological restriction or continuation
map retains the specified endpoint local-coefficient transport.
These maps and the finite root-torsor changes can change a coefficient
or its block basis but do not supply independent action labels. A
solution chosen in one genuine pair/label summand stays in that
summand. All nontrivial endpoint continuation is retained in the
arc just counted. No extension of the tube value object across a
singular branch point is used for this assertion.

Thus the fixed datum is a finite calibration alphabet together with
the preselected tube families. It need not be a finite spatial cover
containing every possible long strip. After the finite-label bound
has produced a compact allowed-mode set, finitely many restrictions
of these fixed families cover its relevant tube portions and give the
uniform comparison gap. These restrictions are then fixed for the
target precision, independently of its intermediate stages.

## 2. The fixed profile also controls the zero cores

At a zero of a nonzero form (1), choose a small primitive disc with
\[
                       f_C(z)-f_C(0)=z^e u(z),\qquad u(0)\ne0.
 \tag{3}
\]
Choose nested circles \(r<R\) with no other zero of \(f_C-f_C(0)\).
There is a positive separation
\[
              \kappa=\min_{r\le |z|\le R}|f_C(z)-f_C(0)|>0.
 \tag{4}
\]
Over this disc require the normal profile to make
\[
                         |F-f_C(q)|<\kappa/4.
 \tag{5}
\]
Take a smaller core where \(|f_C-f_C(0)|<\kappa/4\).
A constant-\(F\) normal path starting over that core cannot cross the
annulus in (4): its value stays within \(\kappa/2\) of \(f_C(0)\), whereas
over that annulus (5) puts it at distance greater than \(3\kappa/4\).
The same argument works for finitely many local branches at a bad point,
using the single source-ball primitives and taking the minimum of their
nonzero separations.

Finite local branch permutations can occur inside the core. They have
zero period in these source balls. They cannot be used to cross the
surrounding annulus for free. At a component where \(\omega\equiv0\) there
is no active central branch transfer; the scalar positive-flow estimate,
rather than (2), is used.

All these conditions are imposed on the fixed profile. They do not use a
positive lower bound for \(|\omega|\) on an as yet unknown future trace.

## 3. A mixed-path finite-alphabet lemma

Consider a one-input linear history with these operations:

1. positive scalar root continuation;
2. a same-central-pair branch transfer, using permitted free normal
   collapses and an arc on \(C\), in either direction;
3. a short actual representative or relation collar extension inside
   its specified endpoint source balls.

Whole-block internal changes are retained in the given block maps.
At a thin acting band the non-cap-compatible primary adjoint changes
have already disappeared. Thus an uncharged change to a different
central pair is not one of these linear operations. A nonlinear term
involving another positive generator will instead be a join in Section 6.
One may also retain actual positive primary switches with their full
positive action; the small-switch argument below is unchanged.

Let \(B\) be the sum of scalar positive action lengths, the masses of
any retained positive primary switches, and the absolute flat lengths
of the branch arcs. If the collar certificates have endpoint
lengths \(d_\nu\le1\), set
\[
              E=\sum_\nu d_\nu^\mu,\qquad 0<\mu<1,
 \tag{6}
\]
where \(\mu\) is chosen below from one uniform analytic gradient
inequality. A free normal move contributes neither to \(B\) nor to \(E\).

**Mixed-path lemma.** In the fixed calibrated atlas there are constants
such that the genuine connector of any such history is represented by
at most
\[
                              C(1+B+E)
 \tag{7}
\]
primitive-transition letters. In particular, a bounded total cost gives
finitely many genuine complex labels. Arbitrarily repeated permitted
normal moves do not change this conclusion.

Here is the small-cost argument underlying (7).

On a regular central-pair neighborhood all scalar flow segments project
under (2) to the same curve, and
\[
                              df_C=dF.
 \tag{8}
\]
Internal endpoint refinements preserve that central pair. A permitted
normal move leaves its image fixed. Thus any number of alternating
scalar and normal moves projects to a curve path whose absolute
\(|\omega|\)-length is bounded by their charged action lengths.
For a retained small internal primary switch, the normalized difference
changes by exactly \(e^{i\theta}v\), with zero added constant. Local
univalence joins its two \(\rho\)-images by the inverse \(f_C\)-arc of
flat length \(v\). That change is included in the charged cost.
The branch arcs add their own absolute flat lengths. The flat metric
has a positive Lebesgue number for a finite primitive-disc cover on
each compact regular annulus. Small total cost cannot pass through such
an annulus or around a nontrivial primitive-cover circuit.

The transition to the exterior is included in this assertion. Over a
compact regular curve chart choose three nested normal profiles
\[
                   U_{\rm in}\Subset U_{\rm mid}\Subset U_{\rm out}.
 \tag{8a}
\]
All permitted free normal paths lie in \(U_{\rm in}\), while the same
\(\rho\) extends to \(U_{\rm out}\). Use saturated inner and outer curve
discs to cover \(U_{\rm mid}\). A history leaving one of these buffered
outer charts must either cross the positive flat-distance gap between
the curve-disc boundaries, or cross the normal gap from \(U_{\rm mid}\)
to the complement of \(U_{\rm out}\).

The first crossing is charged by (8) and by the absolute branch-arc
length. On this fixed compact regular annulus the root covectors are
nonzero even on the central curve, and all the finitely many scalar
fields have uniform bounds. The second crossing therefore has a
positive scalar-action or collar-displacement cost. Free normal moves
cannot traverse it. Endpoint collar paths control the base
displacement because \(\pi:Y\to X\) has bounded differential on compact
\(Y\); for the curve coordinate use \(df_C\ne0\) and the change of the
actual primitive. These estimates have fixed constants on the regular
annulus.

Choose the exterior inner charts wholly away from
\(\overline{U_{\rm in}}\), and give them buffered outer charts.
A free jump cannot exit such a chart without first reaching the
already-covered \(\rho\) buffer. Count departures from retained
**outer** charts, rather than every crossing of an inner interface.
Arbitrarily many tiny entrances and exits then remain in one common
calibration chart until a fixed positive cost has been paid.
Equivalently one can collapse the \(U_{\rm in}\)-fibers and use the
induced path metric; all free moves are constant in that quotient.
The uniqueness in (2) prevents different overlapping charts from
assigning different free directions.

The actual product rectangles can satisfy (8a): choose their normal
radius below the minimum of the inner profile on the compact selected
strip, and put their thick relative normal collar inside that radius.
The radial target lift of the collapse has fixed \(\rho\) and
decreasing normal modulus, so it stays in this same permitted inner
fiber. All choices are made before \(h\).

Outside these tubes and the finitely many zero cores, the relevant
noncritical scalar fields have uniform bounds on a fixed compact region.
Small action then controls displacement. For the copies critical along
an entire ramification component, there is no central branch transfer,
and the positive-flow small-history argument applies directly.

For clarity, that last argument survives the collar extensions in
(6). In one normalized primitive chart put \(w=\operatorname{Re}
(e^{-i\theta}F)\). The uniform all-pairs analytic inequality gives
\[
                         \|dw\|\ge c|w|^\beta,\qquad \beta<1.
 \tag{9}
\]
Along a scalar positive segment, length is bounded by
\(c^{-1}|w|^{-\beta}dw\). The function
\[
                      \psi(w)=\operatorname{sgn}(w)|w|^{1-\beta}
\]
is increasing and uniformly Hölder of exponent \(1-\beta\).
A collar path of endpoint length \(d_\nu\) changes \(w\) by at most
\(C d_\nu\), because the source one-form is uniformly bounded.
Telescoping \(\psi\) over all positive segments therefore bounds their
total length, until first exit from the chart, by
\[
                    C\left(B^{1-\beta}
                               +\sum_\nu d_\nu^{\,1-\beta}\right).
 \tag{10}
\]
Positive primary jumps can only improve this estimate. Their sufficiently
small terms have zero primitive constant by central critical-ball
excision. Take \(\mu=1-\beta\), or a smaller common positive exponent.
This is a uniform first-exit estimate; no switch-count bound or future
trace compactness has been used.

At a zero or bad-point core, the endpoint primitives are defined on the
whole specified source-ball region. Changes and permutations remaining
there create no transition constant. The annulus barrier of Section 2
prevents free normal moves from crossing out of it. A branch arc crossing
the regular annulus has a positive flat cost. One can see the combined
first-exit assertion as follows. Normalize the common source-ball
difference to have value zero at the center. For a history starting
sufficiently near it, small total action cost and collar error keep
this full complex difference close to zero. Every permitted branch
reset then has its central endpoint in a smaller zero core, by
(3)--(5). Choose the fixed profile tending to zero at the center, so
its entire normal fiber remains in a slightly larger inner core.
After the last such reset, (10) prevents the scalar part of a
small-cost history, including its charged collar paths, from leaving
the outer core. The argument can be restarted after each reset,
because all reset endpoints remain in that same inner core. It does
not sum a separate \(B^\mu\) error for every reset.

This includes a branch component with constant central action. It
has no permitted active central reset of its own. If a short collar
or a local block refinement places a history near it, its subsequent
scalar portion is governed by (10) until the next permitted reset;
it has not been granted free motion along that constant-action
component. At a bad point, all local branches with nonconstant
central primitive use (3)--(5), and the constant ones use this
positive-only argument. There are only finitely many branches.

At a singular base point the vertex region means the whole inverse
image of a sufficiently small base neighborhood whose endpoints lie
in the chosen source balls. It need not be a small coordinate ball
on the resolved Galois surface. A short endpoint certificate may move
far along an exceptional fiber at zero endpoint distance. It still
stays in this one exact source-ball region and adds no label.
The pulled-back primitives and a finite-cover version of (9) are
single-valued on the whole region. The surrounding compact annulus,
rather than a fictitious distance inside an exceptional fiber,
provides the positive exit cost.

Alternatively, at the last departure from an inner core before a
proposed exit from the outer one, the buffered regular annulus has
the quotient metric just described. Nonlinear changes of central
pair have been cut out as joins. Thus a complete passage through
this annulus has a uniform positive charged cost. This verifies the
needed barrier for combined strings, not just separate curve arcs.

Choose a common small cost threshold from this finite collection of
regular neighborhoods, positive-only charts, and buffered zero cores.
Every piece below it uses a bounded number of fixed primitive charts;
arbitrarily many moves confined to one zero core or one collapse fiber
use just its actual primitive identification. Cut a general history at
that cost threshold. There are \(O(1+B+E)\) pieces. This proves (7).
Coordinate restrictions and repeated common-star refinements are not new
paths and are collapsed before this count.

This proof uses the allowed transition list. Free changes of central
pair, unconstrained leafwise motion, or an arbitrary independent period
attached to a matrix would invalidate the lemma.

## 4. Actual collar extensions can have a summable budget

At stage \(j\) fix a budget \(\varepsilon_j>0\), with
\[
                              \sum_{j\ge0}\varepsilon_j<\infty.
 \tag{11}
\]
The packet-to-lattice realization is a germ construction. Every finite
collection of its representative, relation, and complete wall-test
collars can be refined into arbitrarily small source-ball charts. A
finite map has uniformly small components over sufficiently small base
neighborhoods, so this includes whole ramified endpoint blocks.
One retains every critical point of the central block; one does not
replace it by independent Morse lines.

There is no positive lower bound on the necessary spatial radius.
The strict all-height gain inequalities remain true on smaller
neighborhoods. Complete positive and negative test cones are germ
conditions and survive shrinking. The whole circle and its prescribed
periodic identifications are retained.

For each term of a newly retained homogeneous representative keep a
direct local origin certificate: its actual coefficient and connector
are obtained from the chosen packet coefficient by the given comparison
inside its source balls. Connect endpoint values by short paths in
those balls. There is no ambiguity in their complex label, since the
primitives are single-valued there.

The needed budget is **per new term and lineage**, not the sum over all
cells of a refined cover. A matrix coefficient of the linear branch
solution chooses one input coefficient of its same pair/label
summand. An exterior term has one prism origin. A term of a face
differential chooses one face, and restriction adds no path.
A fresh representative or relation then requires a bounded number
of direct endpoint source-ball paths. The bound depends on the
fixed operations and degrees, not on the number of cells. A
nonlinear expression is decomposed into its positive input factors
and is handled by the additive complexity estimate in Section 6.

Choose the radius \(d_j\) so that the cost (6) of each such new direct
certificate is at most \(\varepsilon_j\), uniformly in its evaluation
point. This can be done before or after an arbitrary finite cover
refinement: smaller charts preserve the bound. Refining creates more
terms, but does not add more paths to a specified lineage. Subsequent
restrictions retain its direct certificate instead of concatenating
a new path at every combinatorial hop.

Thus no estimate of the form
“number of cells times their diameter” is being used; that estimate
would indeed be circular under refinement. What is excluded is an
unrecorded long chain of independently chosen recuts. The direct
common-star certificate replaces such a chain by its actual short
source-ball path.

Complete branch forward rectangles are not shrunk to these collar
diameters. They retain the fixed profile of Section 1 and use their
separate \(O(h)\) action-cost connection.

## 5. The actual branch primitive has the required linear cost

The branch solution in
[the current-source contraction](compact_current_packet_contraction.md),
Sections 7--8, can be chosen linearly on each actual pair/label summand
and to vanish when that summand's input is zero. A nonzero output
therefore has an input in the same supplied pair/label strip.

For active input and output points in a band \((a,b]\), constant-action
normal collapse, a central arc, and the reversed second collapse have
cost
\[
                               \frac{b-a}{\cos\theta}.
 \tag{12}
\]
This is an ancestry certificate for the label, not an assertion that
the chosen cochain primitive is a causal flow map. It is sufficient for
the mixed-path lemma because its calibration is the one used by the
actual whole-block cohomology.

The exterior operator appends a positive same-root prefix. A retained
active output in this band costs at most the band width in real action.
Cutoff and face restrictions add no path. In the expression
\[
              H_EPv+H_B\bigl((1-P)v+H_EdPv\bigr)
 \tag{13}
\]
an output passes through at most one exterior transfer and one branch
transfer. Thus its newly added linear cost is at most
\[
                              C_1(b-a)+\varepsilon_j
 \tag{14}
\]
including the fresh representative collars.

One final action ceiling is used throughout. The parts of a complete
rectangle beyond \(b\) are zero in the current packet band. A higher
retained coefficient is certified at its actual evaluation point; it
does not acquire an artificial journey to the far end of every previous
rectangle followed by a return.

## 6. Nonlinear products and the stage-independent bound

Assume the current word invariant supplies the following concrete input:
every new aligned source is a finite sum of words in retained positive
homogeneous generators, with the actual calibrated endpoint
compositions. A term linear in one old generator is transported as in
Sections 3--5. Every other term is a product and is treated as a join.
There are no independent off-ray source leaves added by a change of
notation or by resetting the current frame.

Purely nonlinear higher tails retain their old positive atomic factors
and birth weights; they are not renamed as new independent weight-\(a\)
atoms. The linear packet operations are over the finite actual
\(k\)-cohomology spaces with their calibrated transports. They do not
introduce inverses of \(1-T^\gamma\) at zero real gain.

Give a generator born at precision \(e\ge a_0>0\) its birth weight \(e\).
Its actual gain is at least \(e\) on its whole retained collar.
Let its complexity count its initial-source leaves, positive and
absolute-branch transport costs, and the certificate costs (6).
Suppose the previously retained generators have complexity at most
\(K e\).

A nonzero word contributing to an acting root at gain at most \(b\)
has factors of birth weights \(e_\nu\) and retained native positive
primary charges \(p_\mu\) satisfying
\[
                    \sum_\nu e_\nu+\sum_\mu p_\mu\le b.
 \tag{15}
\]
This follows from the actual multiplicative gain filtration on their
common collar, even if some factors are evaluated off their own ray.
Their genuine endpoint primitives telescope in the product. The
native charges are the real action increments of the prescribed
calibrated primary conversions, including their specified evaluation
transports. They are unary geometric costs, not new leaves of birth
\(a_0\). Internal whole-block refinements instead have their direct
local certificate cost.

If the geometric cost of these native conversions is at most
\(C_0\sum p_\mu\), choose \(K\ge C_0\). The input complexity is
then bounded by
\[
              K\sum_\nu e_\nu+C_0\sum_\mu p_\mu\le Kb.
 \tag{15a}
\]
The small-switch argument counts arbitrarily many small native
conversions by their total cost; it does not charge a new leaf or
primitive letter for each one. Changes of evaluation point in the
local realization are included in its collar certificate. This is
the bookkeeping of
[the prescribed full update](full_update_lifts_and_label_provenance.md),
equations (14a)--(14b). Omitting the native charges from (15) would
not justify the input bound.

Realize the new primitive as a generator of birth weight \(a\).
By (14),
\[
 K_{\rm new}\le K\,\frac ba+
          C_1\,\frac{b-a}{a}+\frac{\varepsilon_j}{a}.
 \tag{16}
\]
Writing \(a_{j+1}=b_j\), this gives
\[
 \frac{K_{j+1}+C_1}{a_{j+1}}
 \le
 \frac{K_j+C_1}{a_j}
       +\frac{\varepsilon_j}{a_j a_{j+1}}.
 \tag{17}
\]
Below any fixed target \(N\), it follows that
\[
 K_j+C_1
 \le \frac{N}{a_0}(K_0+C_1)
           +\frac{N}{a_0^2}\sum_j\varepsilon_j.
 \tag{18}
\]
This bound is independent of the number and sizes of the intermediate
precision bands. It also bounds the number of initial-source leaves in
an expanded term. A positive word itself has length at most \(N/a_0\)
at a fixed evaluation point; its possibly deeper ancestry is controlled
by (18).

Cut an expression at its joins. The mixed-path estimate (7), summed over
its linear strings, now gives one bounded number of primitive-transition
letters. There are consequently finitely many genuine complex labels
below \(N\), independent of an adaptive sequence of widths. This
conclusion does not require every branch primitive to be positive.

## 7. Application to the prescribed full update

The finite label list can be formed before taking the compact closure
of the allowed aligned modes. That closure avoids the critical and bad
fibers by the chosen angle. The fixed profile has a positive minimum on
its relevant compact branch arcs. The argument in
[the uniform-step note](uniform_finite_precision_step_size.md),
Sections 3--4, then gives one positive noninternal primary gap and a
fixed precision increment reaching \(N\) in finitely many steps.
This removes a numerical Zeno obstruction for constructions satisfying
the stated invariant.

If the finite-current construction uses a coarser positive action window
for choosing its rectangles, saturate this one compact set through that
window once, using the two-sided scalar continuation theorem. This
enlargement is still compact with finitely many labels and avoids the
same forbidden fibers. Its gaps and profile minima are fixed for the
whole target \(N\); an unused coarse buffer is not charged anew at
every stage.

The new ingredients beyond stagewise strip compactness are the fixed
action-preserving profile, the zero-core annulus barrier, the direct
summably small collar certificates, and the telescoping estimate (17).
They are legitimate restrictions of the actual local constructions,
not a positivity assertion about an arbitrary relative-cohomology
primitive.

For the prescribed construction, the algebraic input is now supplied
by [the full-update realization](full_update_lifts_and_label_provenance.md),
Sections 1--7. Its comparison lift is a specified linear expression
in the retained side representatives and actual cohomological bins.
Its full update retains old higher linear residuals as their original
expressions and nonlinear tails as positive words, with (15)--(15a).
Auxiliary tube outputs return through the prescribed central end
maps in the ORIGINAL adapted chains; no arbitrary full tube
isomorphism or higher comparison tail is inserted. Those are exactly
the operations allowed in Sections 3--6.

Consequently the geometric and numerical conclusion applies to that
update with the supplied whole-block cochain transfers and face maps.
It does not apply to arbitrary choices of a formal lift or to the
earlier additive-projector formula. In particular, independent
off-ray side-gauge tails are not extra source leaves.

The direct-origin and positive-word inputs used here are the ones
recorded in
[the nonlinear support audit](nonlinear_gauge_support_provenance.md).
In particular its representative collars can be made
superexponentially small in the stage index, independently of the
complete branch rectangles. Equations (16)--(18), rather than a
per-stage word-length bound alone, control the expanded ancestry over
all stages.
