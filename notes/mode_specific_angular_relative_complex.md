# A mode-specific angular relative complex

September 2, 2026.

For one labelled comparison between two separated Milnor blocks,
the actual positive and negative value-cap projectors give a
two-sided relative complex. On a fixed real-gain band this
complex is canonically the packet coefficient sheaf shifted by
\([-1]\). It has a natural map to the actual acting coefficient
sheaf. Thus specified compatible side neutralizations realize
an actual obstruction by a packet class in degree ONE lower.

This construction does not take local cohomology of the full
matrix sheaf on the union of all root walls.

## 1. Actual strict-sign subobjects

Retain two admissible Milnor models, their original-real
filtrations, their specified common cap comparisons, and one
genuine connector \(\gamma\). Write
\[
 H=\operatorname{Hom}_k(V_s,V_t),\qquad k=\mathbf F_2,
 \qquad Z_{\alpha\beta}
       =\gamma+c_{t,\alpha}-c_{s,\beta},\qquad
 \eta(z)=\operatorname{Im}(e^{-i\theta}z).
\]
Assume \(\cos\theta>0\) and that the two spectral source
neighborhoods are disjoint. All constructions below use the
fixed homogeneous copy \(T^\gamma H\); suppress its common
monomial and write \(H\).

At \(x\), choose regular imaginary-value bins in the two
Milnor models. Their actual relative-cohomology projections
are \(E_{t,J}\) and \(E_{s,I}\). Define three operators on \(H\):
\[
 P_x^\pm(M)=
 \sum_{\ \pm\eta(\gamma+c_{t,J}-c_{s,I})>0}
               E_{t,J}ME_{s,I},\qquad
 D_x(M)=
 \sum_{\eta(\gamma+c_{t,J}-c_{s,I})=0}
               E_{t,J}ME_{s,I}.
 \tag{1}
\]
Equal-value groups are retained whole. These are complementary
idempotents:
\[
 P_x^-+D_x+P_x^+=1,\qquad
 P_x^-P_x^+=P_x^\pm D_x=D_xP_x^\pm=0.
 \tag{2}
\]

These operators come from actual cochain maps. For a regular
separator, simultaneous restriction of relative cochains to
the two value regions is a quasi-isomorphism: the intervening
regular strip has zero relative cohomology against the common
left cap. Projection to either summand defines the operator.
The restrictions commute with every original real-height
restriction. For several cuts this is one simultaneous
restriction map, so the identities (2) and all refinement
identities hold on ordinary cohomology as literal equalities.
See [the value-cut construction](intrinsic_value_cut_projectors.md),
§§1--2 and 5, and
[the two-block construction](two_block_positive_action_continuation.md).

In particular, these are endomorphisms of the original
filtered Milnor models; they do not rotate the real
filtration. Internal ramification inside a regular bin
does not affect the maps.

Define subsheaves of the constant sheaf \(\underline H\) by
\[
 \mathscr H_\pm(O)=
 \{M\in\Gamma(O,\underline H):P_y^\pm M(y)=M(y)
                                 \text{ for every }y\in O\}.
 \tag{3}
\]
At \(x\), its strict-sign bins retain that sign throughout a
smaller neighborhood. Actual common refinement therefore gives
\[
 P_y^\pm P_x^\pm=P_x^\pm,\qquad
 (\mathscr H_\pm)_x=\operatorname{im}P_x^\pm .
 \tag{4}
\]
The possible splitting of a central zero bin supplies new
strict-sign summands at nearby points; it does not invalidate
(4). Thus (3) defines constructible subsheaves, including their
ordinary stalks at every packet.

For the alignment kernel \(\mathscr K\) of the
[packet coefficient sheaf](intercluster_boundary_coefficient_sheaf.md),
equations (2)--(4) give the canonical direct sum
\[
 \mathscr K=\mathscr H_-\oplus\mathscr H_+.
 \tag{5}
\]
This is a decomposition of the off-alignment modes, not a
choice of thimble bases.

## 2. Passing to the genuine gain band

Let \(a<b<N\), and use the actual homogeneous gain sheaves
\(I_a,I_b\subset\underline H\). Put
\[
 \mathcal C=I_a/I_b,\qquad
 \mathcal C_\pm
  =\frac{I_b+(I_a\cap\mathscr H_\pm)}{I_b}
       \ \subset\mathcal C .
 \tag{6}
\]
The extra finite-cutoff term \(I_N\) is redundant on this band.

Each constant coarse-bin operator in (1) preserves every
gain ideal on its entire neighborhood. Hence it acts on
\(\mathcal C\), and at \(x\)
\[
 (\mathcal C_\pm)_x=P_x^\pm\mathcal C_x,\qquad
 \mathcal C_x
   =P_x^-\mathcal C_x\oplus D_x\mathcal C_x
                           \oplus P_x^+\mathcal C_x.
 \tag{7}
\]
For example, if two strict-sign representatives agree modulo
\(I_b\), applying their complementary projections shows
that both are zero in the quotient. This proves their
intersection is zero as sheaves, including at a gain threshold.

The kernel computation in
[the gain-band comparison](gain_band_packet_comparison.md), §3,
now gives
\[
 \mathcal K=\mathcal C_-\oplus\mathcal C_+,\qquad
 \mathcal A=\mathcal C/\mathcal K .
 \tag{8}
\]
Here \(\mathcal A\) is the actual full packet quotient of the
gain layer. For \(a=n\epsilon,\ b=(n+1)\epsilon\), it is the
corresponding labelled piece of \(A_n=C_n/K_n\).
The proof uses local representatives in \(I_a\), not one
global representative of a section of \(\mathcal C\).

## 3. The two-sided cap resolution and its shift

Define the closed-side coefficient objects
\[
 \mathcal E_+=\mathcal C/\mathcal C_-,
 \qquad
 \mathcal E_-=\mathcal C/\mathcal C_+ .
 \tag{9}
\]
The positive object retains positive and zero modes, and the
negative object retains negative and zero modes.
These are actual quotient sheaves, equivalently the
degree-zero cofibers of the strict-sign inclusions (6).
They are defined by the cap maps above on the whole packet
neighborhood.

There is a natural short exact sequence
\[
 \boxed{
 0\longrightarrow\mathcal C
   \xrightarrow{\iota}\mathcal E_+\oplus\mathcal E_-
   \xrightarrow{\partial}\mathcal A
   \longrightarrow0 .
 }
 \tag{10}
\]
Here \(\iota(M)=([M],[M])\), and
\[
 \partial([u],[v])=[u-v].
 \tag{11}
\]
Changing a representative by the discarded strict-sign
subobject does not change (11). The kernel of \(\iota\) is
\(\mathcal C_-\cap\mathcal C_+=0\). If \(u-v=k_-+k_+\),
then \(u-k_-=v+k_+\) supplies a common local representative,
proving exactness in the middle. Surjectivity is also local.
These arguments prove exactness of ordinary sheaves; no
claim of surjectivity on global sections is used.

Define the angular relative complex by
\[
 \mathcal R_\eta(\mathcal C)=
 \operatorname{Cone}
 \bigl(\mathcal C\xrightarrow{\iota}
                      \mathcal E_+\oplus\mathcal E_-\bigr)[-1].
 \tag{12}
\]
It has \(\mathcal C\) in degree zero and
\(\mathcal E_+\oplus\mathcal E_-\) in degree one.
The actual map (11) gives a canonical quasi-isomorphism
\[
 \boxed{\mathcal R_\eta(\mathcal C)\simeq\mathcal A[-1].}
 \tag{13}
\]
The cone triangle also supplies the canonical morphism
\[
 \mathcal R_\eta(\mathcal C)\longrightarrow\mathcal C .
 \tag{14}
\]
Under (13), it is the extension-class map
\(\mathcal A[-1]\to\mathcal C\) of (10). This map, rather
than the same-degree quotient \(\mathcal C\to\mathcal A\),
is the relevant interface with the original obstruction.

All maps in (10)--(14) can be formed in ordinary cochain
complexes of sheaves. They commute with the supplied actual
stable comparisons, regular-cut refinements, and matched
connector transports, because their defining relative
restriction maps do.

## 4. Comparison with ordinary local cohomology for one root

For an unramified root let \(w=\operatorname{Re}Z\) and
\(v=\eta Z\). The separated endpoints imply \(dZ\ne0\).
Thus \(w,v\) are independent local real coordinates, and
\[
 \mathcal C=k_{\{a<w\le b\}},\qquad
 \mathcal C_\pm=k_{\{a<w\le b,\ \pm v>0\}},
\]
\[
 \mathcal E_\pm=k_{\{a<w\le b,\ \pm v\ge0\}}.
 \tag{15}
\]
The other coordinates contribute a constant factor. In these
product coordinates,
\[
 \mathcal E_\pm
  =Rj_{\pm*}j_\pm^{-1}\mathcal C,\qquad j_\pm:\{\pm v>0\}\to U.
 \tag{16}
\]
There are no higher direct images from the contractible
one-sided normal intervals. The calculation remains valid
at both real-gain endpoints because their coordinate is
independent of \(v\).

Consequently (12) is exactly
\[
 R\mathcal\Gamma_{\{v=0\}}\mathcal C
   =i_*i^!\mathcal C
   \simeq i_*i^{-1}\mathcal C[-1]
   =\mathcal A[-1].
 \tag{17}
\]
The coorientation is given by increasing \(\eta\); over
\(\mathbf F_2\) there is no orientation sign to choose.

For several modes, (12) is deliberately more selective than
ordinary local cohomology on the union of their walls.
If only the first of two modes aligns at \(x\), the two copies
of that mode in (9) have one relative residue. A strictly
positive second mode occurs in only \(\mathcal E_+\), and
the diagonal map on it is an isomorphism, so it contributes
no residue. Ordinary support on the first wall would also
retain the second mode. At a ramified packet, equations
(1)--(7) replace these individual roots by the actual
matching-bin spaces.

## 5. The explicit cochain interface

Suppose this local resolution is used with compatible
comparison maps on the cover under consideration. Let
\[
 c\in\check C^2(\mathcal C),\qquad \delta c=0,
\]
be the actual central matrix defect. A specified two-sided
neutralization means cochains
\[
 \beta_\pm\in\check C^1(\mathcal E_\pm),\qquad
 \delta(\beta_+,\beta_-)=\iota(c).
 \tag{18}
\]
The relative cocycle \((c,\beta_+,\beta_-)\) lies in the
total complex of (12). Under (13), its class is represented
by the packet one-cocycle
\[
 v=\partial(\beta_+,\beta_-),\qquad \delta v=0.
 \tag{19}
\]
Thus it belongs to \(H^1(\mathcal A)\), and its connecting
image under (10) is the original class \([c]\in H^2(\mathcal C)\).

The resulting correction can be written at cochain level.
If \(v=\delta\alpha\), choose local lifts
\(\nu\in\check C^0(\mathcal E_+\oplus\mathcal E_-)\) of
\(\alpha\), refining the cover if necessary. Then
\[
 \partial(\beta-\delta\nu)=0.
 \]
Exactness of (10) gives the unique cochain \(b\) with
\[
 \iota(b)=\beta-\delta\nu .
 \]
Since \(\iota\) is injective, (18) implies
\[
 \boxed{\delta b=c.}                                    \tag{20}
\]
One can use a Čech resolution computing these groups or the
equivalent derived construction; the only lifts used are
local lifts along the stated epimorphism.

In particular, acyclicity of the packet sheaf kills a
SPECIFIED relatively realized defect. It does not require
the unrelated assertion that
\(H^2(\mathcal C)\to H^2(\mathcal A)\) is injective.

## 6. Exactly what side compatibility is required

The objects (9) specify the meaning of compatible off-ray
neutralization through a packet. On a packet star centered
at \(x\), a positive-side datum must have one local class
\(M_+\in\mathcal C_x\) whose projections to
\(\mathcal E_+\) give the prescribed values on every nearby
side and refinement; analogously for the negative side.
On a resolved chamber, this tests the actual positive or
negative cap projection. The condition uses quotient
germs in the gain layer, including its threshold stalks.
It does not require one global \(I_a\)-matrix lift.

An arbitrary cochain on the complement of the geometric
union of walls need not satisfy this condition. Nor do
unrelated choices of one-sided limits supply (18). Actual
collar comparisons giving sections of (9) do supply it,
and (19) automatically retains their packet joint and
chart-seam relations. Constructing such neutralizations
at every later nonlinear order remains a separate task;
the higher-order obstruction in
[the angular-defect note](angular_descent_defect_and_heisenberg_countermodel.md)
is not removed by this local resolution.

For finitely many genuine labels, take the direct sum of
the constructions in the labelled coefficient system,
with the supplied permutation and comparison maps.
Keep this signed exact sequence in the labelled system.
Two labels with the same real exponent and opposite
imaginary signs can specialize to the same matrix, so
the ordinary images of the strict-sign subobjects can
intersect; see [the explicit collision and value-descent
audit](labelled_neutralization_value_descent_obstruction.md).
One must not replace (10) by the sequence of those images.
After a labelled realization and its side neutralizations
give the equation (20), specialization of that linear
cochain equation gives the ordinary matrix correction.
An independently verified faithful coefficient subsystem
also permits using (10) directly in ordinary coefficients.
