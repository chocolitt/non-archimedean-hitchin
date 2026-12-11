# Contracting a finite current packet on the whole smooth-branch complement

September 2, 2026.

A sufficiently narrow current band can be contracted on the actual
angular coefficient sheaf, for a supplied finite physical wall
presentation. The exterior contraction and the branch contraction
act on one cellular complex. Their homotopies need not agree on
overlaps: the propagated cutoff boundary is included in the branch
input.

The band width is chosen after the finite continuation geometry and
the relevant comparison bounds. This proves a finite-current-source
statement. The last section gives a useful quantitative support
property for the branch primitive; a uniform induction through all
later correction stages requires a separate bound for the combined
histories.

## 1. The current data and the conclusion

Use the compact spectral setup, genuine action covers, and generic
angle of [the resolved-flow theorem](resolved_galois_positive_action_flow.md).
In particular \(\cos\theta>0\), and no nonzero genuine critical value,
bad-fiber value, or period lies on the positive \(\theta\)-ray.
Write \(D\) for the reduced branch divisor and \(D_{\rm sing}\) for
its finite singular set.

The input is the supplied finite current presentation from
[the relative-source construction](physical_wall_relative_source_complex.md):
actual whole-circle Milnor models, calibrated current comparison
words, matched graph frames, and all their relation and face
collars. Their physical wall jumps are actual pure aligned
words, including the retained higher terms; purity only in
one additive quotient is insufficient for the side-extension
input below. The actual whole smooth-stratum tube models are available.
Fix a preceding precision \(a>0\), and retain the finitely many
word coefficients relevant to a coarse bounded interval above
and slightly below \(a\). This does not assume that a wide
coefficient band already has graph-line transport.

For a sufficiently small \(h>0\), put \(b=a+h\), with \(b\le2a\).
The [current-wall descent theorem](global_angular_band_descent_from_current_walls.md)
and the actual side extensions give
\[
 0\longrightarrow\mathcal C_{a,b}
 \xrightarrow{\iota}\mathcal E_+\oplus\mathcal E_-
 \xrightarrow{\partial}\mathcal A_{a,b}\longrightarrow0
 \tag{1}
\]
on the genuine labelled coefficient atlas, together with a
specified augmentation of \(\mathcal C_{a,b}\) to the ordinary
acting band \(I_a/I_b\). This may use the full abstract label
sheaf of the descent theorem, §8. Only finite supplied cochains
and the finite extensions constructed below are used.

Let
\[
 dc=0,\qquad d\beta=\iota c,\qquad
                    v=\partial\beta,\qquad dv=0
 \tag{2}
\]
be the actual current source. Thus \(v\) is a degree-one cocycle
of \(\mathcal A_{a,b}\), not arbitrary pointwise packet values.
All labels in (2) are those of the supplied current words.

**Finite-current-source theorem.** There is a positive choice of
\(h\), a finite actual coefficient refinement, and a finite
cochain \(\alpha\) such that
\[
                    d\alpha=v
        \quad\hbox{in }R\Gamma(X;\mathcal A_{a,b}).
 \tag{3}
\]
The construction retains all cutoff incidences. It is relative
to a prescribed collar when the realized coefficients vanish
there, or when the supplied continuation preserves that collar.
For the finitely many bad branch points one can use sufficiently
small collars on which all the continued current packet copies
vanish.

An arbitrary previously fixed annulus is not automatically an
inflow boundary. If the continuation crosses such an annulus,
its face terms have to be retained rather than discarded.
No new comparison with a singular-point Milnor object is
asserted here.

The cochain \(\alpha\), together with (1)--(2), gives a primitive
of the ordinary acting defect by the usual connecting-cochain
construction. In particular, (3) is used through (1); it is not
an assertion that the same-degree projection of ordinary
obstructions to packets is faithful.

## 2. Two-sided scalar continuation within a positive action window

For a root let \(Z\) be its genuine action and \(w=\operatorname{Re}Z\).
On its positive aligned locus use
\[
 Q=\frac{\operatorname{Re}(e^{-i\theta}dZ)^\sharp}
          {\|\operatorname{Re}(e^{-i\theta}dZ)\|^2},
 \qquad W=Q/\cos\theta.
 \tag{4}
\]
Then \(dZ(Q)=e^{i\theta}\) and \(W(w)=1\).

The resolved-flow theorem also allows decreasing action through
a fixed strictly positive window. Here is the additional argument.
Run the complete ordinary field
\(-\operatorname{Re}(e^{-i\theta}dZ)^\sharp\) on the compact
resolved cover. If its action approaches a finite positive
limit before the desired lower endpoint, the squared gradient
norm is integrable and tends to zero. A subsequence approaches
a critical point. In a primitive ball at that point, the same
analytic gradient inequality as in the forward proof gives
\[
 \operatorname{length}(\hbox{remaining portion in the ball})
 \le C\int_{-\varepsilon}^{\varepsilon}|r|^{-\nu}\,dr,
                     \qquad 0<\nu<1.
 \tag{5}
\]
For a sufficiently late entry this is smaller than the
inner-to-outer boundary distance. The tail is trapped and
converges in one lifted primitive chart to a critical point
with positive aligned genuine action. The chosen angle excludes
that value. This is exactly the forward first-entry argument
with the direction reversed.

Consequently a compact genuinely labelled source can be
saturated in either direction through any fixed compact
positive \(w\)-window. The saturation is compact in the
discrete action cover, has finitely many local label branches,
and is subanalytic for compact subanalytic source data.
It avoids the critical locus and the fibers over
\(D_{\rm sing}\). The full action cover, rather than a
possibly nondiscrete subset of the complex plane, is used
for this compactness assertion.

Choose such a coarse window with a spare margin around
all possible \(a\le w\le a+h\) under consideration. From
the finitely many retained word and face charts take every
critical-pair carrier that can support those words in this
window. Their compact closed-star representatives give a
compact subanalytic set \(S\) in finitely many local action
branches. Saturating \(S\) gives a compact set \(\widehat S\).
The construction of \(S\) uses actual critical pairs and
their prescribed constants; it does not assign labels to
arbitrary ordinary matrix entries.

One can therefore remove small bad-point neighborhoods after
this finite saturation. The trace misses their closures,
and all the retained packet copies are zero on smaller
collars. Compactness here is a statement about this finite
source, not about every \(\Gamma\)-translate.

## 3. Finitely many complete branch arcs

At a positive aligned point above a smooth branch stratum,
the two central spectral endpoints are distinct. If they
coincided, their action would be a nonzero period on the
excluded ray.

Every pulled-back spectral one-form has zero normal component
on the smooth ramification curve. The invariant metric makes
the root fields tangent to it. For all constituent pairs of
one ordered pair of central blocks, their restrictions are
the same one-form on that curve. This restriction is nonzero
at a positive aligned point, since otherwise the full
pulled-back root covector would vanish.

After a finite unramified block-label cover, the branch
portion of \(\widehat S\) is therefore contained in smooth
real one-dimensional action carriers. It has finitely many
subanalytic components. Saturate each component through the
whole coarse positive window using §2. This produces
finitely many complete compact action arcs.

If two such arcs for the same central ordered pair meet
after projection, their developed actions differ by an
element of \(\Gamma\) on the \(\theta\)-line. That difference
is zero. They are the same continued arc and can be merged.
Here zero-complex-period connector differences are identified,
as in the genuine complex-label convention with normalized
\(\mathbf F_2\) microlocal coefficients. If those extra
homology labels are retained instead, keep their distinct
coefficient copies.

Each remaining arc is embedded in its block-labelled curve,
and its action is injective. A sufficiently small neighborhood
is a holomorphic inverse strip for the action, by
[the inverse-strip lemma](long_branch_strip_packet_contraction.md), §1.
For any one ordered pair, the finitely many distinct compact
arcs have disjoint smaller strips. Strips for different
ordered pairs may overlap.

Use [the whole smooth-stratum tube](stein_smooth_branch_milnor_tube.md)
over these arcs. After one finite unramified root-and-block
cover, it gives actual block cohomology spaces \(V_a\), their
normal monodromy, and actual generating families. The
corresponding pair coefficient is the whole space
\[
                         H_{ab}=\operatorname{Hom}_k(V_b,V_a).
 \tag{6}
\]
No splitting of a ramified block into nonexistent flat
individual eigenlines is made.

## 4. Actual coefficient identifications near the branch trace

Adjoin finitely many of these actual tube charts as auxiliary
coefficient charts near the compact branch trace. They do not
replace the current ancestor models or their current frames.
Their local comparisons are the actual central
value/cap comparisons of
[central value excision](central_cluster_value_excision_and_uniform_comparisons.md).
These comparisons include the whole bottom cohomology,
matched circle recuts, and the prescribed complex constants.

The grouped compact gap of
[the branch-curve coefficient theorem](smooth_branch_curve_block_contraction.md),
§3, applies to all changes between distinct central blocks.
The proof also covers simultaneous packets: a putative
zero-action limit between distinct central points is killed
by whole critical-ball excision. Internal block transport
remains the actual transport in \(V_a\).

Include in the same positive minimum every earlier positive
frame or collar gauge retained in the current words and in
these comparisons. An arbitrary uncounted off-ray gauge is
not permitted. Compactness and the uniform comparison lemma
give \(\delta_B>0\), valid on smaller whole collars, such that
the remaining nonidentity inter-block terms belong to
\(I_{\delta_B}\).

If \(h<\delta_B\) and \(b\le2a\), their adjoint actions,
as well as those of the current gain-\(a\) gauges, vanish
on \(I_a/I_b\). The strict-side detection argument then
identifies the actual angular quotient maps as well.
Thus, near the chosen trace, \(\mathcal A_{a,b}\) is the
sum of the actual tube pair packets (6), with their genuine
constants and actual coarse-bin restrictions.

This is an identification of the current ordinary angular
sheaf on these charts and overlaps. It does not identify
the full ordinary tube quantization with a singular-point
quantization. Distinct pair packets decouple in this
additive band. Their full nonlinear wall matrices need
not commute.

The return from a tube cochain to an ordinary correction also
uses only this band comparison. At a small output star,
recenter the actual tube and ancestor phases at the source
and target critical points. Critical-ball reduction,
excision, and the normalized cap comparisons give the
central \(k\)-cohomology maps \(a_s,a_t\). Send an active
coefficient \(M\) to \(a_t M a_s^{-1}\), with the prescribed
primitive recuts, and realize it in the original ancestor's
adapted central lattice chain. Its strict central order
\(g>a\) makes that constant map an actual \(I_a\)-map after
shrinking: the central-flag sandwich gives gain at least
\(g-2\epsilon>a\). The central change of coordinates need
not itself extend to a nearby ordinary lattice isomorphism.
The comparison bound above identifies the resulting band
class with the given tube cochain. No full tube-to-ancestor
positive discrepancy is inserted into a current frame or
adjoined as a new higher-order generator.

## 5. Fix the branch collars before choosing the narrow band

For each arc, choose a complete slightly longer inverse
strip and a common normal disk. On it write
\[
      (\zeta,n)\in\Omega\times\Delta,\qquad
      \zeta=Z_{ab}|_{n=0}.
 \tag{7}
\]
For every critical constituent of the full pair phase,
the action \(\mathcal Z\) satisfies
\[
 \mathcal Z(\zeta,0)=\zeta,\qquad
 |\mathcal Z-\zeta|\le C|n|,\qquad
 d\mathcal Z=b_\zeta\,d\zeta+b_n\,dn,\quad |b_\zeta-1|<1/8.
 \tag{8}
\]
These are the whole-strip estimates, with genuine calibrations,
of [the long-strip theorem](long_branch_strip_packet_contraction.md).

Choose complete rectangles and normal radii so that, for
every sufficiently narrow current band around \(a\), the
actual angular band vanishes on all longitudinal boundary
collars. The horizontal collars miss alignment; the left
collar is below the lower gain cut and the right collar
is above the upper cut. Retain a full outer normal collar
as a relative face. All choices have a spare margin.

Choose an inner spatial cutoff so small that the portion
of the original source inside it and the forward trace
of its cutoff faces lie in these outer branch cylinders.
There are two complementary reasons this is possible.
The invariant-metric normal estimate is
\[
              \rho(\varphi_t x)\le e^{Ct}\rho(x)
 \tag{9}
\]
on the fixed compact allowed-mode set. In addition,
continuity of the flow on \(\widehat S\) controls the
longitudinal location: a sequence of initial modes
approaching the branch, and bounded flow times, limits
to the already covered complete branch arcs. Normal
distance alone would not prove this second assertion.

The cut exterior source is compact at positive distance
from ramification. Its whole forward trace is compact
and unramified. On that trace choose the actual
unramified primary and earlier-frame gap \(\delta_E>0\)
as in
[the exterior contraction](exterior_actual_angular_band_contraction.md).
Now take
\[
 0<h<\min(\delta_B,\delta_E,\delta_{\rm current},a),
 \tag{10}
\]
where \(\delta_{\rm current}\) includes the other retained
current collar bounds.

This order is important. A normal cutoff of radius \(O(h)\)
chosen in advance would generally be inappropriate. In an
Airy block its primary gain is of order \(\rho^{3/2}\);
one cannot demand \(h<\delta_E\asymp h^{3/2}\).
The branch cylinders and cutoff are fixed first, and
the current width is made smaller afterwards.

## 6. One actual cellular complex and the full cutoff residual

Take a finite common refinement of the current coefficient
charts, their actual faces, the finite scalar prism images,
and the chosen branch cylinders. Use the actual cellular
cochain diagrams of the finitely retained coefficient
copies, with their specified augmentation to the descended
sheaf \(\mathcal A_{a,b}\). All their ordinary restriction,
recut, and overlap maps are the actual maps of that sheaf.
If the full abstract label sheaf is used, this does not
claim a finite triangulation adapted to all of its
possibly accumulating carriers, or a finite label orbit
invariant under every spatial loop.

On exterior root carriers this realized diagram is compared with the
endpoint-correct relative Borel--Moore chain model of
[the exterior theorem](exterior_actual_angular_band_contraction.md), §3.
The local dual-cell comparisons and the actual coefficient
maps give one common cochain model. Finitely many extra
cells or mapping-cylinder resolutions do not change the
represented ordinary cochain maps. Equivalently, apply
one functorial sheaf-cochain resolution to the finite
diagram and its augmentation; only the specified finite
source, its incidences, and the proper prism and relative
maps below are used. The resulting identities therefore
hold in the actual global \(\mathcal A_{a,b}\) complex
without making a constructibility assertion for its
entire infinite label sum.

Let \(P\) be the cellular exterior mask. It is a linear
projection, not multiplication by a real partition of
unity. Include every incidence meeting the cutoff.
The exterior theorem gives one operator \(H_E\), on
\(Pv\), \(dPv\), and their retained faces, such that
\[
                         dH_E+H_Ed=1.
 \tag{11}
\]
Its stopped forward prisms terminate on a whole collar
above \(b\). They append only the same-root forward
continuation and use the actual gain maps.

Set
\[
 \alpha_E=H_EPv,\qquad
 v_B=v-d\alpha_E=(1-P)v+H_EdPv.
 \tag{12}
\]
Then \(dv_B=0\). The second term is the full propagated
cutoff boundary. By §5 its support lies strictly inside
the outer normal collars of the complete branch
cylinders, and its longitudinal support lies in the
selected strips. No overlap comparison between \(H_E\)
and a branch homotopy has been used.

All new exterior labels are the actual continued
connector labels, and there are finitely many of them
by compactness in the discrete action cover. The added
pair cylinders carry their already fixed genuine
constants. No imaginary-period decoration is chosen
after taking an ordinary matrix coefficient.

## 7. Contract the residual inside the complete branch cylinders

Use §4 to express \(v_B\) in the actual tube pair
packets. For a fixed ordered pair, distinct selected
strips are disjoint; overlapping copies of the same
arc were merged in §3. The whole pair decomposition
is a decomposition of the current sheaf, so every
resulting summand of the closed cocycle is closed.

For one cylinder, let \(D_0\) be its complete
longitudinal rectangle, \(E_0\) its forward collar,
and let \(N_0\) be the outer normal collar. The
full cohomological strip construction gives
\[
 R\Gamma\bigl(D_0\times\Delta,\,
       (E_0\times\Delta)\cup(D_0\times N_0);
                 \mathcal A_{a,b}^{ab,\gamma}\bigr)=0.
 \tag{13}
\]
This is [the long-strip theorem](long_branch_strip_packet_contraction.md),
§§5--6, applied to one actual full difference object.
It retains the closed gain thresholds and the actual
coefficient maps. It is not a calculation of a
projected rank or of an unrelated incoming packet.

The summand of \(v_B\) is an input to the relative
complex in (13): it is zero on the chosen outer
normal collar, and the coefficient sheaf is zero
on the remaining longitudinal collars. Use a thick
closed outer collar, with a smaller collar of the
eventual gluing boundary in its interior. Refine so
that both collars are subcomplexes. In a finite
cellular resolution restriction to this relative
subcomplex is degreewise surjective; its kernel is
an actual model of the relative cochains in (13).
Thus (13) gives a primitive
\(\alpha_B^{ab,\gamma}\) with the same relative
conditions, literally zero on the thick normal
collar, not merely nullhomotopic after restriction.
Extension by zero across the inner gluing boundary
is then an actual cochain map: every incident cell
on that boundary lies in the zero collar. The primitive therefore
defines a cochain in the original global angular
complex. There is no discarded lateral face.

One can work after the finite root-and-block cover
without averaging in characteristic two. Include
the entire finite deck orbit of the strips. A
nontrivial deck transformation cannot stabilize a
complete labelled arc: it preserves its action,
which is injective on the arc, and would therefore
fix a point of the unramified cover. Choose the
finite relative primitive on one orbit representative
and transport it to the other members. All choices
and maps descend. Equivalently the vanishing in
(13) is local for this finite étale descent.

Sum the finitely many descended primitives, writing
the result as \(H_Bv_B\). Then
\[
 \alpha=H_EPv+H_Bv_B,\qquad
                         d\alpha=v.
 \tag{14}
\]
This proves (3). The construction uses actual
ordinary angular sheaf maps on every incidence.
It does not ask a proper pushforward of independently
chosen extracted packets to manufacture those maps.

## 8. A fixed-radius strip still gives an \(O(h)\) action-cost connection

The branch primitive above need not be the output of
a positive root flow. Nevertheless its support has a
stronger geometric control than the strip's spatial
diameter suggests. In particular, no normal radius
of order \(h\) is necessary.

**Constant-action collapse lemma.** On a slightly
smaller complete strip of (7)--(8), every critical
constituent with action \(z\) has a path to the
central branch curve along which its full action is
constant. The endpoint has \(n=0,\ \zeta=z\).
The path exists through every incoming normalization
branch of the finite critical-pair space. It stays
in the same full pair model and retains its genuine
connector calibration.

To prove this, let \(P_{ab}\) be that finite
critical-pair space and consider
\[
                  \Phi=(\mathcal Z,n):
                 P_{ab}\longrightarrow\mathbf C_z\times\Delta_n.
 \tag{15}
\]
Because \(b_\zeta\) is a unit, the local
[finite-action-coordinate lemma](finite_action_coordinate_lifts.md)
makes (15) finite flat near every point under
consideration. There is also one proper representative
over an inner \(z\)-rectangle and a fixed smaller
normal disk. Indeed, \(P_{ab}\) is finite proper over
the original base tube, and the estimate
\(|\mathcal Z-\zeta|\le C|n|\) excludes its
longitudinal boundary over this inner target.
Shrink the normal radius once, using the fixed
outer-to-inner strip margin. Properness and local
finiteness give a finite map over the whole inner
target, and the Cohen--Macaulay source gives
flatness. No source smoothness is being assumed.

For a point \(p\), lift the radial target segment
\[
                  (z,(1-s)n(p)),\qquad 0\le s\le1.
 \tag{16}
\]
Normalize its reduced inverse-image curve. Finite
flatness ensures pure one-dimensional components,
and the ordinary finite-curve path-lifting argument
gives a piecewise Puiseux lift from any prescribed
incoming branch. Properness prevents escape.
Its action remains \(z\), and (8) identifies its
endpoint with the central point \(\zeta=z\).
This argument works on the discriminant as well.
It gives existence of a geometric lift, not a
canonical cochain continuation functor.

The construction respects a previously fixed nested
collapse-tube profile. Choose the cohomological
product \(D_0\times\Delta_r\) inside the permitted
inner tube, taking \(r\) below the minimum of its
profile on the compact central strip and its value
buffer. Put the thick relative normal collar
strictly inside this disk, and the spatial cutoff
still further inside. Along (16) the action-preserving
retraction \(\rho=f_C^{-1}\circ F\) is fixed and
\(|n|\) decreases, so the lift remains in this
same permitted inner fiber. The larger buffered
tube is used only for the proper representative
and continuation estimates. Thus the nested-tube
restriction used in the mixed-history estimate
can be imposed on the actual cohomological
construction, before \(h\) is selected.

Now take any two active constituent points in the
same retained pair/label strip whose real actions
lie in the closed band \([a,b]\). Collapse them
by (16), join their central endpoints by the
selected action arc, and reverse the second
collapse. The total absolute complex-action
length is at most
\[
                  \int |d\mathcal Z|
                     \le \frac{b-a}{\cos\theta}.
 \tag{17}
\]
The two normal pieces contribute zero. Equality
thresholds are included, as required for cellular
carrier representatives. The central arc can
be traversed in either direction.

The full source blocks have single-valued calibrated
primitives on this selected strip and its normal
phase domains. Thus these paths introduce exactly
the prescribed label transport. A zero-action
normal excursion is confined to this actual
whole-block model; it is not permission for
arbitrary zero-cost motion along a global kernel
foliation.

The finite relative solution in §7 can be chosen
linearly and to be zero on a summand whose input
is zero. Every output in a nonzero pair/label
summand can therefore be connected to some input
in that summand as above. This is an \(O(h)\)
absolute-action support relation for the actual
branch primitive. It does not say that every
cohomological output is a positive tree, or that
the path in (16) is the cochain map used to
construct that output.

## 9. What is and is not uniform

For this finite current problem all new label
copies, charts, prisms, strip complexes, and
coefficient maps are finite. This proves compact
finite continuation of the particular cocycle
\(v\), with its cutoff terms, without a global
properness assertion for the full abstract
\(\Gamma\)-sum.

The optional support estimate (17) is useful for
a further uniformity argument. The central
one-form of an ordered branch-block pair extends
holomorphically to the compact normalization of
its branch-pair curve. On a nonzero component
its flat length has only isolated conical
zeros. Bounded absolute flat length, including
reversals, has finitely many primitive-chart
words and hence finitely many genuine complex
period changes. The normal excursions in (16)
carry the stipulated zero period inside the
specified source blocks.

Combining that fact with exterior forward paths,
all later joins, and all changes of active
block pair still requires a uniform support
bound for the combined histories. Neither
finite-dimensionality of an individual relative
complex nor the existence of (14) alone proves
such a bound. In particular this note does not
by itself exclude a sequence of correction
widths tending to zero before a target integer,
and does not assert an ordinary completed
\(k[[t]]\)-lattice.
