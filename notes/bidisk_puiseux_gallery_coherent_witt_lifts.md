# Coherent Witt lifts for bidisk Puiseux norm residues

5 September 2026.

**Finite-order coefficient extension.** For a common-cotangent-value
cluster at a general collision divisor, the
[packet replacement theorem](generic_divisorial_finite_order_packet_lifts.md)
now gives a clean complex sheaf with finite-order smooth monodromy,
retaining all packet multiplicities. It can replace the actual
residual gallery by its semisimplification; the exact-reduction
theorem below remains a different assertion.

This note proves the analytic and sheaf-theoretic extension from one
transverse disk to a full bidisk. Its algebraic input is the coherent
integral gallery transport stated explicitly in Section 2 and proved in
[the coherence note, Theorems 1 and 2](positive_braid_gallery_coherence_over_Z.md).
Existence of the individual braid-move isomorphisms alone would not
replace that input.

## 1. Analytic hypotheses and discrete exceptional parameters

Let \(B=\Delta_z\times S\), with \(S\) a complex disk and
\(D=\{z=0\}\). In an actual central norm phase, suppose a
common finite cover \(z=w^e\) carries holomorphic primitives
\(H_i(w,s)\), with \(H_i(0,s)=0\), permuted by the deck action.
Assume their differentials are pulled-back finite holomorphic
covectors on the base. In particular
\[
       \partial_wH_i=e w^{e-1}f_i(w,s),\qquad
       H_i\in w^e\mathbf C\{w,s\}.
 \tag{1}
\]
Identical joint primitives are combined into packets. Write their
constant positive multiplicities as \(r_i\), and put
\(N=\sum_i r_i\). The distinct joint primitives are indexed by
\(1\le i\le a\).

For each distinct pair choose the first coefficient of \(H_i-H_j\)
in its \(w\)-expansion that is not identically zero on \(S\).
It is a holomorphic function \(a_{ij}(s)\). Exclude its zeros.
These exclusions form a discrete complex-analytic subset of \(S\).
Near any remaining point, shrink the product so that
\[
 H_i-H_j=w^{m_{ij}}U_{ij}(w,s),\qquad
 m_{ij}\ge e,\qquad U_{ij}(0,s)=a_{ij}(s),\qquad
                  U_{ij}\text{ is a unit}.
 \tag{2}
\]
Thus all pairwise Puiseux contact orders are constant. No pair of
distinct packets becomes identical at a remaining parameter.
The \(m_{ij}\) need not agree for different pairs.

We use the actual norm properties from
[the clean-support note](clean_harmonic_norm_microsupport_arbitrary_spectra.md):
the phase residue is a subsheaf
\(\mathcal F\subset(k^N)_{B\times(-\epsilon,\epsilon)}\);
its strict jump heights are \(\operatorname{Re}H_i\); and away
from \(D\) the norm has local apartment splittings, with fixed
packet flags on strict-order regions. Equation (2) makes the
distinct pulled-back covectors distinct off \(D\) after shrinking,
so the reduced-etale apartment assertion applies there.

After removal of the common scalar height the central norm is
constant along \(D\). Indeed (1) gives
\(\partial_sH_i=O(w^e)\) uniformly. The full apartment
differential bounds the metric variation along parameter paths
by \(C|w|^e\). Integration for \(w\ne0\), followed by
continuity as \(w\to0\), proves the assertion. The phase
residue at \((0,s,t)\) is consequently the full ambient space
for \(t<0\), and zero for \(t\ge0\).

## 2. The precise algebraic coherence input

For a positive word \(\beta\) on the packet strands, let
\(\operatorname{Gal}^{\rm cl}(\beta)\) be the closed partial-flag
gallery scheme in one fixed free ambient module. Adjacent packets
are required to be complementary in their common quotient, as
in Section 4 of
[the positive-braid note](positive_braid_flag_gallery_witt_lifts.md).

We use the following coherent version of its integral braid moves,
proved in [the coherence note, Theorems 1 and 2](positive_braid_gallery_coherence_over_Z.md):

**(C)** For equal positive words \(\beta,\gamma\) in the same
positive braid monoid, the elementary braid-move isomorphisms
induce a path-independent isomorphism
\[
 T_{\beta,\gamma}:\operatorname{Gal}^{\rm cl}(\beta)
                  \xrightarrow{\sim}
                  \operatorname{Gal}^{\rm cl}(\gamma).
 \tag{3}
\]
It is defined over \(\mathbf Z\), commutes with base change,
satisfies \(T_{\gamma,\delta}T_{\beta,\gamma}=T_{\beta,\delta}\),
and is the identity for equal source and target words. Each
local move preserves all flag terms outside its changing block,
as well as its endpoint flags. Packet dimensions follow the
strands.

The one-variable theorem already supplies an integral lift of any
one actual closed gallery in this situation: its positive braid
contains a positive full twist. See
[the Puiseux full-twist note](puiseux_full_twist_actual_norm_residue_lifts.md).
The new use of (C) is to make that choice compatible over the
whole parameter disk, including wall-order changes.
When there is only one primitive packet, no braid input is needed:
use the constant free packet on its actual strict height subgraph,
extended by zero.

**Theorem.** Under the analytic and actual norm
hypotheses of Section 1, after the indicated discrete complex
exclusion and a local product shrinking, there exists an ordinary
constructible subsheaf
\[
 \widetilde{\mathcal F}\subset (W(k)^N)_{B\times(-\epsilon,\epsilon)},
 \qquad
 \widetilde{\mathcal F}\otimes^L_{W(k)}k\simeq\mathcal F,
 \tag{4}
\]
with finite free stalks and the actual attachment maps after
reduction. Its characteristic-zero fiber has no additional
microsupport and retains the generic microranks, including
tests with nonzero parameter covector. The construction works
in every residue characteristic and does not refine identical
packets into artificial distinct sheets.

## 3. Uniform positivity and the allowed wall changes

Continue the labels around one base circle
\(z=\rho^e e^{i\theta}\). Uniformly on a smaller parameter disk,
(2) gives
\[
 \partial_\theta\arg(H_i-H_j)
       =\frac{m_{ij}}e+
         \frac1e\operatorname{Re}
               \left(w\frac{\partial_wU_{ij}}{U_{ij}}\right)>0
 \tag{5}
\]
for every sufficiently small positive \(\rho\). At a real-height
crossing this implies
\[
 \partial_\theta\operatorname{Re}(H_i-H_j)
       =-\operatorname{Im}(H_i-H_j)\,
                     \partial_\theta\arg(H_i-H_j)\ne0.
 \tag{6}
\]
Every crossing is positive and transverse in the angular
direction. In particular no pair of angular crossings can be
created or annihilated as the radius and parameter vary.

Divide each pair's real wall equation by \(\rho^{m_{ij}}\).
Its leading angular zeros are simple. There are finitely many
jointly real-analytic angular root functions
\(\theta_b(\rho,s)\), with no other roots for sufficiently
small \(\rho\). Unlike the argument in
[the earlier dense-real-open note](bidisk_generic_parameter_gallery_witt_lift.md),
we do not exclude the loci where different root functions meet.

Choose one base cut \(\theta_0\) avoiding every leading pair
wall at the central parameter. After shrinking \(S\), it
avoids them for every \(s\) and every small \(\rho\). The
real ordering at this cut is constant. Thus all diagrams are
based in the same ordered configuration chamber, which is
contractible. Their based positive braid is one fixed element
\(\beta\). No arbitrary conjugation or cyclic-cut transport
is required.

At a generic change of angular order, two independent equal-height
pairs commute, or three real heights coincide and give the two
positive words \(\sigma_j\sigma_{j+1}\sigma_j\) and
\(\sigma_{j+1}\sigma_j\sigma_{j+1}\). Independent pairs occur
at different heights and affect disjoint flag ranks. In a
three-packet event, (6) makes all three angular derivatives
distinct. All three orders reverse across the event, so each
nearby resolution is a reduced reversal, not a word with an
inverse pair.

The same description handles higher or persistent coincidences
without a transversality assumption in the parameter. At a
fixed \(\rho>0\), choose a short angular interval around
each coincident event, with regular endpoints. Every pair in
one equal-height block crosses exactly once in that interval,
and no other pair enters it after a local shrinking. Any
resolution is a reduced block reversal. Its reduced words are
related by the positive braid relations; different equal-height
blocks commute. This local description also applies when the
coincidence persists on an open parameter set. It does not
require perturbing the actual primitive functions or their
packet multiplicities.

## 4. The actual flags obey those transports

At every event with \(\rho>0\), the actual norm is apartment
regular on a neighborhood in the whole bidisk. A common
splitting basis reduces to a basis of the fixed residue phase.
Within a coincident-height quotient it gives complementary
packet subspaces. Since every pair changes angular order, the
flags at the two ends of the small interval are opposite
partial flags in that quotient.

These two endpoint flags determine the packet decomposition
uniquely, by the transverse intersections of opposite prefixes.
Every reduced refinement is its corresponding coordinate
partial-flag gallery. Consequently the actual field-valued
galleries on the two sides of a wall-order change are related
by exactly the integral formulas underlying (3). The surviving
partial flag at the coincident event is the common one under
all these refinements. This is stronger than knowing merely
that the two braid words are equal.

Put \(P=(0,\rho_0)\times S\). Strict wall-order regions carry
locally constant actual flags. The local comparison just proved
identifies their resolved galleries at every change of ordering,
including higher and persistent coincidences. Because \(P\)
is connected, and because (C) makes the identifications
independent of the chain of moves, every actual gallery is the
transport of any one reference gallery. The initial flag at
the fixed angular cut is the same actual subspace flag throughout
\(P\).

Lift the reference closed gallery to \(W(k)\) by the
one-variable full-twist theorem. Transport this lift by (3).
All operations are transverse sums and intersections inside
the same ambient \(W(k)^N\). They do not replace that ambient
module or introduce transition automorphisms. Base-change
compatibility and the preceding comparison show that each
transported gallery reduces to the actual prescribed one.

Near a simultaneous event, the opposite lifted endpoint flags
again determine one packet decomposition. All lifted reduced
refinements are its coordinate flags, so their common surviving
partial flag is independent of the chosen approach. This is
the needed compatibility at the parameter discriminant.

## 5. Finiteness, stalks, and the parameter covectors

There are only finitely many angular root functions. Their
equalities and inequalities have a finite local subanalytic
stratification. The crossing number is uniformly bounded
(indeed every positive resolved word represents the same
\(\beta\)), so only finitely many resolved words occur.
Condition (C) assigns one fixed lifted gallery to each such
word. Higher coincidences use their finitely many partial-flag
mergers. Thus this prescription uses finitely many actual
submodules of \(W(k)^N\) on finitely many subanalytic pieces.

Keep the original strict height functions
\(\operatorname{Re}H_i(w,s)\), and assign the corresponding
lifted flag step at each point off \(D\). At \(D\), assign
zero for \(t\ge0\) and \(W(k)^N\) for \(t<0\).
Define sections to be locally constant ambient sections that
lie in the assigned submodule at every point.

These assignments are the stalks of that subsheaf. At a strict
height front the smaller flag step is contained in all nearby
allowed steps. At an angular or parameter wall, the surviving
partial flag is common to all nearby refinements by Section 4.
At \((0,s,0)\) the assigned stalk is zero. At negative or
positive central height it is locally full or zero, respectively,
because \(H_i\to0\) uniformly in \(s\). These checks also
show that every attachment map is the indicated inclusion into
the constant ambient module. The stalks are finite free and
their reduction, including every attachment, is exactly
\(\mathcal F\). This proves (4).

Finally take any local Morse test in the full space
\(B\times\mathbf R\), allowing a covector with a nonzero
\(ds\)-component. Finite constructibility and finite free
stalks give a perfect Witt complex computing that test, with
derived reduction equal to the corresponding test of
\(\mathcal F\). Derived Nakayama preserves every vanishing
test. A perfect Witt complex whose reduction is \(k^b\) in
one degree is \(W(k)^b\) in that degree, as follows by taking
a minimal finite free complex over the local ring.
It therefore excludes extra parameter microsupport at the
central divisor as well as elsewhere. This argument uses the
full family sheaf (4); the collection of its separate
one-variable fibers would not suffice.

The passage from an actual generic divisorial cotangent cluster to
these analytic and norm hypotheses is detailed in
[the geometric reduction note](generic_divisorial_norm_residue_puiseux_reduction.md).

The theorem is local on the parameter disk. It prescribes neither
a chosen characteristic-zero smooth microlocal character nor
global descent along the singular divisor, and it does not
supply a comparison with holomorphic quantization.
