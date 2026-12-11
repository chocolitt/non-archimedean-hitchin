# The angular Thom map from actual value cochains

September 2, 2026.

For a supplied pair of separated Milnor blocks, Mayer--Vietoris on
the complex value plane constructs the angular relative complex
directly from ordinary cochains. Its real-cap term is the actual
gain ideal, and its line term is the actual aligned packet. This
works through ramification inside either block. It gives the local
interface needed by forward-rectangle contraction for a defect
with specified compatible side representatives.

The gain ideal and the aligned packet are different sheaves. The
construction relates them by a connecting morphism, rather than
identifying them.

## 1. The supplied object and its closed value regions

Let \(U\) be a small complex base neighborhood. Fix two normalized
finite Milnor models attached to disjoint source neighborhoods in
the embedded spectral variety, with bottom local systems \(V_s,V_t\),
and one genuine connector \(\gamma\). Its coefficient copy is
\(T^\gamma H\), where
\[
                       H=\operatorname{Hom}_k(V_s,V_t),
                       \qquad k=\mathbf F_2.
\]
Retain this label throughout. We suppress its common monomial in
the notation below.

Use the actual normalized difference-value complex
\(C=C_{\mathrm{diff},\gamma}\) of
[the complex convolution construction](local_complex_difference_convolution.md).
It includes its actual end collars and satisfies
\[
             Rp_*C=0,\qquad p:U\times\mathbf C_z\longrightarrow U.
\tag{1}
\]
Its critical pairs have distinct ambient spectral covectors.
Write
\[
 h(z)=\operatorname{Re}z,
 \qquad \eta(z)=\operatorname{Im}(e^{-i\theta}z),
 \qquad \cos\theta>0,
\]
and set
\[
 H_a=\{h\le a\},\qquad H_\pm=\{\pm\eta\ge0\},
 \qquad \ell=\{\eta=0\}.
\tag{2}
\]

All section complexes in what follows are derived direct images
over the indicated closed value regions. In particular, varying
\(a\) means the actual closed region \(h(z)\le a\) in the total
\((x,a,z)\)-space. It is not a collection of unrelated fiber
cohomology groups. On a bounded \(a\)-window the actual regular
end collars give uniform compactified representatives, as in the
complex-convolution and aligned-packet proofs. Restriction maps,
their cones, and proper base change can therefore be used in the
parameter families, including at equality thresholds.

One simultaneous compactification is explicit. Set
\(v_\theta=e^{i\theta}/\cos\theta\) and translate the value
coordinate by \(z'=z-av_\theta\). Then \(H_a\) becomes
\(\{h(z')\le0\}\), while \(H_\pm\) and \(\ell\) are unchanged.
All the regions are fixed closed cones. On a compact parameter
window, all translated critical values lie in one disc. Radial
retraction through the actual exterior collar to a larger closed
disc preserves these cones and their intersections. It gives
compact representatives for the entire diagram. Any angular
monodromy of the exterior local system is retained; it is not
replaced by a constant sheaf.

It is convenient first to use relative cones:
\[
 \begin{aligned}
 \mathcal F(a)&=\operatorname{Cone}\bigl(
 R\Gamma(\mathbf C;C)\longrightarrow R\Gamma(H_a;C)\bigr),\\
 \mathcal Q_\pm(a)&=\operatorname{Cone}\bigl(
 R\Gamma(H_\pm;C)\longrightarrow
                 R\Gamma(H_a\cap H_\pm;C)\bigr),\\
 \mathcal B(a)&=\operatorname{Cone}\bigl(
 R\Gamma(\ell;C)\longrightarrow
                 R\Gamma(H_a\cap\ell;C)\bigr).
 \end{aligned}
\tag{3}
\]
These are relative cochains shifted by \([1]\). By (1),
\(\mathcal F(a)=R\Gamma(H_a;C)\) canonically.

## 2. One Mayer--Vietoris diagram gives the triangle

Apply the ordinary closed-cover Mayer--Vietoris sequence to
\(\mathbf C=H_+\cup H_-\), and to
\(H_a=(H_a\cap H_+)\cup(H_a\cap H_-)\). Restriction gives one
commuting diagram of triangles
\[
\begin{array}{ccccc}
R\Gamma(\mathbf C;C)&\longrightarrow&
 R\Gamma(H_+;C)\oplus R\Gamma(H_-;C)&\longrightarrow&
 R\Gamma(\ell;C)\\
\downarrow&&\downarrow&&\downarrow\\
R\Gamma(H_a;C)&\longrightarrow&
 R\Gamma(H_a\cap H_+;C)\oplus R\Gamma(H_a\cap H_-;C)
 &\longrightarrow&R\Gamma(H_a\cap\ell;C).
\end{array}
\tag{4}
\]
The closed-cover sequence is exact already on sheaf stalks; tensor
its constant-sheaf sequence with \(C\) and take derived sections.
Thus a critical value on a cut does not obstruct (4). This can be
formed using one functorial cochain resolution. Taking
vertical cones therefore gives the actual natural triangle
\[
 \boxed{
 \mathcal F\longrightarrow\mathcal Q_+\oplus\mathcal Q_-
       \longrightarrow\mathcal B\longrightarrow\mathcal F[1].}
\tag{5}
\]
No thimble basis, individual critical branch, or comparison of
dimensions enters (4).

The cone formulation in (3) makes (5) functorial before applying
(1). For example, a supplied map of complete value-cochain models
gives a map of the entire triangle. Restrictions for nested closed
caps compose literally. Families of cuts and compatible domain
refinements give the corresponding cochain homotopies.

## 3. The terms are the actual gain and side sheaves

Let \(\mathscr I\) be the universal gain sheaf on
\(U\times\mathbf R_a\): its sections are locally constant matrices
whose homogeneous maps satisfy
\[
             t^{\operatorname{Re}\gamma}M F^s_r
                         \subset F^t_{r+a}
                  \quad\text{for every real }r
\tag{6}
\]
on their whole open domain in \((x,a)\). The actual comparison is
\[
                       \mathcal F=\mathscr I
                          \subset\operatorname{pr}_U^{-1}H.
\tag{7}
\]
Indeed, equations (18)--(20) of
[the complex convolution note](local_complex_difference_convolution.md)
identify the closed real cap with the ordinary finite difference
kernel, including its specified map into \(H\).
[The universal-gain comparison](universal_gain_parameter_and_difference_caps.md),
Sections 1--2, identifies that kernel with (6) on the whole parameter
space. This is an identification of ordinary sheaves, not just their
vertical ranks.

Likewise,
\[
 \mathcal B
  =\mathsf L P_{\mathbf R}(C|_\ell)
  =\operatorname{im}\bigl(
       \mathscr I\longrightarrow\operatorname{pr}_U^{-1}\mathscr A
                         \bigr),
\tag{8}
\]
where \(\mathscr A=H/\mathscr K\) is the full alignment-packet
coefficient sheaf. The first equality is precisely the closed-line
relative-cone formula; the second is equations (19)--(21) of
[the aligned-gain proof](aligned_gain_packet_microsupport.md).
Thus \(\mathcal B\) is the same ordinary sheaf used by the
forward-rectangle theorem.

Since the first and third terms of (5) are ordinary, its long
cohomology sequence forces both middle summands to be ordinary,
and (5) is the short exact sequence
\[
 0\longrightarrow\mathscr I
  \longrightarrow\mathcal Q_+\oplus\mathcal Q_-
  \longrightarrow\mathcal B\longrightarrow0.
\tag{9}
\]

For comparison with the earlier bin description, let
\(\mathscr H_\pm\subset H\) be the actual strict-sign subsheaves
constructed from the value-cap projectors. Then the individual
restriction maps in (4) identify
\[
 \mathcal Q_\pm
     =\mathscr I/(\mathscr I\cap
                           \operatorname{pr}_U^{-1}\mathscr H_\mp).
\tag{10}
\]
Here is a stalk check retaining the maps. Choose regular value bins
at a base point. A strict negative bin contributes zero to the
positive half-plane pair; a strict positive bin contributes its
unchanged relative real-cap cohomology. For a bin whose critical
values lie on \(\ell\), restriction from the bin to its closed
positive half and then to \(\ell\) preserves the corresponding
relative cap complex. This is the same conical critical-neighborhood
and regular-corridor calculation used in the restriction lemma of
[the aligned-gain proof](aligned_gain_packet_microsupport.md),
Section 3. It includes a critical value on the boundary of \(H_a\).
Consequently the map from \(\mathscr I\) to \(\mathcal Q_+\) is the
actual projection killing exactly its negative-bin summands.
Refinement and proper base change identify its kernel and quotient
as sheaves. The negative case is identical. This proves (10) using
the cap maps, rather than choosing a splitting of the quotient.

## 4. Fixed gains and the ramified angular Thom morphism

Write \(I_a\) for the fixed-gain sheaf on \(U\). Because the two
source neighborhoods are disjoint, the fixed-slice lemma in
[the gain-band comparison](gain_band_packet_comparison.md), Section 1,
gives
\[
                  i_a^{-1}\mathscr I=I_a.
\tag{11}
\]
The reason is substantive: a gain-preserving map between these
distinct spectral supports has zero microlocal map and therefore
strictly positive additional gain locally. A zero-margin diagonal
identification would invalidate (11); it is excluded here by the
separated-endpoint hypothesis.

For fixed \(a<b\), take the actual restrictions from level \(b\)
to level \(a\). Equations (8), (10), and (11) show that all three
vertical maps in (9) are monomorphisms. For the middle terms this
also follows directly from (10), since
\(I_b\cap\mathscr H_\mp=I_b\cap(I_a\cap\mathscr H_\mp)\).
Taking their ordinary quotients gives
\[
 \boxed{
 0\longrightarrow\mathcal C_{a,b}
  \longrightarrow\mathcal E_{+,a,b}\oplus\mathcal E_{-,a,b}
  \longrightarrow\mathcal A_{a,b}\longrightarrow0,}
\tag{12}
\]
where
\[
 \begin{aligned}
 \mathcal C_{a,b}&=I_a/I_b,\\
 \mathcal E_{\pm,a,b}
   &=I_a/\bigl(I_b+(I_a\cap\mathscr H_\mp)\bigr),\\
 \mathcal A_{a,b}
   &=\mathcal B(a)/\mathcal B(b)
     =I_a/\bigl(I_b+(I_a\cap\mathscr K)\bigr).
 \end{aligned}
\tag{13}
\]
In particular the angular relative complex
\[
 \mathcal R_\eta(\mathcal C_{a,b})
    =\operatorname{Cone}\bigl(
       \mathcal C_{a,b}\longrightarrow
       \mathcal E_{+,a,b}\oplus\mathcal E_{-,a,b}\bigr)[-1]
\tag{14}
\]
has the canonical identification and morphism
\[
 \boxed{
 \mathcal R_\eta(\mathcal C_{a,b})
       \simeq\mathcal A_{a,b}[-1]
       \longrightarrow\mathcal C_{a,b}.}
\tag{15}
\]
This is the ramified angular Thom morphism. It is the actual
value-cochain realization of
[the mode-specific angular resolution](mode_specific_angular_relative_complex.md).

For one graph action \(Z\), put \(w=\operatorname{Re}Z\) and
\(v=\eta Z\). Direct calculation of (3) gives
\[
 \begin{aligned}
 \mathcal F(a)&=k_{\{w>a\}},\\
 \mathcal Q_\pm(a)&=k_{\{w>a,\ \pm v\ge0\}},\\
 \mathcal B(a)&=k_{\{w>a,\ v=0\}}.
 \end{aligned}
\tag{16}
\]
Therefore (15) is exactly
\(i_*i^!k_{\{a<w\le b\}}\to k_{\{a<w\le b\}}\), with
\(i^!=i^{-1}[-1]\) for the cooriented normal coordinate \(v\).
Both threshold conventions are retained: the lower endpoint is
open and the upper endpoint closed.

For several roots, (15) is mode-specific. It is not local cohomology
of the full matrix sheaf on the union of all geometric walls. A
strictly positive mode is already carried isomorphically by its
positive side term and has no angular residue, even at a point
lying on another mode's wall.

## 5. Which actual obstruction classes this represents

Let \((P,P_0)\) be a supplied spatial pair, with an actual cochain
model for the sheaves above. A degree-\(q\) relative cocycle for
(14) consists of
\[
 c\in C^q(P,P_0;\mathcal C_{a,b}),\qquad
 \beta_\pm\in C^{q-1}(P,P_0;\mathcal E_{\pm,a,b}),
\]
with
\[
           dc=0,\qquad d(\beta_+,\beta_-)=\iota(c).
\tag{17}
\]
Its packet representative is
\[
             v=\partial(\beta_+,\beta_-)
                       \in Z^{q-1}(P,P_0;\mathcal A_{a,b}).
\tag{18}
\]
The connecting image of \([v]\) is the original \([c]\).
Thus an actual off-wall neutralization supplies the needed input
precisely when its two sides extend as sections of the actual
closed-side sheaves in (12). When supplied whole-block collar
matrices already represent those prescribed side neutralizations,
their quotient maps (10) give the extensions. All their
Picard--Lefschetz coordinate changes are the cohomology maps already
present in (4).

Compact support of an arbitrary \(\mathcal C_{a,b}\)-cocycle does
not by itself give (17). Already in (16),
\(\mathcal C_{a,b}\) lives on an open spatial strip, while the
packet lives on its alignment hypersurface. Nor does an arbitrary
neutralization on the complement of the union of several root
walls automatically give the mode-specific two side extensions.
Equations (17), not projection of \([c]\), specify the class
covered by the construction.

For the unramified actual wall presentation, (15)--(18) recover
the normal Thom comparison of
[the relative-defect bridge](actual_wall_presentation_relative_defect_bridge.md).
At ramification they give the same comparison whenever the supplied
presentation has complete Milnor-block side collars. This is a
local statement; it does not manufacture missing side data from
an arbitrary approximate atlas.

## 6. Forward contraction keeps the transverse faces

Take a complete forward rectangle \((D,E)\), its remaining
parameter neighborhood \(T\), and a compact gain interval
\([a,b]\) lying in its inner complete-packet window. These are the
domains of
[the forward-rectangle criterion](forward_rectangle_gain_packet_criterion.md).
The actual band theorem gives
\[
 \mathfrak R_{D,E}(\mathcal A_{a,b})=0
                      \quad\text{as a complex of sheaves on }T.
\tag{19}
\]
Here \(\mathcal A_{a,b}\) is exactly the band in (13), by (8),
so no new packet test has replaced the original coefficient object.

Restrict \(T\) to a compact constructible parameter domain in that
neighborhood, and let \(T_0\subset T\) be its specified transverse
boundary subspace. Proper relative Fubini gives
\[
 \begin{split}
 &R\Gamma\bigl(D\times T,
       (E\times T)\cup(D\times T_0);\mathcal A_{a,b}\bigr)\\
 &\hspace{25mm}\simeq
 R\Gamma\bigl(T,T_0;\mathfrak R_{D,E}(\mathcal A_{a,b})\bigr)=0.
 \end{split}
\tag{20}
\]
The same holds with \(\mathcal R_\eta(\mathcal C_{a,b})\) in
place of \(\mathcal A_{a,b}\), with the shift in (15).
Consequently a supplied cocycle (17) relative to these actual
forward and transverse faces admits a primitive there. Its image
is a primitive of the actual gain-layer cocycle \(c\).

This is a cochain-level assertion: in a finite cellular model,
use (18), solve \(v=d\alpha\) using (20), lift \(\alpha\)
locally through the epimorphism in (12), and subtract its
differential from \(\beta\). The result lies in the image of
\(\mathcal C_{a,b}\); its unique preimage is the required
primitive. Equivalently use a functorial resolution of (12).
All operations can be performed relative to the displayed faces.

If the original cocycle and its side representatives are supported
away from those faces, their restriction there is literally zero,
and they give such a relative cocycle without another choice.
One can also choose the full forward collar past the upper gain
threshold: if all aligned critical actions on that collar exceed
\(b\), then \(\mathcal A_{a,b}|_E=0\). The strict inequality
must hold for the whole retained packet. Vanishing of the packet
there is not a replacement for any still-required side boundary
condition in (17).

## 7. Naturality and the remaining assembly condition

For a common actual value object, the whole triangle (5), its band
sequence, and (20) commute with actual restrictions of domains,
stable comparisons preserving the full cap data, and connector
transport. Forward directions range over the compact convex family
\(b_0(V)=e^{i\theta}\). The common forward pairs and proper
direction simplices of
[the overlap theorem](forward_packet_overlap_and_refinement.md)
therefore supply coherent comparisons of the resulting extracted
complexes and contractions. Internal ramification remains inside
the full spaces \(V_s,V_t\); no count of zero-action internal
Picard--Lefschetz changes is needed for this local argument.

For a finite chain of complete packet charts with a supplied
common transverse collar model, choose overlapping inner action
windows and actual common-pair comparisons on their intersections.
The resulting finite local-system continuation diagram, its gain
maps, and its band cones glue by the same restriction/prism maps.
All band cones are zero by (19). Finite cellular models give finite
cochain primitives, and finite parameter simplices give their
compatibilities. More generally, if a finite overlap diagram is
already realized by these actual complete-pair complexes, its
cochain contractions can be assembled by the finite Cech-degree
filtration; the homotopy corrections raise overlap degree, so they
terminate without an action gap for internal block operations.

The hypothesis about common transverse collars is meaningful.
An isomorphism after taking complete \(\mathfrak R_{D,E}\) does
not by itself identify the cochains on an arbitrary spatial
overlap face. Nor does a quasi-isomorphism of a value germ allow
one to apply the nonlocal full-line cap functors in (3). For
unrelated ancestors, use only the actual full-domain maps supplied,
or the separately proved reduced-comparison/relative-packet
zigzags on their common inner window. The latter compare the
extracted packets; they do not silently extend the side data
\(\beta_\pm\) on an arbitrary spatial face.

An actual reference Milnor object on a smooth branch tube can
provide literal block and face restrictions for a supplied curve
packet. The construction above then thickens and contracts that
packet with its supplied side representatives. Matching a
singular-point seed to that tube, or showing that an arbitrary
global defect has the needed side representatives on all entry
and exit faces, remains a separate assertion.

All statements retain genuine labels, or a separately verified
faithful labelled subsystem. They do not identify opposite-sign
labels having the same real exponent after specialization. The
endpoint blocks here are separated; diagonal period terms and the
diagonal unit of the full endomorphism algebra are not discarded
or contracted by this argument.
