# The actual relative source complex of a finite wall presentation

September 2, 2026.

For a supplied finite physical wall presentation, the ordinary
closed-side quotient maps give a common relative source complex.
One does not need an atlas of full complex-value sheaves to
assemble this complex.  The source is the original matrix defect
together with its actual side cochains.  Its map to the ordinary
acting coefficient complex is specified before passing to packet
cohomology.

There are two separate requirements.  First the actual side
quotients and their genuine labels must descend on the retained
coefficient atlas.  Second the side cochains must be extensions
of one compatible current reference.  A collection of locally
computed packet classes does not provide either requirement.

## 1. The finite supplied data

Let \(M\) be the compact spatial region under consideration,
with its prescribed incoming, terminal, and transverse boundary
faces.  In the intended application it is the complement of
small neighborhoods of the finitely many singular branch points.
Smooth ramification is retained inside \(M\).

Fix a current central band
\[
                \mathcal C^{\rm act}=I_a/I_b,\qquad
                   0<a<b,\quad b\le2a.
 \tag{1}
\]
Use a width smaller than the positive gain bounds needed for
the current preferred-comparison and inter-block transport
lemmas.  All higher-gain relations are actual collar
relations before passing to (1).

The supplied wall presentation consists of ordinary local
Milnor models, actual lifted comparison words \(g_{ij}\),
actual whole-block branch models, and the current graph
reference off the finite graph-wall diagram.  Every elementary
coefficient has its genuine connector and calibration.
Retain all panel, seam, packet-refinement, and prescribed
boundary incidences.  The presentation is flat at the
preceding precision.

Use its supplied finite genuine coefficient atlas, denoted
\(\mathcal C^{\rm src}\), with the specialization morphism
\[
                   \sigma:\mathcal C^{\rm src}
                                 \longrightarrow\mathcal C^{\rm act}.
 \tag{2}
\]
This means the finite coefficient copies and actual incidence
transports used by the presentation, closed under its supplied
complete-block refinements.  It is not the assertion that
every entry of \(\mathcal C^{\rm act}\) has a chosen complex
label.  Nor is it the infinite sum of every \(\Gamma\)-translate.
If a later continuation introduces a new copy or incidence,
that copy and its maps have to be added and checked.

The algebra below also works for a supplied developed
incidence atlas over \(M\): then (2) includes its actual
pushforward/augmentation to the spatial coefficient diagram.
No faithfulness of (2) away from alignment is required.
Its compatibility with the actual restriction and conjugation
maps is required.

The side-descent hypothesis is precise.  The actual
comparison maps identify the strict-sign subobjects
\[
        \mathcal C^{\rm src}_-,\ \mathcal C^{\rm src}_+
                 \subset\mathcal C^{\rm src}
 \tag{3}
\]
and their complete-bin restriction maps.  This is the
matched preferred-comparison criterion, on the current
band, from
[central layer packet descent](central_layer_packet_descent.md)
and [the current-wall side-descent theorem](global_angular_band_descent_from_current_walls.md).
Its positive gap counts all earlier inter-block gauges
appearing in the supplied words.  Current gauges of
gain \(a\) act trivially by conjugation on this band
because \(b\le2a\).
At a ramified or threshold stalk it is checked on the
actual coarse-bin maps, not by density of the Morse locus.
The input includes genuine reindexing of the retained
labels.  Ordinary matrix equality after identifying
different imaginary periods would not imply this
hypothesis.

Consequently the ordinary quotient sheaves
\[
 \begin{split}
 \mathcal E_+&=\mathcal C^{\rm src}/\mathcal C^{\rm src}_-,\\
 \mathcal E_-&=\mathcal C^{\rm src}/\mathcal C^{\rm src}_+,\\
 \mathcal A&=\mathcal C^{\rm src}/
           (\mathcal C^{\rm src}_-+\mathcal C^{\rm src}_+)
 \end{split}
 \tag{4}
\]
descend with their actual maps.  The cap construction gives
the short exact sequence
\[
 0\longrightarrow\mathcal C^{\rm src}
   \xrightarrow{\iota}\mathcal E_+\oplus\mathcal E_-
   \xrightarrow{\partial}\mathcal A\longrightarrow0.
 \tag{5}
\]
Here \(\iota(c)=(q_+c,q_-c)\), and
\(\partial([u],[v])=[u-v]\).

For separated endpoint blocks, (5) is the actual
[ramified angular Mayer--Vietoris sequence](ramified_angular_mayer_vietoris_triangle.md).
Any retained strictly one-sided coefficient copies are
kept as well: on such a copy the first map of (5) is
an isomorphism onto its single nonzero side term, and
its angular cone is contractible.  One does not discard
ordinary diagonal terms merely because their angular
residue vanishes.

## 2. The complex and its ordinary augmentation

Define the two-term complex of actual sheaves
\[
 \mathcal R^{\rm src}
    =\left[\mathcal C^{\rm src}
                  \xrightarrow{\iota}
                         \mathcal E_+\oplus\mathcal E_-\right],
 \tag{6}
\]
in degrees \(0,1\).  Equivalently
\[
 \mathcal R^{\rm src}
     =\operatorname{Cone}(\iota)[-1]
     \simeq\mathcal A[-1].
 \tag{7}
\]
Projection to its degree-zero term followed by (2)
is a specified morphism
\[
          \mathcal R^{\rm src}\longrightarrow\mathcal C^{\rm act}.
 \tag{8}
\]
Under (7), this is the connecting-class, or angular
Thom, map.  It is not the same-degree projection from
the acting coefficients to packet coefficients.

Choose a finite triangulation or cellular refinement
adapted to the entire retained diagram, all its
ordinary quotient sheaves, its genuine calibration
cuts, and its prescribed faces.  Cellular relative
cochains, or a functorial sheaf resolution followed
by a finite Čech resolution, give an actual complex
\[
                  \mathcal D^\bullet
                     =R\Gamma(M,B;\mathcal R^{\rm src})
 \tag{9}
\]
for any specified boundary subcomplex \(B\).
Equation (8) gives an actual cochain morphism
\[
       \mathcal D^\bullet
                    \longrightarrow
                          R\Gamma(M,B;\mathcal C^{\rm act}).
 \tag{10}
\]
All vector spaces and matrices used for the supplied
finite problem can be retained in a finite cochain
model.

One explicit version uses a finite open cover
\(\{U_i\}\) and the total complex of
\[
 \prod_{i_0<\cdots<i_p}
 C^\bullet(U_{i_0\cdots i_p},B\cap U_{i_0\cdots i_p};
                         \mathcal R^{\rm src}).
 \tag{11}
\]
The overlap differential uses the descended actual
coefficient maps.  Its square is zero because those
maps satisfy the cocycle identities at the current
central precision.  A functorial acyclic resolution
makes (11) a genuine Čech descent model without
assuming that every intersection is acyclic.
Alternatively use the finite face-poset resolution;
it has the same augmentation (10).

Thus no comparison of full ancestor value complexes
on \(U_i\cap U_j\) is needed for (9).  The necessary
overlap morphisms are the already specified ordinary
quotient maps in (4)--(5).  Local value-cochain models
are used to construct and contract these objects,
not to replace their ordinary descent data.

## 3. One pointwise strict reference supplies the source cocycle

Let \(O\) be the common graph-wall complement, with
its supplied honest graph reference.  Use the same
reference in every comparison chart.  If \(B_i(x)\)
is its current graph-to-model comparison, set
\[
                       h_{ij}(x)=B_i(x)B_j(x)^{-1}.
 \tag{12}
\]
These are actual maps on \(O\), and
\[
                         h_{ij}h_{jk}=h_{ik}
 \tag{13}
\]
there.  The current matching invariant says
\[
                 u_{ij}=[g_{ij}h_{ij}^{-1}-1]
                                  \in\mathcal C^{\rm src}|_O.
 \tag{14}
\]
The lift in (14) is the one furnished by the genuine
current words.  It is not obtained by arbitrarily
labelling the entries of an ordinary matrix difference.

Let
\[
                    c_{ijk}
                     =[g_{ij}g_{jk}g_{ik}^{-1}-1]
 \tag{15}
\]
be the current meridian/Čech defect with its
supplied genuine representative.  Centrality and
(13) give the exact additive-band identity
\[
                (\delta_\rho u)_{ijk}
                  =u_{ij}+\operatorname{Ad}_{h_{ij}}u_{jk}
                           -u_{ik}=c_{ijk}
                                    \quad\text{on }O.
 \tag{16}
\]
Here \(\operatorname{Ad}_{h_{ij}}\) and
\(\operatorname{Ad}_{g_{ij}}\) induce the same
current coefficient transport.  Products of two
current terms have gain at least \(2a\) and
disappear in (1).

Now use the actual closed-side extension theorem for
the supplied finite wall data,
[including its collar hypotheses](bandwise_closed_side_extension_for_complete_wall_data.md).
For every retained mode, the two side projections of
(14) extend to actual closed-side cochains
\[
                       \beta_\pm
                             \in C^1(\mathcal E_\pm).
 \tag{17}
\]
That theorem uses the actual complete zero-bin
coefficients and higher-gain relations at all
crossings.  It does not extend arbitrary band
stalks or unspecified partial incoming data.

The extensions are unique on complete strict-side
graph test cones.  Therefore their actual overlap
identities follow from (12)--(14) on those test
cones.  In particular the locally constructed
extensions give the single cochains (17), rather
than unrelated local primitives.

Apply the same detection to
\[
                        \delta_\rho\beta_\pm-q_\pm c .
 \tag{18}
\]
It is an actual closed-side section and vanishes on
every complete strict-side test region by (16).
It therefore vanishes at the ramified and threshold
stalks as well.  Together with the actual Bianchi
identity this proves
\[
                    \delta_\rho c=0,\qquad
                    \delta_\rho\beta=\iota(c).
 \tag{19}
\]
Thus
\[
                             z=(c,\beta)
                    \in Z^2\!\left(R\Gamma(M;\mathcal R^{\rm src})\right)
 \tag{20}
\]
is an actual angular source cocycle.  It belongs
to the relative complex (9) after retaining the
zero boundary collar or the specified boundary
nullhomotopy of §4.  Its packet
representative is \(v=\partial\beta\), in degree one.
Its image under the ordinary augmentation is the
original matrix lifting class \(\sigma(c)\).
The off-wall side/reference information remains
in the source cocycle; the augmentation forgets
that information unless the off-wall region is
also included in the target relative pair.

This construction avoids an independent choice of a
flat anchor on every spatial star.  If independent
side anchors \(r^\pm\) are used instead, their
meridian \(R^\pm_\sigma\) appears explicitly:
\[
       (\delta_\rho\beta_\pm)_\sigma
          =q_\pm c_\sigma-[R^\pm_\sigma-1].
 \tag{21}
\]
Refining the cover does not make the last term
vanish.  The compatible pointwise reference (12)
and its actual closed-side extensions are what
remove it here.

## 4. Boundary anchors, recuts, and all incidence terms

Equation (9) means a relative complex, not deletion
of the boundary cells.  If the supplied data vanish
on a collar of \(B\), use that literal zero
restriction.  More generally retain the specified
boundary nullhomotopy:
\[
        z\in C^2(M;\mathcal R^{\rm src}),\qquad
        \nu\in C^1(B;\mathcal R^{\rm src}),\qquad
                    d\nu=z|_B.
 \tag{22}
\]
The relative cocycle is \((z,\nu)\).  Its
augmentation retains the corresponding boundary
anchor for the original acting coefficient.
Vanishing curvature alone is not a reason to
discard a nonzero boundary/reference cochain.

Integer recuts and general genuine primitive
changes are also explicit coefficient maps.
If
\[
                  S_t^{\,i}=S_t^{\,j}+\delta_t,\qquad
                  S_s^{\,i}=S_s^{\,j}+\delta_s,
 \]
then the root label changes by
\[
                         \gamma_i
                             =\gamma_j-\delta_t+\delta_s.
 \tag{23}
\]
This retains the full action
\(\gamma+S_t-S_s\), hence its angular sign.
The real part of (23) is precisely the power of
\(t\) introduced by the actual frame recut.
The additive identities for the calibrations
give the triple identities for these maps.
Therefore recuts act on the entire sequence (5),
on (9), and on its augmentation, including all
threshold faces.

Whole-block cohomological comparisons at branch
strata are handled in the same way.  Their
ordinary cap quotient maps act on every term
of (5); no separate choice of individual
ramified root bases is made.

## 5. The cellular cutoff acts on this same complex

Choose a cellular cutoff projection \(P\) near a
smooth branch tube.  Apply the same spatial mask
to the acting-coefficient component, both side
components, and the boundary-anchor components
of (9).  The map \(\iota\) is a spatially local
coefficient map, so
\[
                              P\iota=\iota P.
 \tag{24}
\]
Consequently \([d,P]\) consists exactly of the
spatial cutoff incidences in the cellular/Čech
diagram.  There is no omitted angular-side
boundary term.  The prescribed relative faces
use the restriction of the same mask.

If actual exterior and branch homotopies are
defined on the indicated source terms in this
complex, the
[cutoff identity](exterior_branch_cutoff_homotopy.md)
now applies literally:
\[
 \begin{split}
 b_E&=H_EPz,\\
 z_B&=z-db_E=(1-P)z+H_EdPz,\\
 b&=b_E+H_Bz_B,\qquad db=z .
 \end{split}
 \tag{25}
\]
The propagated cutoff cochain includes the actual
side representatives and every seam/threshold
incidence.  Applying (10) gives a primitive of
the original acting defect.

Local contractions from a full exterior packet
or a long branch strip restrict to the ordinary
objects in (5).  They may therefore be represented
in this common cochain model, with all prescribed
faces retained.  Their use does not require a
new full-value comparison between two ancestors.

## 6. What finite Čech refinement does and does not accomplish

Finite refinement assembles the complex (9), its
actual source (20), its boundary data (22), and
the augmentation (10).  Under the stated
side-descent and extension hypotheses there is
no further inter-chart morphism missing at this
central band.

This is not yet a compactly supported global
continuation theorem.  An independently extracted
complete packet on an overlap need not identify
the cochains on arbitrary transverse faces.
Nor does the existence of local primitives imply
that all overlap correction cocycles vanish.
To use (25), the exterior and branch operators
must be defined on the actual cutoff source and
all propagated incidence terms, with finite
support in the allowed region.

In particular a finite list of labels does not
alone prove that a proposed continuation has no
artificial boundary.  A new chart, face, or
packet encountered during continuation must use
an actual restriction/transport in this source
complex.  Proper finite-source continuation is
the next geometric question; it is distinct from
constructing the common source complex above.
