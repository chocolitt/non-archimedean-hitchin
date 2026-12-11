# Positive-action flow on the resolved Galois cover

September 2, 2026.

This note proves finite-time continuation for scalar, genuinely labelled
root flows on a compact resolution of the Galois cover. The metric is on
that resolution, not on the base. Its invariance under inertia makes the
flows tangent to every smooth ramification divisor. Consequently an
actual flow starting off ramification cannot acquire a branch hit at
finite positive action, even when its full alignment carrier meets the
branch divisor.

The result supplies proper finite-action flow prisms for flat
coefficients on the resolved cover. It does not identify those flat
coefficient systems with the ordinary Milnor matrix coefficients, or
construct the initial packets at a singular branch point.

## 1. The cover, the metric, and genuine action labels

Let \(X\) be a smooth projective complex surface and let
\(Y\subset T^*X\) be smooth, embedded, and finite over \(X\). Assume its
Liouville form \(\lambda\) is closed. We work on one connected component
of \(Y\); the construction is componentwise if necessary.

Let \(Z_0\to X\) be the normalization in a Galois closure of the cover,
with group \(G\). Choose a smooth projective \(G\)-equivariant resolution
\(Z\to Z_0\), isomorphic over the smooth locus of \(Z_0\). Write
\[
 p:Z\longrightarrow X,\qquad s_i:Z\longrightarrow Y,\qquad
 \pi s_i=p
 \tag{1}
\]
for the base map and the finitely many sheet maps. Put
\[
 \omega_i=s_i^*\lambda,\qquad \alpha_{ij}=\omega_i-\omega_j.
 \tag{2}
\]
Distinct generic sheets have \(\alpha_{ij}\not\equiv0\). Indeed, \(p\)
is étale on a dense open set, and embeddedness distinguishes the two
spectral covectors there.

Choose a real analytic \(G\)-invariant Hermitian metric on compact
\(Z\). For example, average a projectively induced metric over \(G\).
For a fixed angle \(\theta\), set
\[
 \beta_{ij}=\operatorname{Re}(e^{-i\theta}\alpha_{ij}),\qquad
 a_{ij}=\|\beta_{ij}\|,\qquad
 V_{ij}=\beta_{ij}^{\sharp}.
 \tag{3}
\]
The metric and complex structure give the exact identities
\[
 \|V_{ij}\|=a_{ij},\qquad
 \alpha_{ij}(V_{ij})=e^{i\theta}a_{ij}^{\,2}.
 \tag{4}
\]
We use the positive sign: action increases toward the root of a tree.

The **genuine action cover** \(\mathscr A_{ij}\to Z\) has, over \(z\),
homology classes of connectors from \(s_j(z)\) to \(s_i(z)\), together
with an integer circle shift. Its fibers are discrete and countable.
Continuation of endpoints gives its local trivializations and its
covering-space topology. It carries the holomorphic developed action
\[
 \mathcal Z_{ij}([\gamma],n)=\int_\gamma\lambda+n,\qquad
 d\mathcal Z_{ij}=\alpha_{ij}.
 \tag{5}
\]
One may quotient this cover by classes with zero complex action. The
quotient is still understood as a discrete-label cover. It is never
given the topology of a quotient of \(\mathbb C\) by a possibly dense
period subgroup.

Write
\[
 \Gamma=P_\lambda(H_1(Y;\mathbb Z))+\mathbb Z\subset\mathbb C.
 \tag{6}
\]
All possible actions of a fixed ordered pair differ by \(\Gamma\).
Keeping the larger homology-label cover in (5) is harmless for the
finite-source flow theorem.

## 2. The countable set of angles to exclude

For each ordered pair let
\[
 C_{ij}=\{z:\alpha_{ij}(z)=0\}.
 \tag{7}
\]
It is a compact analytic subset with finitely many connected
components. On each connected component, every developed local
primitive of \(\alpha_{ij}\) is constant. Thus the actions of all its
lifts to (5) lie in a single coset \(c+\Gamma\). There are only
finitely many such cosets for each pair.

Let \(D\) be the reduced branch divisor in \(X\), and let \(B\) be its
finite set of singular points, including intersections of distinct
components. For each \(b\in B\), all sheet endpoints over \(p^{-1}(b)\)
belong to the finite set \(\pi^{-1}(b)\). Their genuine connector
actions therefore belong to finitely many more cosets of \(\Gamma\).
This remains true on exceptional divisors of the resolution.

Choose
\[
 -\frac{\pi}{2}<\theta<\frac{\pi}{2}
 \tag{8}
\]
so that the ray \(e^{i\theta}\mathbb R_{>0}\) contains none of the
nonzero numbers in those critical-value and bad-fiber cosets, nor
any nonzero element of \(\Gamma\). Only countably many angles are
excluded.

The zero action is deliberately retained. It includes the actual
coalescence points from which local branch packets originate.
Critical points with distinct spectral endpoints can occur on the
resolved cover; their nonzero actions are covered by the same
exclusion. No assertion that \(C_{ij}\) equals the coalescence locus
is needed.

It follows immediately that
\[
 \{\mathcal Z_{ij}\in e^{i\theta}\mathbb R_{>0}\}
 \cap\bigl(\text{lifts of }C_{ij}\cup p^{-1}(B)\bigr)
 =\varnothing.
 \tag{9}
\]

## 3. The finite-positive-action flow theorem

On \(Z\setminus C_{ij}\) define the action-normalized field
\[
 Q_{ij}=\frac{V_{ij}}{a_{ij}^{\,2}}.
 \tag{10}
\]
Its lift to the action cover satisfies
\[
 \frac{d\mathcal Z_{ij}}{du}=e^{i\theta}.
 \tag{11}
\]

**Theorem.** Let \(K\subset\mathscr A_{ij}\) be compact, and suppose
\[
 \mathcal Z_{ij}(z)=e^{i\theta}A(z),\qquad A(z)\ge A_0>0
 \quad(z\in K).
 \tag{12}
\]
For every \(T<\infty\), the \(Q_{ij}\)-flow exists on
\(K\times[0,T]\). Its trace in the genuine action cover is compact
and disjoint from the critical locus. In particular \(a_{ij}\) has
a positive lower bound on that trace.

In a fixed finite collection of inner and outer primitive charts,
only finitely many continued label branches meet the trace. If \(K\)
is compact subanalytic, the finite-action trace is subanalytic.
These assertions concern the prescribed finite \(T\); no properness
of an infinite-time flowout is asserted.

### Proof: ordinary time and a possible finite action limit

The smooth field \(V_{ij}\) is complete on compact \(Z\). Lift its
trajectory to (5), starting at any point of (12), and let \(\tau\)
denote its ordinary flow time. By (4),
\[
 \mathcal Z_{ij}(\tau)=e^{i\theta}A(\tau),\qquad
 A'(\tau)=a_{ij}^{\,2}\ge0.
 \tag{13}
\]
The trajectory cannot meet \(C_{ij}\) at finite ordinary time, by
uniqueness for the smooth vector field. The initial point is
noncritical by (9).

Suppose, for contradiction, that \(A(\tau)\) has a finite limit
\(A_*>0\). Then
\[
 \int_0^\infty a_{ij}^{\,2}\,d\tau<\infty.
 \tag{14}
\]
The derivative of \(a_{ij}^{\,2}\) along \(V_{ij}\) is bounded on
compact \(Z\). A nonnegative integrable function with this bound tends
to zero. Consequently some sequence of times \(\tau_n\to\infty\)
has \(z(\tau_n)\to z_*\in C_{ij}\).

Choose a contractible coordinate ball about \(z_*\) and a holomorphic
primitive \(H\) of \(\alpha_{ij}\), normalized by \(H(z_*)=0\).
For
\[
 h=\operatorname{Re}(e^{-i\theta}H)
 \tag{15}
\]
the analytic gradient inequality gives, on a smaller ball,
\[
 a_{ij}=\|\nabla h\|\ge c|h|^\beta,\qquad 0<\beta<1.
 \tag{16}
\]
The inequality is local; a primitive on an entire neighborhood of
the global critical component is not being assumed.

### Proof: first-entry trapping

Put \(h_n=h(z(\tau_n))\) and
\(\delta_n=A_*-A(\tau_n)\). Both tend to zero. Until the trajectory
leaves the chosen primitive ball, \(h\) increases by precisely the
increase of \(A\). Its length during this part of the tail is at
most
\[
 \begin{aligned}
 \int\frac{dh}{a_{ij}}
 &\le c^{-1}\int_{h_n}^{h_n+\delta_n}|v|^{-\beta}\,dv\\
 &\le \frac{2}{c(1-\beta)}
              (|h_n|+\delta_n)^{1-\beta}.
 \end{aligned}
 \tag{17}
\]
The integral is finite even when the interval crosses zero. For
large \(n\), the right side is smaller than the distance from
\(z(\tau_n)\), in a fixed inner ball, to the outer boundary.
Therefore the trajectory cannot leave that primitive ball.

The trapped tail has finite length and converges to a critical point.
The previously chosen subsequence shows that this point is \(z_*\).
The tail also remains in a single lift of the contractible primitive
ball, so its developed action extends to \(z_*\), with value
\[
 \mathcal Z_{ij}(z_*)=e^{i\theta}A_*\ne0.
 \tag{18}
\]
This contradicts the critical-value exclusion in §2. Notice that the
trapping argument itself prevents infinitely many period changes in
the tail; no discreteness of the complex period group was used.

Hence \(A(\tau)\to+\infty\). Every prescribed finite increase \(u\)
of action occurs at a finite ordinary time, which proves existence
of the action-normalized flow for all \(u\ge0\) from each point of
(12).

### Proof: compactness, labels, and subanalyticity

The maximal domain of a smooth flow is open. The analytic field
(10), away from its zero denominator, has analytic dependence on
initial points and action time. Pointwise existence just proved
therefore gives a continuous flow map on the whole compact set
\(K\times[0,T]\). Its lifted image is compact. It avoids the
critical locus, so the asserted positive lower bound follows.

For the label assertion, use finitely many inner base charts whose
closures lie inside contractible outer charts. Over each outer
chart the action cover is a disjoint union of trivializations. The
intersection of the compact trace with the preimage of a closed
inner chart is compact, and hence meets only finitely many of
these disjoint open trivializations. This gives finitely many
continued labels without treating \(\Gamma\) as a discrete subset
of \(\mathbb C\).

Finally, the flow is analytic on a neighborhood of
\(K\times[0,T]\). On the finitely many lifted charts just obtained,
the image of a compact subanalytic domain under this proper
analytic restriction is subanalytic. This is a finite-time
argument, and makes no assertion about analytic flows for
unbounded time. \(\square\)

## 4. Smooth ramification is invariant under every root field

Over a smooth point of the reduced branch divisor, the normalized
Galois cover is smooth. In local coordinates the map is
\[
 p(z,w)=(z^\ell,w).
 \tag{19}
\]
The resolution is an isomorphism here. The local inertia generator
acts by \((z,w)\mapsto(\zeta_\ell z,w)\).

Every \(\omega_i\), not just a colliding-sheet difference, has zero
normal component along \(R=\{z=0\}\). Indeed the tautological
formula for \(\lambda\) gives
\[
 \omega_i=
 \xi_{i,1}(z,w)\,\ell z^{\ell-1}\,dz+
 \xi_{i,2}(z,w)\,dw.
 \tag{20}
\]
At a point of \(R\), invariance of the metric under inertia makes
the normal character and the trivial tangent character orthogonal.
Thus (20) implies
\[
 V_{ij}|_R\in TR
 \quad\text{for every ordered pair }(i,j).
 \tag{21}
\]
This does not require the pair to be exchanged by that inertia.

**Corollary.** If \(K\) in the theorem lies off \(p^{-1}(D)\), its
finite-positive-action trace also lies off \(p^{-1}(D)\). The trace
has positive distance from \(p^{-1}(D)\).

The positive aligned locus avoids \(p^{-1}(B)\) by (9). Elsewhere,
(21) and ordinary uniqueness prevent an off-divisor trajectory
from reaching the invariant smooth divisor at a finite ordinary
time. The theorem prevents an infinite ordinary-time limit at a
finite positive action. Compactness then gives the positive
distance assertion.

This applies to a wall already cut at a strictly positive-action
compact source lying off ramification. It does not supply such a
compact source uniformly near every singular branch point.
It also does not exclude trajectories contained in a smooth
ramification divisor whose zero-action end is a singular branch
point. Those trajectories have no off-ramification starting point.
The family of fields, indexed by ordered sheet pairs, is
\(G\)-equivariant, since \(G\) permutes the forms and preserves the
metric.

## 5. A candidate carrier can still meet the branch divisor

The preceding corollary concerns actual generated flowouts.
There is no corresponding branch-avoidance statement for all
points of an alignment carrier.

For example, consider the holomorphic generating family
\[
 \Phi(x,y;u)=\frac{u^4}{4}+\frac{x u^2}{2}+yu,\qquad
 \Phi_u=u^3+xu+y.
 \tag{22}
\]
Its critical locus is a smooth surface, and its cotangent
embedding has covector \((u^2/2,u)\). On the cusp branch,
\[
 x=-3a^2,\qquad y=2a^3,
 \tag{23}
\]
the double critical point is \(u=a\), and the other critical point
is \(u=-2a\). Their critical values and their difference are
\[
 \Phi(a)=\frac34a^4,\qquad
 \Phi(-2a)=-6a^4,\qquad
 \Phi(a)-\Phi(-2a)=\frac{27}{4}a^4.
 \tag{24}
\]
For every \(\theta\), this difference is on the positive
\(\theta\)-ray at arbitrarily small nonzero branch points.
No choice of angle removes these candidate intersections.
The actual resolved-cover flows have the different property
proved in §4: an off-branch generated trajectory cannot reach
them at finite positive action.

The example itself has an actual global local generating family,
so it is not a counterexample to sheaf quantization.

## 6. The chain consequence and its limit

For a compact finite source of chains in the positive aligned
action cover, the theorem gives the usual flow prism with
coefficients transported in any supplied flat coefficient system.
In characteristic two its boundary identity is
\[
 \partial K+K\partial=\mathrm{id}+T.
 \tag{25}
\]
On a common face the same ordered-pair flow gives the same prism.
There is no artificial first-exit cut and hence no unrecorded
grazing shadow face. Proper finite-time pushforward of this
upstairs prism is defined.

Several further identifications would be needed to use (25) as
an ordinary Milnor-lattice correction downstairs. In particular:

* a singular-branch initial packet must be constructed in the
  actual local Milnor coefficient system;
* its several root components must agree with the ordered-pair
  coefficients transported upstairs;
* rootwise prisms must respect the actual matrix composition and
  the relations of a coalescing Milnor block.

Distinct pair fields are not a single isotopy of the base. The
properness theorem therefore does not itself supply those
coefficient identifications or their higher coherence. Finite
type-\(A\) factorization proves the required algebraic identities
once complete compatible incoming data are supplied, but does
not manufacture those data from the scalar flow.

For a concrete off-branch comparison, an Airy thimble change can
have matrix \(C=1+E_{21}\). A supplied external map
\(1+t^nE_{10}\), with a strictly positive gap throughout the local
packet, then obeys
\[
 (1+E_{21})(1+t^nE_{10})
  =(1+t^nE_{10})(1+t^nE_{20})(1+E_{21}).
 \tag{26}
\]
The \(20\) contribution is forced by actual matrix composition;
its connector is the concatenation of the \(10\) and \(21\)
connectors. Rootwise parallel transport of the \(10\) coefficient
alone would omit it, even though no trajectory hits the branch.
Actual full packet and Picard--Lefschetz comparisons determine
this extra contribution. Thus (26) is a reminder to retain that
coefficient structure, not an additional ambiguity after the
full packet has been supplied.
