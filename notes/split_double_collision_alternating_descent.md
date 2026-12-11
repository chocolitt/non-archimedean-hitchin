# Alternating descent along a split double-collision divisor

5 September 2026.

The alternating two-line gallery has an elementary global realization
along a smooth double-collision divisor. Cyclic angular-cut changes do
not obstruct its descent. Its limitation is equally explicit: its raw
transverse monodromy on each unramified sheet is one. Thus it gives an
existence result, and a precise criterion for matching a prescribed
smooth line, rather than a universal extension of every such line.

We work in the normalized difference-phase model. Restoring a common
closed one-form with nonzero periods is a separate contact-height
descent issue, discussed in Section 5.

For a preserved actual norm phase, that issue is now resolved by
[the circle-valued phase construction](double_collision_schur_divisor_descent.md#3-the-actual-central-phase-removes-the-mean-period-issue).
It uses the integral periods supplied by the actual phase on the
divisor. It does not impose that extra property on an arbitrary
abstract two-graph model.

## 1. Geometric assumptions and the globally normalized primitive

Let \(D\) be a smooth connected divisor in a complex surface, and
let \(U\) be a sufficiently small neighborhood retracting onto
\(D\). Remove points where collision order changes or other sheets
meet the chosen cluster. Suppose the two reduced spectral branches
are graphs locally on \(U\), with a possible exchange of their
labels along loops in \(D\). Their labeling space is an étale
double cover
\[
 q:\widetilde U\longrightarrow U,
 \qquad \widetilde D=q^{-1}(D).
 \tag{1}
\]
It may be disconnected if the two labels are globally defined.
This is the **unramified two-graph case**, not a transversely
ramified Puiseux component. Locally (1) is the normalization of the
union of the two graph branches.

Subtract the mean eigenform. The remaining tautological one-form
\(\beta\) on \(\widetilde U\) is holomorphic and closed,
vanishes as a full cotangent vector on \(\widetilde D\), and
satisfies \(\iota^*\beta=-\beta\) for the sheet involution.
Assume the generic transverse primitive order is one fixed integer
\(m\ge2\), with no remaining zero of its leading coefficient.
The local normal form of
[the double-cluster note, Section 1](divisorial_double_clusters_and_rank_two_residue_lifts.md)
is
\[
                       H_\pm=\pm a(s)z^m,
                       \qquad a(s)\ne0.
 \tag{2}
\]
The divisor is \(z=0\). One may also allow higher terms and
absorb their unit factor into a local transverse coordinate.

There is a unique holomorphic primitive \(H\) of \(\beta\)
on \(\widetilde U\), normalized by
\[
                        H|_{\widetilde D}=0.
 \tag{3}
\]
To see existence, choose the neighborhood so that its lifted tubular
retraction retracts \(\widetilde U\) onto \(\widetilde D\).
Every period of \(\beta\) equals a period on
\(\widetilde D\), where the form is zero. Path integration gives
a single-valued holomorphic primitive on each connected component.
The normalization (3) fixes its constant. Alternatively, normalized
local primitives glue directly, since their differences are constants
and vanish on the divisor. Uniqueness gives
\[
                              H\circ\iota=-H.
 \tag{4}
\]
Thus no arbitrary angular cut is needed to define the two heights
globally on their labeling cover.

## 2. A global clean graph-sum object

Let
\[
 \widetilde M=\widetilde U\times\mathbf R,
 \qquad M=U\times\mathbf R,
 \qquad \widetilde M_-=\{(y,t):t<\operatorname{Re}H(y)\}.
\]
For a local system \(\mathcal L\) on \(\widetilde U\), define
\[
 \mathcal F_{\mathcal L}
   =(q\times\mathrm{id})_*
       j_!\bigl((\operatorname{pr}_{\widetilde U}^*\mathcal L)
                                      |_{\widetilde M_-}\bigr),
 \qquad j:\widetilde M_-\hookrightarrow\widetilde M.
 \tag{5}
\]
The map \(q\) is finite étale, so (5) is locally the direct sum
of two ordinary graph sheaves. If \(\mathcal L\) has rank one,
its local expression is
\[
 \mathcal L_+\otimes\mathbf C_{\{t<\operatorname{Re}H_+\},!}
 \ \oplus\
 \mathcal L_-\otimes\mathbf C_{\{t<\operatorname{Re}H_-\},!}.
 \tag{6}
\]
Each summand has just the corresponding positive graph conormal
outside the zero section. Formula (6) is valid also at the collision:
the two smooth graph fronts simply meet there. It proves that (5)
has no additional microsupport, with generic microrank one on each
sheet. At \(z=0\), its stalk is the full rank-two coefficient
space for \(t<0\) and zero for \(t\ge0\).

Taking the constant line for \(\mathcal L\) gives an object
without any coefficient choices. Its smooth microline is constant
on \(\widetilde U\), and its ambient local system below both
heights is the permutation local system \(q_*\mathbf C\).
All its coefficient monodromy has finite image, of order at most two.
The same construction works over \(\mathbf Z\) or any field.

This construction is global on this neighborhood of the divisor.
It is not a statement about a quantization on all of a projective
surface or about conversion to a holomorphic DQ module.

## 3. Why arbitrary cyclic cuts cause no sign ambiguity

At a fixed transverse radius, (2) has wall braid
\(\sigma_1^{2m}\). In the graph-sum model the intermediate
line alternates between the two fixed coefficient lines; the raw
quotient maps return each line identically after each pair of
crossings. Both transverse raw monodromies are one.

Moving the angular cut past one crossing exchanges the displayed
two-line order. This is implemented by
\[
                       S=\begin{pmatrix}0&1\\1&0\end{pmatrix},
                       \qquad S^2=I.
 \tag{7}
\]
A shift by \(k\) crossings acts by \(S^k\), and a full turn
acts by \(S^{2m}=I\). These are honest identifications, not
projective ones. The construction (5) supplies their cocycle
compatibility intrinsically.

For another description, choose local roots in (2) and put
\(w=a(s)^{1/m}z\), so that \(H_+=w^m\). On overlaps the
normalized primitives obey \(H_j=\epsilon_{ij}H_i\), where
\(\epsilon_{ij}\in\{1,-1\}\) is sheet exchange. Hence
\(w_j=\zeta_{ij}w_i\), with locally constant
\(\zeta_{ij}\in\mu_{2m}\) and
\(\zeta_{ij}^m=\epsilon_{ij}\). The alternating action factors
through this last sign: the subgroup \(\mu_m\) acts trivially,
and sheet exchange acts by (7). No lift of this action to a
nontrivial central extension is needed for the raw graph sheaf.

## 4. Matching a prescribed smooth rank-one line

Let \(\mathcal L^\circ\) be a prescribed rank-one local system
on \(\widetilde U\setminus\widetilde D\), measured using the
normalization-extending relative half-form object. In the present
case the normalization maps étale to \(U\), so its relative
canonical line has the canonical étale trivialization. This
half-form convention is precisely the graph calibration.

**Prescribed-line criterion for the alternating model.** The graph
construction (5) realizes \(\mathcal L^\circ\) if and only if
its monodromy about every transverse meridian of
\(\widetilde D\) is one.

Indeed, a local system on a punctured tubular neighborhood extends
across its smooth divisor exactly when its meridians act trivially.
Locally this is the punctured-disk criterion. Globally the map on
fundamental groups is surjective with kernel normally generated by
those meridians, so these local extensions glue uniquely. Equivalently,
\(j_*\mathcal L^\circ\) is then a local system on
\(\widetilde U\). Use that extension as \(\mathcal L\) in
(5). Conversely, every line in the graph construction extends across
\(\widetilde D\), so its meridians are trivial.

Arbitrary monodromy along \(\widetilde D\) is permitted by this
criterion. If the prescribed line has finite image, its extension
has finite image as well. Sheet exchange requires no extra equivariant
structure on the line on \(\widetilde U\): finite direct image
in (5) already performs the descent to \(U\).

This is a criterion for this construction. A line with nontrivial
meridian may be realized by a different, nonalternating singular
gallery; it is not excluded by this argument.

The extension convention matters. For (2), the singular plane curve
has equation \(\xi^2=m^2a(s)^2z^{2m-2}\). Relative to the
normalization frame, its dualizing generator contains the factor
\(z^{-(m-1)}\), times a unit. Thus a half-form normalized by
that dualizing extension differs transversely by
\((-1)^{m-1}\). In that convention the same alternating object
has prescribed transverse coefficient
\[
                              \rho=(-1)^{m-1},
 \tag{8}
\]
not necessarily one. This agrees with
[the explicit half-form comparison](puiseux_normalization_half_form_monodromy_sign.md).
Along other loops the full specified half-form object, including
its unit transition functions, must be used; (8) computes only
the transverse sign.

## 5. Normal bundles and the remaining phase issue

There is no additional normal-bundle Chern obstruction to (5).
There is, however, a restriction already imposed by the assumed
geometric model. Let \(\chi\) be the order-two flat line on
\(U\) recording sheet exchange. The local normalized functions
\(H_i\), which change by that sign, define a section of
\(\chi\) with divisor exactly \(mD\). Consequently
\[
          \mathcal O_U(mD)\simeq\chi,
          \qquad N_{D/U}^{\otimes m}\simeq\chi|_D.
 \tag{9}
\]
If the sheets are globally labeled, \(\chi\) is trivial; in
general (9) implies \(N_{D/U}^{\otimes 2m}\simeq\mathcal O_D\).
In particular, when \(D\) is compact, its normal bundle has
degree zero. A nowhere-vanishing leading coefficient with this
uniform primitive order cannot be imposed globally on a compact
divisor of nonzero normal degree.

For comparison, on the punctured neighborhood of an arbitrary
compact connected divisor of normal degree \(n\), a rank-one
local system with fiber-meridian value \(T\) necessarily satisfies
\(T^n=1\). A circle bundle over a genus-\(g\) surface has the
presentation in which its central fiber generator \(\mu\)
satisfies \(\prod_{i=1}^g[a_i,b_i]=\mu^{\pm n}\); applying
a rank-one character gives this relation. For the neighborhood
in (9), \(n=0\), so it supplies no further restriction. The
alternating requirement \(T=1\) is stronger and comes from
extension across the divisor, not from the Chern class alone.

Finally, the difference primitive is globally normalized because
its one-form vanishes on the divisor. The common mean eigenform
need not have zero periods on \(D\). If it has a global real
primitive, translate the height coordinate by that primitive to
restore it in (5). Otherwise the local mean primitives have
constant transition differences and define a flat affine height
torsor; (5) can be translated and glued on that torsor. Identifying
this with an already specified global contactification or periodic
height model requires the corresponding period/descent data.
It must not be inferred from the existence of the alternating
gallery. The general compactness and phase restrictions are
recorded in
[the global phase audit](global_holomorphic_phase_obstructions.md).
