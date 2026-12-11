# Current sector references and the complete packet defect

September 2, 2026.

This is a local cochain lemma for an actual finite wall presentation.
It explains how current whole-block sector references supply
compatible angular side neutralizations, including their seam and
joint homotopies. The references must agree with the presentation at
the preceding precision. Replacing them by the original preferred
references at a later stage does not satisfy this hypothesis.

The lemma applies to supplied complete Milnor-block collars. It
does not deduce their existence from separate values of graph maps
on punctured sectors.

## 1. A common packet star and the current precision

Work on one sufficiently small common packet neighborhood \(U\).
All local models \(F_i\), including a distinguished model \(F_0\),
are defined there. Indices may include the charts used to express
wall crossings and spatial seams. A supplied crossing map initially
defined on a collar is included only when its actual continuation
as a complete block map on \(U\) has been supplied or proved.

Fix an additive gain layer
\[
                     \mathcal C_i=I_{a,i}/I_{b,i},
               \qquad 0<a<b,\qquad b\le2a.
\tag{1}
\]
The existing positive comparisons have gain at least \(\epsilon\),
and we also require \(b\le a+\epsilon\). The actual previous
presentation is flat modulo \(I_a\). Its coefficient transport on
(1), denoted \(\rho_{ij}\), is consequently flat.

Let \(g_{ij}:F_j\to F_i\) be the actual lifted comparison maps,
with \(g_{ji}=g_{ij}^{-1}\). The central curvature is
\[
              c_{ijk}=[g_{ij}g_{jk}g_{ik}^{-1}-1]
                         \in\mathcal C_i.
\tag{2}
\]
The data include all the actual joint, seam, transverse, and
gain-threshold faces under discussion. A finite cellular model or
a compatible Cech model records their actual incidence maps.

For each auxiliary common sector \(\sigma\), suppose we have
actual whole-neighborhood reference maps
\[
 r^\sigma_{ij}:F_j\longrightarrow F_i,
 \qquad r^\sigma_{ij}r^\sigma_{jk}=r^\sigma_{ik},
 \qquad r^\sigma_{ii}=1,
\tag{3}
\]
satisfying the **current** agreement
\[
                  g_{ij}(r^\sigma_{ij})^{-1}
                                \in1+I_{a,i}
\tag{4}
\]
as a whole-neighborhood statement. On its prescribed physical
chambers, \(r^\sigma\) is the given current reference lift of the
off-wall object, with its actual identifications. It is obtained
using the original Milnor comparison and all prior collar
corrections, not by resetting those corrections to zero.

The initial references in
[the finite Stokes presentation](initial_finite_stokes_presentation.md)
supply (3)--(4) in the initial layer \(a\le\epsilon_0\).
At a later layer, (4) is part of the maintained current-presentation
invariant. Congruence only modulo \(I_{\epsilon_0}\) does not
replace it.

For the selected genuine separated-endpoint modes, retain the
actual angular band sequence of
[the value-cochain Thom construction](ramified_angular_mayer_vietoris_triangle.md):
\[
 0\longrightarrow\mathcal C
   \xrightarrow{\iota}\mathcal E_+\oplus\mathcal E_-
   \xrightarrow{\partial}\mathcal A\longrightarrow0.
\tag{5}
\]
The two quotient maps are denoted \(q_\pm:\mathcal C\to\mathcal E_\pm\).
All retained labels and block transports are actual ones. A finite
direct sum is permitted when the corresponding coefficient
subsystem is supplied. If one works after ordinary specialization,
its faithfulness on that subsystem must already be verified.

## 2. A whole-star primitive in each sector reference

Define
\[
             u^\sigma_{ij}
                =[g_{ij}(r^\sigma_{ij})^{-1}-1]
                            \in\mathcal C_i.
\tag{6}
\]
This is a section on the whole common neighborhood by (4).
Write \(g_{ij}=(1+u^\sigma_{ij})r^\sigma_{ij}\) in the quotient
extension. Products of two current terms have gain at least
\(2a\ge b\), so they vanish in (1). Equation (3) then gives
\[
 c_{ijk}=u^\sigma_{ij}
             +\rho_{ij}u^\sigma_{jk}-u^\sigma_{ik},
 \qquad\text{that is,}\qquad
                         \delta_\rho u^\sigma=c.
\tag{7}
\]
This identity includes the actual meridian defects: use the finite
dual-cell or Cech presentation of the lifted wall maps in (2).
There is no new curvature obtained by projecting the original
curvature to a quotient.

Applying the actual sheaf maps in (5) gives
\[
 \beta_\pm^\sigma=q_\pm u^\sigma,
 \qquad
        \delta_\rho(\beta_+^\sigma,\beta_-^\sigma)=\iota(c).
\tag{8}
\]
In particular (8) is a side neutralization in the value-half-plane
objects, not merely an ordinary one-sided restriction on the base.
The reason it is a genuine section through ramification is the
whole-neighborhood map (6), followed by the actual quotient map
of (5).

The transports in (8) require the actual cap comparisons.
They are available for the initial Milnor comparisons. A prior
positive correction \(P=1+R\), \(R\in I_\epsilon\), acts on a
current term by
\[
             \operatorname{Ad}_P(M)-M
                      =[R,M]P^{-1}\in I_{a+\epsilon}\subset I_b.
\tag{9}
\]
Thus adding the prior correction products does not change their
action on the current layer. Genuine degree-zero block and
Picard--Lefschetz comparisons retain their actual cohomological
action. This is the reason (5) may be used with the current
coefficient transport; it is not a claim that every real-lattice
automorphism lifts to a map of full value sheaves.

## 3. The normalized Stokes ratio gives the seam homotopy

For two sector references \(\sigma,\tau\), set
\[
      A_i^{\tau\sigma}
          =r^\tau_{i0}(r^\sigma_{i0})^{-1}:F_i\to F_i.
\tag{10}
\]
Both reference maps in (10) agree with the same \(g_{i0}\)
modulo \(I_a\), so \(A_i^{\tau\sigma}\in1+I_{a,i}\).
Put
\[
                        a_i^{\tau\sigma}
                           =[A_i^{\tau\sigma}-1]\in\mathcal C_i.
\tag{11}
\]
All these are actual collar maps. They satisfy
\[
 r^\tau_{ij}
       =A_i^{\tau\sigma}r^\sigma_{ij}
                              (A_j^{\tau\sigma})^{-1},
 \qquad
 A_i^{\upsilon\tau}A_i^{\tau\sigma}
                            =A_i^{\upsilon\sigma}
\tag{12}
\]
as literal identities before taking the central quotient.

If the reference changes were originally expressed by actual
current Stokes products \(S_i^{\tau\sigma}\), so that
\(r^\tau_{ij}=S_i^{\tau\sigma}r^\sigma_{ij}
(S_j^{\tau\sigma})^{-1}\), then (10) is their explicit normalized
relative product
\[
 A_i^{\tau\sigma}
  =S_i^{\tau\sigma}\,r^\sigma_{i0}
     (S_0^{\tau\sigma})^{-1}(r^\sigma_{i0})^{-1}.
\tag{13}
\]
Thus it does not choose an unrelated matrix or a new action label.
The common change at the distinguished model is retained in (13)
and cancels only in this relative ratio.

Linearizing (12) and substituting it in (6) gives
\[
 \boxed{
  u^\tau-u^\sigma=\delta_\rho a^{\tau\sigma},\qquad
  a^{\upsilon\tau}+a^{\tau\sigma}=a^{\upsilon\sigma}.}
\tag{14}
\]
For example the first equality on \((i,j)\) is
\[
 u^\tau_{ij}-u^\sigma_{ij}
      =\rho_{ij}a_j^{\tau\sigma}-a_i^{\tau\sigma}.
\]
The formulas use \(b\le2a\), and hold with the indicated transports;
over \(\mathbf F_2\) the minus signs equal plus signs.

Apply \(q_\pm\) to (14). The actual homotopies
\[
                   h_\pm^{\tau\sigma}=q_\pm a^{\tau\sigma}
\tag{15}
\]
satisfy
\[
 \beta_\pm^\tau-\beta_\pm^\sigma
       =\delta_\rho h_\pm^{\tau\sigma},
 \qquad
 h_\pm^{\upsilon\tau}+h_\pm^{\tau\sigma}
                              =h_\pm^{\upsilon\sigma}.
\tag{16}
\]
These equations include a simultaneous change of several modes.
Every noncommuting Stokes product was formed before taking its
current additive class. No individual root projection is chosen
at a ramification point.

## 4. Auxiliary sector descent is local, and has zero shared residue

On this ONE common packet star, all terms (6) and (15) extend
across the full neighborhood. Auxiliary-sector comparison can
therefore be computed by the Cech nerve of copies of that same
neighborhood. This auxiliary reference degree is different from
the Cech degree of a spatial cover by different packet stars.
It must not be mistaken for an open cover by punctured graph
sectors either.

In the double cochain complex for spatial indices and reference
indices, put \(\beta_\pm^\sigma\) in bidegree \((1,0)\) and
\(-h_\pm^{\tau\sigma}\) in bidegree \((0,1)\), with the usual
total-complex signs. Equations (8) and (16) say precisely
\[
                         D\beta=\iota(c).
\tag{17}
\]
The mixed faces are canceled by the first identity in (16), and
the auxiliary reference-joint faces by its second identity.
Restriction to an actual common refinement with the same anchor
commutes literally with the formulas.

For these SHARED side choices there is, however, no packet residue:
\[
 \partial(q_+u^\sigma,q_-u^\sigma)=0,
 \qquad
 \partial(q_+a^{\tau\sigma},q_-a^{\tau\sigma})=0.
\tag{18}
\]
The entire construction in this section already lifts to the
actual \(\mathcal C\)-cochains \((u^\sigma,-a^{\tau\sigma})\).
It proves coherent local primitives, not a global angular
neutralization or a primitive relative to arbitrary fixed faces.

For prescribed DIFFERENT positive and negative references,
\(r^+,r^-\), the local side cochains instead are
\(q_+u^+\) and \(q_-u^-\). Their packet residue is
\[
             v=\partial(q_+u^+,q_-u^-)
                         =\pi(u^+-u^-),
\tag{19}
\]
where \(\pi:\mathcal C\to\mathcal A\). Although the common-anchor
formula makes this an absolute coboundary on the star, that
primitive need not satisfy the prescribed spatial boundary or
reference conditions. Those relative data must be retained.

## 5. Changing spatial stars retains an anchor obstruction

Now let \(\{U_s\}\) be a spatial packet cover. Choose one current
reference on each star and suppress its auxiliary sector index.
On an overlap, choose an available common ancestor \(j_{st}\)
and form
\[
 A_i^{ts}=r^t_{i j_{st}}(r^s_{i j_{st}})^{-1},
 \qquad a_i^{ts}=[A_i^{ts}-1].
\tag{20}
\]
All the maps in (20) must be actual common-overlap maps; the
existence of a local ancestor at each separate point is not a
substitute for such data. The first equation in (14) still gives
\(u^t-u^s=\delta_\rho a^{ts}\).

The anchors used for different overlaps can differ. On a triple
overlap, retain
\[
             k^{uts}=a^{ut}+a^{ts}-a^{us}.
\tag{21}
\]
It need not be zero. It is the central class of the actual
reference automorphism
\[
            A_i^{ut}A_i^{ts}(A_i^{us})^{-1}.
\tag{22}
\]
For example, expanding (22) gives the loop
\[
 r^u_{i j_{ut}}\,
 r^t_{j_{ut}j_{st}}\,
 r^s_{j_{st}j_{su}}\,
 r^u_{j_{su}i}.
\tag{23}
\]
It telescopes when a single common anchor is used throughout,
but (23) does not telescope for independently chosen overlap
anchors. The intertwining identities imply
\(\delta_\rho k^{uts}=0\) in the inner chart degree. The spatial
Cech differential of \(k\) is also zero, with the actual flat
coefficient transports.

Consequently the spatial total cochain \((u^s,-a^{ts})\) has
differential \((c,0,-k)\), with the usual double-complex signs.
The degree-two spatial-overlap term \(k\) is not removed by
contractibility of the auxiliary-sector choices on each star.
If these formulas extended with \(k=0\) globally in the full
\(\mathcal C\), they would already prove global exactness there,
without angular contraction.

For each prescribed side, perform the same calculation with
its own references. The corresponding preliminary side cochains
have an additional defect \(q_\pm k_\pm\) on spatial triple
overlaps. To cancel it one needs actual side comparison cochains
\(z_\pm^{ts}\), closed in the inner chart degree, with
\[
                 \delta_{\rm spatial}z_\pm=-q_\pm k_\pm.
\tag{24}
\]
After adding these to the side overlap homotopies, and only then,
the total equation is \(D\beta=\iota(c)\). Its packet cocycle
\(\partial\beta\) includes the spatial-overlap and relative-face
terms. Formula (24) is the exact extra compatibility required of
the supplied current side framings.

One concrete way to supply (24) is to start with actual comparison
maps of a single prescribed side reference on the strict-side
regions. Suppose their current coefficient classes extend to
sections \(s_\pm^{ts}\) of the actual \(\mathcal E_\pm\) on
the whole overlaps, with
\[
 \delta_\rho s_\pm^{ts}=\beta_\pm^t-\beta_\pm^s,
 \qquad \delta_{\rm spatial}s_\pm=0.
\tag{25}
\]
Then \(z_\pm=s_\pm-q_\pm a_\pm\) gives (24). Thus the needed
terms are actual differences of side Stokes comparisons and
their anchor normalizations. The second equality in (25) must
be checked through ramification; the next section supplies a
useful uniqueness check once those sections exist.

## 6. There is no invisible strict-side boundary germ

Consider one whole separated central source-target pair at
\(x_0\), with common central difference value \(Z_0\) and nonzero
ambient difference covector \(b_0\). Let \(a<b\) be the fixed
gain thresholds. The uniform first-order critical-value estimate
is
\[
 Z(p)=Z_0+b_0(x-x_0)+o(|x-x_0|)
\tag{26}
\]
for every constituent of the two central blocks. It follows from
the actual finite model and continuity of its ambient spectral
covectors; it does not differentiate a sheet through its branch
point.

If \(\eta Z_0=0\) and \(a<\operatorname{Re}Z_0\le b\), choose
a real direction \(V_\pm\) with
\[
          \pm\eta(b_0V_\pm)>0,
                  \qquad h(b_0V_\pm)<0.
\tag{27}
\]
Such a direction exists because \(b_0\) is a nonzero complex
covector and \(h,\eta\) are independent. For all sufficiently
small positive \(s\), (26) puts ALL the critical pairs over
\(x_0+sV_\pm\) in that strict side and strictly inside the gain
band. The negative real component handles the upper equality
\(\operatorname{Re}Z_0=b\). There is no lower equality stalk,
by the separated-endpoint fixed-slice lemma.

At the central point the nonzero whole-pair stalk of
\(\mathcal E_\pm\) is the full \(H=\operatorname{Hom}(V_s,V_t)\).
On the indicated nearby strict-side cone it is the same \(H\),
and any local lift of a germ to its fixed matrix space has the
same image there. Hence a germ of \(\mathcal E_\pm\) at \(x_0\)
is detected by its values on that strict-side cone. If the
central real action is outside the band or the central imaginary
action has the wrong strict sign, the relevant stalk is zero;
otherwise the same conclusion holds without taking an angular
boundary limit.

Apply this to each retained central pair, using actual critical
cluster refinements. Different pairs may require different test
directions; no common direction is asserted. It follows that
an equality between GIVEN actual side sections can be checked
on the complete strict-side test chambers, including the gain
threshold convention. Therefore, when the sections in (25)
are already supplied as complete block/cap germs, their genuine
strict-side cocycle identities extend through ramification.
This proves coherence of those extensions. It does not construct
a section from arbitrary unrelated values on strict-side faces.

## 7. Faces and a complete forward correction

All of (7), (12), (14), and (17) are identities of actual maps
on neighborhoods, so they restrict to the prescribed transverse
and cutoff faces. If the presentation and reference agree at
the new precision on a face to be held fixed, then \(u^\sigma=0\)
there, the references agree there, and the normalized seam classes
\(a^{\tau\sigma}\) vanish there too. Otherwise their actual
face values must remain in the incidence list; they cannot be
discarded as if this were a relative zero boundary.

Suppose the specified side class, including (24)--(25) and all
its spatial and relative-face terms, is represented on a complete
forward pair \((D,E)\) with transverse pair \((T,T_0)\), and
its gain band lies in the inner complete-packet window. The
forward-band theorem and proper relative Fubini give
\[
 R\Gamma\bigl(D\times T,
       E\times T\cup D\times T_0;\mathcal A\bigr)=0.
\tag{28}
\]
Solve its packet cocycle as \(v=D\alpha\) in this actual relative complex.
The short exact sequence (5) then gives a relative primitive
of \(c\): lift \(\alpha\) in a compatible cochain resolution,
subtract its differential from \(\beta\), and use exactness to
take the preimage in \(\mathcal C\). This is the explicit
connecting-map calculation of
[the angular MV note](ramified_angular_mayer_vietoris_triangle.md),
Sections 5--6.

After an actual local lift through the gain-ideal quotient,
the resulting current-order cochain changes the lifted lattice
comparisons by \(1-b_{ij}\). Its curvature is
\(c-\delta b=0\) in the current layer. Such a lift is a lift
of the specified ordinary sheaf quotient on a refined collar,
not a choice of separate projected root coefficients. It
preserves the prescribed relative faces when the cochain is
relative to those faces. Full block monodromy and internal
ramification remain in the same actual cohomology model.

## 8. What is supplied and what is not automatic

The auxiliary-sector calculation itself introduces no new local
joint obstruction: (10)--(16) are actual ratio identities.
Its geometric input is stronger than a list of graph-sector
values. It requires current references on a common complete
packet neighborhood, agreement (4) in the actual gain ideal,
and the actual cap-compatible coefficient comparisons (5).

For a smooth branch tube, a supplied finite family of whole-Hom
collar maps with strict positive central gain extends to actual
Milnor-lattice maps by the min--max height estimate. The reference
object and its normal block local systems are constructed in
[the smooth-stratum tube note](stein_smooth_branch_milnor_tube.md).
This provides a concrete way to satisfy the complete-block part
of the hypothesis. It does not turn an arbitrary partial incoming
normal packet into that whole-Hom datum, and does not compare an
arbitrary isolated-singularity seed to the tube reference.

In particular, (16) proves compatibility on one common anchored
star. Spatial anchor changes retain (21), and prescribed different
side references retain (19) and the relative boundary terms.
The extension and coherence in (25), or an equivalent actual
side comparison, are still required. Independent choices on
arbitrary spatial overlap faces cannot be declared equivalent
using only the local ratio formula.

Finally, genuine labels matter in (5). Ordinary equality of
matrices with different imaginary actions does not prove equality
of their labelled side projections. On a supplied positive
aligned packet algebra, uniqueness of the label for each ordered
central block pair makes specialization faithful; the actual
ratio identities can then be read in that labelled system. If
the presentation includes a larger coefficient system, its
labelled comparisons must be supplied separately. No diagonal
unit or off-ray period residue is erased by this lemma.
