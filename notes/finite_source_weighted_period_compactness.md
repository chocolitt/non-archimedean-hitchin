# Compactness of connector labels at bounded weighted length

September 2, 2026.

For linear continuation, one can remove the gradient-path hypothesis
from the label-finiteness estimate. A path of ordered spectral
endpoints with bounded weighted projected length can acquire only
finitely many connector homology classes. Its complex action need
not be monotone.

This supplies compactness for a proposed rootwise causal relation.
It does not on its own supply a sheaf propagator through ramified
packets. The distinction matters when several root blocks are
present.

## 1. The ordered-pair space and the weight

Let \(Y\) be compact and smooth, let \(\pi:Y\to X\) be finite, and
let \(Y\subset T^*X\) be the given embedded spectral variety. Write
\(\lambda_Y\) for its closed complex Liouville form. Put
\[
 P=(Y\times_XY)_{\mathrm{red}},\qquad q:P\to X,
 \qquad p_s,p_t:P\to Y.
 \tag{1}
\]
We use the underlying compact analytic space; smoothness of \(P\)
is not required. At \(p=(y_t,y_s)\), let
\[
 \ell_p=\xi(y_t)-\xi(y_s)\in T^*_{q(p)}X,\qquad
 a(p)=\|\operatorname{Re}\ell_p\|.
 \tag{2}
\]
The metric is Hermitian. Thus, for a real tangent vector \(v\),
\[
 |\ell_p(v)|\le a(p)\|v\|.
 \tag{3}
\]
Embeddedness gives
\[
 a^{-1}(0)=\Delta_Y\subset P.
 \tag{4}
\]
One can instead use the closure of the distinct-pair locus and
intersect its zero set with the diagonal; the proof is identical.

For a continuous piecewise smooth stratified path \(p(t)\) in \(P\)
whose projection is rectifiable, define
\[
 \mathcal L(p)=\int a(p(t))\,|d(qp)(t)|.
 \tag{5}
\]
Each path in the statement may have finite ordinary projected length
depending on the path; no uniform bound on that unweighted length is
assumed. The estimates also apply to closures of sets of such paths.

The closed difference form is
\[
 \alpha=p_t^*\lambda_Y-p_s^*\lambda_Y.
 \tag{6}
\]
Its local primitive along a pair of source primitive charts is the
difference of the two primitives. Formula (3) gives
\[
 \left|\int_p\alpha\right|\le\mathcal L(p).
 \tag{7}
\]
Here integration can equivalently be defined by analytic continuation
of these local primitives.

## 2. An exact neighborhood of coinciding endpoints

Choose a metric on the compact manifold \(Y\) and a uniform short
geodesic neighborhood of its diagonal in \(Y\times Y\). For pairs
in this neighborhood there is a distinguished short connector.
The function
\[
 A(y_t,y_s)=\int_{\text{short connector }y_s\to y_t}\lambda_Y
 \tag{8}
\]
satisfies
\[
 dA=\operatorname{pr}_t^*\lambda_Y-
            \operatorname{pr}_s^*\lambda_Y,\qquad A|_\Delta=0.
 \tag{9}
\]
Indeed, locally both endpoints lie in one primitive ball, and (8)
is the difference of that primitive at the endpoints. These local
identities agree because the specified short connectors are
homotopic inside such balls.

Restrict (8) to \(P\). Choose nested neighborhoods
\[
 Z=\Delta_Y\subset\operatorname{Int}T_0
       \subset T_0\subset N_1\Subset N_2
 \tag{10}
\]
inside its domain, where \(T_0\) is closed and \(N_1,N_2\) are open.
The closures are taken in \(P\). The function \(A\) is defined on
a neighborhood of \(\overline N_2\).

There is a stronger topological fact here. The two endpoint maps
\(N_2\to Y\) are homotopic through their short connectors. Therefore
the homomorphism
\[
 (p_t)_*-(p_s)_*:H_1(N_2;\mathbf Z)\longrightarrow H_1(Y;\mathbf Z)
 \tag{11}
\]
is zero. Excursions in \(N_2\) produce no new connector homology
class, not merely a class with zero complex period.

Choose these neighborhoods and the coordinate domains below
subanalytically, with defining data extending past their compact
closures. There are then only finitely many connected components of
the overlaps used below. For example, an analytic metric and small
distance tubes about the diagonal give such neighborhoods.

## 3. A uniform fact about a finite map

**Small-component lemma.** For every \(\varepsilon>0\) there is
\(\delta>0\) such that every connected subset of
\(q^{-1}(B_\delta(x))\), for every \(x\in X\), has diameter less
than \(\varepsilon\) in \(P\).

Choose any metric on the compact space \(P\). If the assertion
failed, there would be radii tending to zero, centers tending to
\(x\), and connected subsets of diameter at least
\(\varepsilon\). Their closures are connected compact subsets.
A subsequence has a Hausdorff limit which is connected, still has
diameter at least \(\varepsilon\), and lies in the finite fiber
\(q^{-1}(x)\). This is impossible.

In particular, for the disjoint compact sets
\(T_0\) and \(P\setminus N_1\), there is \(\delta_*>0\) such that
every path from \(T_0\) to \(P\setminus N_1\) has projected length
at least \(\delta_*\).

This last assertion is about paths, not distances between projected
sets. Those projected sets can intersect. A finite ramified map
nevertheless cannot move a connected lifted path between separated
source clusters while its entire projected image has arbitrarily
small diameter.

## 4. Compressing shallow excursions

Set
\[
 a_*=\min_{P\setminus\operatorname{Int}T_0}a>0,\qquad
 e_*=a_*\delta_*>0.
 \tag{12}
\]
Consider a path with \(\mathcal L(p)\le L\).
Whenever it reaches \(T_0\), absorb the whole following segment up
to its first exit from \(N_1\), or up to its endpoint if no exit
occurs. Each absorbed segment lies in \(\overline N_1\subset N_2\)
and uses the one primitive (8).

Each absorbed segment that exits costs at least \(e_*\). To see
this, take its last visit to the closed set \(T_0\) before the exit.
The remaining subpath has weight at least \(a_*\) and projected
length at least \(\delta_*\). Distinct exiting segments use disjoint
parts of the original path.

There are consequently at most
\[
 1+L/e_*
 \tag{13}
\]
absorbed segments. Every remaining segment stays outside \(T_0\),
and their total projected length is at most \(L/a_*\).

This procedure retains every shallow return and every grazing
contact inside an absorbed segment. It is a compression of the
whole path, not a first-exit truncation of a chain, and it creates
no grazing boundary face.

Choose a finite sufficiently small base cover. Each ordered
source-cluster part of its inverse image lies in a product of two
contractible primitive neighborhoods in \(Y\). Refine by inner
coordinate domains with compact closure in those outer domains.
Let \(\delta_B>0\) be a Lebesgue radius for the inner base cover.
A remaining segment of projected length less than \(\delta_B\)
lies in one such base domain, and its connected lift lies in one
of its ordered source-cluster parts.

Divide all remaining segments at this length scale. Together with
the absorbed segments, this writes the path using at most
\[
 C_0+C_1L
 \tag{14}
\]
pieces from a fixed finite family of primitive domains. One can take
constants depending only on \(a_*,e_*,\delta_B\); their precise
values are immaterial. This proof works across arbitrary
ramification.

## 5. Finitely many genuine connector labels

Give the initial and final endpoint charts fixed connector frames.
On each primitive domain use its specified local connector frame.
The change of frames on an overlap is locally constant with values
in \(H_1(Y;\mathbf Z)\), or in its chosen quotient of period labels.
There are finitely many possible changes, since the domain family
and the connected components of its overlaps are finite.

The domain \(N_2\) has such a frame by the short connectors and
(11). Its use does not introduce an arbitrary closing path.

**Weighted-length finiteness theorem.** Fix finitely many initial
connector labels and \(L<\infty\). Ordered-pair paths with
\(\mathcal L\le L\) have only finitely many final connector labels
in the fixed endpoint chart frames.

Indeed, (14) bounds the number of letters in the transition word,
and the alphabet of transition classes is finite. This proves
finiteness even in \(H_1(Y;\mathbf Z)\), before applying the complex
period homomorphism. An additional integral circle shift can be
retained in the connector framing in exactly the same way.

In terms of a period cover of \(P\), bounded weighted length from
a compact finite collection of lifted source charts has relatively
compact reachable set. Only finitely many lifted endpoint domains
occur, and each has compact closure inside a lifted outer
trivialization. This is not a claim that the full period group is
discrete as a subset of \(\mathbf C\).

## 6. Consequences for positive continuation

For a cone-admissible positive root velocity as in
[the angular note](finite_action_angular_thickening.md),
\[
 \|V\|\le C a,\qquad
 \operatorname{Re}(e^{-i\theta}\ell(V))\ge c a^2,
\]
its rotated action mass \(A_{\rm mass}\) satisfies
\[
 \mathcal L(p)\le(C/c)A_{\rm mass}.
 \tag{15}
\]
Thus the theorem applies to these trajectories, including the
constant base velocities used in intercluster Milnor packets.
Unlike the tree estimate, the proof does not require that an
incoming connector was itself generated by a tree.

More generally, any proposed causal continuation satisfying
\[
 a(p)\,|dx|\le C\,|du|
 \tag{16}
\]
for its increasing clock \(u\) has only finitely many reachable
connector labels in a bounded time interval.

Suppose the initial actions lie in a compact positive part of the
chosen ray, and all subsequent action increments lie in the
initial fixed angular cone. At fixed total bound, the theorem
produces a finite list of possible diagonal endpoint labels.
Their full actions are actual periods. First form that list, then
shrink the cone to exclude its nonzero periods using
\(\Gamma\cap e^{i\theta}\mathbf R=\{0\}\).
No positive path in the smaller cone can reach a coinciding
endpoint, even as a limit. Compactness then gives a positive
lower bound for the ambient covector norm on its reachable
closure.

The order of these choices is noncircular: the neighborhoods,
weighted-length constants, and admissibility constants are fixed
before the finite list and before the final angular shrinking.

## 7. A genuine contraction in the unramified scalar case

Here is a case in which compactness does lead to the required
cochain homotopy. Suppose all paths under consideration stay in
an unramified ordered-pair region, with its genuine connector
cover. There the full action \(Z\) is a local holomorphic function
and \(\ell=dZ\).

On its alignment locus \(\eta Z=0\), put
\[
 V=\frac{\operatorname{grad}\operatorname{Re}(e^{-i\theta}Z)}
                {a^2\cos\theta}.
 \tag{17}
\]
Then
\[
 dZ(V)=\frac{e^{i\theta}}{\cos\theta},\qquad
 d(\operatorname{Re}Z)(V)=1,\qquad d(\eta Z)(V)=0,
 \qquad a\|V\|=1/\cos\theta.
 \tag{18}
\]
The coefficients are the supplied locally constant scalar root
coefficients; any orientation issue disappears over \(k\).

For a compact source in the positive band
\(a_0<\operatorname{Re}Z\le b_0\), flow for time
\(b_0-a_0+\epsilon\). The weighted-length theorem prevents escape
through infinitely many connector labels. If the reachable
closure remains unramified, (17) is smooth there, and the
preceding generic-angle argument prevents a zero of its
denominator. The flow therefore exists for the entire stated
time and preserves the exact alignment locus.

The coefficient at the terminal point is zero in the band,
on a whole collar. Proper pushforward of the product prism gives
\[
 \partial K+K\partial=1+T,\qquad T=0
 \tag{19}
\]
on the band coefficient chains. Thus a supplied finite closed
two-chain has the actual filling \(K(C)\). Common faces have the
same field, the same label transport, and the same prism, so
their cancellations in (19) are literal.

This proves a finite-source contraction in that unramified case.
It does not use the incorrect statement that every closed causal
preorder has a constant-sheaf propagator.

## 8. The remaining sheaf-theoretic step at ramification

For separated endpoint clusters the local aligned gain sheaf has
the bound proved in
[the packet microsupport note](aligned_gain_packet_microsupport.md):
\[
 \xi=-\tau\,\operatorname{Re}\ell+\sigma\,\eta\ell,
 \qquad \tau\ge0.
 \tag{20}
\]
The full Milnor packet is necessary. Passing to the normalization
of the ordered-pair space and simply following (17) can introduce
spurious critical points: the projection to the base may ramify
even though the ambient covector \(\ell\) is nonzero.

There is a rigorous sheaf propagation theorem available without
choosing one global vector field. Theorem 2.9 and Corollaries
2.10--2.11 of
[Jubin--Schapira, *Sheaves and D-modules on Lorentzian manifolds*](https://webusers.imj-prg.fr/~pierre.schapira/ResPapers/ShvDmodCausal.pdf)
use closed causal preorders, properness of the time projection on
the causal past of every compact set, and avoidance of the
appropriate polar cones by microsupport. Under the two-sided
hypotheses the derived restriction to a time slice is an
isomorphism. This supplies compatible continuation maps at the
derived sheaf level; unrelated local flow choices are unnecessary.
The paper also corrects the older automatic-propagator claim.

The weighted-length theorem proves the required finite-label
compactness for a ROOTWISE causal relation satisfying (16).
Two additional assertions are not proved here:

1. The descended ramified packet bands must realize a causal
   sheaf object to which that theorem applies, with the actual
   coefficient restriction maps on all spatial faces.
2. Its causal relation must preserve the rootwise estimate (16).
   A broad cone on the base chosen to accommodate several roots
   uses the smallest of their covector norms. It can permit one
   coefficient to move rapidly because a different root is close
   to coinciding endpoints. Such motion is not bounded by the
   weight of the transported root, so (16) cannot be inferred
   from that broad cone without an additional argument.

The established common-\(Q\) box gives an actual product-prism
identity for one complete packet with its incoming data. It does
not identify the side faces of boxes using different packet
fields. To finish the general step one needs either the specified
global causal realization, or a compatible system of local prism
homotopies, including their overlap homotopies. Compactness of the
possible labels proves neither assertion by itself.

Finally, the conclusion concerns the supplied aligned source class.
It does not show that projecting a class in the full central
matrix sheaf to alignment packets detects that class faithfully.

## 9. A band needs only finite-time continuation

The [finite-band torsion argument](finite_packet_band_acyclicity.md)
reduces the required continuation interval to one band width.
For the sliding band
\[
 Q_\epsilon(d)=B(d)/B(d+\epsilon),
\]
the family of persistence maps from \(d+h\) to \(d\), for
\(0\le h\le\epsilon\), begins with the identity and ends with
zero. If its properly descended derived global sections are
locally constant throughout that interval, the family forces
them to vanish. Thus a future causal realization needs a finite
budget in (16), not continuation to infinite physical action.

Local value excision is relevant to building that realization,
but its exact scope should be retained. The positive-height
microsupport of \(Q_\epsilon\) has two endpoint copies of the
action modes, at
\[
 d=\operatorname{Re}Z,\qquad
 d+\epsilon=\operatorname{Re}Z.
\]
Near a fixed \(d_0\), choose a fixed regular gap \(r\) strictly
between \(d_0\) and \(d_0+\epsilon\). On a sufficiently small
parameter neighborhood there is an exact sequence
\[
 0\longrightarrow \frac{B(r)}{B(d+\epsilon)}
  \longrightarrow Q_\epsilon(d)
  \longrightarrow \frac{B(d)}{B(r)}
  \longrightarrow0.
 \tag{21}
\]
Excision at the individual complex critical values can localize
the varying endpoint parts of these two quotients. Contributions
from critical values strictly inside either fixed subinterval
are instead pulled back from the base in the \(d\) direction.
Without an additional argument, (21) is a filtration and need
not have a specified splitting compatible with all comparisons.

In particular, separating distinct phase critical points over
one central value does not by itself split a whole sliding band
or identify the prisms for its two endpoint families. The
weighted-length theorem settles the geometric label budget;
the compatible causal continuation of (21) is still the
coefficient-level construction required in the ramified case.
