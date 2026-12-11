# The relative defect of an actual aligned wall presentation

September 2, 2026.

A supplied finite wall presentation has a stronger invariant than an
arbitrary approximate atlas: it includes a specified graph object off
the walls and its actual chamber identifications. Its next defect is
therefore a relative lifting obstruction. The ordered meridian
products give a representative on the labelled root carriers. This is
the original lifting obstruction, with its specified off-wall
neutralization; it is not obtained by projecting an arbitrary absolute
cohomology class to an alignment quotient.

The statement below concerns an unramified region and an actual wall
presentation. It does not construct that presentation from the
small-action seed at singular branch strata.

## 1. The supplied finite data

Let \(U\) be an unramified region of real dimension \(d\), with a
compact finite subanalytic wall problem and its specified spatial
boundary. All local models are the actual periodic graph-lattice
models. Fix an additive central correction layer \(\mathcal C\),
realized by actual matrix maps of these models.

For example, use the intrinsic gain layer
\[
                    \mathcal C=I_a/I_b,\qquad 0<a<b.
\tag{1}
\]
If corrections from the preceding positive group have gain at least
\(\epsilon\), the inequalities
\[
                    b\le a+\epsilon,\qquad b\le 2a
\tag{2}
\]
make (1) central relative to those corrections and make products of
two current corrections zero. Other *specified* changes of Milnor
frame can still act on (1); their actual conjugations are retained in
the coefficient transport.

The following are part of an actual supplied wall presentation.

1. There is an honest graph object \(M\) off the finite wall diagram
   \(W\), with specified identifications of the preceding-stage
   object there. The graph object is given at the new precision too.
   Thus the off-wall reference is a genuine lift, not just its
   microstalk or a list of graph ranks.
2. Each oriented wall crossing is a finite product of supplied
   homogeneous root factors, defined as actual maps on a collar of
   the wall piece. Its reverse uses the actual inverse. A factor with
   label \(\rho=(\gamma,i,j)\) has action
   \[
       Z_\rho=\gamma+S_i-S_j,\qquad
       \eta Z_\rho=0,\quad \operatorname{Re}Z_\rho>0
                                  \quad\hbox{on its support},
       \qquad \eta(z)=\operatorname{Im}(e^{-i\theta}z).
   \tag{3}
   \]
   Its collar map need not remain aligned away from the support.
3. The preceding-stage presentation is flat. Actual lifts of all
   its crossing and chart-seam maps to the new precision have been
   chosen. At seams, the identifications agree with the specified
   off-wall graph identifications. Complete packet and
   common-refinement maps, when used, are the supplied cohomology
   maps. In particular an unrelated approximate overlap map is not
   silently added to the wall presentation.
4. All faces incident to the finite problem are retained: ordinary
   joints, seams, gain-threshold faces, and prescribed spatial
   boundary faces. A discarded terminal face has identity map on a
   whole collar in the **actual new quotient**.

One can choose a common finite cellular or exit-path model for this
constructible data. This means the model of the actual sheaves and
their restriction maps; it does not mean that an arbitrary
constructible sheaf is acyclic on a contractible open star.

The labels are complex action labels. Set
\[
 \Gamma=\operatorname{Per}_{\lambda}(H_1(Y;\mathbf Z))+\mathbf Z
              \subset\mathbf C,\qquad
 \cos\theta>0,\qquad
                 \Gamma\cap e^{i\theta}\mathbf R=\{0\}.
\tag{4}
\]
Matched local calibrations are understood in (3). Homology classes
with the same complex period are not treated as different labels.

## 2. The relative class is specified before angular localization

Use a local cellular or Čech description of the actual lifted maps,
and denote its first surviving defect by \(c\). The actual coefficient
transport is flat at this order: conjugation by the preceding
curvature acts trivially on the additive correction layer. Thus
\[
                              \delta_\rho c=0.
\tag{5}
\]
Write \(O=U\setminus W\). The supplied graph object gives a genuine
reference cocycle \(r\) on \(O\). In any chosen comparison charts,
\[
                u=[g r^{-1}]\in\check C^1(O,\mathcal C),
             \qquad \delta_\rho u=c|_O.
\tag{6}
\]
Consequently
\[
 (c,u)\in
 \operatorname{Cone}\!\left(
    R\Gamma(U,\mathcal C)\longrightarrow
    R\Gamma(O,\mathcal C|_O)\right)[-1]
\tag{7}
\]
is the specified relative degree-two class. Its image in
\(H^2(U,\mathcal C)\) is the actual lifting obstruction.

The off-wall reference in (6) is maintained throughout the
construction. Forgetting it after a curvature happens to vanish
would lose precisely the lower-order torsor information exhibited
by the Enriques example in
[the angular descent audit](angular_descent_defect_and_heisenberg_countermodel.md).
In that example the nontrivial scalar \(1+t\) torsor cannot be
presented by positive aligned scalar walls for (4).

In chamber frames supplied by the reference, (6) can be represented
by zero off-wall comparison cochain. With other frames, the
nonzero \(u\) and its seam jumps are retained. These are two
descriptions of the same relative problem.

## 3. The meridian representative and its genuine labels

Subdivide so that small dual two-cells meet one complete joint or
seam panel at a time. Transport all incident crossing maps to one
local frame and take their ordered meridian product. If the product
around a panel \(\sigma\) is \(H_\sigma\), set
\[
                         c_\sigma=[H_\sigma-1]\in\mathcal C.
\tag{8}
\]
The product lies in the current layer because the preceding
presentation is flat. A dual cell meeting only the smooth interior
of a wall has zero defect: the two crossings are actual inverses.
Cells missing the wall diagram have the reference graph
presentation and zero defect. Seam cells use both adjacent wall
presentations and their actual seam comparison.

At a point of a joint, each incident root factor is aligned there.
All products occurring in (8), including inverse expansions, have
positive aligned total action. For each ordered sheet pair there
is at most one such complex label: two actions differ by an
element of the forbidden intersection in (4). There is no positive
aligned diagonal label. More generally there is no directed cycle
of positive aligned roots, since its total action would be a
nonzero period on that line.

It follows that the aligned root algebra at the joint is finite
nilpotent, with nilpotence degree at most the number of sheets.
Specialization
\[
                         e^\gamma E_{ij}
                \longmapsto t^{\operatorname{Re}\gamma}E_{ij}
\tag{9}
\]
is injective on it and on its actual gain-layer subquotients.
The latter assertion uses collar germs, not only a single lattice
stalk: in each matrix entry a retained aligned sum has only one
possible monomial label, and its labelled and specialized forms
satisfy the same whole-neighborhood gain inequalities. See
[the strict specialization calculation](aligned_specialization_and_bianchi.md),
§§1--2.

Thus (8) has a unique expansion in its surviving genuine aligned
root coefficients. Those coefficients give the finite labelled
codimension-two source
\[
                           c_{\rm wall}
                     =\sum_\sigma c_\sigma[\sigma].
\tag{10}
\]
One retains the whole actual threshold subquotient. Formula (10)
is not a rule for discarding individual Morse entries of a coarse
packet independently.

Around a codimension-three face the usual Bianchi identity is
\[
       \sum_{\sigma\supset\tau}
                \operatorname{tr}_{\sigma\tau}(c_\sigma)=0.
\tag{11}
\]
It follows by comparing the products on the boundary of the dual
three-cell, with opposite crossings inverted. The transports
include the actual frame and seam comparisons. In local fine
frames, any positive transport factors incident to the same
joint are themselves aligned at that joint; degree-zero
permutations and calibration changes just reindex the formula.
Injectivity of (9) therefore proves (11) before forgetting complex
action labels.

If a packet change mixes root entries, (11) uses the resulting
complete transported sum, rather than keeping the old entries
fixed. The exact identities
\[
 \operatorname{Ad}_C(AB)
       =\operatorname{Ad}_C(A)\operatorname{Ad}_C(B),
 \qquad
 \sum_\nu i_\nu p_\nu=1
\tag{12}
\]
for actual conjugation and complete cohomological refinement give
the common-face identifications. Equal surviving
\((\gamma,i,j)\) identify the full action germ
\(\gamma+S_i-S_j\), not just its value at the joint. Hence the
identified source faces lie in the same carrier germ.

These arguments give the labelled closedness of the **complete
actual incidence list**. They do not define a boundary operator
on an arbitrarily enlarged collection of candidate walls which
has not been supplied with actual incidence maps. For the finite
supplied diagram, further subdivisions and the relations between
its face maps lift faithfully for the same reason: the actual
relation holds and every surviving aligned entry has a unique
label.

## 4. The normal Thom map identifies the obstruction it represents

The degree shift can be checked without the gerbe quotient
\(\mathcal C\to\mathcal A\). For one unramified root put
\[
     w=\operatorname{Re}Z_\rho,\qquad v=\eta Z_\rho,
             \qquad \Sigma_\rho=\{v=0\}.
\]
The endpoints are distinct points of the embedded Lagrangian, so
\(dZ_\rho\ne0\). Because \(\cos\theta>0\), \(w,v\) are independent
real coordinates. In a calibrated root frame the actual layer is
\[
       \mathcal C_\rho
           =L_\rho\otimes k_{\{a<w\le b\}},
 \qquad
       \mathcal A_\rho=i_{\rho*}i_\rho^{-1}\mathcal C_\rho.
\tag{13}
\]
Here \(L_\rho\) is the flat root coefficient line. The same
calculation applies entrywise to a supplied coefficient block.

Let \(j_\pm\) be the two open sides of \(\Sigma_\rho\). The actual
closed-side cap resolution is
\[
 0\longrightarrow\mathcal C_\rho
 \longrightarrow
 Rj_{+*}j_+^{-1}\mathcal C_\rho
       \oplus Rj_{-*}j_-^{-1}\mathcal C_\rho
 \longrightarrow \mathcal A_\rho\longrightarrow0.
\tag{14}
\]
The middle terms are ordinary closed-side extensions; no higher
direct images occur because the normal intervals are
contractible and independent of the gain coordinate. Thus
\[
 i_{\rho*}i_\rho^!\mathcal C_\rho
      \simeq\mathcal A_\rho[-1],
 \qquad
 i_{\rho*}i_\rho^!\mathcal C_\rho
                  \longrightarrow\mathcal C_\rho.
\tag{15}
\]
The last arrow is the normal Thom, or support-forgetting, map.
It is the connecting-class map of (14), not the same-degree
projection to the aligned coefficient quotient.

There is a concrete cellular version. The cochain complex in (15)
is represented by locally finite carrier chains with
\[
 \text{degree }q
   =\text{chains of dimension }d-q
      \text{ in }\Sigma_\rho\cap\{a\le w\le b\},
                       \quad\text{relative to }w=b,
\tag{16}
\]
with the specified spatial boundary convention and local
coefficients \(L_\rho\). The reversal of the half-open gain
endpoints is the usual Verdier-dual endpoint convention: on
\(\Sigma_\rho\), the dual of \(k_{\{a<w\le b\}}\) is
\(k_{\{a\le w<b\}}[d-1]\). In particular a degree-one carrier
cochain is a wall, and a degree-two cochain is a joint panel.
The map in (15) is inclusion of the corresponding carrier
chains into the actual ambient coefficient complex.

Apply this map cell by cell to (10). A small normal two-disk to
a joint panel evaluates the resulting cellular obstruction as
the ordered meridian product (8). This is also the defining
cellular calculation of the lifting obstruction of the supplied
transition maps. On a chamber cell both presentations use the
specified graph reference. On seam cells they use the same
actual seam product. Thus the normal Thom comparison sends
the distinguished labelled cocycle \(c_{\rm wall}\) to the
relative class \((c,u)\) of (7), and hence to the original
absolute lifting class.

On a single-root normal collar, one can equivalently cut into
the two half-collars in (14). The reference chamber
identifications and their actual seam maps give the one-sided
cochains. Their difference is the meridian residue. The
identity that its connecting image is \(c\) is the cellular
boundary calculation just made. In the Čech form of this
local calculation one has
\[
 \delta_\rho\beta=\iota(c),\qquad
        v_{\rm rel}=\partial\beta,\qquad
        \delta_\rho v_{\rm rel}=0.
\tag{17}
\]
Here the one-sided sections are furnished by the actual collar
presentation. For an interacting diagram, one retains the
total cellular complex and its additional seam and joint
incidences. The argument does not claim that an arbitrary
cochain on the complement of the union of all walls extends
to a global section of every mode-specific side quotient.

The construction is local on the supplied finite diagram and
respects the actual packet/refinement transports (12). It
therefore gives a comparison for its complete relative source
complex. It does **not** assert that ordinary local cohomology
on the union of the walls equals the mode-specific angular
complex for every coefficient. Nor does it assert a
quasi-isomorphism from all absolute sheaf cochains to a freely
chosen root-carrier complex. Only the distinguished obstruction
and its supplied correction operations are being identified.

## 5. Seams, reverse edges, and cutoff faces

For an oriented dual edge \(e\), write its lifted map from the
source frame to the target frame as \(g_e\). A current correction
has the convention
\[
                    g'_e=(1+b_e)g_e,\qquad
          b_{\bar e}=-\operatorname{Ad}_{g_e^{-1}}(b_e).
\tag{18}
\]
The minus sign disappears over \(\mathbf F_2\); the transport
does not. Expanding a face product gives
\[
                         c'_f=c_f+(\delta_\rho b)_f.
\tag{19}
\]
The incidence boundary of an actual collar wall chain is the
same formula. Thus any relative carrier primitive produced by
the supplied proper prism and packet maps gives an actual
correction of the transition maps.

For two local wall descriptions, let \(S_i,S_j\) be their
crossing maps and \(H_\pm\) their actual seam maps. The required
square is
\[
                              S_iH_-=H_+S_j.
\tag{20}
\]
If it fails first at the current order, that failure is one of
the meridian sources in (10). It cannot be omitted as an
artificial chart boundary. A subdivision duplicates the seam
with inverse maps; the duplicated contributions cancel.
Complete cohomological regrouping uses (12) and leaves (20)
unchanged.

At an action cutoff the geometric relative boundary in (16)
must be implemented by actual maps. A safe terminal choice
flows to action strictly past the upper cutoff, with a uniform
margin. Then the final factor is identity on a neighborhood of
its terminal panel in the actual quotient. Identity on a
single graph flag or at a single point is insufficient.
In particular a face discarded at the old precision must be
reintroduced if its map is visible at the new precision.

At the lower cutoff one either retains the specified incoming
presentation and its seam compatibility or treats that collar
as part of the fixed relative boundary. The same applies to a
spatial boundary. An unexplained lower or spatial face would
be an omitted term of (11).

When (19) kills all the recorded meridians, finite products of
the corrected actual collar maps are path independent in each
small cell neighborhood. They consequently give strict overlap
maps for the actual finite-stage local sheaves. Ordinary sheaf
descent applies. If only a quotient automorphism group has
been realized at an intermediate step, this gives its flat
quotient torsor; ordinary sheaf descent follows when the
working finite-stage group acts on the stated sheaf models.
This is the distinction already made in
[the central wall-repair lemma](finite_order_central_wall_repair.md).

## 6. The precise consequence and the remaining interface

For an actual supplied aligned wall presentation, there is no
additional assumption that the next defect becomes a labelled
cycle only after projecting away invisible absolute
cohomology. Its actual meridian representative is a labelled
relative cycle, and the normal Thom comparison sends it to
the original lifting obstruction with its specified off-wall
reference. A contraction of this actual relative source
complex therefore repairs that obstruction; absolute
\(H^2(U,\mathcal C)\)-vanishing is unnecessary.

For example, if the faithful carrier and actual collar
operations in the
[finite perturbation theorem](secondary_wall_prisms_and_filtered_transfer.md)
have been supplied for this source, its formula \(b=Hc_{\rm wall}\)
and (19) give the new wall presentation. The off-wall reference
and all lower-order wall data are retained, so the same
relative invariant is available at the next step.

Two constructions are still distinct from this result.

* A truncated global cohomological seed is not, by itself, a
  global actual wall presentation with all collar and seam
  lifts at singular branch strata.
* The unramified carrier chains in (16) are not a Čech
  complex of complete forward Milnor rectangles. Contraction
  of those relative packet tests through ramification still
  needs an actual augmentation or comparison taking spatial
  source and overlap faces to the complete forward-packet
  tests. The present meridian construction does not supply
  that ramified comparison.

The bridge removes the relative-versus-absolute ambiguity for
the stated supplied-wall input, while preserving those
separate geometric tasks.
