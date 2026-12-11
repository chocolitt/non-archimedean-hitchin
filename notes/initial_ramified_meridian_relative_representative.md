# The prescribed-side representative of one ramified meridian

September 2, 2026.

On one complete Milnor packet star, the two prescribed sector
references give an explicit representative in the angular
Mayer--Vietoris complex. Its packet coefficient is the difference
between those references, hence the actual seam meridian
\(S_iS_j^{-1}\). Taking both angular sides from one reference
instead gives zero packet coefficient. Boundary trivializations
are therefore part of the statement.

The construction below includes ramification inside either of two
separated central source blocks. It uses the actual full-star maps
of [the initial presentation](initial_finite_stokes_presentation.md),
not arbitrary extensions of maps known only on graph sectors.
Everything is over \(k=\mathbf F_2\).

## 1. Actual references at the current precision

Fix one common packet neighborhood \(U\). All the local Milnor
objects \(F_i\) and the reference maps being used are defined on
this whole neighborhood. Their full cohomological comparisons
include the actual end collars, phase recuts, and genuine complex
connector labels.

Use a current additive gain layer
\[
                  \mathcal C=I_a/I_b,
       \qquad 0<a<b\le 2a,\qquad b\le a+\epsilon,
\tag{1}
\]
where the previously inserted positive corrections have gain at
least \(\epsilon\). Products of two current terms vanish in this
layer. Conjugation by prior positive corrections acts trivially
on it; actual degree-zero block transport is retained.

For the selected separated source and target blocks, retain the
actual homogeneous coefficient subsystem and its connector. A
finite sum of these subsystems can be used when its actual
transport and refinement maps have been supplied. Noncommuting
Stokes products are formed before taking their current class;
one does not assign new imaginary labels to arbitrary coefficients
of an unlabelled \(B\)-matrix.

Let \(g_{ij}:F_j\to F_i\) be the lifted maps in the presentation.
Let \(r^+\) and \(r^-\) be the two **prescribed** physical-side
reference cocycles. For each sign, a common sector is used for all
indices, and its full-star extension satisfies
\[
 r^\pm_{ij}r^\pm_{jk}=r^\pm_{ik},\qquad
                 g_{ij}(r^\pm_{ij})^{-1}\in1+I_a.
\tag{2}
\]
These are actual identities and current-gain estimates on
neighborhoods of all the retained collars. The initial preferred
maps provide (2) when \(a\le\epsilon_0\), with \(\epsilon_0\)
as in the initial-presentation note. At a later stage (2) must
hold for the maintained current references. The initial bound
alone does not establish a later-stage statement.

Write \(\rho_{ij}\) for the resulting flat coefficient transport.
With all terms in the target frame, set
\[
 \begin{aligned}
 c_{ijk}&=[g_{ij}g_{jk}g_{ik}^{-1}-1],\\
 u^\pm_{ij}&=[g_{ij}(r^\pm_{ij})^{-1}-1].
 \end{aligned}
\tag{3}
\]
Expanding the products in (2) gives
\[
             \delta_\rho u^+=c=\delta_\rho u^-.
\tag{4}
\]
For example,
\(c_{ijk}=u^\pm_{ij}+\rho_{ij}u^\pm_{jk}-u^\pm_{ik}\).
The same formula holds on the actual dual cells of a finite
wall-and-seam presentation. Reverse edges use the transported
negative coefficient of the original edge. In characteristic two
the minus signs agree with plus signs, but the coefficient
transport is still necessary.

## 2. The angular relative representative

For this actual separated-block coefficient subsystem, the
[value-cochain Mayer--Vietoris construction](ramified_angular_mayer_vietoris_triangle.md)
gives the short exact sequence
\[
 0\longrightarrow\mathcal C
   \xrightarrow{\iota=(q_+,q_-)}
           \mathcal E_+\oplus\mathcal E_-
   \xrightarrow{\partial}\mathcal A\longrightarrow0.
\tag{5}
\]
Here \(\mathcal A=\mathcal B(a)/\mathcal B(b)\) is the actual
aligned gain band, and \(\pi:\mathcal C\to\mathcal A\) is its
quotient map. With the standard difference convention,
\[
                 \partial(q_+x,q_-y)=\pi(x-y).
\tag{6}
\]
All these maps are induced by the same closed real caps and
closed imaginary half-planes. They exist as maps of sheaves
through ramification; they are not independent projections in
different Morse bases.

Use one simultaneous cochain resolution of (5) and its face
restriction diagrams. One may use a compatible injective
resolution, or a cellular model of the actual constructible
diagram. This is not an assertion that a constructible sheaf is
acyclic on a contractible star, nor that an arbitrary quotient
map surjects on sections of a fixed overlap.

Put
\[
                   \beta=(q_+u^+,q_-u^-).
\tag{7}
\]
Equation (4) implies \(d\beta=\iota c\). Thus
\[
       z=(c,\beta)\in
 C^2\!\left(U;
   \operatorname{Cone}(\mathcal C\to
                \mathcal E_+\oplus\mathcal E_-)[-1]\right)
\tag{8}
\]
is a cocycle. The canonical quasi-isomorphism of this angular
relative complex with \(\mathcal A[-1]\) sends it to
\[
 \boxed{
          v=\partial\beta
                    =\pi(u^+-u^-)\in Z^1(U;\mathcal A).}
\tag{9}
\]
Its connecting image is the original coefficient cocycle \(c\).
This is a representative constructed from the actual prescribed
side data, not the image of an arbitrary class in
\(H^2(U;\mathcal C)\).

The auxiliary lift \(g\) drops out of (9). Indeed, (3) gives
\[
 u^+_{ij}-u^-_{ij}
             =[r^-_{ij}(r^+_{ij})^{-1}-1].
\tag{10}
\]
Consequently the residue has the genuine finite labels of the
actual reference ratio. If an auxiliary unlabelled lift is used
to write (3), it can only be projected to a labelled subsystem
when that realization has been supplied. Formula (10) computes
the labelled meridian directly from the given Stokes maps and
does not require assigning labels to the auxiliary lift.

## 3. The actual seam square

On fine graph sectors write the prescribed comparison maps as
\[
 r^\pm_{ij}=B_{i,\pm}B_{j,\pm}^{-1},
             \qquad S_i=B_{i,+}^{-1}B_{i,-}.
\tag{11}
\]
Then the exact matrix identity is
\[
 r^-_{ij}(r^+_{ij})^{-1}
       =B_{i,+}\,(S_iS_j^{-1})\,B_{i,+}^{-1}.
\tag{12}
\]
The packet coefficient on the seam is therefore
\[
 \boxed{
 v_{ij}=\pi\left(
    \operatorname{Ad}_{B_{i,+}}
                         [S_iS_j^{-1}-1]\right).}
\tag{13}
\]
All conjugations, periods, and whole-block refinements in (13)
are the supplied cohomological ones. For a simultaneous crossing,
\(S_i\) and \(S_j\) are the full ordered packet maps. Splitting
into individual Morse entries is only a way of computing these
maps on the graph locus.

If the prescribed graph frames have nonidentity seam maps
\(H_\pm\), the same small square uses
\[
                    S_iH_-S_j^{-1}H_+^{-1}
\tag{14}
\]
in the chosen common frame. This is the usual meridian product
including both seam edges. Identity seam maps give (13).

There is no conflict with an actual full-star map intertwining
the two Stokes presentations. The two restrictions of one such
map satisfy their exact intertwining square. Formula (13)
measures the difference between the *prescribed side reference
squares*. The difference between the actual lift and those
references is recorded by \(u^+\) and \(u^-\).

In particular, setting \(r^+=r^-\) gives
\[
                   \beta=\iota u,\qquad v=0.
\tag{15}
\]
One has only the ordinary local primitive \(du=c\). Replacing
two prescribed references by this shared choice changes the
relative problem unless the prescribed side and boundary
identifications are changed as well.

Likewise, changing \(g_{ij}\) to \((1+w_{ij})g_{ij}\), with
\(w\) a supplied current coefficient cochain, changes
\[
 (c,\beta)\longmapsto(c+dw,\beta+\iota w).
\tag{16}
\]
This is an angular relative coboundary and leaves (9) unchanged.
It is a permitted equivalence relative to a fixed spatial face
only if the corresponding change of its boundary datum is also
retained.

## 4. Entry, exit, transverse, and threshold faces

Let \(P\) be the compact cellular domain of the packet-star
problem. Retain all its entry, exit, transverse, seam, and
gain-threshold faces, including their intersections. Let
\(P_0\) be precisely the union of faces whose prescribed
trivialization is to be fixed. A nonzero incoming face is not
silently made part of \(P_0\) with zero data.

Here is the exact relative formula. All differentials below are
written in characteristic two. In the angular cone, write
\[
                   D(c,\beta)=(dc,\iota c+d\beta).
\tag{17}
\]
A supplied degree-one boundary datum is a pair
\[
 b\in C^1(P_0;\mathcal C),\qquad
 \lambda\in C^0(P_0;\mathcal E_+\oplus\mathcal E_-)
\]
satisfying
\[
             c|_{P_0}=db,\qquad
             \beta|_{P_0}=\iota b+d\lambda.
\tag{18}
\]
Thus \(((c,\beta),(b,\lambda))\) is a degree-two cocycle of
the additional spatial relative cone. Applying (9) gives the
actual relative packet cocycle
\[
 \boxed{
       (v,v_0)=(\partial\beta,\partial\lambda),\qquad
                dv=0,\quad v|_{P_0}=dv_0.}
\tag{19}
\]
In other words, it lies in
\(C^1(P,P_0;\mathcal A)\), modeled by the mapping cone of
the face restriction. The angular connecting morphism sends
(19) to the original relative gain-layer cocycle with its
specified boundary datum.

The formulas use actual restrictions. On intersections of entry,
transverse, or cutoff faces they are the restrictions of the same
\(u^\pm\) and prescribed boundary maps. If separate boundary
presentations are used, their supplied homotopies belong in
\(\lambda\) and its own face diagram. A disagreement between
prescribed boundary maps is not removed by changing the auxiliary
sector or by choosing a different absolute primitive on \(P\).

This explains why an absolute coboundary need not solve the
problem. A common anchor can make (10) an absolute coboundary on
the whole star. Its primitive may have nonzero prescribed entry
or transverse value. Formula (19) keeps exactly that discrepancy.
Even in the shared-reference situation (15), a boundary datum
different from \((u|_{P_0},0)\) can retain nontrivial relative
information.

## 5. A forward collar with a canonical boundary primitive

There is a useful condition under which no boundary choice has
to be invented. On a face neighborhood \(N\), suppose
\(\mathcal A|_N=0\). Then (5) identifies \(\mathcal C|_N\)
with \((\mathcal E_+\oplus\mathcal E_-)|_N\). Hence
\[
                       b_N=\iota^{-1}(\beta|_N)
\tag{20}
\]
is defined uniquely, and \(db_N=c|_N\). The angular cocycle
has the canonical nullhomotopy \((b_N,0)\) there, with zero
packet boundary datum. The side terms need not vanish
individually. This uses an actual isomorphism of sheaves onto
\(\ker\partial\), not a chosen lift through a sheaf
epimorphism on an overlap.

The complete forward rectangle provides this condition with a
strict buffer. Use the notation of
[the forward-rectangle theorem](forward_rectangle_gain_packet_criterion.md):
\[
 \begin{gathered}
 w=u+iv,\qquad D=\{|u|,|v|\le R\},\qquad
 E=D\cap\{u\ge r\},\quad R/2\le r\le3R/4,\\
 \eta(z_0)=0,\qquad
 |Z(p)-z_0-e^{i\theta}w|
                    \le\delta+\varepsilon|w|,\qquad
 \delta\le R/8,\quad\varepsilon<1/8.
 \end{gathered}
\tag{21}
\]
This estimate holds on the finite pair space, on every ramified
branch. Put \(a_0=\operatorname{Re}z_0\), and choose the current
band inside the central window
\[
 a_0-R\cos\theta/8\le a<b\le a_0+R\cos\theta/8.
\tag{22}
\]
For an aligned critical pair above \(E\), (21) gives
\[
 \begin{split}
 \operatorname{Re}Z(p)
 &\ge a_0+\cos\theta\bigl(r-\delta-\varepsilon\sqrt2 R\bigr)\\
 &>b+\frac{(2-\sqrt2)R\cos\theta}{8}.
 \end{split}
\tag{23}
\]
Here alignment is used to pass from
\(\operatorname{Re}(e^{-i\theta}Z)\) to
\(\operatorname{Re}Z\). The estimates do not assert that
unaligned critical values have the same real bound.

Consequently no aligned critical action lies in \((a,b]\) on
a neighborhood of the full forward collar. The actual cap
restriction maps identify \(\mathcal B(b)\) with
\(\mathcal B(a)\) there, so
\[
                         \mathcal A|_E=0.
\tag{24}
\]
Equations (20) and (24) give the canonical forward boundary
nullhomotopy, including its intersections with transverse faces.
The argument uses the whole packet and a uniform neighborhood,
not only vanishing of individual matrix entries at a point.

There are similar geometric checks for the other outer faces.
On \(v=\pm R\), every critical pair satisfies
\(|\eta Z|>R/2\), so there is no aligned packet. On the full
left face \(u=-R\), an aligned critical value has real part
strictly below \(a\), again with a uniform buffer. These outer
faces therefore have (24) as well for the central band. An
incoming slice chosen inside the rectangle need not have this
property. Its actual incoming class and side data must remain
in (18)--(19).

In particular a gain-threshold face cannot be omitted just
because its critical value equals \(b\): the upper endpoint
of the graph model \(k_{\{a<\operatorname{Re}Z\le b,\eta Z=0\}}\)
is closed. Formula (23), or another whole-neighborhood strict
bound, is what permits a terminal face to be assigned the
canonical zero packet datum.

## 6. What this supplies to local contraction

The actual initial side references on one complete star produce
(8), with meridian coefficient (13). Prescribed face maps produce
(19), and a sufficiently forward collar has the canonical datum
(20). These are exactly the local inputs to the relative
forward-packet contraction: it may now be applied to the actual
packet class with its actual entry and transverse conditions.

No arbitrary side value has been extended in this construction.
The side maps come from supplied full-star Milnor comparisons;
all projection, restriction, and cone maps come from the one
value-cochain diagram. Actual stable comparisons and common
refinements preserving that diagram carry the formulas to their
corresponding formulas.

This is a single-star result. Changing spatial packet stars can
introduce additional anchor-overlap cochains. Their compatibility
is separate from the exact local meridian identity and is retained
in [the current-reference audit](current_sector_neutralizations_and_packet_defect.md).
