# Independent audit of the mixed transport bound

September 2, 2026.

The geometric argument in
[mixed branch transport](mixed_branch_transport_label_compactness.md),
§§1--3, passes the checks below. Its conclusion applies to the
specified transport operations. The algebraic assertion that every
later ordinary correction has such a certificate is a separate
input, recorded at the end.

## 1. Hypotheses used in the geometric verdict

The fixed geometric data consist of the compact resolved spectral
cover, its finite family of closed root forms, the normalized
source-ball primitives, and the actual preferred primary
comparisons. The angle has the stated period and critical-value
exclusions.

The permitted linear operations are:

1. positive root flow and actual positive primary switches, with
   both continuous increments and primary masses counted;
2. transfer within one central ordered pair, by the stipulated
   constant-action normal paths and an arc on its branch curve
   of charged absolute action length;
3. a direct endpoint-source-ball certificate whose cost is
   \(d^\mu\), for the fixed uniform analytic exponent \(\mu>0\).

An internal refinement preserves the central pair. An uncharged
change to another pair is not included. A sufficiently small
primary switch has the exact zero-constant normalization supplied
by critical-ball excision. All recuts are the actual primitive
recuts. No independently assigned imaginary-period labels are
allowed.

Free normal paths lie in one fiber of a fixed action-preserving
retraction. They remain in its permitted inner tube and in the
specified exact source calibration. Arbitrary motion in a global
kernel foliation is not a free operation.

## 2. The retractions genuinely agree

On a regular branch-pair curve, choose primitives \(F\) on the
whole pair space and \(f_C=F|_C\). Since \(df_C\ne0\), the germ
\[
                         \rho=f_C^{-1}\circ F
\]
fixing \(C\) is unique. On an overlap both primitives change by
the same constant. The chosen inverse germs consequently agree
near \(C\), including on every normalization branch of a
nonnormal pair space. A variable-radius shrinking removes
irrelevant remote overlap components.

Thus this is one retraction, not a choice of different free
directions in different charts. A free normal move fixes \(\rho\).
A positive scalar segment in its domain satisfies
\[
                         df_C=dF=e^{i\theta}\,du.
\]
Its projected flat length is its charged action length.
For a small internal primary switch, the before/after
\(\rho\)-images lie in one inverse chart; their primitive values
differ by its exact positive action. The short curve arc between
them has that same flat length. Large switches can be charged
separately.

These replacements preserve the genuine complex label: each
normal fiber lies in the prescribed source primitive domains.
No finite-dimensional coefficient comparison or equality of
ranks is being substituted for that identification.

## 3. The exterior seam has a positive exit cost

Use three nested profiles on each compact regular annulus,
\[
                U_{\rm in}\Subset U_{\rm mid}\Subset U_{\rm out}.
\]
Free moves are confined to \(U_{\rm in}\), and \(\rho\) is defined
on \(U_{\rm out}\). Cover \(U_{\rm mid}\) by buffered
\(\rho\)-saturated curve charts.

A departure from a retained outer chart either crosses a
positive flat-distance gap on the curve or crosses the normal
gap from \(U_{\rm mid}\) to the exterior of \(U_{\rm out}\).
The latter cannot be a free move. On this compact regular
pair-copy the scalar fields are bounded, so it has a uniform
positive scalar-action or endpoint-displacement cost.

Exterior chart closures are buffered away from
\(\overline{U_{\rm in}}\). They therefore cannot be left by an
unaccounted free jump. One counts departures from the retained
outer charts, not every crossing of an inner interface.
Arbitrarily many small boundary oscillations then consume only
the same calibration chart until a fixed positive cost is paid.

The actual branch contractions obey these profiles. Their
normal cohomology product is chosen inside \(U_{\rm in}\);
the thick relative collar and the spatial cutoff lie still
further inside. The radial lift of
\((\mathcal Z,(1-s)n)\) keeps \(\rho\) fixed and decreases
\(|n|\). All these restrictions are imposed before the
current band width is chosen. See
[the fixed-radius construction](compact_current_packet_contraction.md),
§8.

## 4. Critical vertices and constant components

At a zero of a nonconstant branch form, choose nested primitive
discs with
\[
 f_C-f_C(0)=z^e u(z),\qquad
 \kappa=\min_{\text{buffer annulus}}|f_C-f_C(0)|>0.
\]
The profile may be fixed so that
\(|F-f_C(q)|<\kappa/4\), while the smaller core has
\(|f_C-f_C(0)|<\kappa/4\). A constant-\(F\) normal move
from this core cannot cross the buffer annulus.

For a complete small-cost history, use the common source-ball
normalization of \(F\). Positive segments, primary jumps,
absolute branch lengths, and the charged endpoint certificates
keep its full complex variation small. Hence every branch
reset ends in the same slightly enlarged inner vertex region.
After the last such reset, the positive-only estimate
\[
       \operatorname{length}
          \le C\left(B^\mu+\sum_\nu d_\nu^\mu\right)
\]
prevents exit from the outer region. This does not sum a new
\(B^\mu\) allowance for every reset.

A pair whose central form vanishes identically has no active
positive aligned central transfer at the chosen angle. It has
not been granted free motion along that component. Its scalar
portions use the positive-only estimate until another permitted
operation occurs.

At a singular base point the vertex region is the whole
source-ball inverse-image region. It is not one small
coordinate ball on the resolution. An endpoint certificate
can move far along an exceptional fiber at zero endpoint
distance; this remains inside one exact source-ball region
and adds no period. The surrounding compact annulus supplies
the exit cost. Filling punctures in a branch normalization
also adds no complex period, since its one-form extends
holomorphically there.

This establishes the finite-alphabet conclusion for the
permitted mixed strings. No counterexample from repeated
normal moves, critical vertices, or constant components
remains under these restrictions.

## 5. What the audit does not supply

The actual finite cochain contraction and its
\(O(h)\) branch-support certificate are the inputs from
[the current packet construction](compact_current_packet_contraction.md).
The summable collar rule must be per term and direct lineage,
not a bound obtained by multiplying a post-refinement number
of cells by their radius.

To apply the geometric bound to the complete induction one
still needs an algebraic certificate for each newly retained
ordinary comparison, side gauge, relation map, and tail.
It must be a word in the existing positive generators with
their actual birth gains, primitive labels, and permitted
origin certificates. An arbitrary lift in \(I_b\) is not
automatically a new generator with controlled ancestry.

The nonlinear angular factorization supplies the appropriate
pure-wall replacement for the failed additive projector,
but the bookkeeping for an entire update, including the
lift of \(\beta-d\lambda\), must be checked separately.
This audit proves no omitted algebraic update statement
and does not by itself assert a completed ordinary lattice.
