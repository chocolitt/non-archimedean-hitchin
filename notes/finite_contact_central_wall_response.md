# Central wall corrections at arbitrary finite tangencies

September 2, 2026.

The mod-two flowout construction in
[the fold note](fold_tangency_chain_response.md) works at every finite
order of tangency, including a cusp of the projection of the joint to
the space of flow lines. The output coefficient is determined by the
sign of a defining function at the two ends of a trajectory. Critical
values of the flowout map contribute no additional wall.

This is a local statement with a proper flowout and a fixed flat
coefficient in an abelian root group. Centrality relative to the other
incoming factors makes it an exact sheaf-gluing statement. The last
section explains its use in successive central quotients.

## 1. A compact flow box and the degree calculation

Let \(M\) be a real analytic \(d\)-manifold, \(V\) a nonvanishing
analytic vector field, and \(J=\{p=0\}\) a smooth analytic hypersurface,
so \(dp\ne0\) on \(J\). Take a compact flow box
\[
 B=[v_-,v_+]\times\Sigma,\qquad V=\partial_v,
 \tag{1}
\]
where \(\Sigma\) is a compact ball. The same construction permits a
positive multiple of \(\partial_v\). Assume \(p\) is nonzero on the
entry and exit faces and that \(J\) meets the lateral boundary
transversely. These conditions concern a compact box inside a chart;
all the functions and the flow extend to a neighborhood of it.

Assume every zero of \(p(v,\sigma)\) on a trajectory has finite order.
The entry sign
\[
 \eta_-(\sigma)=\mathbf1_{\{p(v_-,\sigma)>0\}}
 \tag{2}
\]
is locally constant, hence constant when \(\Sigma\) is connected.
The initial correction is zero.

Form the compact \(d\)-dimensional manifold with corners
\[
 D=\{(u,\sigma,v):(u,\sigma)\in J\cap B,\quad u\le v\le v_+\}
 \tag{3}
\]
and the proper map
\[
 \Phi:D\longrightarrow B,\qquad (u,\sigma,v)\longmapsto(v,\sigma).
 \tag{4}
\]
The boundary \(v=u\) maps isomorphically to \(J\cap B\).
The boundary \(v=v_+\) maps to the exit face, and the remaining boundary
maps to the lateral boundary. Thus every boundary component except
the source maps to \(\partial B\). Equivalently, (4) is a map of
relative chain pairs with target \((B,J\cup\partial B)\).

**Finite-contact response.** The pushforward of the mod-two relative
fundamental class of \(D\) is represented by the region
\[
 \Omega=\{(v,\sigma)\in B\setminus J:
       \mathbf1_{\{p(v,\sigma)>0\}}+\eta_-(\sigma)=1\}.
 \tag{5}
\]
Its top-dimensional multiplicity away from \(J\) is
\[
 N(v,\sigma)=
 \mathbf1_{\{p(v,\sigma)>0\}}+
 \mathbf1_{\{p(v_-,\sigma)>0\}}\quad\text{in }\mathbf F_2.
 \tag{6}
\]
In particular \(\partial[\Omega]=[J\cap B]\) relative to
\(\partial B\). There is no additional boundary on the caustic of
\(\Phi\).

To prove this, first take a transverse parameter \(\sigma\) for which
all zeros of \(p(u,\sigma)\) are simple. At an output point outside
\(J\), the preimages in (4) are exactly the zeros with \(u<v\).
Each is a regular preimage and contributes one to the mod-two degree.
Each simple real zero changes the sign of \(p\), proving (6) there.
Regular parameters are dense: they are the regular values of the
smooth projection \(J\cap B\to\Sigma\), with the boundary excluded
from the interior calculation.

The degree of a proper map between manifolds of the same dimension
is locally constant away from the image of the domain boundary.
Here that boundary image is contained in \(J\cup\partial B\).
Consequently the calculation at regular values extends across all
critical values in the interior of \(B\setminus J\). This proves
(5)--(6), including the assertion about the boundary. This equality
is an equality of relative fundamental classes, or of geometric
top-dimensional chains described by their local multiplicities;
it does not assign the Euler characteristic of a special fiber
as the wall coefficient.

At a source zero of order \(m\), its local degree contribution is
\(m\bmod2\). A small perturbation replaces it by simple zeros whose
parity is fixed by the signs at the two ends of a small interval.
Even contacts therefore contribute zero, and odd contacts contribute
one. Set-theoretic counting at a degenerate fiber would give one in
both cases and is incorrect for even contact.

## 2. Why the local hypotheses hold at a finite contact

Suppose \(x_0\in J\) has contact order \(m\):
\[
 Vp(x_0)=\cdots=V^{m-1}p(x_0)=0,\qquad V^mp(x_0)\ne0,
 \tag{7}
\]
with the first string empty for \(m=1\). An analytic flow box puts
\(V=\partial_v\). After shrinking, \(\partial_v^mp\) is nonzero
throughout the box. Rolle's theorem then bounds the number of distinct
zeros on each trajectory by \(m\). In particular no trajectory is
contained in \(J\).

Choose \(v_-<0<v_+\) sufficiently close to the contact, with the
central trajectory nonzero at both ends. Then shrink the transverse
ball so that the entry and exit remain disjoint from \(J\).
A generic smaller transverse radius makes the lateral boundary
transverse to \(J\). This gives precisely the compact construction
in §1. No classification of singularities or globally transverse
vector field is used.

More generally, on a compact flow box with finite contacts, finitely
many neighborhoods where some \(\partial_v^mp\) is nonzero give a
uniform finite bound on the number of intersections, by the same
Rolle argument. The bound is for this fixed compact source problem.

The entry condition matters. If \(J\) meets the entry face, the boundary
of the source there also flows into the interior. Formula (6) still
describes the change of sign away from these exceptional entry
parameters, but its second term has a propagated interface.
That interface must be retained as incoming boundary data; it cannot
be discarded while asserting that the sole interior boundary is \(J\).

Compactness/properness also matters. On a circle with \(V=\partial_v\)
and \(p=\sin v\), every contact is transverse, but the unrestricted
forward flowout \(J\times[0,\infty)\) has infinitely many preimages
over an ordinary point. Its mod-two pushforward is not defined by
the argument above. A finite causal flow box avoids this issue.

## 3. The cusp explicitly

On the three-dimensional carrier take
\[
 p(v,a,b)=v^3+av-b,\qquad V=\partial_v.
 \tag{8}
\]
Here \(J=\{b=v^3+av\}\) is smooth, since \(\partial_b p=-1\).
The projection of \(J\) to \((a,b)\) has its cusp at the origin:
\[
 a=-3u^2,\qquad b=-2u^3,\qquad 4a^3+27b^2=0.
 \tag{9}
\]
The contact order at the cusp is three.

Take \(v_\pm=\pm\epsilon\), \(|a|<\epsilon^2/4\),
and \(|b|<\epsilon^3/4\), or a smaller transverse ball. Then
\(p(-\epsilon,a,b)<0<p(\epsilon,a,b)\). The flowout map is
\[
 \Phi(u,a,\tau)=(u+\tau,a,u^3+au),\qquad \tau\ge0,
 \tag{10}
\]
with the compact truncation from §1. Its Jacobian vanishes precisely
where \(3u^2+a=0\).

When \(4a^3+27b^2<0\), there are three simple real zeros
\(u_1<u_2<u_3\), and
\[
 N(v,a,b)=
 \mathbf1_{\{v>u_1\}}+
 \mathbf1_{\{v>u_2\}}+
 \mathbf1_{\{v>u_3\}}
 =\mathbf1_{\{v^3+av-b>0\}}.
 \tag{11}
\]
In the region with one real zero the same formula holds. At a fold
of the cusp two contributions merge with even local degree and
cancel. At the cusp three merge with odd local degree. Thus the
output is the single region \(\{p>0\}\), with its smooth boundary
\(J\); the cusp curve and its forward flow create no extra boundary.

## 4. Central coefficients and actual local gluing

Let \(z(c)=I+cE_{ik}\) be a root map with fixed coefficient \(c\) in
characteristic two. Assume it is an allowed lattice automorphism
throughout the chart and commutes with the other factors in this
local interaction. Give the source \(J\) this flat coefficient.
The outgoing coefficient is
\[
 c\,N(v,\sigma).
 \tag{12}
\]
An existing flat incoming coefficient \(d\) changes this to
\(d+cN(v,\sigma)\).

For any three points in order on a trajectory, outside \(J\),
\[
 N(v_0,v_2)=N(v_0,v_1)+N(v_1,v_2).
 \tag{13}
\]
Since \(z(c)z(d)=z(c+d)\), the corresponding root maps compose
exactly. Changes of flow-box coordinates, subdivisions, and passage
through higher-contact strata introduce no extra factor.

For the original \(12,23,13\) interaction, use the notation
\(p,q,X,Y,Z\) of the fold note, with
\[
 M=\{p+q=0\},\quad J=\{p=q=0\},\quad
 X=x_{12}(a),\quad Y=x_{23}(b),\quad Z=x_{13}(ab).
 \tag{14}
\]
The hypothesis that \(dp,dq\) are independent is unchanged by any
degeneracy of the outgoing field. When the entry sign is negative,
(5) gives exactly \(\{p+q=0,p>0\}\). The five chamber gauges in
§4 of that note therefore give actual ordinary lattice-sheaf descent
without alteration. Their transition maps are \(G_{C'}G_C^{-1}\);
every loop product telescopes, including at higher tangencies and
cusps. Positive entry sign uses the opposite half-wall and the
opposite ordering of the incoming factors. The normal wall
configuration depends on \(p,q\), not on the order of contact of \(V\).

Thus the conclusion is stronger than a boundary calculation for
chains: in this central interaction it supplies the same strict
local sheaf presentation through all finite-contact strata.

## 5. Noncentral transport and successive central quotients

The parity formula presupposes that different source points carry
the same flat coefficient in a common abelian group. If intervening
transport conjugates that coefficient nontrivially, two emissions
with the same original root label need not cancel.

For example, in rank four over a characteristic-two coefficient ring,
put \(Z=x_{13}(c)\) and \(H=x_{34}(d)\). Direct multiplication gives
\[
 ZHZ=H\,x_{14}(cd),\qquad [Z,H]=x_{14}(cd).
 \tag{15}
\]
Discarding the two \(13\)-emissions by parity would lose the
\(14\)-correction. With action labels its coefficient has the sum
of the two actions, so the new root generally has a different
carrier. The problem is transport of the coefficient, not a new
caustic boundary for the old carrier.

There is a precise order-by-order remedy. Suppose
\(G=G^1\supset G^2\supset\cdots\) is a filtered positive-gain group
with
\[
 [G^a,G^b]\subset G^{a+b}.
 \tag{16}
\]
Then
\[
 A_n=G^n/G^{n+1}
 \tag{17}
\]
is central in \(G/G^{n+1}\). For \(G=1+\mathcal A\) over
\(\mathbf F_2\), with a multiplicative positive filtration on
\(\mathcal A\), it is an additive \(\mathbf F_2\)-vector space.
At a step correcting order \(n\), the flowout proof applies
coefficientwise in \(A_n\): conjugation by positive lower-order
transport changes an order-\(n\) coefficient only at order \(n+1\).
Hence finite-contact caustics cause no additional obstruction in
this successive central correction.

If there is also a degree-zero group, such as nontrivial changes
of basis within a Milnor block, its conjugation action on \(A_n\)
need not vanish. The correct coefficients then form the associated
local system, and the chain must use its parallel transport.
In a trivialized flow box the proof remains valid for a flat
section of that system. Centrality cannot be inferred merely by
ignoring the degree-zero action.

This removes noncommutativity from the stated local calculation
at each fixed order. It does not supply the higher-order source
chains, prove their boundary compatibility, or ensure proper,
finite flowouts for all new action labels. Those remain separate
requirements for a convergent global construction.
