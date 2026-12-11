# A labelled relative-cohomology continuation through an Airy fold

September 2, 2026.

This proves continuation of a supplied positive-action morphism from
an external graph into an Airy block, using its actual relative
cohomology class and universal path coefficients. The continuation
respects every original real height and has the Airy
Picard--Lefschetz transformation and its joint relation. A proper
full-space action domain is also constructed. Its constant
cohomology is distinguished from an action-filtered Hom complex.

## 1. The input and its endpoint coefficients

Consider
\[
 P(x,z)=xz-z^3/3,\qquad S_E(x)=ax-c,\qquad a\ne0.
 \tag{1}
\]
The local pieces of the embedded Lagrangian are
\[
 y_A(z)=(z^2,z),\qquad y_E(x)=(x,a).
 \tag{2}
\]
Both maps are defined on their whole respective small disks, not
only at critical points for a fixed parameter \(x\).

Put \(R=k[H_1(Y;\mathbf Z)]\), \(k=\mathbf F_2\), and let
\(\mathcal U\) be the universal rank-one \(R\)-local system. On the
full auxiliary space use the actual endpoint coefficient system
\[
 \mathcal L=
 y_A(z)^*\mathcal U\otimes_R y_E(x)^*\mathcal U^\vee.
 \tag{3}
\]
Thus a relative class with these coefficients is a map from the
external coefficient fiber into Airy relative cohomology.

The input is an incoming morphism already represented by such a
relative class. Its coefficient transport is supplied by an actual
path \(\sigma_{\rm in}\) in \(Y\) from an external endpoint to an
Airy endpoint. Its universal label is \(\gamma\). The mere numbers
\(a,c\), or a chosen matrix entry, do not supply this path.
We first treat one homogeneous contribution: in endpoint frames it
is \(T^\gamma v\), with \(v\) in the two-dimensional \(k\)-space
\(V_k\), rather than an arbitrary vector of \(V_R=V_k\otimes_k R\).
General sums are treated term by term below.

This one path extends the coefficient transport over the full
small domain. Join the central external point to its incoming
endpoint inside the external disk, follow \(\sigma_{\rm in}\),
then join the incoming Airy endpoint to \(y_A(0)\) inside the
Airy disk. Call the concatenation \(\sigma_0\). For arbitrary
\((x,z)\), use
\[
 y_E(x)\longrightarrow y_E(0)
 \xrightarrow{\sigma_0}y_A(0)\longrightarrow y_A(z).
 \tag{4}
\]
The two local end pieces can be taken along straight coordinate
segments. Changing them is a homotopy relative to endpoints in
contractible disks. Formula (4) agrees with the incoming transport
up to that homotopy and gives a flat trivialization of (3).
This uses the incoming connector, rather than choosing a new
unlabelled shear.

Write \(\operatorname{per}(\gamma)=\int_\gamma\lambda_Y\) in the
chosen endpoint frames and set
\[
 c_\gamma=c+\operatorname{per}(\gamma),\qquad
 H_\gamma=P-S_E+\operatorname{per}(\gamma).
 \tag{5}
\]
The constant is calibrated by the incoming path, as in
[the universal-coefficient note](universal_action_labels_for_local_comparisons.md).
The continuation assertion for lattice morphisms assumes
\[
 \operatorname{Re}c_\gamma>0.
 \tag{6}
\]
For a wall passing through the fold at angle \(\theta\), assume more
specifically \(c_\gamma=e^{i\theta}m\), \(m>0\),
\(\cos\theta>0\).

## 2. A common proper relative domain

Let \(\alpha=|a|\), choose \(\rho\ll\alpha\), and put
\[
 \delta=\rho^3,\qquad \epsilon=\rho^3/(10\alpha),\qquad
 \Omega=\{|z|\le\rho,\ |H_\gamma-c_\gamma|\le\delta\}.
 \tag{7}
\]
The holomorphic coordinates
\[
 w=H_\gamma-c_\gamma=(z-a)x-z^3/3,\qquad z
\]
identify this domain with a product of closed disks:
\[
 \Omega\simeq\overline D_\delta\times\overline D_\rho,
 \qquad x=\frac{w+z^3/3}{z-a}.
 \tag{8}
\]
In particular its action projection is proper and has no interior
singularity at \(c_\gamma\).

For \(|x|\le\epsilon\) and \(|z|\le\rho\),
\[
 |H_\gamma-c_\gamma|
 \le(\alpha+\rho)\epsilon+\rho^3/3<\delta.
 \tag{9}
\]
Hence the fiber of the same domain over every \(x\) in this
smaller disk is the entire disk \(D=\overline D_\rho\).
Moreover all of \(\Omega\) has
\(|x|<2\rho^3/\alpha\).

Choose three fixed points \(E=\{p_0,p_1,p_2\}\) in the negative
ends of \(P_x\) on \(\partial D\), uniformly for this parameter
range. For a fixed angle with \(\cos\theta>0\) they may lie near
\(\rho\exp(i(\theta/3+2\pi j/3))\); choose \(\rho/\alpha\)
small enough depending on \(\theta\). Put
\(\Omega_E=\Omega\cap\{z\in E\}\).

The pair \((\Omega,\Omega_E)\) is, in (8), the product
\((\overline D_\delta\times D,\overline D_\delta\times E)\).
With (3) and the supplied transport (4), its relative cohomology
is
\[
 V_R=H^1(D,E;R)=R^3/R(1,1,1),
 \tag{10}
\]
and the other relative cohomology groups vanish.
Its proper derived pushforward, shifted by one, is this constant
rank-two module under either projection: under \(x\) on
\(|x|<\epsilon\), and under \(H_\gamma\) on
\(|H_\gamma-c_\gamma|<\delta\).

The identifications come from actual pair maps. An \(x\)-fiber
in the coordinates (8) is the graph
\(w=(z-a)x-z^3/3\). Contracting this graph to \(w=0\) stays
inside \(\overline D_\delta\), keeps \(z\) fixed, and respects
the relative ends. Parallel transport of (3) along this
homotopy is given by (4). Thus an incoming relative class has
a unique extension in the constant system (10).

**Scope of this action projection.** The ends \(E\) are negative
ends for \(P_x\) on each fixed \(x\)-fiber. They are not negative
ends for \(H_\gamma\) on an action fiber: \(H_\gamma\) is constant
there. Consequently the constant action pushforward just
constructed is not, on that basis alone, a computation of an
action-filtered Hom or obstruction complex. The next section
identifies exactly which actual filtered morphisms are represented
by (10).

## 3. Compatibility with every original real sublevel

Shrink the \(x\)-disk further so that the two Airy critical heights
\[
 h_\pm(x)=\operatorname{Re}(\pm2x^{3/2}/3)
\]
lie uniformly above
\[
 b_\gamma(x)=\operatorname{Re}(ax-c-\operatorname{per}(\gamma)).
 \tag{11}
\]
This follows from (6). For this single labelled contribution,
calibrate the external frame by \(T^{-\gamma}\); its primitive
becomes \(S_E-\operatorname{per}(\gamma)\), and its matrix
coefficient loses \(T^\gamma\). Restoring the original frame
restores that coefficient. This keeps the action degree of a
group-ring monomial separate from its formal coefficient.

Set
\[
 A_x(s)=\{z\in D:\operatorname{Re}P_x(z)\le s\},\qquad
 Q_A(x,s)=R\Gamma(D,A_x(s);y_A^*\mathcal U)[1].
 \tag{12}
\]
Use a bounded admissible height window and extend the usual
constant lower and zero upper collars. A fixed negative end
belongs to each negative component in the part of the admissible
window below the critical heights.
These components are contractible, and their inclusion of \(E\)
is a cohomology equivalence. Therefore the restriction
\[
 H^1(D,A_x(s);y_A^*\mathcal U)
 \longrightarrow H^1(D,E;y_A^*\mathcal U)
 \tag{13}
\]
is an isomorphism below both critical heights within this window.
Below the window this statement uses the specified constant
collar extension: the literal raw pair in (12) would eventually
have \(A_x(s)=\varnothing\), and then \(E\subset A_x(s)\) and
(13) would no longer hold. Inside the window the maps are natural
restriction maps, and their constant continuation defines the
maps on the lower collar.

In the calibrated frame the finite external graph model is
\[
 Q_E=j_!p^*(\mathcal U_E),\qquad
 j:\{(x,s):s<b_\gamma(x)\}\hookrightarrow U\times\mathbf R.
 \tag{14}
\]
On this open set \(Q_A\) is the constant Airy relative-cohomology
system, by (11)--(13). Adjunction for \(j_!\) consequently
identifies a morphism \(Q_E\to Q_A\) with a section of (10), with
the Hom coefficients (3).
This is an identification of all ordinary \(R\)-linear morphisms
with \(V_R\); it does not declare every such morphism to have
action label \(\gamma\). The fixed-label summand under
consideration is \(V_k\), after the calibration, and
\(T^\gamma V_k\) in the original endpoint frames.

More explicitly, below \(b_\gamma(x)\) lift the supplied incoming
class through the inverse of (13). At and above
\(b_\gamma(x)\) the source is zero. Naturality of (13) makes
these maps compatible with every original real sublevel map,
and with restriction in \(x\). This constructs the actual
filtered morphism through the fold. It is not inferred from
constancy of the action pushforward.

For the supplied \(v\in V_k\), restoring frames and specializing
\(T^\gamma\mapsto t^{n}\), \(n=\operatorname{Re}\operatorname{per}(\gamma)\),
periodization gives the map \(t^nv\,e_E^*\).
Directly, every vector in the normalized Airy \(k\)-space has
additive height at least \(\min(h_+,h_-)\), so
\[
 n+\min(h_+,h_-)-\operatorname{Re}S_E>0
 \tag{15}
\]
proves preservation of every strict \(k[[t]]\)-lattice. The map
is a sheaf map because its ambient coefficient is constant and
all its stalk maps preserve these lattices. The associated
unipotent map \(I+t^nv e_E^*\) is invertible since its
off-diagonal part squares to zero.

Thus (10) computes the ordinary \(R\)-linear incoming morphism
space on the calibrated small \(x\)-slab. Its specified
\(T^\gamma V_k\) slice gives the fixed-label, positive-margin
continuation after specialization. An extra group-ring
monomial in \(v\) changes the action and cannot be ignored in
(15). The continuation starts with the class representing the
incoming morphism; it does not choose \(v\) afresh.

For a finite sum \(\sum_\gamma T^\gamma v_\gamma\), carry out
this construction for each supplied path label, using its own
\(b_\gamma,c_\gamma,n_\gamma\). If every central real action is
strictly positive, one common shrinking works for the finitely
many terms. For a completed sum, require the real Novikov
condition: only finitely many nonzero terms occur below any
given real action bound. The positive actions then have a
uniform positive lower bound; the bounded local critical
heights permit one common shrinking, and the maps are defined
order by order in the real filtration. No sums over infinitely
many equal-real-action labels, or inverses of
\(1-T^\gamma\) for zero-real-action \(\gamma\), enter this
construction.

## 4. Picard--Lefschetz coefficients and the joint relation

The homology classes of arcs between the three ends satisfy
\[
 \delta_{02}=\delta_{01}+\delta_{12}.
 \tag{16}
\]
This identity holds with the universal coefficients trivialized
by (4): the relevant paths in the Airy disk are homotopic
relative to endpoints. In particular their labels agree before
any specialization.

For the specified parallel vanishing paths at angle \(\theta\),
take the established Airy dual thimble bases
\[
 B_0=(e_1,e_2),\quad
 B_1=(e_1,e_1+e_2),\quad
 B_2=(e_2,e_1+e_2),\quad
 B_3=(e_2,e_1).
 \tag{17}
\]
They follow from (16), as in
[the Airy path calculation](airy_external_wall_response.md).
If the continued incoming vector is \(Ae_1+Be_2\), its
coordinates in these frames are respectively
\[
 (A,B),\quad(A+B,B),\quad(A+B,A),\quad(B,A).
 \tag{18}
\]
These equalities hold in \(R\); for the calibrated homogeneous
input \(A,B\in k\), and restoring the frame supplies its common
monomial \(T^\gamma\). The last permutation is the
exchange of the tracked critical labels; the fixed-end
cohomology has no branch meridian monodromy.

For the first elementary PL change let
\(C=I+E_{12}\), with the external index denoted \(0\).
The local joint relation is
\[
 C(I+BE_{20})
  =(I+BE_{20})(I+BE_{10})C.
 \tag{19}
\]
The new \(10\)-coefficient is exactly the same labelled \(B\),
forced by (16); it is not an independent shear. In arbitrary
frames the internal arc transport conjugates this identity
and multiplies the outgoing label by the internal one, as
required by concatenation of actual paths.

There is a relative-cohomology construction on the external
alignment walls themselves. Use a small convex Milnor value
domain containing both Airy critical values, with a far-left
cap. It can be chosen inside the disk of values bounded away
from \(P_x(\partial D)\). Its inverse image and the three
negative collars identify its relative cohomology with (10);
the collars have no critical points. Cut this value domain
along
\[
 \operatorname{Im}(e^{-i\theta}P_x)
 =\operatorname{Im}(e^{-i\theta}(S_E-\operatorname{per}(\gamma))).
 \tag{20}
\]
Away from critical values on the separator, restriction to
the two half-domains is an isomorphism: the overlap strip
and its far-left cap have zero relative cohomology.
This is the actual Mayer--Vietoris projector \(\Pi\) of
[the value-cut note](intrinsic_value_cut_projectors.md),
now with (3). All pairs and coefficient maps lie in the
same Airy disk and its specified collars.

Across a smooth external wall its jump is the rank-one
thimble projector. Applied to the supplied \(v\), it gives
precisely the corresponding coefficient in (18).
The chamber maps \(I+t^n\Pi_\gamma(v)e_E^*\), for the
fixed-label \(v\in V_k\), therefore give the
wall transitions by ratios of actual filtered maps from
§3. Every nearby loop product is the identity, including
at an internal/external joint and at the fold. For one
elementary joint this is (19); for several cuts it is
functoriality of simultaneous restriction. All cancellations
retain their universal path labels.

Here the subscript on \(\Pi_\gamma\) records its separator
(20). For several labels the actual chamber map is
\(I+\sum_\gamma t^{n_\gamma}
\Pi_\gamma(v_\gamma)e_E^*\), with the finiteness or completion
condition in §3. One cannot apply one fixed \(\Pi\) to an
arbitrary \(R\)-linear vector and then read all its monomials
as having the same real or imaginary action. All external
off-diagonal terms have the same source and land in the Airy
block, so their pairwise products vanish; the termwise
continuations and joint identities therefore sum without
additional mixed terms in this local model.

## 5. The limitation is necessary

Without the positive margin the same ambient vector need not
give a filtered morphism. For example let \(a>0,c_\gamma=0\)
and restrict to real \(x\). For \(x<0\), the external height
\(ax\) lies below both Airy critical heights, which are zero.
For \(x>0\) sufficiently small, \(ax\) lies above both
\(\pm2x^{3/2}/3\). The finite external-to-Airy morphism space
is consequently \(V_R\) on the first side and zero on the
second. A nonzero incoming ambient vector cannot extend as
a filtered morphism over the whole neighborhood, despite
\(\partial_xH=z-a\ne0\).

Thus this model does resolve continuation through an unrelated
fold for a supplied positive-action relative morphism. The
endpoint maps exist on the entire required Airy domain, and
the supplied incoming connector supplies their path labels.
It does not construct an incoming connector from the two
local spectral equations, and it does not turn the constant
\(H_\gamma\)-pushforward of §2 into the general global
action-filtered obstruction complex.
