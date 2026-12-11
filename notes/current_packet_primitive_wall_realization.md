# Realizing a current packet primitive by actual wall maps

September 2, 2026.

A germ of an ordinary aligned-packet coefficient has a local
realization by actual wall maps. On a complete star centered at a
pair of separated source points, a nonzero coefficient in the gain
band \((a,b]\) has a strict margin above the lower gain \(a\).
This margin makes every piece of its actual value-cut decomposition
an ordinary full-period map, including at ramification.

The resulting wall maps are genuine matrix roots in the matched
fine graph frames. At a multiple crossing they form one complete
cohomological packet. This is a local realization statement, with
finite refinement of supplied coefficient and relation collars. It
does not supply a global packet primitive or comparisons between
previously unrelated spatial stars.

## 1. The current coefficient and its ordinary representative

Work over \(k=\mathbf F_2\). Retain two normalized finite Milnor
models \(W_s\subset V_s\), \(W_t\subset V_t\), each centered at
one source point above \(x_0\). These two source points are
distinct in the embedded spectral variety. Each block can have
arbitrary internal ramification. Fix one genuine connector
\(\gamma\), and write
\[
       H=\operatorname{Hom}_k(V_s,V_t),\qquad
       n=\operatorname{Re}\gamma\in\mathbf Z,
\]
\[
       Z_{ij}=\gamma+c_{t,i}-c_{s,j},\qquad
       \eta(z)=\operatorname{Im}(e^{-i\theta}z),\quad
       \cos\theta>0.
\tag{1}
\]
All source and target phase calibrations, end identifications,
and cap maps are the supplied ones.

For a current central band use
\[
       \mathcal C=I_a/I_b,\qquad
       \mathcal A=\mathcal B(a)/\mathcal B(b),\qquad
       0<a<b\le2a,
\tag{2}
\]
and also \(b\le a+\epsilon\) for the gain \(\epsilon\) of the
previous positive corrections. The ordinary quotient map is
\[
                        I_a\longrightarrow\mathcal A.
\tag{3}
\]
Here and below \(I_a\) denotes the fixed homogeneous copy
\(t^n H\), with its actual all-height gain condition. It is not
an arbitrary coefficient of a matrix in a newly chosen formal
basis.

Let \(\alpha\) be an actual section germ of \(\mathcal A\).
The epimorphism (3) permits, after shrinking, a representative
\[
                    M\in I_a(U)\subset H,
                    \qquad \pi(M)=\alpha.
\tag{4}
\]
The notation means that the actual map is \(t^nM\). For a
finite collection of cochain entries represented on supplied
collars, (4) can be done after finite local refinement. No
surjectivity of (3) on sections of a preassigned global overlap
is asserted.

## 2. The strict lower margin through ramification

Let the central source and target phases be \(c_s,c_t\), and put
\[
                      g_0=n+\operatorname{Re}c_t
                                  -\operatorname{Re}c_s.
\tag{5}
\]
For the separated source-point blocks, the fixed-gain comparison
with the universal gain sheaf gives
\[
 (I_a)_{x_0}=
 \begin{cases}
 H,&g_0>a,\\
 0,&g_0\le a.
 \end{cases}
\tag{6}
\]
This is the fixed-slice statement of
[the universal gain comparison](universal_gain_parameter_and_difference_caps.md),
§§2--3. The strict inequality in (6) is essential. At equality,
the two distinct ambient cotangent vectors admit a base direction
decreasing every nearby target-minus-source height to first
order. An actual constant map preserving the lattices throughout
that neighborhood must then be zero. A diagonal constant-action
map would be an exception; the separated-endpoint hypothesis
excludes it here.

The positive part of (6) has a useful uniform version. Given
\(g_0>a\), choose \(d>0\) with \(2d<g_0-a\), and shrink so
that every source critical height lies in
\((\operatorname{Re}c_s-d,\operatorname{Re}c_s+d)\), and every
target height lies in the analogous interval about
\(\operatorname{Re}c_t\). If the source finite sheaf can be
nonzero at height \(r\), then
\[
 r+a-n<\operatorname{Re}c_s+d+a-n
                         <\operatorname{Re}c_t-d.
\tag{7}
\]
The whole target end space is present at that shifted height.
Consequently **every** constant map in \(H\) belongs to \(I_a\)
on this smaller neighborhood, with a common spare gain margin.
The argument does not split any moving flag inside a ramified
block.

If \(\alpha_{x_0}\ne0\), then additionally
\[
                    \eta(\gamma+c_t-c_s)=0,
                         \qquad a<g_0\le b.
\tag{8}
\]
Indeed a strict-sign central bin is killed by the alignment
quotient, and \(g_0>b\) puts all of \(H\) in \(I_b\) near
the center. At \(g_0=b\) the coefficient is retained: the upper
endpoint is closed. At \(g_0=a\) the germ is zero, and an
actual section with that zero germ vanishes on a smaller
neighborhood. Thus the construction does not try to extend a
nonzero lower-endpoint value through a sheaf germ where it is
absent.

## 3. The projectors are actual source-target rectangle maps

In the complement of the finitely many retained alignment loci
\(\eta Z_{ij}=0\), let \(\sigma\) be a connected fine chamber.
The supplied cochain cap maps define the positive projector
\[
 P_\sigma^+(M)=
       \sum_{\eta(\gamma+c_{t,i}-c_{s,j})>0}
                         E_{t,i} M E_{s,j}.
\tag{9}
\]
At a ramified parameter with a regular sign separation, the
\(E\)'s in (9) are the corresponding whole-bin projectors.
They are not chosen splittings of the end spaces.

There is a substantive identification behind (9). The actual
real-height difference convolution in the \(\eta\) coordinate
identifies its cap kernel as a subspace of
\(H=V_s^\vee\otimes V_t\). On the rectangle indexed by a
source bin \(J\) and target bin \(I\), that kernel is the
actual subspace \(E_{t,I}HE_{s,J}\) precisely when the
corresponding difference lies on the retained side of the cut.
The source duality is precomposition by \(E_{s,J}\); the target
map is postcomposition by \(E_{t,I}\). The common end
identification is the one used in forming the difference
convolution. The complementary cap identifies the complementary
rectangle sum. This proves the equality of the projector with
(9), including its map into \(H\), rather than merely its rank.
These are the actual comparisons in
[the aligned-gain proof](aligned_gain_packet_microsupport.md), §4,
and [the angular coefficient construction](mode_specific_angular_relative_complex.md), §1.
No additional difference-phase Thom--Sebastiani theorem is used.

Regular value-strip Mayer--Vietoris shows that the bin projections
commute with all original \(\operatorname{Re}S\) cap maps.
Thus (9) is locally constant on \(\sigma\) in the fixed end
space, and respects the original filtration. Internal
Picard--Lefschetz changes do not create a new jump away from an
external alignment: the two internally exchanging critical
values have the same \(\eta\)-value, so for every opposite
endpoint they are either both selected or both unselected.
At internal ramification, a whole merging bin is selected or
unselected for the same reason.

In a relatively compact local representative the wall set and a
compatible stratification are finite and subanalytic. Only the
supplied finite connector set is used. There are finitely many
projector matrices needed in this local presentation.

## 4. Actual chamber gauges and their matrix-root jumps

For an oriented source-to-target block, write
\[
            U(M)=1+t^n M
\tag{10}
\]
as an automorphism of the direct-sum model containing \(F_s\)
and \(F_t\), acting by the indicated off-diagonal block. It is
then carried to the actual local Milnor object by the supplied
full-star reference map. Distinct source and target blocks give
\[
                  U(M)U(N)=U(M+N),\qquad U(M)^{-1}=U(M).
\tag{11}
\]
The second formula uses characteristic two. These are exact
identities, not only identities modulo the current band.

On a nonzero germ as in (8), define
\[
                     G_\sigma=U(P_\sigma^+M).
\tag{12}
\]
By (7), each of the finitely many constant matrices in (12)
is an actual full-period lattice automorphism on a common
whole star. Hence its restriction to any retained chamber or
wall collar is an actual sheaf map, even when that collar
meets ramification. Its gain is at least \(a\), with a spare
margin. This extension assertion follows from (7), not from
an unsupported extension of a Morse basis through a branch
point.

The crossing map from \(\sigma\) to \(\tau\) is
\[
 R_{\tau\sigma}=G_\tau G_\sigma^{-1}
             =U\bigl((P_\tau^+-P_\sigma^+)M\bigr).
\tag{13}
\]
At a regular single external wall, source and target internal
\(\theta\)-bases are unchanged across the wall. Let
\(B_s,B_t\) identify their fine graph ends with \(V_s,V_t\),
and set \(\widetilde M=B_t^{-1}MB_s\). Only one rectangle
changes sign in (9), so
\[
 (P_\tau^+-P_\sigma^+)M=E_{t,i}ME_{s,j},\qquad
 B_t^{-1}(E_{t,i}ME_{s,j})B_s
                         =\widetilde M_{ij}E_{ij}.
\tag{14}
\]
Thus (13) is a genuine **matrix root**
\(1+t^n\widetilde M_{ij}E_{ij}\) in the matched fine graph
frames. It is not merely a rank-one operator on the much larger
space \(H\). Its support is its own physical carrier
\(\eta Z_{ij}=0\), and its real action remains greater than
\(a\) on the retained collar.

At a simultaneous or ramified crossing, use (13) as a complete
block map. A small generic comparison path on the graph locus
crosses finitely many regular wall panels. Formula (14)
factorizes its comparison into the corresponding actual roots;
internal crossings away from the selected carrier have no
projector jump. The product is (13). All roots in this one
oriented block commute by (11). The complete map extends through
the ramified crossing by (7), without assigning independent
scalar continuations to newly split Morse points.

For any finite sequence of chambers the products telescope:
\[
 R_{\sigma_q\sigma_{q-1}}\cdots
 R_{\sigma_1\sigma_0}=G_{\sigma_q}G_{\sigma_0}^{-1}.
\tag{15}
\]
In particular every local closed loop has product one. This
gives the actual overlap and refinement identities for the
complete correction packet, including a cusp or a multiple
branch crossing inside either endpoint block.

The current positive corrections already present in a frame act
trivially on \(I_a/I_b\) under the bound in (2). Their supplied
actual conjugations are nevertheless retained in the wall word.
One does not replace that word by an unrelated positive
automorphism. This is how the current reference frames, rather
than reset initial frames, enter the construction.

On an old wall away from the new packet's own carriers, the
projector and the actual map \(G_\sigma\) agree on its two
sides in the common whole-block model. Update the specified
frames by that same actual map. The old incident word is then
its exact gauge conjugate in a fixed ambient frame and remains
the old root word in the matched updated frames. On simultaneous
panels retain the combined finite exact word. Higher commutators
are not re-expanded as allegedly new off-ray roots in an
obsolete frame. This is a statement on the supplied wall and
face collars; the new correction's endpoint faces are still
recorded by its cochain boundary as in §6.

## 5. Genuine labels and primitive recuts

The exponent \(n\) in (14) is that of the homogeneous
coefficient in the original source and target calibrations. If
a fine graph chart instead uses
\[
 \widehat c_{t,i}=c_{t,i}+\delta_{t,i},\qquad
 \widehat c_{s,j}=c_{s,j}+\delta_{s,j},
\]
where these are the prescribed genuine primitive translations,
then the same action is
\[
 Z_{ij}=\gamma_{ij}+\widehat c_{t,i}-\widehat c_{s,j},
 \qquad
 \gamma_{ij}=\gamma-\delta_{t,i}+\delta_{s,j}.
\tag{16}
\]
The fine graph basis is recut by the corresponding powers of
\(t\), and the root exponent becomes
\[
       n_{ij}=n-\operatorname{Re}\delta_{t,i}
                         +\operatorname{Re}\delta_{s,j}.
\tag{17}
\]
Equations (16)--(17) preserve both the full complex action and
the original real gain. In particular an imaginary primitive
change is accompanied by the change in its connector. It does
not create a new physical alignment wall.

For a finite sum of supplied homogeneous oriented blocks, apply
the construction to each block and retain a chosen finite order
of the actual root factors. Products between different current
blocks have gain at least \(2a\ge b\); hence the constructions
add in the acting band. Their higher-order products are retained
as actual words with the composed genuine connectors. They are
not discarded or assigned new unrelated labels.

## 6. The angular cochain that the wall maps realize

Write the actual band sequence as
\[
 0\to\mathcal C\xrightarrow{\iota}
       \mathcal E_+\oplus\mathcal E_-
             \xrightarrow{\partial}\mathcal A\to0.
\]
The representative (4) gives the degree-zero side lift
\[
                    \lambda=(q_+M,0),
                         \qquad \partial\lambda=\alpha.
\tag{18}
\]
Away from its alignment loci there is no zero bin. There
\(\lambda=\iota(P_\sigma^+M)\), by the rectangle formula
(9). The ordinary chamber gauge realizing that common
preimage is exactly (12). Its change on a wall is exactly
(13). Thus the wall construction realizes the actual
Mayer--Vietoris cochain (18), with its specified maps to
the current coefficient complex.

Suppose a supplied relative meridian cocycle has side cochain
\(\beta\) and packet coefficient \(v=\partial\beta\), as
in [the prescribed-side note](initial_ramified_meridian_relative_representative.md).
If a supplied packet zero-cochain satisfies \(d\alpha=v\),
use (18) entrywise and change the side cochain to
\[
                       \beta' =\beta-d\lambda.
\tag{19}
\]
Then \(\partial\beta'=0\), so \(\beta'=\iota w\) for its
unique common current cochain \(w\), and \(dw=c\). Formula
(19) is also the meridian calculation for inserting the actual
wall words (13). In local cochain terms their meridian change
is \(d\alpha\). The shared preimage \(w\) identifies that
calculation with the correction of the original coefficient
defect; it is not a replacement instruction to choose arbitrary
unlabelled comparison lifts for the next presentation.

At the corrected precision retain the explicit wall words,
their chamber gauges, and the original full ramified models.
The prescribed sector references are updated by those actual
current corrections. Their lower-precision values are unchanged,
and on the supplied corrected collars they have the new
agreement modulo \(I_b\). A nontrivial boundary value of
\(\alpha\) updates the corresponding entry or exit datum;
it is not silently made zero.

## 7. Lifts, relations, and boundary scope

The kernel in (3) is
\[
                I_b+(I_a\cap\mathscr H_+)
                           +(I_a\cap\mathscr H_-),
\tag{20}
\]
where the strict-sign objects are the actual cap-defined
subsheaves. If two supplied representatives have the same
packet class, their difference can be written locally as
\[
                      M'-M=N_b+N_++N_-,
\tag{21}
\]
with \(N_b\in I_b\) and
\(N_\pm\in I_a\cap\mathscr H_\pm\).

There is an explicit common-bin way to choose (21) on a
relation collar. At its center take the cohomological
strict-positive, strict-negative, and zero-bin projectors
\(P_x^+,P_x^-,D_x\). Apply them to the actual constant
difference. The first two pieces extend as actual strict-sign
sections on a smaller collar. The zero-bin piece has zero
packet class, so it belongs to \(I_b\) there after shrinking.
All operators preserve the original gain filtration. This
constructs the required \(I_a\) and \(I_b\) relation lifts
from actual maps; it does not assert global lifting through
the sheaf epimorphism (3).

With common regular cuts, this decomposition is additive.
Consequently a finite relation diagram can be refined so that
its sums and triple identities are the literal identities of
the original constant differences, followed by the same
cochain projectors. Changing the regular cuts uses their
actual common-refinement maps. This gives finite actual
collar representatives for the local relation diagram.

In a chamber,
\[
 P_\sigma^+(M'-M)=P_\sigma^+N_b+N_+.
\tag{22}
\]
The first term is in \(I_b\) on the retained refined collar;
the second is one common actual strict-side gauge. Thus the
wall factors from the two lifts agree at the current precision
up to the prescribed side gauge, and that gauge has zero
angular residue. The alternative lift
\((0,q_-M)\) of (18) gives the same class after the common
whole-star gauge \(U(M)\). All these statements keep the
actual gauges rather than forgetting them.

At the upper threshold \(g_0=b\), keep the full wall map (13)
on its collar even where some nearby fine entries acquire
gain greater than \(b\). The actual quotient gives their
correct vanishing and generization maps. They are not cut off
by deleting selected Morse entries of a coarse packet. A
terminal face can be omitted only after the whole correction
is trivial in the required new quotient on a neighborhood of
that face, or when its actual boundary trivialization is
retained.

If the supplied zero-cochain vanishes on a genuine boundary
collar, choose the zero representative there; relation changes
on neighboring collars are handled by (21)--(22). If its
relative description instead contains a nonzero boundary
homotopy, retain that homotopy in (18)--(19). The construction
does not extend arbitrary boundary values or identify an
arbitrary spatial overlap with a complete forward packet.

Thus a supplied finite local packet primitive yields actual
homogeneous wall words in the intrinsic oriented block frames,
actual side gauges, and current-band relation collars after
finite refinement. Exact preservation in an already changed
current frame is an additional issue: the additive positive
projector can produce a higher-order diagonal wall jump, as in
[the preferred-frame note, Section 6](pointwise_preferred_frame_induction.md).
The current-band calculation does not resolve that issue.
The finite-precision replacement is
[nonlinear angular factorization](nonlinear_current_angular_factorization.md),
which retains the multiplicative factors and their actual collars.
Availability and compatibility of the primitive on all spatial
stars remain the separate global descent question.
