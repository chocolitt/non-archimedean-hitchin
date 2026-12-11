# Finite action coordinates and bounded lifts through ramification

September 2, 2026.

At a pair of distinct spectral endpoints, the complex action can
replace one base coordinate in a finite analytic map. Straight
paths in this action coordinate lift through every source branch.
Although the lifted source paths may only be Puiseux continuous,
their projected base paths are \(C^1\) and have uniformly bounded
weighted speed.

This is a local geometric statement. It does not choose a
canonical lift or construct continuation on a coefficient sheaf.

## 1. The local assertion

Let \(X\) be a smooth complex surface, and let
\(\pi:Y\to X\) be finite with \(Y\) smooth and embedded in
\(T^*X\). Assume the pulled-back Liouville form is closed.
For two small source blocks put
\[
 P=Y_t\times_XY_s,\qquad q:P\to X,
 \qquad p=(y_t,y_s),
\]
where \(y_t\ne y_s\) lie over \(x_0\).
Local primitives give an actual holomorphic function \(Z\) on
\(P\), including any prescribed locally constant action label,
with
\[
 dZ=b_1\,dx_1+b_2\,dx_2,\qquad
 (b_1,b_2)=\xi(y_t)-\xi(y_s).
 \tag{1}
\]
This equality is an equality of holomorphic Kähler differentials
on \(P\), not just an equality on its smooth locus.
Choose coordinates centered at \(x_0\) with
\(b_1(p)\ne0\), and shrink so that \(b_1\) is a unit.

**Lemma.** There are finite proper representatives near \(p\)
for
\[
 \Phi=(Z-Z(p),x_2):(P,p)\longrightarrow(\mathbf C^2,0).
 \tag{2}
\]
The map is finite flat. If a straight segment
\[
       (w(u),c)=(w_0+e^{i\theta}u,c)
 \tag{3}
\]
stays in a compactly contained target polydisc, it has a
continuous lift through any prescribed point of its initial
fiber, and through any prescribed analytic branch of the
reduced curve \(\{x_2=c\}\) at that point.
The lift can be chosen real analytic between finitely many
Puiseux branch times.

For every such lift \(p(u)\), its projected base path
\(x(u)=q(p(u))\) is \(C^1\), and
\[
 \frac{dx_1}{du}=\frac{e^{i\theta}}{b_1(p(u))},
 \qquad \frac{dx_2}{du}=0 .
 \tag{4}
\]
The formula extends continuously across all branch times.
For a fixed Hermitian metric, set
\[
                  a(p)=\|\operatorname{Re}
                              (\xi(y_t)-\xi(y_s))\|.
\]
On a sufficiently small relatively compact representative,
there is a constant \(C\), independent of the chosen lift, with
\[
       1\le a(p(u))\left\|\frac{dx}{du}\right\|\le C.
 \tag{5}
\]
In particular
\[
       \int a(p(u))\,\|dx(u)\|\le C(u_1-u_0).
 \tag{6}
\]
If \(\cos\theta>0\), the right side is
\(C/\cos\theta\) times the increase of \(\operatorname{Re}Z\).

## 2. Reducedness, dimension, and flatness

In this setting the fiber product is already reduced; taking
its reduction does not change it.

Indeed each source block is finite flat over a sufficiently
small base neighborhood: it is smooth of the same dimension
as the smooth base. Their fiber product is therefore finite
flat over the base, and its ring is torsion-free over the
regular base ring. At the generic point both covers are
étale in characteristic zero, so their tensor product is
reduced. A nilpotent in the fiber product would vanish
generically and hence be base torsion, which is impossible.

The local rings of \(P\) are Cohen--Macaulay of dimension two.
For example, the two base parameters form a regular sequence
by flatness. This argument allows \(P\) to be reducible,
singular, and nonnormal.

Once the finiteness of (2) is proved, the same
Cohen--Macaulay property and the smooth two-dimensional target
make \(\Phi\) flat. This is the local-ring
[miracle-flatness criterion](https://stacks.math.columbia.edu/tag/00R4).
The finite map consequently has no isolated vertical
components after restricting the second coordinate to a
constant.

If desired, one may first pass to the normalization
\(\nu:P^\nu\to P\). This is finite, and its local surface
components are normal and hence Cohen--Macaulay.
Both \(q\nu\) and \(\Phi\nu\) are again finite flat.
This also lets one retain an arbitrarily specified
normalization branch of \(P\), rather than just its point
in the nonnormal space.

## 3. Finiteness and the radial estimate

There is a short argument for finiteness using (1).
Suppose the central fiber
\[
                       \{Z=Z(p),\ x_2=0\}
\]
had a positive-dimensional irreducible component through \(p\).
Restrict (1) to the normalization of an analytic curve in
that component. It gives
\[
                            0=b_1\,dx_1 .
\]
Since \(b_1\) is a unit, \(x_1\) is constant on that curve.
Its value is zero at \(p\), so the curve lies in \(q^{-1}(x_0)\),
contrary to finiteness of \(q\). Thus the central fiber is
isolated at \(p\). The local analytic finiteness criterion,
or Weierstrass finiteness for the resulting system of
parameters, supplies finite proper representatives for (2).

The proposed estimate gives a quantitative version of the
same argument. Choose a finite representative of the
\(q\)-germ whose central fiber is the single point \(p\).
For every \(\eta>0\), shrink it so that
\[
                         |b_1-b_1(p)|<\eta .
\]
For a point \(p'\) over \((x_1,0)\), normalize the reduced
curve \(q^{-1}(\{x_2=0\})\), and lift the radial base segment
\(r\mapsto(rx_1,0)\) backwards from \(p'\).
The lift ends over \(x_0\), hence at \(p\) after projection
to the chosen representative.

The normalized curve is finite over the \(x_1\)-disc. Its
nonconstant local maps have the form \(\zeta\mapsto\zeta^e\).
Thus this radial lift is piecewise Puiseux, and (1) can be
integrated between its branch times and then across their
limits. It gives
\[
 Z(p')-Z(p)
       =x_1\int_0^1 b_1(p(r))\,dr,
\]
and therefore
\[
 |Z(p')-Z(p)-b_1(p)x_1|\le\eta |x_1|.
 \tag{7}
\]
This is uniform over every lifted branch.
Taking \(\eta<|b_1(p)|\) proves directly that
\(Z(p')=Z(p),x_2=0\) implies \(x_1=0\).

The slice \(\{x_2=0\}\) may be nonreduced. Its reduction and
then its normalization suffice for this path calculation.
Flatness guarantees that its reduced underlying components
are curves mapping nonconstantly to the base disc; one must
not assume the original slice itself is smooth or reduced.

## 4. Lifting from every incoming branch

Take finite proper representatives
\[
                   \Phi:V\to D_w\times D_v
\]
inside the neighborhood where \(b_1\) is a unit.
For fixed \(c\in D_v\), let
\[
                   C_c=(V\cap\{x_2=c\})_{\mathrm{red}}.
\]
Its normalization \(\widetilde C_c\) is a disjoint union of
Riemann surfaces, finite and proper over \(D_w\).
Flatness of \(\Phi\) makes this slice pure of dimension one.
Its reduced components are therefore curves, and finiteness
prevents any of those curves from mapping to a point.

Every prescribed point of \(C_c\) has a point above it in
\(\widetilde C_c\); choosing that point chooses an analytic
branch. A finite holomorphic map of Riemann surfaces has
local form
\[
                          w-w_*=\zeta^e .
 \tag{8}
\]
For example, this follows by absorbing the nonzero
holomorphic factor in the leading Taylor term into the
source coordinate; see
[the local normal form, Theorem 0.1](https://www.ihes.fr/~dustin/files/RiemannSurfaces/RS6.pdf).

Ordinary covering-space lifting away from the branch values,
and (8) at a branch value, lift (3) from the chosen branch.
There are only finitely many branch values along the given
compact segment: the inverse image of that segment is
compact and the ramification set of a nonconstant map
between Riemann surfaces is discrete. Properness prevents
a lift from escaping before reaching the endpoint.
An incoming Puiseux lift can therefore be continued past
every encountered branch value.

This argument also works when the target line \(x_2=c\)
is contained in the discriminant of the two-dimensional
map. One normalizes its reduced inverse-image curve;
one does not require the ambient finite map to become
étale at a generic point of that particular line.

For a prescribed normalization branch of \(P\), perform the
same construction after the finite normalization
\(P^\nu\to P\), as in Section 2, and then project the lift
back to \(P\).

The outgoing branch is generally not uniquely determined
by an incoming lift. Existence through each branch is the
assertion here; it is not a canonical path-lifting rule.

## 5. The projected derivative at ramification

At a branch time, use the normalization coordinate (8).
Equation (1), with \(x_2=c\), becomes
\[
           \frac{dx_1}{d\zeta}
                    =\frac{e\zeta^{e-1}}{b_1(\zeta)} .
 \tag{9}
\]
Since \(b_1(0)\ne0\), integration gives
\[
 x_1(\zeta)-x_1(0)
       =\frac{\zeta^e}{b_1(0)}+O(\zeta^{e+1}).
\]
Along the ray this reads
\[
 x_1(u)-x_1(u_*)
   =\frac{e^{i\theta}}{b_1(p(u_*))}(u-u_*)
          +O(|u-u_*|^{1+1/e}).
 \tag{10}
\]
Thus the base projection has a derivative at the branch
time, equal to the limit in (4). Away from branch times,
(4) follows directly from (1). Continuity of \(p(u)\) and
of the unit \(b_1\) makes that derivative continuous
through every branch time, including a choice of a new
outgoing branch.

Let \(b_*=\inf_V|b_1|>0\), \(a^*=\sup_Va\), and let
\(\kappa\) bound the coordinate-vector norm for the chosen
metric on the compact base neighborhood. Then
\[
                  a(p(u))\|x'(u)\|
                          \le \kappa a^*/b_* .
\]
The lower bound in (5) follows from
\[
 1=\left|\frac{d}{du}Z(p(u))\right|
      =|(\xi_t-\xi_s)(x'(u))|
      \le a(p(u))\|x'(u)\|.
\]
The action derivative is evaluated along the lift using (1);
\(Z\) need not be a single-valued function on the base.

On a compact set of separated endpoint pairs, finitely many
inner and outer proper representatives give a common speed
bound and a positive common target-step size. No uniform
target-step size near the diagonal is asserted.

In particular these are rootwise paths to which
[the weighted-length compactness theorem](finite_source_weighted_period_compactness.md)
applies. Their action label is the actual analytically
continued primitive \(Z\).

## 6. A branch test and the remaining distinction

Take the Airy source \(x_1=z^2\), with
\(\xi_t=z\,dx_1\), and a separated graph
\(\xi_s=c\,dx_1\), where \(c\ne0\).
With \(x_2\) a spectator, the difference action is
\[
                     Z=\frac23z^3-cz^2 .
\]
Near \(z=0\), the map \((Z,x_2)\) is ramified of degree two.
Nevertheless
\[
                       \frac{dx_1}{dZ}=\frac1{z-c}
\]
extends across \(z=0\), with value \(-1/c\), exactly as
the lemma predicts. The two outgoing square-root choices
show why a finite action coordinate is not a single-valued
smooth flow on the source.

The equality
\[
 \begin{pmatrix}dZ\\dx_2\end{pmatrix}
 =
 \begin{pmatrix}b_1&b_2\\0&1\end{pmatrix}
 \begin{pmatrix}dx_1\\dx_2\end{pmatrix}
\]
also shows that \(q\) and \(\Phi\) have the same relative
Kähler differential module locally. Replacing a base
coordinate by the action does not remove the source
ramification; it makes its projected path cost bounded.

No coefficient-sheaf transport, compatibility of different
branch choices, or chain homotopy is asserted. Those are
additional questions even though the rootwise path
existence and cost estimate hold through arbitrary local
ramification.
