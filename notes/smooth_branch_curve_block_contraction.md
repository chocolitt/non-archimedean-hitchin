# Finite-source contraction along a smooth branch curve

September 2, 2026.

Keeping an entire ramified Milnor block gives an honest coefficient
local system along a smooth branch stratum.  On a compact finite
source problem, conversions between different blocks have a positive
gain gap.  In a sufficiently narrow correction band this makes the
coefficient differential the ordinary flat-coefficient differential
on one-dimensional action carriers.  Forward intervals then give an
explicit contraction.

This note constructs that contraction and its precision-preserving
thin-tube representatives for supplied actual wall data.  Incoming
annulus references are retained.  It does not choose the comparison
between the smooth-stratum tube and a missing cusp or other singular
branch model.

## 1. Actual block coefficients on the whole smooth stratum

Use the projective spectral setup, resolved Galois cover, metric,
and genuine complex action cover of
[the resolved-flow theorem](resolved_galois_positive_action_flow.md).
Let \(C^\circ\) be a connected smooth ramification curve above a
smooth branch stratum, with the fibers over singular branch points
removed.  It is a finite unramified cover of that branch stratum.
Further finite covers can be used to label its ramification cycles.

The [whole smooth-stratum tube](stein_smooth_branch_milnor_tube.md)
provides actual cohomology local systems \(V_a\), one for each
central spectral point over this curve.  The rank of \(V_a\) is
the ramification multiplicity of that point.  A graph point has
rank one.  Finite normal Milnor monodromy and permutations of
these blocks are retained in these local systems.

After a local real lift \(h_a\) of the circle phase, the ordinary
lattice restricted to the curve is
\[
           L_a(s)=t^{\lfloor s-h_a\rfloor+1}(V_a\otimes B).
 \tag{1}
\]
The actual coefficient for an ordered pair of distinct blocks is
\[
                    H_{ab}=\operatorname{Hom}_k(V_b,V_a).
 \tag{2}
\]
A homogeneous map \(t^nM\), \(M\in H_{ab}\), has central real
gain \(n+h_a-h_b\).  The phase lifts and \(n\) change together.
There is no division by a ramification multiplicity in this
integral period bookkeeping.

A genuine complex connector gives a developed holomorphic action
\[
             Z_\rho=\gamma+S_a-S_b,\qquad
             dZ_\rho=\alpha_{ab}|_{C^\circ},
 \tag{3}
\]
where \(\rho=(a,b,\gamma)\).  Its real part is the gain just
described.  The action cover has discrete labels, even when the
image of the complex period group is dense.

In the smooth ramification coordinates of the resolved cover,
all pulled-back spectral forms have zero normal component.
The invariant metric makes the tangent and normal directions
orthogonal.  Thus every root gradient is tangent to
\(C^\circ\).  All pairs belonging to the same ordered pair of
central blocks have the same covector on the curve and the
same limiting gradient there.  Internal changes of thimble
coordinates are already transport in \(V_a\); they are not
separate zero-cost root switches.

## 2. Positive carriers and proper forward intervals

Choose \(\cos\theta>0\), excluding the nonzero critical-value,
bad-fiber, and period values listed in the resolved-flow theorem.
The period exclusion can be made on the full line:
\[
                \Gamma\cap e^{i\theta}\mathbb R=\{0\}.
 \tag{4}
\]
There are only countably many such value exclusions.

For a root write
\[
 \Sigma_\rho=\{\operatorname{Im}(e^{-i\theta}Z_\rho)=0,\
                          \operatorname{Re}Z_\rho>0\},
 \qquad d_\rho=\operatorname{Re}Z_\rho .
 \tag{5}
\]
At a point of \(\Sigma_\rho\), the full pulled-back root
covector is nonzero.  Its normal component is zero, so
its restriction to the tangent of \(C^\circ\) is nonzero
as well.  Consequently \(\Sigma_\rho\) is a smooth real
one-dimensional carrier in the genuine action cover.

If \(Q_\rho\) is the field normalized in the resolved-flow
note by \(dZ_\rho(Q_\rho)=e^{i\theta}\), set
\[
                      R_\rho=Q_\rho/\cos\theta .
 \tag{6}
\]
Then
\[
             R_\rho(d_\rho)=1,\qquad
             R_\rho\operatorname{Im}(e^{-i\theta}Z_\rho)=0.
 \tag{7}
\]
Its direction is intrinsic on the carrier.  In particular,
the one-dimensional forward path does not depend on the
speed chosen for a Hermitian gradient.

**Finite-source interval lemma.** Let \(K\) be a compact
subset of finitely many positive labelled carriers, with
\(d_\rho\ge a_0>0\) on \(K\).  For any finite \(B_0\)
above its actions, every point of \(K\) flows to action
\(B_0\).  All these intervals lie in one compact subset
of the genuine action cover over \(C^\circ\), avoiding
critical points and the removed singular fibers.  They
meet only finitely many label charts.

This is the resolved-flow theorem applied for time at
most \(B_0-a_0\) to (6).  The vector field remains tangent
to the ramification curve, so its compact trace lies
in \(C^\circ\).  Compactness is obtained in the discrete
action cover before passing to its image in the complex
plane.  For compact subanalytic source data the trace
has a finite subanalytic presentation in those charts.

There is also a version allowing a finite number of the
supplied positive primary conversions.  The
[switched-history compactness theorem](finite_switched_history_compactness.md)
gives one compact allowed-mode set for every fixed mass
bound, including sources on ramification.  The next
section gives the inter-block gap on this compact
set.  It is unnecessary to infer a positive gap for
internal operations in a ramified block.

## 3. A uniform gap for inter-block conversions

Fix a compact trace \(K_1\subset C^\circ\) and finitely
many actual preferred cohomological presentations defined
near retained closed stars covering it.  Their genuine
connector frames are part of the data.  Arbitrary winding
changes of vanishing paths are not included.

**Grouped conversion-gap lemma.** There is a number
\(\delta>0\) such that every nonzero preferred conversion
between different central blocks has real gain at least
\(2\delta\) on its alignment carrier.  On smaller full
comparison collars its nonidentity map belongs to
\(I_\delta\).  The same conclusion holds for a complete
simultaneous packet, after degree-zero block transport
has been separated.

To prove this, suppose nonzero inter-block conversions
have gains tending to zero.  Compactness and the finite
presentation list give a single limiting star and a
single pair of central blocks.  Their central points
in \(Y\) remain distinct: the partition into central
points and their ramification multiplicities is locally
constant on this smooth stratum.

Their complex action difference tends to zero, since
on a positive alignment
\[
                      \operatorname{Re}Z
                              =\cos\theta\,|Z|.
 \tag{8}
\]
At the limiting equal critical value, actual central
value reduction and disjoint critical-ball excision
split the *whole* coincident-value group by its distinct
central \(Y\)-points.  This splitting includes the
original-real caps, bottom cohomology, and preferred
imaginary cuts.  Thus every preferred conversion between
these different summands is zero near the limit, a
contradiction.

This is the argument of
[the primary-gap note, §7](unramified_compact_primary_conversion_gap.md),
with ramified central summands retained instead of
replaced by Morse lines.  Taking finite minima and
using a spare margin on the comparison collars gives
\(\delta\).  Positive products add gains, which proves
the assertion for full packets.

For a map \(M\in I_a\), a target or source comparison
whose nonidentity terms lie in \(I_\delta\) therefore
satisfies
\[
                  C_tMC_s^{-1}-M\in I_{a+\delta}.
 \tag{9}
\]
On a band
\[
                        0<a<b,\qquad b-a<\delta,
 \tag{10}
\]
these inter-block comparisons act identically on the
actual quotient \(I_a/I_b\).  The remaining transports
are the honest flat transports in the \(V_a\), with
their permutations and integral calibrations.

This conclusion is only on the compact smooth stratum.
It does not make the normal Milnor monodromy trivial
and does not apply across a point at which the block
partition changes.

## 4. Coincident carriers use a whole nilpotent packet

At a point of positive alignment, two genuine labels
for the same ordered block pair differ by an element
of (4), and hence give the same complex action.
There is no positive aligned diagonal label.  A
directed cycle of positive aligned block roots is
also impossible: the sum around it would be a
nonzero period on the forbidden line.

Consequently, after ordering the finitely many
central blocks, the whole aligned algebra is
strictly block triangular:
\[
 \mathfrak n\subset
       \bigoplus_{a<b}T^{\gamma_{ab}}H_{ab},
             \qquad \mathfrak n^\nu=0,
 \tag{11}
\]
where \(\nu\) is the number of blocks.  Composition
uses the actual maps of Milnor cohomology and
concatenates their genuine labels.

Every matrix in \(1+\mathfrak n\) factors uniquely
in any fixed ordering of the available full root
groups.  Indeed, its \((a,b)\)-entry is the new
root coefficient plus products through intermediate
blocks; increasing block distance determines the
coefficients recursively.  The factors need not
commute.  Refining a packet, multiplying packets,
and changing a factor order use this same finite
matrix algebra, so their comparisons retain all
the actual higher terms.

For completeness, the angle can also be chosen so
that distinct nonproportional carrier germs meet
transversely on the curve.  For two holomorphic
action germs \(A,B\), consider
\[
 \Psi(x,\theta)=
 \bigl(\operatorname{Im}(e^{-i\theta}A(x)),
       \operatorname{Im}(e^{-i\theta}B(x))\bigr).
 \tag{12}
\]
At a positive common alignment, its full differential
fails to have rank two only if \(d(A/B)=0\).
For nonconstant \(A/B\), these points are discrete.
Exclude their aligned angles and apply Sard's
theorem to the zero set of \(\Psi\) over the angle.
There are countably many relevant analytic label
germs, so their exceptional angle sets still have
measure zero.

The remaining persistent common carriers have
\(B=cA\), \(c>0\).  Their positive flows have the
same direction, since \(Q_B=Q_A/c\).  Keep the
full group (11) along such a carrier.  It would
be incorrect to declare two coincident
noncommuting roots independent or commuting.

On a fixed compact trace, the finite supplied
carriers and propagated arcs admit a finite
subanalytic graph subdivision.  All defining
analytic functions are used on neighborhoods
of the closures of the chosen compact charts.
Noncoincident intersections cannot accumulate
at an omitted open-chart boundary.  This
finiteness is of this supplied finite-source
problem, not of every period-translated
candidate carrier on the curve.

## 5. Actual compact germs have a spare gain margin

The precision of a tube extension requires more
than positivity of a map.

**Compact-germ buffer lemma.** Suppose a finite
family of homogeneous maps between distinct
whole blocks is defined on neighborhoods of
specified compact closed stars, and every map
is an actual member of \(I_a\).  There are a
common \(\eta>0\) and smaller neighborhoods of
those stars on which all these maps belong
to \(I_{a+\eta}\).

The separated-endpoint
[fixed-slice lemma](gain_band_packet_comparison.md)
states that an actual \(I_a\)-germ has some
additional gain.  Apply it at every point
of the compact stars, cover by finitely
many such neighborhoods, and take the
minimum of their extra gains.  This is
a statement about one actual map on
each neighborhood, not about a chosen
lift of each value of a quotient sheaf.

For the tube model there is an elementary
check on the curve.  Every nonzero whole
block coefficient at a point has the
single central gain \(n+h_a-h_b\).  If
that gain equals \(a\), it cannot have
any additional gain at that point.
The fixed-slice lemma therefore forces
an actual \(I_a\)-germ there to be zero.
A nonzero actual germ has strictly
greater central gain.  Compactness
makes this inequality uniform.

This applies to finite honest meridian
representatives as follows.  In the
actual tube frame the whole-block
projections preserve the lattice, and
its defining filtration is homogeneous
in \(t\).  Hence each homogeneous
whole-block component of
\[
                         H_\sigma-1\in I_a
 \tag{13}
\]
is itself in \(I_a\).  If the finite
meridian maps and their comparisons
are actual maps on the retained full
stars, these components satisfy the
lemma.  Genuine labels must already
come from the supplied presentation;
the argument does not label an
arbitrary matrix retrospectively.

An arbitrary class of \(I_a/I_b\),
a projected packet value, or a
costalk chain touching the lower
threshold need not have these
compact-star lifts.  The buffer
lemma does not apply to such data.
Any threshold face without an
actual collar lift must be retained
as additional input, not removed
by a compactness assertion.

## 6. The explicit interval contraction

Fix a band satisfying (10), also with
\[
                             b<2a .
 \tag{14}
\]
Let a finite supplied meridian source
be represented by whole coefficients
in (2), on the genuine aligned
carriers, with compact-star \(I_a\)
lifts as in §5.  Suppose its
off-wall and angular side references
are the actual ones of the supplied
wall presentation.  Thus its carrier
class maps to the original relative
gain-layer obstruction, as in
[the actual-wall bridge](actual_wall_presentation_relative_defect_bridge.md)
and, for whole ramified blocks,
[the angular cochain triangle](ramified_angular_mayer_vietoris_triangle.md).

The statement concerns that specified
relative class.  It does not project
an arbitrary absolute obstruction
class to a packet quotient.

In the narrow band, (9) identifies
the coefficient transport with
flat transport in the full
\(H_{ab}\).  Abstract root copies
are retained at geometric crossings.
The angular carrier complex on a
real two-dimensional curve is the
flat-coefficient chain complex of
these real one-dimensional carriers:
\[
 \begin{array}{c}
 \text{cochain degree }1:
          \text{oriented carrier intervals},\\
 \text{cochain degree }2:
          \text{carrier points}.
 \end{array}
 \tag{15}
\]
The normal Thom map uses
\(k_{\{a<d_\rho\le b\}}\); its
chain convention is the interval
with lower endpoint included and
upper endpoint relative.  The
opposite gain endpoints in this
chain description are the usual
Verdier-dual endpoint convention.

Choose \(\kappa>0\) and propagate
to the physical terminal level
\(B_0=b+\kappa\).  Write
\(\Phi_\rho^u\) for the flow of
(6).  For a carrier point \(p\)
put
\[
 {\mathsf H}[p]=
 \left[\,u\longmapsto
       \Phi_\rho^u(p),\
           0\le u\le B_0-d_\rho(p)\,\right],
 \tag{16}
\]
with its coefficient transported
in \(H_{ab}\).  Extend linearly
and use a common finite subdivision.
For a point coefficient \(v\),
\[
       \partial\,{\mathsf H}(v[p])
         =v[p]+\operatorname{PT}(v)
                    [\Phi_\rho^{B_0-d_\rho(p)}(p)] .
 \tag{17}
\]
The last term is in the terminal
collar, where the coefficient
is zero in \(I_a/I_b\).

More generally the homotopy
\[
 (p,s)\longmapsto
       \Phi_\rho^{\,s(B_0-d_\rho(p))}(p),
                         \qquad 0\le s\le1,
 \tag{18}
\]
is an actual flat-coefficient
prism.  It gives
\[
                  \partial{\mathsf H}
                        +{\mathsf H}\partial
                              =1
             \quad\text{relative to the terminal collar}.
 \tag{19}
\]
On a cellular interval complex
one can simply set the homotopy
on one-chains to zero: subtracting
the two forward suffixes of an
edge gives that edge.  This is
the same formula as (18).

Properness in §2 makes all these
chains compact for the given
source.  No infinite sum of
histories is involved.  The
monodromy of \(V_a\) is retained
by the parallel transport in
(16), rather than replaced by
a chosen constant basis on
the whole curve.

**Finite-source contraction theorem.**
Under the stated actual-data,
narrow-band, and incoming-collar
conditions, a supplied finite
relative degree-two meridian
class has the primitive (16).
It is a finite cochain of full
\(H_{ab}\)-maps, and its image
under the actual angular Thom
map is a primitive for the
original gain-layer cocycle.

There is a direct matrix check.
At a source vertex insert the
outgoing factor
\(1+t^nM_{ab}\) with the
coefficient in (16).  Its
linear contribution cancels
the given meridian defect.
At an ordinary crossing with
a supplied inter-block packet,
the change of transported
coefficient lies in
\(I_{a+\delta}\subset I_b\),
by (9).  Two current correction
factors have product gain
at least \(2a>b\).  At a
coincident carrier, insert
the factor in a specified
order in the full group
(11); changing that order
has precisely these
higher-gain terms.  They
are retained in the actual
matrix products for a later
precision step.

Thus this operation gives
a finite actual wall
presentation flat at the
new precision on the
curve.  It constructs no
unexplained differential
on an enlarged collection
of candidate walls.

## 7. Preserving prescribed incoming annulus faces

The source and its side
neutralizations are required
to vanish on the prescribed
incoming collars.  In
addition, those collars
must be inflow collars
for the retained modes:
the forward intervals
from their complement
cannot enter them.
Under this condition
(16) is supported off
the fixed collars and
leaves their actual
reference maps unchanged.

There is a concrete
small-collar criterion
at each removed point.
On the normalization of
the compactified curve,
write a coordinate \(z\)
at that point.  For a
fixed genuine label, the
developed action extends
holomorphically there.
If its limiting value
is nonzero, that value
is off the chosen ray,
so the retained carrier
misses a sufficiently
small disk.

If the limiting value
is zero and the action
is not identically zero,
write
\[
                   Z_\rho(z)=c z^e(1+O(z)),
                         \qquad c\ne0 .
 \tag{20}
\]
Along a positive aligned
arc, \(Z_\rho=e^{i\theta}A\)
with \(A>0\).  Implicit
differentiation of (20)
gives
\[
      \frac{d}{dA}\log|z|
          =\frac1{eA}(1+O(|z|))>0
 \tag{21}
\]
on a smaller punctured
disk.  Hence every such
arc crosses its small
boundary circle outward.
An identically zero
action supplies no
positive carrier.

The finite-label bound
is used before taking
the minimum of these
radii.  The resulting
finite list gives
simultaneously valid
inflow circles.  With
full incoming Milnor
collar data supplied
on those annuli, the
construction preserves
them literally.

An arbitrary fixed
annulus need not be
an inflow collar.
Already \(Z(z)=1+z\)
and \(\theta=\pi/6\)
give positive-ray
paths \(z=e^{i\theta}A-1\)
that enter and leave
some disks around zero,
although \(Z(0)=1\)
is off the chosen ray.
Smaller disks are
avoided.  Thus either
verify (21) and the
nonzero-value exclusion
for the prescribed
collars, or retain
additional face data;
the theorem does not
silently move a fixed
boundary or stop a
chain at its first
exit.

## 8. Precision-safe normal thickening

The actual compact-star
hypothesis in §5 gives
a common margin
\[
                  d_\rho\ge a+\eta
 \tag{22}
\]
for every nonzero
retained correction
representative.
Forward transport
only increases
\(d_\rho\).
The full maps in
(16) therefore meet
the strengthened
[thin-tube extension lemma, §8](stein_smooth_branch_milnor_tube.md).
Choose normal endpoint
height errors below
\(\eta/4\).
Their extensions are
still in \(I_a\),
with gain at least
\(a+\eta/2\).

Terminal factors are
kept to \(b+\kappa\)
and stopped only on
a full collar where
their actual maps
belong to \(I_b\).
The positive margins
in (9) and (14)
likewise keep their
commutator errors in
\(I_b\) after a
sufficiently thin
normal extension.

At the finitely many
source vertices, the
surviving coefficients
at gain \(\le b\) have
been cancelled.
Any remaining nonzero
aligned inter-block
term has strictly
greater central gain
than \(b\).  There
are finitely many
actual terms and
compact vertex stars,
so these residual
terms have a spare
margin as well.
Retaining their
actual collar maps
preserves the
new-precision
identities on a
common thin tube.

Consequently the
finite correction
cochains and all
their stated
precision relations
have ordinary
full-Milnor tube
representatives.
This does not
identify a
projected normal
packet with a
whole Hom column.

For a band class
without the actual
compact-star lifts
of §5, (22) may
fail at its lower
threshold.
Such a class
requires the
actual gain/cap
extension with
its threshold
faces.  Positivity
alone, which can
lose half the gain
under normal
thickening, is
insufficient.

The result supplies
global degree-zero
block transport
and a finite
narrow-band
correction for
the specified
smooth-curve
problem.  It
does not manufacture
the missing
incoming annulus
comparisons with
a cusp model,
and it is not
a proof of
surface-wide
compatibility
between unrelated
forward rectangles.
