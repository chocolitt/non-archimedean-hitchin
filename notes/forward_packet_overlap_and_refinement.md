# Comparisons between forward packet charts

September 2, 2026.

For a supplied actual complex difference sheaf, sufficiently small
forward packet charts have compatible relative-cohomology comparisons.
The directions and forward caps can be chosen from contractible
families. The comparisons commute with the original real-action
operations. Their equivalence for the gain packet uses the whole-line
forward-cap calculation, not just constancy of a local value sheaf.

The statement concerns one separated central endpoint pair, with its
whole possibly ramified source and target blocks and a genuine action
label. It also applies to a finite direct sum of such supplied labelled
objects when the same positive direction works. No comparison between
unrelated full value ancestors is constructed.

## 1. The fixed object and a common coordinate family

Let \(C=C_{\mathrm{diff},\gamma}\) be the actual sheaf on
\(U_x\times\mathbf C_z\), including its normalization, end collars, and
endpoint coefficient systems. Use the object of
[the complex difference construction](local_complex_difference_convolution.md).
Its nonzero microsupport lies in
\[
 z=Z(p),\qquad (\xi_x,\ell)=(-\ell\circ b(p),\ell),\qquad \ell\ne0,
 \quad b=\xi_t-\xi_s.
 \tag{1}
\]
The two central endpoints are distinct, so \(b_0\ne0\).
Assume the central action \(z_0\) is on the chosen aligned line and
\(\cos\theta>0\).

Fix \(W=\ker b_0\), a complex line in the chosen local coordinates on
\(X\). Normalize a complex coordinate direction by
\[
                    b_0(V)=e^{i\theta}.
 \tag{2}
\]
A finite collection of normalized directions is contained in a compact
convex subset \(\mathcal P\) of this affine space. The coordinates
\[
              x=x_0+w+\zeta V,\qquad w\in W,\quad \zeta=u+iv
 \tag{3}
\]
are nonsingular for every \(V\in\mathcal P\), with the same transverse
parameter space \(W\). After shrinking the source charts and \(U\),
\[
                 |e^{-i\theta}b(p)(V)-1|<\epsilon
 \tag{4}
\]
uniformly over \(\mathcal P\) and every constituent of both blocks.
Here \(\epsilon\) is chosen small before the shrinking.

The finite action-coordinate lemma and the radial estimate used in
the forward-cap calculation imply that, after further shrinking the
\((z,w)\)-parameter window, the entire critical packet lies in a fixed
inner square
\[
                   |\operatorname{Re}\zeta|,\,
                   |\operatorname{Im}\zeta|<\rho
 \tag{5}
\]
for every \(V\in\mathcal P\). One can see the uniformity directly:
the estimate
\[
 |Z(p)-z_0-e^{i\theta}\zeta|\le \delta+\epsilon|\zeta|
 \tag{6}
\]
has one \(\epsilon\) on the compact direction set, and its \(\delta\)
tends to zero with the transverse window. Equation (6) bounds
\(|\zeta|\) for every critical point whose \(z\)-value is in the
smaller window. It retains all roots; it does not require choosing
an outgoing normalization branch.

Choose constants \(\rho<r_0<R_0<R_1\), a fixed \(c<1\), and
\[
 \begin{split}
 D_R&=\{-R\le u\le R,\ -R\le v\le R\},\\
 E_{R,r}&=D_R\cap\{u\ge r\},\\
 R_0&<R<R_1,\qquad r_0<r<cR.
 \end{split}
 \tag{7}
\]
Take \(R_1\) small enough for all boxes to remain in the fixed actual
model. Shrink the transverse window so that
\(\delta+\epsilon\sqrt2 R<R\) uniformly for \(R>R_0\).
Then the two horizontal faces contain no aligned critical value on
the entire original line. The vertical relative boundary has the
forward sign in the cap calculation. The smaller central \(z\)-window
has all its critical values in (5), away from every boundary and cap.

## 2. The proper family and direction comparisons

Pull \(C\) back by
\[
  (\zeta,w,V,z)\longmapsto(x_0+w+\zeta V,z)
 \tag{8}
\]
and keep the same coefficient system. For fixed \(R,r\), form
\[
 \mathcal V_{\mathcal P,R,r}
 =
 \operatorname{Cone}\!\left(
 Rp_{D_R*}C\longrightarrow Rp_{E_{R,r}*}C
 \right)
 \quad\text{on }\mathcal P\times B_{z,w}.
 \tag{9}
\]
All projections in (9) are proper; \(B_{z,w}\) is the smaller
central parameter window.

**Proposition 1.** The complex (9) is a finite local system, including
in the direction variable \(V\). Consequently it gives canonical
derived continuation between the packet charts for any two directions
in \(\mathcal P\), and coherent homotopies for direction simplices.

**Proof.** Pullback of a covector in (1) has \(\zeta\)-component
\(-\ell\circ b(p)(V)\), which is nonzero by (4). Thus no nonzero
microsupport covector in the interior is pulled back from the output
parameters \((V,w,z)\). On the compact boundary collars the pulled-back
sheaf is locally constant, by (5). Extension from the closed domains
there adds only boundary-normal covectors in \(\zeta\), and these also
cannot be nonzero pullbacks from the output parameters. The proper
direct-image estimate puts the microsupport of both terms of (9) in
the zero section. The finiteness follows from the finite proper local
model. These are precisely the pullback and proper-image
microsupport operations recalled in
[Schapira, Section 3.2](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/Newspaces.pdf).
\(\square\)

Actual relative cochains over a direction interval restrict by
quasi-isomorphisms to both endpoint complexes. Their span gives
continuation. Relative cochains over a square or simplex give its
prism homotopies. All of these maps preserve the coordinate \(z\).
They are maps for the entire packet, not choices of individual
critical branches.

The contractibility claim is a claim about these choices and their
continuation: the path spaces between two directions in the convex
set \(\mathcal P\) are contractible. It does not assert that the
automorphism space of an arbitrary coefficient complex is contractible.

## 3. Common forward pairs and literal restriction maps

For a fixed \(V\), an inclusion of pairs
\[
      (D_{R_i},E_{R_i,r_i})\hookrightarrow
      (D_{R_*},E_{R_*,r_*})
 \tag{10}
\]
gives an actual map of relative cochain complexes, in the opposite
direction. Given finitely many choices, set
\[
                      R_*=\max_iR_i,\qquad r_*=\min_ir_i.
 \tag{11}
\]
These parameters are still admissible, and (10) holds for every
\(i\). Thus the pair-comparison poset has common enlargements.

**Proposition 2.** The restriction map induced by (10) is a
quasi-isomorphism of (9) on the common central parameter window.
These maps compose literally and are natural in the supplied sheaf.

**Proof.** Shrink the outer square from \(D_{R_*}\) to \(D_{R_i}\).
Its boundary remains outside the fixed critical core (5), so the
noncharacteristic deformation lemma gives
\[
                  R\Gamma(D_{R_*};C)\simeq
                  R\Gamma(D_{R_i};C).
 \tag{12}
\]
The larger cap lies entirely in \(u\ge r_*>\rho\). It and the smaller
cap are contractible and contained in the same regular region.
Restriction of their actual locally constant coefficient complex
therefore gives an isomorphism on derived sections. The square of
these two restriction maps commutes, proving the assertion for their
cones. Restrictions of cochains compose, so the resulting maps do
too. \(\square\)

The inequalities for \(R,r\) in (7) define a convex parameter region.
Their variations can also be realized by an isotopy of pairs which
is fixed near (5), with changes only in the regular collars. Together
with (11), this proves contractibility of the local pair choices
after passing to the common central germ. It is unnecessary to
intersect arbitrary forward caps or assume that their intersections
remain admissible.

For finitely many charts, first use (11), then the convex direction
family of Section 2. The resulting comparisons and all their
coherences come from common restriction diagrams and the one proper
family. A change between sufficiently small holomorphic coordinate
charts can also be included: interpolate their coordinate
parametrizations with their linear parts on a common smaller ball.
The Jacobian remains invertible there, and (4) remains uniform.
Their linear parts then belong to the family (3). This is a
germ statement with finite simultaneous shrinking, not a statement
about arbitrary large coordinate boxes.

## 4. Compatibility with the original real gain

Let \(i\) be the original aligned line, parametrized by
\(a=\operatorname{Re}z\). Retain its full end collars, and write
\[
 \mathsf T(F)=\mathsf L P_{\mathbf R}(F),\qquad
 P_{\mathbf R}(F)=
       \operatorname{Cone}(p^{-1}Rp_*F\longrightarrow F),
 \qquad
 \mathsf L(F)=F*_{\mathbf R}k_{[0,\infty)}.
 \tag{13}
\]
The actual gain object is \(\mathscr B=\mathsf T(i^{-1}C)\).
For a pair \(o=(V,R,r)\), set
\[
 \begin{split}
 K_o^{\mathrm{all}}
    &=\operatorname{Cone}\!\left(
       Rp_{D_R*}i^{-1}C\longrightarrow Rp_{E_{R,r}*}i^{-1}C
       \right),\\
 \mathcal G_o
    &=\operatorname{Cone}\!\left(
       Rp_{D_R*}\mathscr B\longrightarrow Rp_{E_{R,r}*}\mathscr B
       \right).
 \end{split}
 \tag{14}
\]
Proper Fubini with the actual compactified end collars gives the
natural comparison
\[
                         \mathcal G_o\simeq\mathsf T(K_o^{\mathrm{all}}).
 \tag{15}
\]
This is the exact formula in
[the phase-exchange cap audit](proper_phase_exchange_and_action_caps_audit.md).
It holds for the complete whole-line object, including the parts
outside the central parameter window.

Use here [the uniform forward-cap calculation](forward_rectangle_gain_packet_criterion.md):
for the choices (7),
\[
 SS(K_o^{\mathrm{all}})\subset\{\tau_a\ge0\},
 \qquad
 K_o^{\mathrm{all}}=0
 \text{ on both distant ends}.
 \tag{16}
\]
The horizontal exclusion and vertical sign establishing (16) are
uniform under (4), including over direction and cap families.
In (16), other output covector components may be nonzero; the
assertion is the nonnegativity of the \(a\)-component.
The cap projector and the acyclic whole-line normalization then
give a natural isomorphism
\[
           \mathcal G_o\simeq K_o^{\mathrm{all}}.
 \tag{17}
\]
Its restriction to the smaller central \(a\)-window is the real-line
restriction of (9).

All arrows in (10)--(15) preserve \(z\), and the normalization arrows
are retained. The diagrams for original real sublevel inclusions,
real translation/gain maps, and their cones therefore commute.
This includes finite quotients whenever the compared terms are
concentrated in degree zero. Direction intervals and prisms give
the same statement in families. Thus Propositions 1 and 2 compare
the actual gain packets, with their prescribed maps, on any common
compact threshold window for which (5) and (16) hold.

This assertion does **not** make the whole-line objects for different
pairs equivalent. In the graph example \(H=x_1\), \(\theta=0\),
\[
                         K_{R,r}^{\mathrm{all}}=k_{[-R,r)}.
 \tag{18}
\]
Changing \(R,r\) changes that sheaf. The pair restriction is an
equivalence on an interval strictly inside every \((-R,r)\), and
commutes with the whole-line cap operations; it is not an equivalence
at arbitrary moving cutoffs. Threshold or translation comparisons
requiring values outside the common window need a larger common
forward box and another verification of its collars.

## 5. Source-cluster refinements with a common actual object

Refinement is harmless when it means an actual excisive cover of the
given cochain domains. Cover \(D_R\), its cap, or the supplied proper
incidence domain by finitely many smaller critical neighborhoods and
a regular complement, retaining all overlaps and their coefficient
restriction maps. Use open covers with regular compact collar
representatives. Derived Mayer--Vietoris computes (9) by the total
relative Cech complex of this cover. Restriction to original
\(z\)-caps and the operations in (13) commute with this finite
homotopy-limit presentation. A common cover refinement gives the
comparison; triple and higher refinements give its coherences.

This supplies the comparison when a source block is resolved into
smaller critical clusters **inside the same supplied model**, even
when its critical values coincide. Disjoint critical phase
neighborhoods can be used in the actual incidence cochains in that
case. The endpoint local system is restricted on these domains, so
its genuine action labels are carried by the same maps.

One must retain the regular complement and the overlap terms in
this assertion. Replacing the refinement by a bare direct sum of
the reduced critical germs is an additional assertion and is false
in general without attachment data. The Airy versus split-Morse
calculation in
[the value-descent note](labelled_neutralization_value_descent_obstruction.md)
already exhibits the lost regular monodromy. Mayer--Vietoris of the
actual object keeps precisely those attachments. A stable
comparison that is already supplied as a map of the full proper
cochain model, preserving its end maps, is likewise respected by
all the functors above.

## 6. A complete local value reduction loses no relative packet

There is a useful extension of the common-object statement. Choose
an outer contractible compact value disc \(D_z\), and require
\[
 \partial D_z\cap\{Z(p):x\in D_R\times U_w\}=\varnothing
 \tag{19}
\]
on a neighborhood of the compact base box. It contains all the
critical values of the packet being compared throughout that box,
and no critical value is allowed to enter or leave through its
boundary. Write
\[
 p_z:U_x\times D_z\longrightarrow U_x,\qquad
 B=Rp_{z*}(C|_{D_z}),\qquad
 \operatorname{red}_{D_z}C=
 \operatorname{Cone}(p_z^{-1}B\longrightarrow C|_{D_z}).
 \tag{20}
\]

**Proposition 3.** The complex \(B\) is locally constant in \(x\).
The actual reduction map consequently gives a canonical
isomorphism
\[
 \mathfrak R_{D_R,E_{R,r}}(C|_{D_z})
       \xrightarrow{\sim}
 \mathfrak R_{D_R,E_{R,r}}(\operatorname{red}_{D_z}C).
 \tag{21}
\]
It is natural for actual sheaf maps, nested admissible value
domains, and all value-cap restrictions inside \(D_z\).

**Proof.** In the interior, (1) has a nonzero value component
\(\ell\), so it cannot be pulled back from \(U_x\). The boundary
condition (19) makes \(C\) locally constant on the value-boundary
collar. Extension from the closed value disc there adds only
normals in the value direction. The proper direct-image
microsupport estimate proves that \(B\) is locally constant.

On the contractible base box it is a constant complex up to its
actual parallel transport. Thus the restriction map
\[
 R\Gamma(D_R;p_z^{-1}B)\longrightarrow
 R\Gamma(E_{R,r};p_z^{-1}B)
 \tag{22}
\]
is a quasi-isomorphism, uniformly in the remaining parameters.
Applying the exact relative functor to the triangle (20) gives
(21). This is canonical because it is induced by the displayed
reduction arrow; a choice of basis of \(B\) is unnecessary.
Restriction of the absolute and fiber cochains defines the nested
reduction maps, so their composites and (21) commute. The same
argument applies after any fixed value-cap restriction inside
\(D_z\). \(\square\)

The domains in this proposition can have the required nested
scales: first take the base rectangle small, then take an outer
value disc containing the oscillation of \(Z\) on it, and finally
take the much smaller inner \(z\)-parameter window of Section 2.
This does not ask for simultaneous completeness of both phase
projections on the same rectangle of radii.

Proposition 3 applies directly to the actual convolution object
\(C_{\mathrm{diff}}\), since it uses its proved microsupport bound
and an actual proper value restriction. It does not need an
identification with a full phase \(S_t-S_s\). Therefore, if two
ancestors come with an actual isomorphism
\[
 \operatorname{red}_{D_z} C_{\mathrm{diff},i}
       \xrightarrow{\sim}
 \operatorname{red}_{D_z} C_{\mathrm{diff},j}
 \tag{23}
\]
on the whole outer value domain and the base rectangle, (21)
produces an isomorphism of their inner relative packets.
Homotopy-coherent maps (23) give homotopy-coherent packet maps.
Full unreduced value-sheaf isomorphisms are stronger than necessary
for this conclusion.

For the original gain objects, use the forward comparison
(15)--(17) **separately for each original object**, and then (21).
This compares them on the common inner threshold window. It
preserves gain maps whose parameters and translates remain in
that window: there the whole-line cap maps identify with the
ordinary continuation maps of the same local system. It does not
apply the nonlocal functor \(\mathsf T\) to a chosen extension of
the locally reduced sheaf. No such extension has been provided,
and outside-\(D_z\) data can change \(\mathsf T\).

Actual reductions of the separate source and target Gauss--Manin
sheaves are not themselves maps of their whole-line
duality/convolution construction. The needed comparison is now
provided in [the stationary-excision proof](stationary_excision_for_reduced_difference_packets.md).
It cuts the source and target value planes at unequal radii,
retains every pair with the given central difference, and constructs
actual convolution zigzags whose cones are locally constant.
The normalized duality arrows and all regular boundary terms are
included. Applying (21), or directly applying the relative functor
to those cones, gives the desired packet maps from actual central
reduced-input comparisons. This uses those full value-sheaf maps,
not merely isomorphisms of critical cohomology groups.

## 7. Scope of the local comparison

The result compares extracted full-packet coefficient systems over
the common action/transverse parameter space. Directions use
different foliations of the original \(X\)-neighborhood; (9)
compares them through the actual swept family (8). It does not
identify a chosen individual critical branch with another, or
create a pointwise morphism of every original stalk on \(X\).

For a finite family with one common actual \(C_{\mathrm{diff},\gamma}\),
the local coordinate, cap, and excisive refinement choices therefore
do not introduce a new coherence obstruction. The proof supplies
actual derived comparisons preserving the original real-gain
operations on the common window. It does not supply full
value-sheaf descent between unrelated generating-family ancestors,
a labelled lift of an arbitrary ordinary obstruction, or a global
quantizing sheaf.
