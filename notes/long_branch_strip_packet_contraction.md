# One long complete packet strip along a branch curve

September 2, 2026.

For one compact positive-action arc of a separated block pair,
the actual smooth-stratum tube gives a single full complex
difference object on a long forward rectangle.  Its normal
collar is common along the entire arc.  The rectangle therefore
has the actual cochain data required by the angular
Mayer--Vietoris contraction; it is unnecessary to compare a
sequence of independently extracted short packets.

The construction concerns a selected inverse branch of the
developed action.  It makes no properness assertion for its
entire global inverse image and does not prescribe missing
incoming comparisons with singular-point models.

## 1. A compact action arc has a holomorphic inverse strip

Let \(C^\circ\) be a smooth branch curve after a finite cover
labelling its central spectral blocks.  Retain two different
blocks \(a,b\), their genuine connector, and the developed
action \(Z_{ab}\) on the discrete action cover of \(C^\circ\).
Use the generic angle and the proper resolved-cover flow
of [the positive-action theorem](resolved_galois_positive_action_flow.md).

Let \(J\) be a compact positive real-gain interval.  A
specified point of the aligned carrier gives a unique
positive continuation through \(J\), provided the point
starts below its upper endpoint.  To discuss the whole
interval, take such a continuation from its lower
endpoint.  The action is
\[
                     Z_{ab}=e^{i\theta}u,
                \qquad u\cos\theta\in J .
 \tag{1}
\]
It is noncritical and stays in a compact subset of
\(C^\circ\).  It can be extended a little at each
endpoint while its real gain stays positive.

The arc is embedded in the action cover, since \(u\)
strictly increases.  Its projection to the curve
with the ordered blocks labelled is embedded as
well: a return to the same point would make the
increase of (1) a nonzero genuine period on the
forbidden ray.

**Inverse-strip lemma.** After the small extension
at both endpoints, there is an open neighborhood of
this compact arc on which \(Z_{ab}\) is biholomorphic.
Its image contains a thin complex rectangle about
the segment (1).  This rectangle has a selected
holomorphic inverse into \(C^\circ\).

Indeed \(dZ_{ab}\ne0\) along the compact arc.  If
arbitrarily small neighborhoods of the arc failed
to be injective, pairs of distinct points with
the same image would have subsequences converging
to points of the arc.  The limiting points must
coincide, by injectivity on the arc, contradicting
local univalence there.  Thus one such neighborhood
is injective.  Its open image contains a uniform
thin rectangle about the compact segment.
The same compact argument makes projection from
the action cover injective on a smaller
neighborhood, if that identification is desired.

Write \(\zeta=Z_{ab}\) for the holomorphic coordinate
on this selected strip.  No other inverse branch
of the global action map is included.

## 2. A common normal product and actual generating families

Use the ordinary object of
[the smooth-stratum tube theorem](stein_smooth_branch_milnor_tube.md).
The finite cover of the branch curve extends to
a finite unramified cover of its base tube.
After the finite root cover used in that theorem,
choose any one of its holomorphic transverse
coordinates and retractions.

Over the closure of a slightly smaller action
strip, they give a common holomorphic product
\[
                 T_{\rm arc}
                    =\Omega_\zeta\times\Delta_n ,
                    \qquad D^\circ=\{n=0\}.
 \tag{2}
\]
The normal radius can be chosen uniform here,
because the smaller strip has compact closure
in the selected inverse neighborhood.  The
different blocks need not use the same
retraction in their original Legendre formulas:
substitute their actual coordinates
\((x_c(n,\zeta),w_c(n,\zeta))\) into those
formulas.  The resulting functions are
ordinary holomorphic generating families
on the single base (2).

Their common closed one-form terms are
holomorphically exact on this contractible
product.  Choose primitives with the
specified circle-phase lifts and calibrate
their imaginary constants using the given
connector.  For a ramified block this gives
the full family
\[
 S_c(n,\zeta;v_c)
   =G_c(n,\zeta)+
        \Phi_c(x_c(n,\zeta),w_c(n,\zeta);v_c).
 \tag{3}
\]
A graph block uses its actual holomorphic
primitive with no phase variable.

For the pair \(a,b\), the full difference
of critical values, with its genuine
connector included, is a holomorphic
function \(\mathcal Z\) on the finite
pair space over (2).  On the central
fiber \(n=0\), every point of either
block is at its central critical point,
so
\[
                          \mathcal Z(\zeta,0)=\zeta .
 \tag{4}
\]
This is an equality of the actual
calibrated actions, not an assignment
of new labels to matrices.

The domains in the phase variables
can be chosen fixed and sufficiently
small over this compact parameter
strip.  Their normalized functions
have the fixed leading coefficients
from the tube theorem; further
normal shrinking retains every
critical point inside the chosen
domains.  Their marked-end
cohomology and regular value collars
therefore give actual full value
sheaves \(C_a,C_b\) on (2) times
the entire complex value line.
The possible large variation of
the common primitives \(G_c\)
is handled by their actual
translation of that value line,
not by removing a moving end cap.

In particular,
\[
           C=C_{{\rm diff},\gamma}
 \tag{5}
\]
is one actual normalized difference
object on this whole product,
formed by the functors in
[the complex convolution construction](local_complex_difference_convolution.md).
It is not a collection of
unrelated value germs.  All
normal face restrictions,
all end maps, and all original
real-cap maps refer to this
same object.

## 3. Uniform estimates independent of the strip length

Write the differential on the
finite pair space as
\[
                    d\mathcal Z
                     =b_\zeta\,d\zeta+b_n\,dn .
 \tag{6}
\]
These are the differences of
the actual ambient spectral
covector components.  At
\(n=0\), all pairs have
\[
                             b_\zeta=1
 \tag{7}
\]
by (4).  Compactness of the
selected strip and finiteness
of the spectral maps give,
after uniform normal shrinking,
\[
        |b_\zeta-1|<\varepsilon<1/8,
                         \qquad |b_n|\le C_0 .
 \tag{8}
\]

There is a useful stronger
value estimate:
\[
                  |\mathcal Z-\zeta|
                              \le C_0|n|.
 \tag{9}
\]
To prove it for any one
critical pair over \((\zeta,n)\),
lift the straight normal
segment to \(n=0\) through
that pair.  The finite
branched model, or the
normalization of its
one-dimensional normal slice,
provides a continuous
piecewise Puiseux lift.
It remains in the chosen
proper finite representative.
Integrating (6) with
\(d\zeta=0\) gives (9),
using (4) at its endpoint.

Individual roots need not
be differentiable functions
of \(n\).  The bounded
coefficient \(b_n\) in the
differential identity is
what justifies the estimate.
It holds simultaneously
for all constituents of
the two Milnor blocks.

Unlike an estimate of the
form \(\delta+\varepsilon
|\zeta-\zeta_0|\), (9)
has no error proportional
to the length of the
selected action interval.
The exact central identity
(4) is the reason a long
thin rectangle works.

## 4. One complete forward rectangle with proper end faces

Fix a real-gain interval
\[
                            0<a<b
 \tag{10}
\]
in the interior of the
selected arc.  Write
\[
                     \zeta=e^{i\theta}(u+iv).
 \tag{11}
\]
Choose one closed rectangle
and its full forward collar
\[
 \begin{split}
 D&=[u_-,u_+]\times[-V,V],\\
 E&=[r,u_+]\times[-V,V],
                    \qquad u_-<r<u_+ .
 \end{split}
 \tag{12}
\]
They lie inside the selected
inverse strip, and their
longitudinal ends are
chosen with buffers beyond
the interval (10).
Choose \(V\) small enough
that
\[
 \Delta_-=
      a-u_-\cos\theta-|\sin\theta|V>0,\qquad
 \Delta_+=
      r\cos\theta-|\sin\theta|V-b>0 .
 \tag{13}
\]
The endpoint extension
in §1 makes these choices
possible.  Finally shrink
the common normal disk
to radius \(\rho\) so that
\[
             C_0\rho
                  <\tfrac14\min(V,\Delta_-,\Delta_+).
 \tag{14}
\]
Conditions (8) remain
valid after this shrinking.

On the two horizontal
faces \(v=\pm V\),
(9) gives
\[
       |\operatorname{Im}(e^{-i\theta}\mathcal Z)|
                             \ge 3V/4 .
 \tag{15}
\]
Thus no aligned critical
value meets these faces,
on the entire original
value line.  This holds
on actual collars.

On the left face every
critical real action
is strictly less than
\(a\).  On the whole
forward collar \(E\),
every critical real
action is strictly
greater than \(b\),
by (9), (13), and
(14).  The same
strict inequalities
hold on slightly
smaller face collars.

Consequently the
actual gain-band
sheaves and their
closed angular side
quotients vanish
on both longitudinal
end collars.  This
is a statement about
the whole paired
Milnor packet, not
just one selected
Morse root.

All phase and spatial
projections used
over the closed
rectangle are proper
on their retained
finite representatives.
The full value line
is compactified
using the actual
regular end collars,
with their monodromy
and normalization.
No first-exit
operation on an
arbitrary spatial
boundary is used.

## 5. The forward-cap calculation on the long rectangle

Let \(i\) denote the
original aligned
value line, with
coordinate \(d=\operatorname{Re}z\),
and put \(F=i^{-1}C\).
The actual aligned
gain image is
\[
 \mathscr B
  =\mathsf L P_{\mathbb R}(F),
 \qquad
 K_{\rm all}
   =\mathfrak R_{D,E}(F)[1].
 \tag{16}
\]
Here \(\mathfrak R\)
is relative direct
image over the
indicated spatial
pair; its remaining
parameter is the
normal coordinate
\(n\).

The proof of
[the forward-cap criterion](forward_rectangle_gain_packet_criterion.md)
applies to this
rectangle without
an equal-side-length
assumption.  Indeed,
\[
 k_{D\setminus E}
       =k_{[u_-,r)}
                     \boxtimes k_{[-V,V]} .
 \tag{17}
\]
Its two vertical
boundary conormals
both have the
form \(\nu\,du\),
\(\nu\ge0\).
Equation (8) gives
the tangential
critical coefficient
\(b_w=e^{i\theta}\beta\),
\(|\beta-1|<\varepsilon\).
The possible
boundary cancellation
in the direct-image
estimate therefore
gives
\[
                 \tau_d
        =\frac{\nu\,\operatorname{Re}(1/\beta)}
                       {\cos\theta}\ge0 .
 \tag{18}
\]
At horizontal faces
and corners, (15)
makes \(F\) locally
constant.  In the
interior, the
invertible complex
\(w\)-coefficient
excludes a nonzero
output covector.
The bounded normal
coefficient also
gives
\(\|\xi_n\|\le C\tau_d\).

On both distant
action ends the
coefficient is a
base local-system
complex.  Its
relative cohomology
over the contractible
pair \((D,E)\)
is zero.  Thus
\(K_{\rm all}\)
has proper action
support and the
forward cap sign.
Proper Fubini and
the retained
normalization give
the actual natural
isomorphism
\[
            \mathfrak R_{D,E}(\mathscr B)[1]
                         \simeq K_{\rm all}.
 \tag{19}
\]

There is a complex
neighborhood \(J_z\)
of the aligned
output segment
corresponding to
\([a,b]\) on which
every critical point
over the rectangle
is strictly inside
its critical core,
away from all four
outer faces and
the forward collar.
This follows directly
from (9), shrinking
\(J_z\) inside the
buffers in (13)--(14).

For
\[
                   \mathcal K
                      =\mathfrak R_{D,E}(C)[1],
 \tag{20}
\]
the proper
microsupport estimate
then has no nonzero
parameter covector
on \(\Delta_n\times J_z\).
In the interior
the nonzero complex
tangential coefficient
would have to vanish;
on the boundary
the object is locally
constant there.
Hence \(\mathcal K\)
is a finite local
system on this
whole product.
Its restriction
to the aligned
line is the
central part of
\(K_{\rm all}\).

The original gain
maps in (19) are
the canonical
closed-cap maps.
They induce the
same continuation
isomorphisms of
this local system
between any two
levels of \([a,b]\).
More precisely, use
the single map
\(\mathscr B(d+h)\to\mathscr B(d)\)
on the closed
\((d,h)\)-triangle,
as in Sections 1--2
of [the gain-band contraction](forward_packet_gain_band_contraction.md).
Proper relative
base change makes
its cone a local
system on the
complete inner
window.  At \(h=0\)
the map is the
identity, so that
cone vanishes.
This identifies the
actual maps; no
independent choice
of an isomorphism
between two local-system
stalks is used.
Taking their
actual derived
quotient gives
\[
       \boxed{\quad
       \mathfrak R_{D,E}(\mathcal A_{a,b})=0
                     \quad\hbox{on }\Delta_n ,
       \quad}
 \tag{21}
\]
where
\[
 \mathcal A_{a,b}
       =\mathscr B(a)/\mathscr B(b)
       =I_a/\bigl(I_b+(I_a\cap\mathscr K)\bigr)
 \tag{22}
\]
is the actual
gain-band packet
of this separated
block pair.

Thus one complete
long rectangle,
not a succession
of local-system
identifications
on different base
boxes, realizes
the entire
continuation.

## 6. What this contracts, with the transverse faces retained

Use the actual
closed-value
Mayer--Vietoris
sequence of
[the angular cochain theorem](ramified_angular_mayer_vietoris_triangle.md):
\[
 0\longrightarrow I_a/I_b
 \longrightarrow \mathcal E_+\oplus\mathcal E_-
 \longrightarrow \mathcal A_{a,b}
 \longrightarrow0.
 \tag{23}
\]
It is formed from
the single full
object (5) on
this rectangle.
The first term
is the full
homogeneous acting
gain band, not
its packet image.

Let \(N_0\) be a
specified compact
constructible
transverse boundary
subspace of the
normal parameter
domain.  Proper
relative Fubini
and (21) give
\[
 \begin{split}
 R\Gamma\bigl(
 D\times\Delta_n,\,
 (E\times\Delta_n)\cup(D\times N_0);
 \mathcal A_{a,b}
 \bigr)=0 .
 \end{split}
 \tag{24}
\]
One may use a
smaller compact
normal parameter
domain throughout.
All of its
prescribed faces
remain in (24).
An incoming
longitudinal
collar can also
be fixed: the
band and its
side terms are
zero there by
§4.

Suppose the
supplied relative
cochain data are
\[
 dc=0,\qquad
        d(\beta_+,\beta_-)=\iota(c)
 \tag{25}
\]
in (23), relative
to these actual
faces.  Its
packet cocycle is
\(\partial(\beta_+,\beta_-)\).
Equation (24)
gives a primitive
for that cocycle.
Lifting it in an
actual cochain
resolution of
(23) and subtracting
its differential
from \((\beta_+,\beta_-)\)
gives a primitive
for the original
gain-band cocycle
\(c\).

This is the same
cochain construction
as in the angular
theorem, now on
one common domain
along the full
arc.  It includes
the threshold
stalks of (22);
no spare-margin
argument is used
to replace a band
class by a chosen
constant matrix.

Full actual
whole-block side
or collar columns,
when they already
represent the
specified
neutralizations,
map into the
closed-side terms
of (23).  The
ordinary tube
and its common
normal product
make their face
restrictions
literal.
Equation (23)
does not itself
produce the
neutralizations
in (25).

## 7. Finite collections and the scope of the construction

Finitely many
selected compact
arcs admit
finitely many
such strips.
All may be
constructed after
one finite root
and block cover,
with the actual
coefficient
monodromy retained.
Within any one
strip, subdivision
and changes of
the end faces
use restrictions
of the same full
phase/cochain
domains and hence
have the ordinary
prism coherences.

For different
strips, only
the actual
comparisons of
their coefficient
objects and
spatial faces
that have been
supplied are
used.  The
construction does
not infer raw
spatial-overlap
maps merely from
an isomorphism
of their extracted
packets.

It supplies
the common-normal-
collar conveyor
required by the
angular theorem
for each compact
separated-block
source arc of the
actual branch-tube
model.  Prescribed
unramified
exterior faces
can remain
relative faces.
Comparisons with
a singular-point
Milnor object,
and simultaneous
compatibility of
different block
directions on a
surface, have not
been deduced from
this one-arc
construction.
