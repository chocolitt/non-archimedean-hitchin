# A constructible-chain response at an outgoing fold tangency

September 1, 2026.

A generic tangency between the outgoing direction and a two-wall
joint has an explicit local resolution over \(\mathbf F_2\). One
must count the top-dimensional flowout with multiplicity. Two
joining points on the same outgoing trajectory then contribute
twice and cancel. The apparent caustic of the flow parametrization
does not become an additional wall.

The result below includes actual lattice-sheaf gluing maps and
their relations at the codimension-three tangency locus. It treats
one isolated interaction of roots \(12,23,13\), with locally
constant incoming factors. It does not prescribe all incoming
factors of a global scattering construction.

## 1. Calibrated actions and the local lattice

Let \(U\) be a small contractible open subset of a complex surface.
Choose three holomorphic graph primitives \(S_i\), with distinct
covectors \(dS_i\). Choose complex constants \(\gamma_{12}\) and
\(\gamma_{23}\), whose real parts \(n_{12},n_{23}\) are integers.
Set

\[
 A_{12}=S_1-S_2+\gamma_{12},\qquad
 A_{23}=S_2-S_3+\gamma_{23},\qquad
 A_{13}=A_{12}+A_{23}.
 \tag{1}
\]

Thus \(n_{13}=n_{12}+n_{23}\). With \(h_i=\operatorname{Re}S_i\),
the strict periodic graph lattice is

\[
 L_s=\bigoplus_{i=1}^3
 t^{\lfloor s-h_i\rfloor+1}Be_i,\qquad
 B=\mathbf F_2[[t]],\quad K=\mathbf F_2((t)).
 \tag{2}
\]

Suppose the two incoming actions at the central joint lie on
\(e^{i\theta}\mathbf R_{>0}\), with \(\cos\theta>0\).
After shrinking, their original real parts are bounded below by
a positive constant throughout \(U\). Fix incoming coefficients
\(\alpha,\beta\in\mathbf F_2\), and put

\[
 a=\alpha t^{n_{12}},\qquad
 b=\beta t^{n_{23}},\qquad
 X=I+aE_{12},\quad Y=I+bE_{23},\quad Z=I+abE_{13}.
 \tag{3}
\]

These are constant automorphisms of the entire lattice (2).
For example the off-diagonal part of \(X\) raises the additive
norm by \(n_{12}+h_1-h_2=\operatorname{Re}A_{12}>0\).
The other two gains are \(\operatorname{Re}A_{23}\) and
\(\operatorname{Re}A_{13}\). They induce identity on normalized
microstalks. The same proof permits arbitrary constant \(a,b\in K\)
whose valuation gains have these uniform positive bounds.

Put

\[
 p=\operatorname{Im}(e^{-i\theta}A_{12}),\qquad
 q=\operatorname{Im}(e^{-i\theta}A_{23}).
 \tag{4}
\]

Assume \(dp,dq\) are linearly independent. The incoming walls,
joint, and outgoing carrier are

\[
 H_{12}=\{p=0\},\quad H_{23}=\{q=0\},\quad
 J=\{p=q=0\},\quad M=H_{13}=\{p+q=0\}.
 \tag{5}
\]

The output carrier is forced by the full complex additivity in
(1). The product weight is also forced: \(ab\) has exponent
\(n_{12}+n_{23}\), so the outgoing gain is the sum of the two
incoming gains.

## 2. The fold hypothesis and its normal form

Let \(V\) be a nonvanishing local outgoing vector field tangent
to \(M\). The required phase condition is
\(\operatorname{Im}(e^{-i\theta}dA_{13}(V))=0\).
If action is to increase in the forward direction, take its
rotated real part positive.

At a point \(x_0\in J\), suppose

\[
 Vp(x_0)=0,\qquad V^2p(x_0)<0.
 \tag{6}
\]

These are the ordinary nondegenerate fold conditions. Since
\(dp|_{TM}\ne0\), the tangency locus is a smooth curve in \(J\)
near \(x_0\). It has codimension three in \(U\).

There are local coordinates \((v,r,z)\) on the real
three-manifold \(M\) for which

\[
 p=r-v^2,\qquad J=\{r=v^2\},
 \tag{7}
\]

and \(V\) is a positive multiple of \(\partial_v\).
Only a positive reparametrization of the same trajectories is
needed to replace it by \(\partial_v\).

Here is a direct justification. First use a flow box for \(V\).
By (6), the defining function \(p\) is strictly concave in the
flow variable on a smaller box. Its unique critical time depends
smoothly on the two transverse parameters, by the implicit
function theorem. The critical value has nonzero differential
at \(x_0\), because \(dp|_{TM}\ne0\); use it as one transverse
coordinate \(r\). Taylor expansion about the critical time
writes \(p=r-u^2c(u,r,z)\), where \(c>0\). Replacing \(u\) by
\(v=u\sqrt c\) gives (7), and preserves the flow orientation.
In the real analytic case all these changes are analytic.

Choose a small box with incoming face \(v=-\epsilon\) and
\(|r|<R<\epsilon^2\). The function \(p\) is negative on that
face. We first prescribe zero incoming \(13\)-correction there.

## 3. The actual mod-two flowout chain

Emit the coefficient \(ab\) from every point of \(J\) and
transport it in the positive flow direction. In the coordinates
(7), the flowout map is

\[
 \Phi(v_0,\tau,z)=(v_0+\tau,v_0^2,z),\qquad \tau\ge0.
 \tag{8}
\]

Restrict \(v_0,z\) to a compact source patch and restrict the
output to a compact flow box. All boundary faces except
\(\tau=0\) can be placed on the outer boundary of that box.
Thus (8) is a proper map of the relevant relative chain pairs.
Push forward the mod-two fundamental three-chain of its domain.

At a regular output point with \(r>0\), the possible joining
points are \(v_0=-\sqrt r,+\sqrt r\). A joining point contributes
exactly when \(v\ge v_0\). Therefore its top-dimensional
multiplicity is

\[
 \begin{aligned}
 N(v,r,z)
 &=\mathbf 1_{\{r>0,\ v>-\sqrt r\}}
   +\mathbf 1_{\{r>0,\ v>\sqrt r\}}\pmod2\\
 &=\mathbf 1_{\{r>v^2\}}
  =\mathbf 1_{\{p>0\}}.
 \end{aligned}
 \tag{9}
\]

There are no source points when \(r<0\). For \(r>0\), the first
joining point creates the correction; after the second point the
two identical corrections cancel. The output chain is precisely

\[
 [\Omega],\qquad
 \Omega=M\cap\{p>0\},\qquad
 \partial[\Omega]=[J]
 \tag{10}
\]

relative to the outer boundary, with coefficients in
\(\mathbf F_2\). Multiplying by \(abE_{13}\) supplies its root
coefficient.

This is a pushforward of a relative top-dimensional chain, or
equivalently its mod-two local degree. It is not the Euler
characteristic of every fiber of \(\Phi\). Indeed, on the fold
image \(r=0,v>0\), the set-theoretic fiber has one point, but
the top-dimensional degree is zero: two regular preimages have
merged. Assigning that special fiber Euler characteristic as a
wall coefficient would create a spurious contribution on the
caustic.

The underlying topological rules are ordinary relative chain
functoriality and addition of local degrees; see
[Hatcher, §2.1 and Proposition 2.30](https://pi.math.cornell.edu/~hatcher/AT/AT.pdf#page=145).
In this normal form the entire degree calculation is (9).

No orientation choices are needed over \(\mathbf F_2\).
The two contributions have the same weight, not merely the same
unweighted parity: the incoming factors are flat on this
primitive chart, and (1) fixes the same constant output exponent
and coefficient at both joining points.

## 4. Explicit sheaf gluing on the calculated support

The chain (10) gives the output half-wall
\(\{p+q=0,p>0\}\). The two full incoming walls and this half-wall
divide a normal two-plane into five chambers. Their lattice
frames can be given explicitly as follows:

\[
 \begin{array}{c|c}
 \text{chamber}&G\\ \hline
 p<0,\ q<0&I\\
 p<0,\ q>0&Y\\
 p>0,\ q>0&XY\\
 p>0,\ q<0,\ p+q<0&X\\
 p>0,\ q<0,\ p+q>0&XZ .
 \end{array}
 \tag{11}
\]

Each \(G\) is an automorphism of (2) on the whole neighborhood.
For passage from chamber \(C\) to \(C'\), use the actual sheaf
map \(G_{C'}G_C^{-1}\). Direct multiplication gives:

* Across \(H_{12}\), in the direction of increasing \(p\), the
  transition is \(X\) on both sides of \(J\).
* Across \(H_{23}\), in the direction of increasing \(q\), the
  transition is \(Y\) on both sides of \(J\).
* Across \(\Omega\), the transition is \(Z\).
* The other half of \(H_{13}\) has identity transition.

The only multiplication involved is

\[
 XY=YXZ,\qquad Z^2=X^2=Y^2=I,
 \qquad ZX=XZ,\quad ZY=YZ.
 \tag{12}
\]

For example, across the right half of \(H_{23}\) the transition
is \(XY(XZ)^{-1}=Y\), as required.

The frames (11), extended as constant maps on overlap collars,
give ordinary sheaf descent. The resulting sheaf is identified
with \(L\) by \(G_C^{-1}\) on each chamber, including a common
neighborhood model at the joint. Thus this is an actual
constructible lattice-sheaf presentation, with no extra singular
support along any artificial interface.

Every product around a local loop telescopes. In particular the
same five-chamber relation holds on both sides of the tangency
curve and at it. The output support (10) has the smooth boundary
\(J\); it has no extra boundary at the fold locus. Hence no new
root factor is needed at this codimension-three stratum. This
verifies the sheaf-level compatibility, not only the homological
identity \(\partial^2=0\).

If \(V^2p>0\), the same calculation uses the other half-wall
\(\{p+q=0,p<0\}\). One may interchange the two incoming walls
and reverse their matrix order in (11). The coefficient remains
\(ab\), since the central commutator is its own inverse.

## 5. Boundary data, subdivision, and independence of a global flow

For a transverse segment of one trajectory with endpoints
outside \(J\), its intersection count is

\[
 N(v_0,v_1)=
    \mathbf1_{\{p(v_1)>0\}}+
    \mathbf1_{\{p(v_0)>0\}}\pmod2.
 \tag{13}
\]

It follows directly that subdivision is exact:
\[
 N(v_0,v_2)=N(v_0,v_1)+N(v_1,v_2).
 \tag{14}
\]
Since \(x_{13}(c)x_{13}(d)=x_{13}(c+d)\), the corresponding
root maps compose exactly under the same subdivision. The
quadratic contacts at this fold have even local intersection
multiplicity and do not alter this identity.

An already present constant incoming \(13\)-factor
\(I+dE_{13}\) on this same calibrated carrier is handled by
addition: the outgoing coefficient
is \(d+ab\) on \(\Omega\), and \(d\) on the other half of
\(H_{13}\). Its positivity as a lattice map is retained if
that incoming factor is itself allowed on the neighborhood.
It commutes with \(X,Y,Z\), so all the preceding identities are
unchanged.

Formula (13) also explains what is independent of the flow-box
choice. With the same incoming boundary data, the parity is
determined by the side of the smooth joint containing the
endpoint. Positive changes of time parametrization and compatible
local refinements do not alter it. One need not choose an
everywhere transverse outgoing field along the entire joint.
The fold is included in the local continuation rule.

These assertions require the two incoming factors to be
locally constant in this isolated interaction. If their
coefficients change on the tangency stratum, or if other
noncommuting roots also enter there, further local data are
needed.

## 6. The holomorphic example with unavoidable tangency

Use the actual primitives from
[the pseudogradient note, §4](pseudogradient_refinement_geometry.md):

\[
 \widetilde S_3=0,\qquad
 \widetilde S_2=2+i(z^2-1)+w^2,\qquad
 \widetilde S_1=\widetilde S_2+2+z.
 \tag{15}
\]

Write \(z=x+iy\), \(w=u+iv_0\), and take
\[
 x_0:\quad z=0,\qquad w=(1+i)/\sqrt2,\qquad\theta=0.
\]
The incoming actions are \(2,2\) there, and their differentials
are independent in imaginary part. The three spectral covectors
are distinct.

The phase equations are
\[
 p=y,\qquad
 q=x^2-y^2-1+2uv_0,\qquad
 M=\{y+x^2-y^2-1+2uv_0=0\}.
 \tag{16}
\]

Use the positive flat gradient of
\(\operatorname{Re}(\widetilde S_1-\widetilde S_3)\), so that
the \(13\)-action increases in the forward direction. Its real
coordinate velocities are
\[
 \dot x=1-2y,\qquad
 \dot y=-2x,\qquad
 \dot u=2u,\qquad
 \dot v_0=-2v_0.
 \tag{17}
\]
It preserves \(p+q\), and on \(J\) one has
\[
 Vp=-2x,\qquad V^2p=-2.
 \tag{18}
\]

Thus the tangency curve is
\(\{x=y=0,\ uv_0=1/2\}\), and it is precisely the negative
fold of (6). The output support computed from its flowouts is
the explicit real-analytic half-hypersurface
\[
 \boxed{\quad
  y+x^2-y^2-1+2uv_0=0,\qquad y>0.
 \quad}
 \tag{19}
\]

The invariant \(r=x^2-y^2+y=1-2uv_0\) on \(M\) displays the
fold projection directly: the joint has \(r=x^2\), while the
local caustic has \(r=0\). The spurious caustic is absent from
(19).

For normalized circle lifts put
\[
 S_1=\widetilde S_1-4,\qquad
 S_2=\widetilde S_2-2,\qquad S_3=0.
\]
Then take \(\gamma_{12}=\gamma_{23}=2\), so the calibrated
actions remain those in (15). With unit incoming coefficients,
the actual matrices are
\[
 X=I+t^2E_{12},\qquad
 Y=I+t^2E_{23},\qquad
 Z=I+t^4E_{13}.
 \tag{20}
\]
Their gains are respectively the original real parts of the
two incoming actions and their sum. They are uniformly positive
on a small neighborhood of \(x_0\).

The pseudogradient note uses the negative of (17).
Reversing the flow leaves its tangency set and \(V^2p\)
unchanged, and with zero incoming data at the opposite end it
gives the same parity support (19). One should nevertheless
keep track of this orientation when interpreting growth of a
root action; for \(E_{13}\) and the calibration (1), that action
increases along (17).

The local fold passage is therefore constructed by explicit
holomorphic phase data, a proper mod-two chain map, and the
ordinary sheaf comparisons (11). No count of a global tree
space or global transverse flow has been assumed.
