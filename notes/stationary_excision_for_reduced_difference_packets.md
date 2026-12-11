# Stationary excision for reduced difference packets

September 2, 2026.

The actual complex difference convolution can be recentered using
the reduced critical-value models of its two inputs. Unequal input
cutoff radii exclude all artificial stationary pairs near the chosen
output value. The comparisons are actual maps whose cones are locally
constant. Thus a complete relative base packet kills their cones
canonically. A full Thom--Sebastiani identification is unnecessary.

All input critical-value clusters and every ordered pair with the
chosen central difference are retained below. Discarding one of
several pairs with the same difference would give a false statement.

## 1. Inputs, values, and the local convolution

Let \(C_s,C_t\) be the supplied normalized Milnor value objects on
\(U\times\mathbf C\), with their actual coefficient systems. Their
nonzero singular covectors have nonzero value component. Their
exterior value collars are local systems in both value and base.
Use the normalized duality and ordinary convolution of
[the complex difference construction](local_complex_difference_convolution.md):
\[
 A=\operatorname{rev}^{-1}\delta C_s,\qquad B=C_t,\qquad
 C_{\mathrm{diff},\gamma}=T_\gamma(A*_{\mathbf C}B)[1].
 \tag{1}
\]
The genuine constant complex label \(\gamma\) is retained throughout.
The reflection is already included in \(A\), so the convolution in
this note uses addition.

At the central base point, write the distinct critical values of
\(C_s\) as \(c_i\) and those of \(C_t\) as \(d_j\). Each value can
support several critical source points; the whole cluster is used.
The corresponding centers for \(A\) are \(-c_i\).
Fix an output center \(z_0\), and put
\[
             \mathcal S=\{(i,j):d_j-c_i+\gamma=z_0\}.
 \tag{2}
\]
There are finitely many centers. Choose \(r>0\) so small that
\(20r\) is less than every nonzero input-center separation and every
nonzero number \(|d_j-c_i+\gamma-z_0|\). All the closed discs below
must lie in the supplied local value domains. After shrinking \(U\),
every input critical value remains within
\(\delta<r/100\) of its central value.

Take disjoint source discs of radius \(r\), disjoint target discs
of radius \(3r\), and an output disc
\[
                         D_0=\{|z-z_0|<r/10\}.
 \tag{3}
\]
Use slightly smaller or larger regular collar representatives when
a proper closed disc is required. These choices leave strict
margins throughout. In particular every boundary circle misses
the corresponding input singular support.

For open inclusions of the reflected source and target discs, set
\[
 \widetilde A=\bigoplus_i j_{-c_i,r\,!}(A|_{D(-c_i,r)}),
 \qquad
 \widetilde B=\bigoplus_j j_{d_j,3r\,!}(B|_{D(d_j,3r)}).
 \tag{4}
\]
Adjunction gives actual maps \(\widetilde A\to A\) and
\(\widetilde B\to B\), hence a specified convolution map
\[
       T_\gamma(\widetilde A*\widetilde B)[1]
                         \longrightarrow C_{\mathrm{diff},\gamma}.
 \tag{5}
\]
The cutoffs have compact value support. Their convolution is proper
over bounded output windows.

## 2. Why the cutoff comparison has only a constant error

**Lemma 1.** The cone of (5) is locally constant on \(U\times D_0\).

**Proof.** Put \(Q_A=\operatorname{Cone}(\widetilde A\to A)\),
and similarly \(Q_B\). All original critical values are inside the
selected discs. Thus the nonzero microsupport of \(Q_A\) and \(Q_B\)
occurs only on the respective cutoff circles. Near those circles
the original objects are locally constant, so these new covectors
are purely in the value direction.

Factor (5), before its shift and translation, as
\[
 \widetilde A*\widetilde B
        \longrightarrow A*\widetilde B
        \longrightarrow A*B.
 \tag{6}
\]
The two cones are \(Q_A*\widetilde B\) and \(A*Q_B\).
For a nonzero output covector, the two input value covectors must
agree under addition. A zero input covector cannot pair with a
nonzero one to produce an output covector. Therefore all possible
new finite stationary pairs in these cones use a cutoff circle.

For a pair of centers whose difference is \(z_0\), their output
distance from \(z_0\) is bounded below as follows:
\[
 \begin{array}{c|c}
 \text{stationary inputs}&\text{lower bound}\\ \hline
 \text{source circle, target critical value}&r-\delta\\
 \text{source critical value, target circle}&3r-\delta\\
 \text{source circle, target circle}&3r-r=2r .
 \end{array}
 \tag{7}
\]
All bounds exceed the output radius \(r/10\).
For nonselected pairs of centers, the center separation exceeds
\(20r\), while the total cutoff displacement is at most \(4r\)
(or a smaller circle/critical displacement). They cannot produce
a stationary point in \(D_0\) either.

The fibered tensor product used before addition is
noncharacteristic. Indeed a nonzero covector of either factor has
a nonzero component in its own independent value variable.
This remains true for the cutoff and complement complexes.
The ordinary convolution at infinity is handled by the same
radial compactification as in the supplied construction:
on a bounded output window, for large first input value the
integrand is a local system in the base, output, and outer annulus.
Its \(Rj_*\) boundary extension has only fiber-normal covectors,
so contributes no nonzero output covector. The cutoff cones retain
these same regular exterior collars. In particular this argument
does not replace ordinary convolution by compactly supported
convolution.

The noncharacteristic tensor and proper-image estimates now
exclude every nonzero output covector of both cones in (6).
Both are locally constant on \(U\times D_0\); so is the cone of
their composite. The estimates used here are the standard ones
in [Schapira, Section 3.2](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/Newspaces.pdf).
\(\square\)

This proves more than equality of critical multiplicities:
(5) is an actual cochain map, and its actual cone has the stated
property.

## 3. Replacing each input by its central reduction

Use the unreflected source discs and the target discs to define
\[
 R_{s,i}=\operatorname{red}_{D(c_i,r)}(C_s),\qquad
 R_{t,j}=\operatorname{red}_{D(d_j,3r)}(C_t).
 \tag{8}
\]
Here
\[
 \operatorname{red}_{D}(C)=
 \operatorname{Cone}
       \bigl(p_D^{-1}Rp_{D*}(C|_D)\longrightarrow C|_D\bigr),
 \tag{9}
\]
and the disc direct image uses its actual regular proper collar.
Each background \(Rp_{D*}(C|_D)\) is locally constant in \(U\):
an interior nonzero covector has nonzero value component, and the
regular boundary contributes only value-normal covectors.
Thus the canonical reduction arrows have locally constant cones
on the whole input disc.

The source duality causes an arrow reversal, which is important.
Write \(D'=D_{U\times\mathbf C}[-\dim_{\mathbf R}U-2]\), with the
same local definition on an open value disc. Dualizing the source
reduction arrow and then applying the original normalization arrow
gives an actual map
\[
 D'R_{s,i}
       \longrightarrow D'(C_s|_{D(c_i,r)})
       \longrightarrow(\delta C_s)|_{D(c_i,r)}.
 \tag{10}
\]
Both arrows have locally constant cones. For the second arrow this
uses the supplied fact that \(Rp_*D'C_s\) is a local system; it
is the normalization term in \(\delta C_s=P_{\mathbf C}D'C_s\).
Reflection preserves this assertion.

Define the compactly supported local inputs
\[
 \begin{split}
 A^{\mathrm{red}}&=
   \bigoplus_i j_{-c_i,r\,!}
             (\operatorname{rev}^{-1}D'R_{s,i}),\\
 B^{\mathrm{red}}&=
   \bigoplus_j j_{d_j,3r\,!}R_{t,j}.
 \end{split}
 \tag{11}
\]
Equations (9)--(10) give the actual zigzag
\[
 \widetilde A*\widetilde B
       \longrightarrow \widetilde A*B^{\mathrm{red}}
       \longleftarrow A^{\mathrm{red}}*B^{\mathrm{red}}.
 \tag{12}
\]

**Lemma 2.** After translation by \(\gamma\) and restriction to
\(U\times D_0\), every arrow in (12) has locally constant cone.

**Proof.** Before cutoff, each changed input has a locally constant
cone. Its extension by zero therefore has nonzero microsupport
only on its cutoff circle. The other input has only its original
critical covectors and its own cutoff-circle covectors. The
separations (7) exclude every stationary pair involving that
circle. Everything is compactly supported in the input value
variables, so the proper convolution estimate applies directly.
\(\square\)

No arbitrary identification of a Milnor space with its dual occurs
in (10). It is ordinary Verdier duality applied to the specified
cochain map, followed by the specified normalization.

## 4. The exact reduced-difference comparison

Distribute the finite sums in (11). If \((i,j)\notin\mathcal S\),
the corresponding local convolution is locally constant on
\(U\times D_0\), by the same center-gap and stationary estimates.
The relevant local object is therefore
\[
 L_{\mathrm{crit}}=
 T_\gamma\!
 \bigoplus_{(i,j)\in\mathcal S}
 \left(
   j_{-c_i,r\,!}\operatorname{rev}^{-1}D'R_{s,i}
        *_{\mathbf C}
   j_{d_j,3r\,!}R_{t,j}
 \right)[1].
 \tag{13}
\]
The projection from the sum over all pairs to (13) has locally
constant cone on this output window.

**Theorem.** There is a specified zigzag of actual maps between
\(C_{\mathrm{diff},\gamma}|_{D_0}\) and \(L_{\mathrm{crit}}|_{D_0}\),
all of whose cones are locally constant. Consequently their
reductions on a proper collar representative of \(D_0\) are
canonically equivalent through that zigzag:
\[
 \operatorname{red}_{D_0}(C_{\mathrm{diff},\gamma})
                 \simeq \operatorname{red}_{D_0}(L_{\mathrm{crit}}).
 \tag{14}
\]

The zigzag consists of (5), (12), and the finite-sum projection
just described. Reduction kills their locally constant cones
because the value disc is contractible. Thus (14) is induced by
actual maps, not inferred from equality of microsupports.

This is a local stationary-excision result for the actual
convolution. It does not assert a full value-sheaf isomorphism
between the original convolution and the local sum (13).

## 5. Relative packets kill the same errors directly

First suppose all the retained separated endpoint pairs admit one
common positive coordinate direction: after its normalization,
every covector difference \(b_\alpha\) satisfies
\[
                 |e^{-i\theta}b_\alpha(V)-1|<\epsilon
 \tag{15a}
\]
throughout the chosen neighborhood. Choose a compact contractible
forward base pair \((D_x,E_x)\) for this direction. It must satisfy
the complete-packet and forward-boundary conditions in
[the forward rectangle lemma](forward_rectangle_gain_packet_criterion.md).
The original critical values over this base pair fit in the
outer window \(D_0\); take a smaller inner action window for the
complete relative packet. These are nested scales.

Every locally constant cone above has zero relative cohomology
on \((D_x,E_x)\). Applying the exact proper relative functor to
the actual zigzag therefore gives
\[
 \boxed{\quad
 \mathfrak R_{D_x,E_x}(C_{\mathrm{diff},\gamma})
             \simeq \mathfrak R_{D_x,E_x}(L_{\mathrm{crit}})
       \quad}
 \tag{15}
\]
on the common output window. This cancellation is canonical:
restriction of a local system from the contractible rectangle to
its contractible forward collar is a quasi-isomorphism.
One can either use (14) and the reduction cancellation lemma or
apply this observation directly to the zigzag.

All maps preserve the actual complex output \(z\), including
\(\gamma\), and commute with value-cap restriction maps on this
window. To compare the original gain objects, apply the
whole-line forward-cap theorem separately to each original
\(C_{\mathrm{diff}}\), then use (15) on their common inner window.
One must not apply the original whole-line gain projector to an
arbitrary extension of the local object (13).

In particular the persistence maps and their finite-band cones
whose thresholds stay in the common inner window are respected.
The varying-width argument in
[the forward band contraction](forward_packet_gain_band_contraction.md)
identifies those maps with ordinary local-system continuation.

Equality of output centers does not imply (15a). For example the
two graph differences \(z_0+x\) and \(z_0-x\) have the same central
value, but their covector differences cannot evaluate near the
same positive number on one direction.

If no common direction exists, first use the actual critical-point
excision of each reduced input object in (8). Its finite sum over
central critical source points distributes through (13). Keep
every resulting endpoint-pair summand, including all coincident
output values, and extract each **separated** endpoint-block
packet with its own forward pair. Its original gain comparison
is made using that block's actual local difference object.
Do not apply the forward criterion to a mixed sum whose
directions violate (15a), or infer a splitting of the original
whole-line gain sheaf merely from a reduced local splitting.
If a retained pair has coincident endpoints, stationary excision
still keeps it, but the separated-endpoint forward theorem is
inapplicable to that summand.

The cancellation of locally constant cones in (15), as a formal
relative-cohomology identity, holds for any fixed contractible
pair. The common-cone condition is needed for its interpretation
as the complete forward gain packet and for the gain-band
contraction.

## 6. Naturality, critical refinements, and labels

The construction is functorial in actual comparisons of the
reduced input objects \(R_{s,i},R_{t,j}\): apply duality to the
source map, restriction and extension by zero, ordinary
convolution, and the displayed zigzags. An actual isomorphism of
the central reduced source and target models consequently gives
an isomorphism of the extracted difference packet.

The central value excision and stable generating-family
comparisons in
[the critical comparison note](central_cluster_value_excision_and_uniform_comparisons.md)
provide precisely such input maps. They retain all critical
source points over one central value, including an entire
ramified block. Their finite direct-sum critical refinements
distribute through (13). Every pair in \(\mathcal S\) is retained,
including distinct pairs with coincident output values.

For finitely many ancestors, shrink to common value discs inside
the domains of their actual reduced-germ comparisons and choose
one set of unequal radii. Their input maps through common central
models give the corresponding coherent packet maps. Restrictions,
adjunction, duality, finite sums, convolution, and cones are all
functorial in the actual cochain diagrams; hence their simplices
and homotopies are preserved.

Here is the finite radius audit. Maintain the ratio
\[
                 (R_s,R_t)=(q,3q)
 \tag{16}
\]
throughout a comparison. Given finitely many previously chosen
scales \(q_i\), choose \(q_*<\min_i q_i/10\), then shrink the base
so all critical-value variations are \(<q_*/100\), and use the
common output germ \(|z-z_0|<q_*/10\). In each individual ancestor,
the simultaneous path \(q\in[q_*,q_i]\) keeps the two artificial
circles separated by \(2q\ge2q_*\). Circle--critical distances are
at least \(q_*-\delta\); the nonselected center gaps retain their
original strict bound. No artificial stationary pair enters the
common output germ. The same calculation works in a parameter
family: a moving circle has a nonzero value-normal component,
and addition still requires the two value components to agree.
Possible scale-parameter components do not change the value
separation. Thus the comparison cones are locally constant
jointly in the scale parameter and in \(U\times D_0\).

There are also literal simultaneous cutoff maps
\[
 L_i(q_*)\longrightarrow L_i(q_i)
                      \longrightarrow C_{\mathrm{diff},i},
 \tag{17}
\]
whose composite is the cutoff map at \(q_*\). Both maps from a
cutoff object to the original convolution have locally constant
cones. The first arrow in (17) therefore becomes an equivalence
after killing those cones. One must not justify it by separately
changing source and target radii through an intermediate pair
\((q_i,3q_*)\): those artificial circles might align. Equation
(17), or the simultaneous family (16), avoids that assertion.

Across different ancestors, use their respective maps to their
own original convolutions, and compare the reduced inputs only
at the common much smaller scale \(q_*\). No literal intersection
of the originally chosen pair of cutoff domains is required.
For any finite collection, one can take a still smaller common
scale, base, and output window. The simultaneous restriction
triangles commute. This cofiltered system of output germs and
the contractible simultaneous scale intervals supply the
coherences. The forward-pair and coordinate choices are handled
in [the overlap note](forward_packet_overlap_and_refinement.md).

The input comparison required at \(q_*\) is an actual map on a
**full common value disc**, with a regular collar. It is not a
map just on a critical stalk. More explicitly, choose the common
critical Milnor models and their stable comparisons on discs
slightly larger than \(D(c_i,q_*)\) and \(D(d_j,3q_*)\), before
applying restriction, Verdier duality, and \(j_!\). For a finite
set of supplied local comparisons this is achieved by choosing
\(q_*\) smaller than all their value-germ radii and then shrinking
the base. The critical comparison note supplies such full
normalized value-sheaf maps, including caps, by critical-ball
excision and stabilization. If only critical cohomology
isomorphisms were supplied, the present theorem would not apply.

Full complex primitive translations must be matched before making
these comparisons. If the recentering translations differ on
different source germs, the corresponding genuine connector
translation must be included so that the full output \(z\)
remains the same. Universal endpoint local systems are restricted
and dualized on the actual domains. No action monomial is assigned
afterward, and distinct genuine labels are not identified merely
because their real exponents agree.

The result supplies the reduced-difference comparison needed for
these local target packets. It does not assign genuine labels to
an arbitrary ordinary obstruction or produce a global
neutralization of the first integer class.
