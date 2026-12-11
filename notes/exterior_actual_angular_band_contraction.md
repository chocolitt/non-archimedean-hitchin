# Exterior contraction of an actual angular gain band

September 2, 2026.

For a finite compact source in the unramified locus, a sufficiently
narrow current gain band has actual rootwise coefficient transport.
The proper forward root prism then contracts that source in the
ordinary angular coefficient complex. No Picard--Lefschetz
perturbation series is needed in this band.

The finite trace is chosen first, the comparison gap second, and
the band width third. This order avoids assuming that a scalar
flow already transports the full Milnor coefficient system.

## 1. Current data and the compact trace

Let \(X^\circ=X\setminus D\), and suppose the current actual wall
atlas and its genuinely labelled angular sequence have been
constructed as in
[the coefficient-descent note](global_angular_band_descent_from_current_walls.md).
Write
\[
 \mathcal C_{a,b}=I_a/I_b,\qquad
 \mathcal A_{a,b}
  =I_a/\bigl(I_b+(I_a\cap\mathscr H_-)
                         +(I_a\cap\mathscr H_+)\bigr).
 \tag{1}
\]
Full genuine labels are retained. This can be the full abstract
label sheaf of that note, §8; only the particular finite source
and its propagated labels will be used below.

Fix a coarse positive action window
\[
                         0<a_0<B_0<\infty
 \tag{2}
\]
and a finite compact collection \(K\) of genuinely labelled,
unramified root panels and all their faces. Include both an
exteriorly cut source and the boundary introduced by that cut.
The panels lie on positive alignment carriers, and their real
actions lie in \([a_0,B_0]\). When a cellular representative
has an endpoint at a gain cut, retain that endpoint in the
closed carrier-chain model described in §3.

Choose a common terminal buffer \(\rho>0\). On the resolved
Galois cover use the invariant-metric root fields and genuine
action covers of
[the positive-action flow theorem](resolved_galois_positive_action_flow.md).
If \(Z\) is the developed root action, that theorem's field
\(Q\) has \(dZ(Q)=e^{i\theta}\). We instead use
\[
                  W=Q/\cos\theta,
 \qquad W(\operatorname{Re}Z)=1,\quad W(\eta Z)=0.
 \tag{3}
\]
All the flows from \(K\) for
\(0\le t\le T_0=B_0-a_0+\rho\) exist. Retain the compact
subtrace
\[
 \widehat K=\{\varphi_t(x):x\in K,
                    \ 0\le t\le B_0+\rho-w(x)\}.
 \tag{3a}
\]
It lies below the common action ceiling \(B_0+\rho\),
is compact in the discrete genuine-action cover, lies a
positive distance from ramification and the critical locus,
and meets only finitely many local label branches. For
compact subanalytic panels this trace is subanalytic in
finitely many charts.

These conclusions concern scalar flow and actual flat root
lines. They use no asserted Milnor transport yet. The fields
are equivariant under the finite Galois group and hence
descend to the labelled ordered-pair cover. No averaging over
that group is used.

Choose finitely many actual preferred Milnor presentations
on a neighborhood of the spatial image of \(\widehat K\).
The compact unramified
[primary-conversion theorem](unramified_compact_primary_conversion_gap.md)
gives a positive gain bound for every nonzero primary
conversion there, including simultaneous packets. Include
in the same minimum every other earlier positive frame or
collar gauge in the current finite presentation. Denote the
result by \(\delta>0\). An arbitrary uncounted off-ray gauge
is not covered by this assertion.

We now take a current band satisfying
\[
 a_0\le a<b\le B_0,\qquad b\le2a,
                    b-a<\delta.
 \tag{4}
\]
Current gauges in \(1+I_a\) need not enter the earlier minimum:
they act trivially on this band by \(b\le2a\).

## 2. Identification with actual graph-line sheaves

On a fine graph chart let the source and target phases be
\(S_s,S_t\), with their prescribed affine primitive frames.
For a genuine homogeneous label \(\gamma\), put
\[
                 Z_\gamma=\gamma+S_t-S_s,
 \qquad w=\operatorname{Re}Z_\gamma,
 \qquad v=\eta Z_\gamma.
 \tag{5}
\]
The actual graph cap calculation, including its map into
the ambient Hom space, gives
\[
 \mathcal A^\gamma_{a,b}
       =\mathcal L_\gamma\otimes
                      k_{\{v=0,\ a<w\le b\}}.
 \tag{6}
\]
Here \(\mathcal L_\gamma\) is the flat source-dual/target
coefficient line. Over \(\mathbf F_2\), its normalized local
microstalk generators have no sign ambiguity. We keep the
flat-line notation to record actual endpoint and primitive
transport.

The endpoints in (6) are essential. For distinct endpoints,
membership in the fixed-gain sheaf \(I_a\) requires
\(w>a\) on the germ; quotienting by \(I_b\) retains
\(w=b\). Formula (6) follows from the actual gain and angular
quotient maps, rather than from their dimensions. It is the
graph instance of
[the angular Mayer--Vietoris sequence](ramified_angular_mayer_vietoris_triangle.md).

If \(P=1+R\) is a primary or earlier comparison with
\(R\in I_\delta\), then for \(M\in I_a\),
\[
                 PMP^{-1}-M\in I_{a+\delta}\subset I_b.
 \tag{7}
\]
The same statement for a current gauge follows from
\(I_aI_a\subset I_{2a}\). These are identities of actual
sheaf maps on the supplied collars. They hold at gain
thresholds and retain each genuine monomial.

Consequently the graph projectors defining (6) match across
all these changes in the current band. The remaining maps
are the actual sheet permutations, normalized graph-line
comparisons, and affine primitive recuts. Under a recut,
the displayed \(\gamma,S_s,S_t\) change but their full sum
\(Z_\gamma\) does not. These are exactly the transition
maps of the flat lines on the genuine ordered-pair action
cover. Thus (6) glues there with its actual restriction maps.

Equivalently, on a neighborhood of this trace, the descended
angular sheaf is the direct image with locally finite label
support of the sum of (6). This means a sheaf direct sum,
not a product; on the particular compact trace only finitely
many local copies occur. Positive diagonal periods contribute
no aligned term, since the chosen ray misses nonzero periods.

This proves the desired coefficient identification. In
particular an input coefficient crossing a primary interface
does not secretly acquire a surviving second root: the actual
extra compositions in (7) lie beyond the upper gain cut.
Those actual higher terms are retained in the full wall
presentation for the next stage.

## 3. The cellular model with the correct open and closed ends

For one root let
\[
              N=\{\eta Z=0\}
 \tag{8}
\]
inside its unramified genuine-action cover. Since
\(dZ=\lambda_t-\lambda_s\ne0\), \(N\) is smooth and
\(w|_N\) is a submersion. If \(\dim_{\mathbf R}X=d\),
write \(m=d-1=\dim_{\mathbf R}N\).

There is a convenient natural resolution of the sheaf
\(\mathcal L_{\{a<w\le b\}}\) on \(N\). Use locally
finite chains with coefficients in \(\mathcal L\) on the
closed pair
\[
                 (N_{\ge a},N_{\ge b}),
 \qquad N_{\ge c}=\{w\ge c\}.
 \tag{9}
\]
Put a chain of dimension \(m-q\) in cohomological degree
\(q\). The resulting relative Borel--Moore chain sheaf is
quasi-isomorphic to \(\mathcal L_{\{a<w\le b\}}\).

One can check this identification without guessing the
endpoints. The dualizing chain sheaf on the closed manifold
with boundary \(N_{\ge c}\), extended to \(N\), is
\(\mathcal L_{\{w>c\}}[m]\). Take the cone of the actual
closed inclusion from \(N_{\ge b}\) to \(N_{\ge a}\).
After the shift \([-m]\), this is
\[
 \operatorname{Cone}
    \bigl(\mathcal L_{\{w>b\}}\longrightarrow
                       \mathcal L_{\{w>a\}}\bigr)
          =\mathcal L_{\{a<w\le b\}}.
 \tag{10}
\]
The local half-ball calculation at each boundary proves the
dualizing assertion. Orientations are canonical with the
present characteristic-two coefficients.

Thus the upper *closed* set in the relative chain pair does
not mean that the sheaf's stalk at \(w=b\) is zero. The
stalk at that point is represented by chains approaching
and crossing the relative boundary. Replacing (9) by a pair
with the opposite endpoints would give the wrong sheaf.

Triangulate the finite trace, its gain cuts, and its retained
faces. The relative cellular version of (9) is an actual
finite model for the corresponding part of (6). The usual
local dual-cell comparison gives its map to any previously
chosen cellular sheaf resolution, after common subdivision.
It respects the actual flat coefficient and face maps.
Alternatively use (9) itself as the common cellular model
of the angular sheaf. This supplies an identification with
the sheaf complex, not just a comparison of homology ranks.

For a complex surface, \(m=3\). A packet source in degree
one is represented by two-dimensional carrier chains, and
its degree-zero primitive is represented by three-dimensional
walls, exactly as required by the angular Thom shift.

## 4. Inverse time identifies the maps with gain restriction

Write \(\varphi_t\) for the flow of (3), so
\(w(\varphi_t x)=w(x)+t\). Near a fixed compact flow
segment it is a diffeomorphism onto its image; its inverse
is the negative-time flow along that segment. Flat transport
identifies the root coefficient lines along this map.

In these coordinates, the moved band sheaf is
\[
          \mathcal L_{\{a+t<w\le b+t\}}.
 \tag{11}
\]
There is a canonical map from (11) to the original band:
it is induced by the two inclusions
\[
 k_{\{w>a+t\}}\longrightarrow k_{\{w>a\}},
 \qquad
 k_{\{w>b+t\}}\longrightarrow k_{\{w>b\}}.
 \tag{12}
\]
On their quotients it is the identity where both bands are
present and the indicated zero map at the remaining germs.
The inclusions (12) exist as one sheaf diagram on the whole
parameter space \((x,t)\), \(t\ge0\), including \(t=0\)
and both equality thresholds. They are precisely the graph
gain maps \(I_{a+t}/I_{b+t}\to I_a/I_b\).

Conjugating (12) by inverse-time flat transport gives the
coefficient map for forward flow on (9). The comparison in
§2 shows that these are the restrictions of the *actual*
Milnor gain and bin maps. Thus a continuation selected merely
because the graph fibers have rank one has not been used.
Composition in time follows from literal composition of the
inclusions and of flat transport. This also gives the
compatible parameter homotopies at a subdivided flow segment.

## 5. Proper forward prisms give the exterior contraction

Use a stopping time with a common strict terminal action:
\[
 T(x)=\max\{0,b+\rho-w(x)\},\qquad
                 \Phi_s(x)=\varphi_{sT(x)}(x),\quad0\le s\le1.
 \tag{13}
\]
This is piecewise analytic and continuous; on the active
part \(w\le b+\rho\) its terminal action is exactly
\(b+\rho\). Its times are at most \(b-a+\rho\le T_0\)
on \(N_{\ge a}\), and its trace lies in (3a). The
inverse-time calculation in §4 applies to each trajectory
segment; no inverse for the collapsed terminal map is needed.
For a retained chain \(c\), form its ordinary flow prism
\[
                   H_Ec=\Phi_*([0,1]\times c),
 \tag{14}
\]
with its actual flat root coefficient. The map is proper on
the compact support under consideration. The same ordered
pair and genuine label on a common face give literally the
same prism. The mod-two boundary formula is
\[
                   dH_E+H_Ed=1+\Phi_{1*}.
 \tag{15}
\]
Forward flow preserves both closed subsets in (9). It
therefore defines (14) on their relative chain complex.
The terminal image of every chain supported in \(N_{\ge a}\)
lies in \(\{w\ge b+\rho\}\), so its map in that complex
is zero. This is zero on a whole terminal collar, including
the actual quotient sheaf maps. Consequently
\[
                         dH_E+H_Ed=1.
 \tag{16}
\]
The operator has degree \(-1\), increases real action, and
has bounded propagation within \(\widehat K\).

Take the sum over the finitely many continued root copies,
then use the actual coefficient identification (6).
Equivariance and genuine recut covariance make the resulting
operator independent of a choice of lift to the Galois cover.
Proper pushforward to the spatial presentation commutes with
boundary. The finitely many prism images and faces have a
common finite subanalytic refinement. Tangencies in a prism's
projection create no additional boundary term; it is the
proper chain pushforward, not a count of individual fibers.

Equation (16) holds for the given finite source family and
its differential, with all their actual relation and face
maps. It is not a bounded operator on the entire infinite
label sum with one uniform properness estimate.

If a fixed spatial relative boundary is prescribed, the
flow must preserve it or the realized coefficients must
vanish on its collar. Otherwise its face prism must be
retained as a boundary contribution. In particular one
cannot introduce a first-exit spatial cut and then discard
the outgoing face. The construction above uses the complete
finite trace, without such a cut.

## 6. Order of choices and cutoff faces

The compactness theorem in §1 supplies the whole coarse
scalar trace before any narrow-band transport is asserted.
The primary/frame gap is then chosen on that trace. A finite
subdivision of \([a_0,B_0]\) into bands satisfying (4) uses
the same trace and comparison atlas. This is why no
circular dependence on an already-constructed coefficient
flow or a shrinking first-exit neighborhood occurs.

For a given current source \(v\) and cellular exterior mask
\(P\), include the supports of \(Pv\) and \(dPv\) and
their actual labelled faces in \(K\). Apply the same
operator (14) to both. If \(dv=0\), set
\[
 \alpha_E=H_EPv,
 \qquad
 v_B=v-d\alpha_E=(1-P)v+H_EdPv.
 \tag{17}
\]
Then \(dv_B=0\). The second term is the full propagated
cutoff incidence. It is not removed by the fact that the
original source is closed. The invariant-metric normal
distance estimate places it in the required outer branch
tube when the cutoff annulus is chosen sufficiently thin,
as in [the cutoff lemma](exterior_branch_cutoff_homotopy.md).

If the supplied branch operator contracts this precise
source, the common actual angular complex gives
\[
             \alpha=\alpha_E+H_Bv_B,
                         \qquad d\alpha=v.
 \tag{18}
\]
This last line uses the branch operator on the retained
relative source, rather than just its vanishing cohomology
on an unrelated rectangle.

## 7. Causal support and the scope of uniformity

The exterior operator appends one forward segment of the
same root. It changes neither endpoint pair nor connector
by an independently chosen path: the connector is continued
along that segment. Cutoff and cellular face maps append
no positive segment. Therefore any previously established
causal support envelope, closed under such continuations,
is preserved by (14). No primary switching expansion is
needed in the band (4).

For repeated stages below a prescribed ceiling \(N\),
choose terminal buffers inside one fixed larger ceiling
\(N+\rho\); do not add a fresh buffer to every stage's
action budget. If a separate finite-history theorem gives
one compact unramified envelope and one finite label list
for all future inputs up to that ceiling, choose the
comparison gap once on that envelope. The exterior argument
then uses this single gap at every such stage.

The finite-current-source theorem proved here does not
itself establish that stronger envelope for arbitrarily
many future joins. Such a statement requires the actual
support invariant and the multiple-input action/label
bound. It also does not treat a source meeting ramification;
that source uses the whole-block branch construction.
