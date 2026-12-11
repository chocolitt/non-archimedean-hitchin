# Descent of the angular gain-band sequence

September 2, 2026.

The angular sequence descends for a supplied current wall atlas
whose graph frames and collar words retain their genuine labels.
The proof uses the adjoint action on the current gain band and
strict-side detection at ramification. It does not require an
equivalence between the full complex-value sheaves of different
ancestors.

Ordinary flatness alone is insufficient. The additional condition
is that the comparisons match the prescribed graph frames at
the current precision, and that every remaining change of frame
is either an actual cap-compatible block comparison or has gain
larger than the band width. In particular, a small off-ray gauge
cannot be ignored merely because the physical wall factors have
larger gain.

## 1. The finite labelled coefficient atlas

Fix a finite retained wall-and-collar presentation, and a current
band
\[
                   0<a<b\le\min(2a,a+\delta).
\tag{1}
\]
The local coefficient objects are the actual whole Milnor
packets, with their existing refinement and face maps. On each
local genuine separated source-target mode they have the exact
sequence
\[
 0\longrightarrow\widetilde{\mathcal C}_i
   \xrightarrow{\iota_i}
       \widetilde{\mathcal E}_{i,+}
                  \oplus\widetilde{\mathcal E}_{i,-}
   \xrightarrow{\partial_i}
                       \widetilde{\mathcal A}_i
   \longrightarrow0,
\tag{2}
\]
where
\[
 \begin{aligned}
 \widetilde{\mathcal C}_i&=I_{a,i}/I_{b,i},\\
 \widetilde{\mathcal C}_{i,\pm}
  &=\bigl(I_{b,i}+(I_{a,i}\cap\mathscr H_{i,\pm})\bigr)/I_{b,i},\\
 \widetilde{\mathcal E}_{i,+}
  &=\widetilde{\mathcal C}_i/\widetilde{\mathcal C}_{i,-},\qquad
 \widetilde{\mathcal E}_{i,-}
  =\widetilde{\mathcal C}_i/\widetilde{\mathcal C}_{i,+},\\
 \widetilde{\mathcal A}_i
  &=\widetilde{\mathcal C}_i/
       (\widetilde{\mathcal C}_{i,+}
                   \oplus\widetilde{\mathcal C}_{i,-}).
 \end{aligned}
\tag{3}
\]
These are the actual cap-defined sheaves in
[the angular Mayer--Vietoris note](ramified_angular_mayer_vietoris_triangle.md).
The tilde emphasizes that the genuine complex labels are retained.
A finite sum is taken only with the supplied complete-packet
refinement maps. It is not a direct sum of independent line
sheaves on the naive ordered-sheet cover: that would already
fail to describe the Milnor end space through an Airy branch.

The relevant hypotheses on the overlap maps are the following.

1. The maps \(g_{ij}\) are actual current full-period collar
   maps. Their inverses and all joint, seam, and boundary words
   are retained. Their genuine lifts act on the local labelled
   coefficient diagrams; labels have not been assigned after
   ordinary specialization.
2. On each fine graph chamber there are matched current
   graph-to-Milnor frames \(B_{i,C}\). They use the same graph
   reference and the same endpoint primitive torsor. Thus
   \(h_{ij,C}=B_{i,C}B_{j,C}^{-1}\) has strict labelled triple
   identities there, and
   \[
                       g_{ij}h_{ij,C}^{-1}\in1+I_a
   \tag{4}
   \]
   on the retained current collars. This is an agreement of
   actual homogeneous maps at the current precision.
3. The change between the current frame and its actual
   cap frame consists of the supplied finite positive words
   of gain at least \(\delta\), together with actual
   whole-block cap comparisons and matched primitive recuts.
   Current side and anchor gauges have gain at least \(a\).
   Each gain assertion is for the complete actual homogeneous
   coefficient on its collar, not just its specialization.

These are coefficient and collar hypotheses, not the assumption
of a global angular sequence. They are the data maintained
locally in [the current wall-realization construction](current_packet_primitive_wall_realization.md)
and [the closed-side extension construction](bandwise_closed_side_extension_for_complete_wall_data.md).
If the retained presentation covers the whole domain under
discussion, the conclusion below is global on that labelled
coefficient atlas. A collection of local presentations without
their spatial overlap maps does not yet satisfy this input.

## 2. Which changes of frame disappear in the band

Let \(P=1+R\) be one actual positive change of frame, with
\(R\in I_e\). For \(M\in I_a\),
\[
       \operatorname{Ad}_P(M)-M
            =[R,M]P^{-1}\in I_{a+e}.
\tag{5}
\]
The inverse is an actual lattice automorphism and preserves
the gain ideals. The gain filtration is multiplicative, so
(5) holds for actual maps on their entire collars.

If \(e\ge\delta\), equation (1) makes (5) zero in
\(I_a/I_b\). If \(e\ge a\), the inequality \(b\le2a\)
has the same effect. In particular:

* prior inter-block positive words of gain \(\delta\) act
  trivially by conjugation in the current band;
* the current strict-side gauges produced from
  \(M'-M=N_b+N_++N_-\) act trivially there;
* normalized current anchor ratios in \(1+I_a\), including
  a nonzero triple-anchor ratio, act trivially there.

These are termwise labelled statements. Imaginary monomials
are units for the real filtration, but retain their labels;
each product in (5) still has the sum of the real gains of
its actual factors. No cancellation after forgetting imaginary
periods is being used.

Equation (4) consequently gives
\[
             \rho_{ij}:=\operatorname{Ad}_{g_{ij}}
                =\operatorname{Ad}_{h_{ij,C}}
                  \quad\text{on the current coefficient band}.
\tag{6}
\]
Its fine graph description is the actual graph/cap transport.
The current corrections in the frames do not alter that
description by (5). Degree-zero block maps remain their actual
cohomology maps; they are not discarded.

A whole-star equivalence of ancestor value sheaves is not a
consequence of (6), nor is it needed. For example, the Airy
value sheaf and the sum of its separate Morse value sheaves
have different regular value-plane monodromy. Formula (6)
only compares the indicated thin gain band.

## 3. The test for preserving the angular kernels

We first recall a useful detection statement. At a point
where a separated central source-target pair has common
central action \(Z_0\), its nonzero gain-band stalk is the
full finite space
\[
             H=\operatorname{Hom}_k(V_s,V_t)
            \quad\text{when }a<\operatorname{Re}Z_0\le b.
\tag{7}
\]
At \(\eta Z_0=0\), the nonzero closed positive-side stalk
is also this \(H\). Choose a real base direction \(V\) with
\[
           \eta((\lambda_t-\lambda_s)(V))>0,
       \qquad
           \operatorname{Re}((\lambda_t-\lambda_s)(V))<0.
\tag{8}
\]
The difference of the ambient complex cotangent vectors is
nonzero, so such directions exist. The uniform first-order
critical-value estimate puts all nearby constituents in the
positive side and strictly inside the gain band. The negative
real derivative handles the upper equality in (7). Generic
points in this test cone are unramified.

The same actual constant \(H\)-representative is obtained
on that cone. Hence a given section germ of
\(\widetilde{\mathcal E}_{+}\) which vanishes on every such
complete strict-side graph test cone is zero. The negative
case is identical. A version using only a negative real
direction detects a given germ of
\(\widetilde{\mathcal C}\) itself on the graph locus.
These assertions apply after each of the supplied central
packet refinements. They do not construct sections from
arbitrary values on test cones. The proof with the endpoint
conventions is in [the current-reference note](current_sector_neutralizations_and_packet_defect.md), §6.

Now consider the actual sheaf map
\[
 \widetilde{\mathcal C}_{j,-}
       \longrightarrow\widetilde{\mathcal C}_j
       \xrightarrow{\rho_{ij}}\widetilde{\mathcal C}_i
       \xrightarrow{q_{i,+}}\widetilde{\mathcal E}_{i,+}.
\tag{9}
\]
All its target terms already exist locally. On a complete
positive-side graph test cone, (6) identifies this with the
matched root transport. A source strict-negative mode stays
strict-negative because its full complex action is unchanged
by the matched recut. Its image under \(q_{i,+}\) is zero.
Detection therefore proves that (9) is zero through
ramification as well. Thus
\[
       \rho_{ij}(\widetilde{\mathcal C}_{j,-})
                    \subset\widetilde{\mathcal C}_{i,-}.
\tag{10}
\]
Use the negative-side test and then the inverse comparison
to obtain
\[
 \boxed{
       \rho_{ij}(\widetilde{\mathcal C}_{j,\pm})
                    =\widetilde{\mathcal C}_{i,\pm}.}
\tag{11}
\]
This proves preservation of both angular kernels as actual
subsheaves of the gain-band sheaf. It is stronger than a
rank comparison, and it did not assume a global side object.

## 4. Primitive recuts and triple overlaps

For a central endpoint \(p\), suppose the primitive in chart
\(i\) differs from that in chart \(j\) by the prescribed
translation \(\delta_{ij,p}\in\Gamma\). The corresponding
full-period block comparison has the form
\[
                t^{-\operatorname{Re}\delta_{ij,p}}a_{ij,p},
\tag{12}
\]
where \(a_{ij,p}\) is its actual normalized finite cohomology
map. A homogeneous map from \(q\) to \(p\), with label
\(\gamma_j\), is consequently reindexed by
\[
       \gamma_i=\gamma_j-\delta_{ij,p}+\delta_{ij,q}.
\tag{13}
\]
Both its real gain and its imaginary alignment value are
unchanged. The actual affine primitive translations satisfy
their additive triple identities. This is why arbitrary
imaginary decorations of ordinary matrices cannot substitute
for the matched recuts in hypothesis 2.

For ordinary coefficients, flatness modulo \(I_a\) gives
\[
 g_{ij}g_{jk}g_{ik}^{-1}=1+R_{ijk},\qquad R_{ijk}\in I_a.
\]
Equations (1) and (5) imply
\[
                         \rho_{ij}\rho_{jk}=\rho_{ik}.
\tag{14}
\]
For the retained labelled coefficient diagram, one can
either check the same identity for its actual labelled
collar words, or use the matched graph frames. On every
fine graph chamber (6) and the strict labelled identity
\(h_{ij,C}h_{jk,C}=h_{ik,C}\) give (14). The graph detection
statement for the given target coefficient germs then
extends (14) through the complete ramified packets.
This latter proof does not use faithfulness of ordinary
specialization on off-ray modes.

By (11), the quotient maps induced by \(\rho_{ij}\) on
\(\widetilde{\mathcal E}_{\pm}\) and
\(\widetilde{\mathcal A}\) are defined. By (14) they have
strict triple identities. Ordinary sheaf descent therefore
gives the global exact sequence
\[
 \boxed{
 0\longrightarrow\widetilde{\mathcal C}
  \longrightarrow\widetilde{\mathcal E}_+
                         \oplus\widetilde{\mathcal E}_-
  \longrightarrow\widetilde{\mathcal A}
  \longrightarrow0.}
\tag{15}
\]
Exactness is local. Every retained face restriction commutes
with these maps because the maps are the actual collar
matrices and their induced quotient maps. In a cellular
presentation, refine to its actual overlap stars; the same
calculation applies to their supplied incidence maps.

The descent is canonical relative to the labelled current
presentation. Replacing a seam by another one with the
same matched graph comparison and error in \(1+I_a\), or
changing an auxiliary frame by one of the factors in (5),
gives the same band maps. It is not a canonical labelling
of the entire ordinary matrix sheaf.

## 5. A labelled graph reference exists before global quantization

There is a concrete way to provide the matched graph reference
in hypothesis 2. It uses only the unramified spectral cover and
the Liouville primitive torsor.

Let
\[
 \Gamma=\operatorname{Per}_{\lambda}(H_1(Y;\mathbf Z))+\mathbf Z,
       \qquad \Gamma_0=\ker(\operatorname{Re}:\Gamma\to\mathbf Z).
\]
The given real-period integrality and the distinguished element
\(1\in\Gamma\) give
\(\Gamma=\Gamma_0\oplus\mathbf Z\cdot1\). Put
\[
 R_0=k[\Gamma_0],\qquad B_\Gamma=R_0[[t]],\qquad
 K_\Gamma=R_0((t)),\qquad
 T^\gamma=t^{\operatorname{Re}\gamma}
                       T^{\gamma-\operatorname{Re}\gamma}.
\tag{16}
\]
Only finite genuine words in this notation are needed for
the current local construction. No infinite-label microsupport
or properness claim is made here.

On the primitive cover of \(Y\) and the real time cover of
the circle, let \(H\) be the complex primitive. Take the
local rank-one graph lattice
\[
                     t^{\lfloor s-\operatorname{Re}H\rfloor+1}
                                  B_\Gamma e.
\tag{17}
\]
Under a deck transformation \((\ell,m)\), use the fiber
identification multiplier
\[
                        T^{m-\operatorname{Per}_{\lambda}(\ell)}.
\tag{18}
\]
This sends the lattice to its deck transform: the power of
\(t\) changes by \(m-\operatorname{Re}\operatorname{Per}(\ell)\),
and the remaining imaginary monomial is a unit of \(B_\Gamma\).
The conventional flat holonomy is the inverse multiplier,
\(T^{\operatorname{Per}(\ell)-m}\). In particular its
increasing-circle holonomy is \(t^{-1}\).

Restrict to the unramified locus and take the finite direct
image along the spectral cover. This gives the one labelled
graph reference used by all charts. It does not give a
quantization through the branch locus.

On every source ball used by a local Milnor chart, the
underlying rank-one \(R_0\)-local system is trivial.
Form the actual thimble/cap comparisons with this local
system. They are the existing finite \(k\)-cohomology
comparisons after flat scalar extension, with the actual
endpoint and primitive-translation monomials retained.
Thus each \(B_{i,C}\) can be taken as a map from this same
labelled graph reference. The cancellation
\[
      (B_iB_j^{-1})(B_jB_k^{-1})=B_iB_k^{-1}
\tag{19}
\]
then holds before ordinary augmentation, including the
imaginary recuts.

This construction supplies a meaningful global choice of
labels on the graph reference. To use (15), the actual
overlap and correction words must still satisfy the current
gain bounds with these coefficients. In the supplied local
construction the source-ball comparisons are flat extensions
of the same finite cap maps, and new homogeneous correction
words have the stated gain individually. An arbitrary
ordinary comparison whose normalized microstalk is merely
the identity over \(k\) does not have this conclusion by
itself.

## 6. Two checks showing what the hypotheses exclude

First, a low-gain off-ray gauge can preserve the ordinary
lattice and its gain band while failing to preserve either
angular subobject. This is visible in actual local generating
families. Put
\[
 S_{x,y}(u)=\left(1+\frac{i}{10}\right)
 \left(\frac{u^4}{4}-\frac{(1+i)u^3}{3}
                              +\frac{iu^2}{2}\right)
                                  +xu+yu^2.
\tag{20}
\]
At \((x,y)=(0,0)\), the three simple critical points are
\(i,1,0\), with critical values
\[
 c_1=-\frac1{15}-\frac{7i}{40},\qquad
 c_2=-\frac1{10}+\frac{19i}{120},\qquad c_3=0.
\tag{21}
\]
Their cotangent vectors are \((u,u^2)\), hence are distinct.
The full critical locus of (20) is a connected smooth affine
surface, parameterized by \((u,y)\); its Liouville form is
the differential of the critical value. Thus the displayed
differences are genuine actions. A small base neighborhood
is an unramified three-graph model.

Take \(a=9/5\), \(b=2\), and
\(\tan\theta=\sqrt2/100\). The real-period group here is
\(\Gamma=\mathbf Z\), and this angle misses its nonzero
elements. On a sufficiently small neighborhood,
\[
 P=1+E_{12},\qquad M=t^2E_{23}
\]
are actual maps with gains
\[
         \operatorname{gain}(P-1)=1/30,
 \quad \operatorname{gain}(M)=19/10,
 \quad \operatorname{gain}(t^2E_{13})=29/15.
\tag{22}
\]
Both latter gains lie strictly in the band. The action of
\(M\) has positive \(\eta\), whereas that of
\(t^2E_{13}\) has negative \(\eta\). Nevertheless
\[
                    \operatorname{Ad}_{P}(M)
                            =t^2E_{23}+t^2E_{13}.
\tag{23}
\]
So \(P\) does not preserve the positive angular subobject.
It can be used as a seam of an exactly flat ordinary atlas.
If a bound \(\delta\) only counts physical walls and omits
this off-ray seam gauge, the claimed descent inference is
false. The current normalization (4), or inclusion of this
gauge's gain in the bound in (1), excludes the example.
This is a local comparison test, not a compact quantization
counterexample.

Second, ordinary matrices do not determine their imaginary
transport. If a genuine loop has nonzero purely imaginary
period \(\kappa\), a diagonal labelled transport
\(\operatorname{diag}(T^\kappa,1)\) specializes to the
identity ordinary matrix but shifts the label of \(E_{12}\)
by \(\kappa\). Decorating one overlap by this loop without
the corresponding primitive recut can change a side and
break labelled triple identities while leaving every
ordinary matrix unchanged. The matched primitive torsor
and the common reference in (16)--(19) prevent this.
The phenomenon is the label-loss issue of
[the value-descent audit](labelled_neutralization_value_descent_obstruction.md), §1.

## 7. Coefficient descent and neutralization are different assertions

Sequence (15) supplies a global angular relative complex
\[
 \operatorname{Cone}(\widetilde{\mathcal C}\to
       \widetilde{\mathcal E}_+\oplus
       \widetilde{\mathcal E}_-)[-1]
              \simeq\widetilde{\mathcal A}[-1]
              \longrightarrow\widetilde{\mathcal C}.
\tag{24}
\]
Its specialization gives an augmentation to the ordinary
acting coefficient complex. Opposite imaginary labels can
have the same specialization, so (15) is not silently
replaced by an exact sequence of their ordinary images.

For a particular defect, one still needs an actual labelled
lift \(\widetilde c\) and side cochains with
\[
                   D\widetilde\beta=\iota\widetilde c.
\tag{25}
\]
Neither (15) nor the triviality of conjugation by a central
anchor ratio proves (25). That ratio's additive class can
remain a nonzero inhomogeneous side-overlap term even though
its adjoint action is the identity on every coefficient in
the current band.

There is a useful sufficient condition for (25). If the
actual graph comparisons in (19) are the prescribed global
side reference, then on the complement of the finite walls
\(u_{ij}=[g_{ij}h_{ij}^{-1}-1]\) obeys
\(\delta_\rho u=\widetilde c\) before specialization.
Suppose the actual closed-side extension theorem applies
to these entries and all their retained relation and face
collars. Their extensions are then unique by the test in
§3. Equations between them, including the triple equation,
hold on complete strict-side graph tests and hence hold
globally. This gives (25) without introducing independent
spatial-anchor choices.

That last step uses the existence of those actual complete
side extensions, as proved for supplied collar data in
[the bandwise extension note](bandwise_closed_side_extension_for_complete_wall_data.md).
It is a separate input from coefficient descent. Neither
step supplies a proper finite global flow carrier, identifies
arbitrary partial incoming faces with complete packets, or
proves a global contraction of (24).

## 8. The full abstract label sheaf does not need a finite monodromy orbit

There is a useful extension of the descent statement. Suppose the
current atlas is supplied over the actual coefficient ring
\(B_\Gamma=k[\Gamma_0][[t]]\) of §5, with the same matched
primitive recuts and current collar identities. Then the finite
retained diagram can be replaced, for coefficient descent, by the
full abstract sheaf of genuine labels. No finite subset of labels
invariant under every spatial loop is required.

On a relatively compact local phase chart, the real heights of all
source and target critical points are bounded. Consequently only
finitely many powers of \(t\) can contribute to a fixed gain band
\(I_a/I_b\). At each such power the coefficient is an element of
\(k[\Gamma_0]\), hence a finite sum of genuine imaginary monomials.
Thus every germ in the full labelled band is a finite sum of
homogeneous coefficient germs. Its support in labels is allowed
to change under the prescribed affine recuts.

Define the strict angular kernels by the direct sum of the actual
cap-defined kernels on these homogeneous copies, and form their
ordinary sheaf quotients. This uses direct sums, not products or a
completion in the imaginary labels. Locally each homogeneous copy
has the exact cap sequence already used above, and direct sums of
sheaves of vector spaces are exact. Constant-action diagonal copies
are retained: at positive gain their genuine period has nonzero
\(\eta\) by the generic-angle assumption, so their angular sequence
is the corresponding one-sided, contractible sequence. The fixed
integer-gain scalar residue remains in its indicated side term.

The adjoint action is defined sectionwise on this full sheaf.
An actual current matrix and its inverse have only finitely many
relevant \(t\)-coefficients at the chosen band, each a finite
\(k[\Gamma_0]\)-polynomial. Their action therefore takes a finite
homogeneous germ to another finite homogeneous germ. The estimates
in §2 are uniform in the imaginary monomial, because that monomial
has real gain zero. Apply the kernel and triple checks of §§3--4
to each finite germ. At a same-source integer residue, use its
actual normalized scalar comparison; that comparison is visible
in the graph restriction as well. This proves the full version of
(15) as an exact sequence of ordinary \(k\)-sheaves.

This is an algebraic sheaf-descent assertion. These full sheaves
need not be finitely constructible, their microsupport can have
new limits, and the projection of their alignment carriers need
not be proper. In particular no propagation theorem for the full
sum is obtained by this argument.

For the actual finite current wall presentation, its defect and
side cochains are represented by the supplied finite words and
cap maps. On a compact collection of their retained closed stars,
these representatives use finitely many local label branches:
choose neighborhoods on which each representative has finite
support, and then a finite subcover. This statement is about the
specified representatives, not every arbitrary cochain in an
injective resolution. A subsequent finite continuation may add
labels; their finiteness must be proved for that continuation.

Thus one may first form the full abstract global angular sequence,
then restrict attention to the finite support of the particular
current source and its actual propagated faces. This avoids a
spurious requirement that its initially retained labels form a
finite orbit under all of \(\pi_1\), without making any assertion
about microsupport or properness of the full label sheaf.
