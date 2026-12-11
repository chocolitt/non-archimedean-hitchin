# Extending current wall coefficients to the closed angular sides

September 2, 2026.

For a finite actual wall presentation on one complete Milnor packet,
there is a useful bandwise extension argument. Current coefficients
cross walls of other modes without an inhomogeneous jump; transport
in a common increasing-imaginary-action direction then constructs
their closed-side cap germs. The proof needs the actual whole-block
collar lifts, including the higher-gain relations being discarded.
It does not apply to arbitrary sections of a half-open gain band.

## 1. The precise local input

Fix one pair of distinct central endpoint blocks, with constant
Milnor spaces \(V_s,V_t\), actual complex cap data, and a genuine
label \(\gamma\). Put \(H=\operatorname{Hom}_k(V_s,V_t)\),
\(k=\mathbf F_2\), and use the original real gain ideals
\(I_d\subset H\). Write
\[
 \eta(z)=\operatorname{Im}(e^{-i\theta}z),\quad
 \mathcal C=I_a/I_b,\quad
 \mathcal E_+=I_a/(I_b+I_a\cap\mathscr H_-),\quad
 \mathcal E_-=I_a/(I_b+I_a\cap\mathscr H_+).
\tag{1}
\]
Here \(\mathscr H_\pm\) are the actual strict-sign cap
subsheaves of \(H\). These are the closed-side sheaves of
[the angular Mayer--Vietoris triangle](ramified_angular_mayer_vietoris_triangle.md).

The following hypotheses spell out the finite presentation used.

1. Internal ramification and changes of thimble coordinates remain
   in the full local systems \(V_s,V_t\). The neighborhood has one
   actual whole-block model, or supplied actual cap-compatible
   comparisons identifying such a model.
2. Every inter-block crossing is an actual finite word of genuine
   homogeneous root maps carried by its wall panel. Current
   references are matched to the preceding presentation modulo
   \(I_a\), as in
   [the current-reference lemma](current_sector_neutralizations_and_packet_defect.md).
   Current frame changes across a panel are those actual root
   words in the matched current root frames.
3. On the compact region under consideration, all those inter-block
   factors have gain at least \(\delta>0\), and
   \[
                     b-a<\delta,\qquad b\le2a.
   \tag{2}
   \]
4. The finite coefficient expressions being continued have actual
   whole-neighborhood homogeneous \(I_a\)-lifts. Every relation
   used modulo \(I_b\) has its actual \(I_b\)-lift on the
   relevant collars. All threshold face values are retained in
   those actual lifts. The backward transport below preserves
   these gain conditions; a relation is never transported forward
   after its higher-gain validity has been lost.

The fourth condition concerns supplied collar maps, not arbitrary
quotient stalks. If a uniform choice over a compact family is
needed, the separated-endpoint positive-kernel lemma gives each
actual \(I_d\)-germ additional gain, and a finite family on compact
closed collars has a common spare margin. The local proof below
has a stronger directed control: both the negative angular spaces
and the higher real-gain spaces are nested under its BACKWARD
transport. It does not choose a global lift of an arbitrary band
section on a punctured or half-open domain.

All statements can be made in the finite genuine label system.
If a relation is checked after ordinary specialization, use the
faithfulness of the retained aligned root algebra. Opposite
imaginary actions with the same real exponent are not identified.

## 2. An exact panel formula controls inhomogeneous changes

Consider a panel in common current frames. Its two reference
cocycles are related by actual Stokes words
\[
                  r_+=S_i r_- S_j^{-1}.
\tag{3}
\]
Write \(g=(1+u_-)r_-=(1+u_+)r_+\) in the current quotient;
both \(u_\pm\) have gain \(a\). Before linearization there is
the identity
\[
 1+u_+
   =\bigl(gS_jg^{-1}S_i^{-1}\bigr)
                       \operatorname{Ad}_{S_i}(1+u_-).
\tag{4}
\]
Since \(S_j-1\) has gain at least \(\delta\), replacing \(g\)
by \(r_-\) in the first factor changes it only in gain
\(a+\delta>b\). Similarly \(\operatorname{Ad}_{S_i}\) acts
trivially on \(I_a/I_b\). Consequently
\[
 \boxed{
 u_+-u_-=
       [r_-S_jr_-^{-1}S_i^{-1}-1]\quad\text{in }\mathcal C.}
\tag{5}
\]
The right side is an inhomogeneous change of reference; it is
not being discarded by the conjugation estimate.

By hypothesis 2 it is a word in roots carried by that panel,
now expressed in one matched current root frame. Every monomial
in the word has action equal to the sum of its factors' genuine
actions. Those factors have \(\eta=0\) on the panel, so every
surviving monomial has \(\eta=0\) there as well. Thus a fixed
genuine current mode has no inhomogeneous jump across a panel
away from its own alignment locus. Composites generated at a
joint still obey this statement: their total action is aligned
at that joint, and all the incident panels and relations are
retained.

This is stronger than saying that transport conjugations are
trivial. If the current \(S_i,S_j\) were arbitrary positive
changes of reference instead of the specified root words,
the right side of (5) could contain an unrelated current-order
term. The conclusion would not follow from (2) alone.

## 3. The negative cap subspaces are nested in a common direction

Let \(x_0\) be the central branch point of this packet and
\(b_0=\lambda_t^0-\lambda_s^0\ne0\). Choose a constant real
base vector \(V\) with BOTH inequalities
\[
          \eta(b_0(V))>0,\qquad
                      \operatorname{Re}(b_0(V))<0.
\tag{6}
\]
This is possible because the nonzero complex covector \(b_0\)
is surjective onto \(\mathbf C\), and the real functionals
\(\operatorname{Re}\) and \(\eta\) are independent. After shrinking,
every source-target difference in the two whole blocks has those
strict signs on \(V\), uniformly. Along \(x(r)=x+rV\) the
actual negative cap spaces consequently satisfy
\[
       (\mathscr H_- )_{x(r_2)}
                  \subset (\mathscr H_- )_{x(r_1)}
                         \quad(r_1<r_2),
\tag{7}
\]
inside the same \(H\).

There is also nestedness for EVERY original real gain threshold
\(d\):
\[
                 I_d(x(r_2))\subset I_d(x(r_1))
                           \quad(r_1<r_2).
\tag{7a}
\]
Indeed \(-V\) has strictly positive original real difference
evaluation, so the constant-field real-gain theorem applied
backwards proves (7a), in fact with a strict gain increase.
This is a statement about actual sheaf germs on their flow
collars.

This is a filtration statement, not a splitting into individual
moving eigenspaces. To prove it, apply the cohomological
monotonicity argument of
[the constant-field transport theorem](intercluster_constant_field_gain_transport.md)
to the value coordinate \(-\eta\), with the actual common
comparison end. Negative \(\eta\)-gain decreases along \(V\),
so a map lying in a later negative cap space lies in every
earlier one. The proof uses the actual relative sublevel
inclusions and remains valid at ramification.

In particular, suppose an aligned packet is crossed at time
\(r_0\). A supplied coefficient in its whole zero-bin space
lies in \(\mathscr H_-\) immediately before the crossing:
strict positivity in (6) makes all the selected zero-bin
critical values negative there. By (7), its constant transport
lies in the negative cap space at every earlier point of the
segment.

No assertion that projectors at different crossing times commute
or are orthogonal is needed. The nested subspaces (7) are the
property used below.

## 4. Construction of the positive-side germ

Only an active central action needs extension. Write it as
\(Z_0\), with \(\eta Z_0=0\) and
\(a<\operatorname{Re}Z_0\le b\). Choose a small positive time
\(T\) so that \(Z_0+T b_0(V)\) has strictly positive \(\eta\)
and real part strictly between \(a\) and \(b\). The negative
real derivative in (6) also handles the upper equality
\(\operatorname{Re}Z_0=b\).

The uniform first-order critical-value estimate then permits a
smaller initial flow box such that its entire final face has
ALL critical differences of this packet in
\[
                 \eta>0,\qquad a<\operatorname{Re}Z<b.
\tag{7b}
\]
Choose all trajectories inside the actual common packet model.
On this connected complete final face,
\(I_a=H\), \(I_b=0\), and \(\mathcal E_+=\mathcal C=H\).
In particular a final value is an honest \(H\)-value, not merely
a section of a quotient which might lack a global lift.

Consider a fixed current cochain entry, in its fixed homogeneous
\(H\)-space. On the final face its class has no jump across
walls of other modes, by (5), and it has no wall of its own
mode there. Since \(I_b=0\) on the final face, agreement modulo
higher gain is literal agreement in \(H\). Thus its values give
one constant \(M_+\) on that connected face. The values are
restrictions of the given current reference, not a new prescribed
complete-face map. Unrelated data on disconnected faces are not
equated.

Compare this value with the prescribed chamber value \(u(x)\)
at an earlier point. Along a generic trajectory there are
finitely many crossings in the finite proper packet. Crossings
of other modes make no change in the selected current mode.
At a crossing of its own alignment, the change is represented
by the supplied zero-bin block coefficient. By Section 3, that
coefficient lies in \(\mathscr H_-(x)\) after constant transport
back to the initial point. Summing the finite actual comparison
relations gives
\[
              M_+-u(x)
                \in I_b(x)+(I_a(x)\cap\mathscr H_-(x)).
\tag{8}
\]
For precision, a wall's current jump may initially be specified
as a zero-bin coefficient modulo \(I_b\). Choose its supplied
actual zero-bin representative and retain the actual
\(I_b\)-difference. The zero-bin term transports into the earlier
\(\mathscr H_-\) by (7), while its \(I_a\)-membership and the
discarded \(I_b\)-relation transport backwards by (7a). The
terminal matrix \(M_+\), which has gain greater than \(a\) on
the final face, likewise lies in \(I_a\) throughout that backward
flowout. This proves (8) for actual sheaf germs. No \(I_b\)-term
is transported in the direction that could lower its gain.

Equation (8) proves that
\[
                             \beta_+=q_+(M_+)
\tag{9}
\]
is an actual section of \(\mathcal E_+\) extending the prescribed
positive-side coefficient values. It uses the whole block
\(H\); internal ramification has not been separated into
zero-cost individual switches. Multiple simultaneous crossings
are handled by their supplied complete zero-bin coefficients,
or by a finite regular deformation with the same actual packet
relations.

For the negative side choose a NEW direction with
\(\eta(b_0(V_-))<0\) and
\(\operatorname{Re}(b_0(V_-))<0\). It need not be \(-V\).
The same argument, now using \(\mathscr H_+\), gives
\(\beta_-\) with the same backward real-gain control.

There are two qualifications in (8). First the zero-bin coefficient
must be the actual complete packet coefficient of the wall
presentation; separately assigned incoming root pieces do not
supply it. Second the transported relation must have the actual
collar lift in hypothesis 4. These are the geometric inputs
preventing the argument from being a reconstruction theorem for
arbitrary band sections.

## 5. Uniqueness makes the extensions coherent

A closed-side germ for a whole separated pair is detected on a
complete strict-side test cone. At a central action \(Z_0\) with
\(a<\operatorname{Re}Z_0\le b\), choose a direction with the
desired strict \(\eta\)-sign and negative real evaluation.
The uniform critical-value expansion puts all its constituents
in that strict side and inside the gain band. The nonzero
central stalk and the nearby test value are the same \(H\).
At other central action values the relevant stalk is zero or
already lies on a strict side. This is the detection lemma in
[the current-sector note](current_sector_neutralizations_and_packet_defect.md),
Section 6.

Consequently two actual extensions obtained by different
admissible flow boxes agree whenever they extend the same
prescribed complete strict-side data. One may test each central
pair separately; different pairs need not admit one common
direction.

This also proves the cochain and joint identities. For example,
if the prescribed side data obey \(\delta\beta_\pm=q_\pm c\)
on the complete strict-side test regions, then both sides are
actual \(\mathcal E_\pm\)-sections on the packet neighborhood.
Detection proves their equality through ramification. The same
argument applies to comparison and triple-comparison equations,
provided their actual side maps and higher-gain collar relations
belong to the finite supplied family. Thus the actual reference
identities, rather than an arbitrary choice of graph values,
give the coherent extension.

For spatial-star comparisons, this is the extra input needed
in equations (24)--(25) of the current-sector note. The actual
side comparisons extend by (9), their strict-side cocycle
identities extend by detection, and their differences from
the normalized anchor comparisons supply the terms canceling
\(q_\pm k_\pm\). The spatial degree-two anchor term itself
has not been declared zero in the full acting sheaf.

## 6. Scope for the actual correction

Under these finite collar hypotheses, the actual side cochains
therefore give
\[
                  D\beta=\iota(c),\qquad
                  v=\partial\beta,\quad Dv=0,
\tag{10}
\]
with all the prescribed spatial and relative boundary terms.
The angular Thom map sends \([v]\) to the actual relative
lifting obstruction. A complete forward rectangle whose action
window contains the band then contracts \(v\) by the actual
gain-band theorem, including a supplied transverse boundary pair.
The connecting-map calculation gives the corresponding ordinary
current-order collar correction.

The construction is compatible with a finite proper common
packet conveyor, or one developed action strip in an actual
smooth-branch tube, when its stated entry, exit, and transverse
faces are supplied. It does not prove that arbitrary external
annulus data match that tube, or that every global obstruction
admits the finite complete collar presentation used here.

In particular, small band width alone is insufficient: it kills
the conjugation term in (4), but the root-word calculation (5),
the nested actual cap spaces (7), and the genuine collar lifts
in (8) are all needed. No diagonal unit or constant period
coefficient is quotiented away by this argument.

## 7. The local input is preserved by the actual wall corrections

There is a finite local induction supplying the inputs in
Section 1. Its objects are the actual wall words, current
chamber frames, side gauges, and relation homotopies on the
specified collars. It is not an induction on a list of
ordinary matrices after forgetting their frames or faces.

At the initial precision,
[the finite Stokes presentation](initial_finite_stokes_presentation.md),
Sections 2--6, supplies these data. The whole-source-block
comparisons absorb all internal ramification. Preferred
whole-star maps can themselves be chosen as the actual lifts
\(\widetilde g_{ij}\), so their differences from the sector
references are finite products of the supplied cohomological
Stokes maps. The arbitrary comparisons used only to prove the
positive-gain bound are not used as the lifted wall data.
Thus no arbitrary power-series coefficient has to be assigned
a genuine connector. On each retained compact packet star,
the nonzero inter-block factors have a positive lower gain
bound after a finite refinement; internal zero-gap basis
changes remain inside the whole Milnor blocks.

**Correction to the induction claim below.** The additive projector
construction proves the current-band identities, but does not in
general preserve exact aligned wall words in previously changed
frames. A two-graph determinant counterexample is recorded in
[the preferred-frame note, Section 6](pointwise_preferred_frame_induction.md).
Accordingly the exact preservation assertions following (11)
require an additional multiplicative wall realization. The
closed-side extension theorem for already supplied complete
physical wall data is unaffected. The needed realization through
each fixed target precision is supplied by
[nonlinear angular factorization](nonlinear_current_angular_factorization.md);
use those factors in the maintained current frames.

For the induction step, assume a finite collection of actual
packet primitives and its relation and boundary cochains has
been supplied at the current precision. Apply
[the current wall-realization construction](current_packet_primitive_wall_realization.md)
after its finite local refinement. Each coefficient has an
actual homogeneous representative \(M\in I_a\), and its
projector pieces give actual whole-star maps
\[
                G_\sigma=1+t^nP_\sigma^+M.
\tag{11}
\]
The strict lower gain margin is proved there from the
separated-endpoint stalk condition, not assumed for an
arbitrary quotient section. Keep the full maps (11), even
where their classes disappear above the current upper
threshold.

The relevant frame calculation is exact. Write
\(B_\sigma\) for the old graph-to-Milnor frame and use
\[
                          B'_\sigma=G_\sigma B_\sigma
\tag{12}
\]
as the new frame. At an old wall away from the new packet's
own alignment locus, the actual cap projector has the same
value on both sides. This includes internal basis changes:
all critical points exchanging internally are selected
together, or are all unselected. Hence
\(G_\tau=G_\sigma\), and
\[
           (B'_\tau)^{-1}B'_\sigma
                         =B_\tau^{-1}B_\sigma .
\tag{13}
\]
The old root word is unchanged in the matched current
frames. In fixed ambient coordinates it is its exact gauge
conjugate. Those are equivalent descriptions; re-expanding
that conjugate into roots in obsolete frames and assigning
their coefficients new wall supports is not an equivalent
operation.

At a new regular wall, the old frames agree across the panel
and the projector jump is
\(E_{t,i}ME_{s,j}\). Thus the new word is the actual genuine
root in the current wall-realization theorem. At a simultaneous
crossing, retain the finite ordered combined words and their
whole-block cohomology map. Their joint identities are the
literal identities of the chamber gauges and old comparison
maps before passing to the new band. Sequentially inserting
finitely many primitives therefore preserves this physical
wall invariant. Terms involving more than one current
correction disappear in \(I_a/I_b\), but their actual words
are retained for subsequent precision. The positive lower
bound for a later finite family can be taken no larger than
the old bound and the gains of the newly inserted factors.

The relation collars carry additional data. If two supplied
representatives give the same packet class, the common-bin
construction gives actual maps on a refined collar
\[
                      M'-M=N_++N_-+N_b,
\qquad N_b\in I_b,\quad
                 N_\pm\in I_a\cap\mathscr H_\pm.
\tag{14}
\]
In a chamber their gauge difference is, modulo \(I_b\),
the single actual strict-side gauge \(1+t^nN_+\).
This is retained as a side or spatial-anchor homotopy.
It need not be aligned, and must not be reclassified as
an extra physical root wall. The actual \(I_b\)-term and
its collar are also retained. Additivity with common cuts
gives the finite relation and triple-relation identities;
all its cut changes use the actual cochain comparisons.
These are precisely the relation lifts needed in (8) and
the spatial side-comparison terms in Section 5.

All of these operations restrict to the supplied entry,
exit, transverse, and cutoff faces. A nonzero boundary
homotopy is updated as a boundary homotopy. It is not
replaced by an artificial zero terminal value. On a smaller
packet star contained in the domains of this finite local
diagram, each chamber of the complete test face in Section 4
therefore already has its updated reference value. Its
constant value \(M_+\) is obtained by restriction and (5);
it is not an additional unspecified complete-face map.
The same observation applies to the negative side and to
the supplied relation cochains.

This proves preservation of the finite **local** input for
each actual packet correction. It does not assert existence
of the packet primitive on a global carrier, create an
unprovided comparison between unrelated stars, or extend
prescribed partial data to an arbitrary external boundary.
Those remain separate questions. In particular, the local
induction retains the side homotopies (14); forgetting them
would invalidate the claimed cochain and spatial-face
compatibility even though all physical wall words survived.
