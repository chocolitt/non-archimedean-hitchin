# Actual incoming and outgoing transfer at an A3 cusp

September 2, 2026.

There is an explicit local transfer operator for a prescribed positive-action
wall entering a cusp cluster. It is computed in the three-dimensional
relative cohomology of the quartic Milnor model. It can split one incoming
root into several outgoing roots, and its comparisons satisfy exact
cocycles. The construction uses an actual incoming coefficient and a
common Milnor model; it does not manufacture compatible incoming data on
different global neighborhoods.

Throughout, \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\). The real
height variable is \(s\). The original real part of the phase defines the
lattice at every step.

## 1. The actual cusp object

Put
\[
 \Phi(w;x,y)=\frac{w^4}{4}+\frac{xw^2}{2}+yw,\qquad
 \Phi_w=w^3+xw+y.
 \tag{1}
\]
Its critical locus is the smooth surface with coordinates \((x,w)\),
mapping by \(y=-w^3-xw\). Its critical value and cotangent vector are
\[
 c=-\frac{3w^4}{4}-\frac{xw^2}{2},\qquad
 dc=\frac{w^2}{2}\,dx+w\,dy.
 \tag{2}
\]
The branch curve is \(4x^3+27y^2=0\).

Use the disk and four fixed negative ends of
[the cusp model](local_cusp_building_model.tex). With
\[
 A_{x,y}(s)=\{w\in D:\operatorname{Re}\Phi(w;x,y)\le s\},
\]
evaluation on the four ends identifies
\[
 V=H^1(D,A(s_-);k)=k^4/k(1,1,1,1),\qquad
 W_{x,y}(s)=H^1(D,A_{x,y}(s);k)\subset V.
 \tag{3}
\]
Here \(s_-\) is a fixed regular bottom level. The sublevel components have
no holes and every component contains an end. Thus \(W(s)\) consists
exactly of functions on the ends constant on each sublevel component,
modulo constants. The relative restrictions in (3) are the actual
ordinary sheaf maps, including at critical levels.

On a normalized period the lattice is
\[
 L_{x,y}(s)=W_{x,y}(s)\otimes B+tV_B,\qquad
 L(s+1)=tL(s).
 \tag{4}
\]
In particular \(tV_B\subset L(s)\subset V_B\). The sublevel is closed,
so the active lattice at a critical height has already changed from
\(B\) to \(tB\). This is the required strict-height convention.
The ambient \(V\) is constant over the entire parameter ball, including
the cusp. Moving individual thimble coordinates does not give spatial
monodromy to \(V\).

A common holomorphic summand in the phase, such as \(x^2/6\) for the
trace-free cusp, translates all three critical values and heights.
Everything below respects that translation.

## 2. A supplied incoming root has a unique whole-block extension

Add an external graph with holomorphic primitive \(b(x,y)\), bottom
line \(ke_0\), and lattice
\[
 L_0(s)=t^{\lfloor s-\operatorname{Re}b\rfloor+1}Be_0.
\]
Fix an actual endpoint connector, with calibrated complex constant
\(\gamma\), whose real part \(n=\operatorname{Re}\gamma\) is integral.
Suppose
\[
 n+\min_i\operatorname{Re}c_i(x,y)-\operatorname{Re}b(x,y)
       \ge\delta>0
 \tag{5}
\]
on a sufficiently small ball \(U\). A strict positive central action
gives (5) after shrinking.

For every \(v\in V\), the formula
\[
 U(v)=1+t^n v e_0^*
 \tag{6}
\]
is an automorphism of the entire ordinary sheaf \(L\oplus L_0\) on
\(U\times S^1\). It induces identity on its normalized microstalks.

Indeed every nonzero vector of \(V\) has lattice norm at least the
smallest critical height. Consequently the off-diagonal term of (6)
raises the norm by at least \(\delta\), at every height. Its square is
zero. These pointwise restrictions of a constant ambient map are
therefore an actual sheaf morphism, and commute with the period map.

More precisely, the [two-block Hom theorem](two_block_positive_action_continuation.md)
identifies the entire derived Hom of the calibrated finite sheaves with
\[
 R\operatorname{Hom}(W_0^\gamma,W)
       =\operatorname{Hom}_k(k,V)[0]=V[0].
 \tag{7}
\]
Thus a supplied actual incoming map on a nonempty connected open set
has a unique extension in this fixed homogeneous coefficient space.
It is not necessary to choose a continuation of its individual target
sheet through the ramification.

At a simple incoming wall, the actual value-cut projector gives a
one-dimensional subspace of \(V\). Over \(\mathbf F_2\) its nonzero
vector is unique. A nonzero scalar root with its specified wall,
cohomology normalization, and connector therefore supplies an actual
\(v\) in (6). Merely naming a sheet without this comparison does not
supply the vector.

The same statement holds for a map out of the cusp, using a covector
\(\ell\in V^\vee\), and for another ramified source block, replacing
\(V\) by \(\operatorname{Hom}(V_s,V)\).

For completeness, an internal cusp matrix \(t^nM\), \(M\in\operatorname{End}V\),
also extends if \(n>0\) and the critical-height spread is smaller than
\(n\). Then \(1+t^nM\) is invertible by its \(t\)-adic series. But an
internal *positive aligned* wall cannot reach the cusp when the angle
satisfies
\[
 \Gamma\cap e^{i\theta}\mathbf R=\{0\}.
 \tag{8}
\]
Its two endpoints would have the same central value, so its positive
limiting action would be a forbidden period on that ray. The relevant
positive aligned cusp passage consequently joins distinct central
source clusters, where (5) applies.

## 3. The projector is an actual relative-cohomology map

Write
\[
 \eta(z)=\operatorname{Im}(e^{-i\theta}z),\qquad \cos\theta>0,\qquad
 \tau(x,y)=\eta(b(x,y)-\gamma).
\]
Off the external walls \(\eta(c_i)=\tau\), cut the proper Milnor value
tube into regions below and above \(\eta=\tau\). A regular overlap strip
meets the common original-real bottom cap. The relative cohomology of
that strip and its intersection with every original-real sublevel is
zero. Relative Mayer--Vietoris therefore gives an actual direct-sum
restriction isomorphism. Its below-cut projector is
\[
 P_{x,y}:V\longrightarrow V.
 \tag{9}
\]
This is the [intrinsic value-cut construction](intrinsic_value_cut_projectors.md),
not a choice of a splitting of an exact sequence.

The projector preserves every \(W_{x,y}(s)\), is constant on each
external chamber, and does not change at an internal degeneration
whose critical values remain on one side of the external cut.
Regular-cut refinements give exact orthogonal projector identities.
At a Morse parameter it selects the dual thimbles whose critical
values have \(\eta(c_i)<\tau\).

Define the chamber framing
\[
 G_C=1+t^n P_Cv e_0^*.
 \tag{10}
\]
Every numerical value of (10) extends to an actual lattice
automorphism on all of \(U\), by (5). Across an adjacent chamber pair,
\[
 T_{CD}=G_C^{-1}G_D
       =1+t^n(P_D-P_C)v e_0^*.
 \tag{11}
\]
At a simple wall this is one root or identity; at a multiple wall it
is the whole cohomology packet. All loop products telescope exactly:
\[
 T_{CD}T_{DE}=T_{CE}.
 \tag{12}
\]
This includes loops in the punctured cusp neighborhood and all
relations at their limiting fold and cusp strata.

These formulas describe the chamber framings of the actual sheaf
\(L\oplus L_0\). They also give a concrete ordinary descent construction:
use the whole Milnor sheaf on wall neighborhoods and its transported
copies on chamber neighborhoods, with the comparisons (10). The maps
agree by (12), including the actual sublevel generizations. Equivalently,
on a finite stratification one conjugates the existing generization
maps by the chosen chamber automorphisms and any fixed extensions on
the remaining strata. This produces a sheaf isomorphic to the whole
Milnor model. It has the same ordinary free stalks and microsupport;
no discontinuous gauge is being asserted to be an endomorphism of the
unframed sheaf.

## 4. Transfer from specified incoming coefficients, rather than a presumed vector

Here is an explicit input-to-output operator. Consider a complete small
incoming semicircle around the cusp, transverse to the external walls.
Choose its orientation so the external projector changes from \(0\) to
\(1\). Group simultaneous crossings into packets, and let
\[
 D^{\mathrm{in}}_\nu=P_{\nu,+}-P_{\nu,-}.
\]
For this semicircle the relative-cohomology projectors satisfy
\[
 D^{\mathrm{in}}_\nu D^{\mathrm{in}}_\mu=0\ (\nu\ne\mu),\qquad
 (D^{\mathrm{in}}_\nu)^2=D^{\mathrm{in}}_\nu,\qquad
 \sum_\nu D^{\mathrm{in}}_\nu=1.
 \tag{13}
\]
The corresponding statements hold for a complete outgoing semicircle,
using its crossings with the reverse selection direction.

For the quartic these complete semicircles exist for the same reason
as in the general [finite packet construction](finite_branch_packet_completion.md),
with an explicit estimate. At the center require
\(\gamma-b(0)=Ae^{i\theta}\), \(A>0\), and \(db(0)\ne0\).
Choose a real two-plane transverse to the cusp tangent line \(y=0\)
and on which \(\eta(db(0))\) is nonzero. On a radius-\(\epsilon\)
semicircle in it the three critical points satisfy
\[
 w_i=O(\epsilon^{1/3}),\qquad
 c_i=O(\epsilon^{4/3}),\qquad
 \frac{dc_i}{du}=O(\epsilon^{4/3}).
\]
The discriminant misses this semicircle: its \(y^2\) term has order
\(\epsilon^2\), whereas \(x^3\) has order \(\epsilon^3\).
Thus every imaginary external action, divided by \(\epsilon\), is
\(C^1\)-close to the same nonzero sinusoid
\[
 -\eta\bigl(db(0)(v\cos u+w\sin u)\bigr).
\]
Choose the endpoints where this sinusoid is nonzero. Each of the
three actions crosses zero once, with the same orientation. At a
crossing the new summand is split from the previously unselected
part by the actual relative restriction decomposition. Internal
changes within the selected or unselected parts preserve that
decomposition. This proves the successive orthogonality in (13),
including grouped crossings.

Now prescribe the complete incoming coefficients
\[
 v_\nu\in\operatorname{im}D^{\mathrm{in}}_\nu.
\]
The incoming transports are \(1+t^nv_\nu e_0^*\), with identities
included where the coefficient is zero. Reconstruct the vector by
\[
 v=\sum_\nu v_\nu.
 \tag{14}
\]
Equation (13) shows that (11) reproduces every given incoming map,
not just their total product.

For another complete output cut, the coefficients are explicitly
\[
 \boxed{\quad
  v^{\mathrm{out}}_\mu
      =D^{\mathrm{out}}_\mu\sum_\nu v_\nu
      =\sum_\nu D^{\mathrm{out}}_\mu D^{\mathrm{in}}_\nu v_\nu .
       \quad}
 \tag{15}
\]
This is a linear isomorphism between the two packet presentations of
\(V\). In particular a nonzero full input cannot disappear from every
output packet, though some individual coefficients can cancel.

Write this operator as \(\mathcal T_{\mathrm{out,in}}\). For any
three admissible complete presentations,
\[
 \mathcal T_{32}\mathcal T_{21}=\mathcal T_{31}.
 \tag{16}
\]
The proof is the literal identity \(\sum_\nu D^2_\nu=1\).
Refinement and coarsening are restrictions and sums of the same
relative-cohomology components. Thus (15)--(16) give actual coherent
comparisons on overlaps in this common Milnor family.

This is also a general two-block transfer lemma. Replace \(V\) by
\(\operatorname{Hom}(V_s,V_t)\), and replace \(P\) by the actual
imaginary-difference projector of the two-block theorem. For distinct
central cotangent vectors, its small transverse semicircle has the
same common-sign crossing property; the general endpoint estimate
is \(c_{b,i}(x)=c_b+\xi_b(x-x_0)+o(|x-x_0|)\), with the corresponding
\(C^1\) control along the semicircle. Relative product-bin projections
then prove (13) on this entire Hom space. Equations (14)--(16) give
the transfer, and the strict whole-block real-action gap makes all
its entries actual ordinary sheaf maps. This treats one block
orientation; noncommuting block orientations require the composition
and factorization in §7.

One isolated incoming root can be treated by setting the remaining
coefficients on the chosen incoming semicircle to zero. This choice
is explicit. Additional prescribed faces elsewhere must agree with
(15); they are not independently adjustable.

## 5. Explicit A3 cohomology matrices

Label the four ends \(1,2,3,4\). An end function \(f\), modulo constants,
pairs with the cycle
\[
 \delta_{ij}=p_i+p_j\in V^\vee
 \quad\text{by}\quad \delta_{ij}(f)=f_i+f_j.
\]
Take a distinguished vanishing-path presentation with ordered tree
\((12,23,34)\). Such presentations are obtained by the usual path
slides in a morsification of the quartic: a four-vertex tree is a path
or a star, and sliding incident edges converts a star to a path.
Relabel the ends and order the paths in this presentation. The
dual cohomology basis is
\[
 e_1=[(1,0,0,0)],\quad
 e_2=[(1,1,0,0)],\quad
 e_3=[(1,1,1,0)].
 \tag{17}
\]
This follows just by evaluating the three edge differences.

An adjacent Hurwitz path slide on two tree edges sharing an end has
the relative-homology rule
\[
 (\delta,\delta')\longmapsto(\delta',\delta+\delta').
 \tag{18}
\]
The geometric reason is elementary: the simple critical-value
monodromy exchanges the two corresponding regular-fiber points;
transporting the other path applies this transposition to its
endpoints. For disjoint edges the rule is just interchange.
Thus (18) is an actual relation among relative paths in \(D\), rather
than an invented matrix relation.

Starting at \((12,23,34)\), the two Hurwitz routes are
\[
\begin{aligned}
 (12,23,34)&\longmapsto(23,13,34)
   \longmapsto(23,34,14)\longmapsto(34,24,14),\\
 (12,23,34)&\longmapsto(12,34,24)
   \longmapsto(34,12,24)\longmapsto(34,24,14).
\end{aligned}
 \tag{19}
\]
The middle move in the second route interchanges disjoint edges.
With new cycle vectors as columns in the old cycle basis, put
\[
 H_1=\begin{pmatrix}0&1&0\\1&1&0\\0&0&1\end{pmatrix},\quad
 H_2=\begin{pmatrix}1&0&0\\0&0&1\\0&1&1\end{pmatrix},\quad
 P_1=\begin{pmatrix}0&1&0\\1&0&0\\0&0&1\end{pmatrix}.
\]
Then the exact relation is
\[
 H_1H_2H_1=H_2P_1H_2
    =R=\begin{pmatrix}0&0&1\\0&1&1\\1&1&1\end{pmatrix}.
 \tag{20}
\]
Using the same shared-edge matrix even when the edges are disjoint
would give an incorrect computation.

The dual cohomology basis changes by \(R^{-\mathsf T}\). Hence a
fixed incoming vector with coefficients \((a,b,c)\) in (17) has
coefficients
\[
 (a,b,c)\longmapsto(c,b+c,a+b+c)
 \tag{21}
\]
in the final dual basis. In particular \(e_3\), initially a single
nonzero coefficient, has three nonzero coefficients in that basis.
When those bases are the actual input and output value-cut
presentations, (21) is the scalar form of the transfer (15).

The calculation is a relation for actual vanishing-path
presentations. It does not identify a chosen word of base meridians
with (19) without tracking its paths, or assert that arbitrary
distinguished paths are straight rays for one fixed angle. For the
angle-supported walls one uses the actual projectors in §§3--4;
(19)--(21) verify their cohomological coordinate changes whenever
these path slides occur.

Here is the exact sheaf comparison square in any such frames.
If \(B_C\) is the cohomology-basis matrix in the fixed \(V\), set
\(\widehat B_C=\operatorname{diag}(B_C,1)\). For the fixed operator (6),
\[
 U_C=\widehat B_C^{-1}U(v)\widehat B_C,\qquad
 A_{CD}=\widehat B_C^{-1}\widehat B_D.
\]
Then
\[
 U_CA_{CD}=A_{CD}U_D,\qquad A_{CD}A_{DE}=A_{CE}.
 \tag{22}
\]
These are equalities of the actual maps already constructed in (6).
To express them in free lattice bases, multiply each thimble column
by its prescribed power \(t^{\lfloor s-h_i\rfloor+1}\). The powers
come from the original heights; the Picard--Lefschetz operation
does not change the filtration or introduce a new action label.

## 6. Fold neighborhoods and the cusp overlap

At a nonzero fold point write
\[
 (x,y)=(-3a^2,2a^3),\qquad a\ne0.
\]
The two coincident critical points have value \(3a^4/4\); the remaining
critical point \(-2a\) has value \(-6a^4\). The two values are distinct,
with difference \(27a^4/4\).

Where an actual regular imaginary-value cut separates them, relative
restriction gives
\[
 V=V_{\mathrm{Airy}}\oplus V_{\mathrm{Morse}},\qquad
 \dim V_{\mathrm{Airy}}=2,\quad\dim V_{\mathrm{Morse}}=1.
\]
Equation (15) then decomposes into the usual Airy response and a
one-dimensional graph response. These maps are restrictions of the
same quartic cohomology maps, so their common refinements and triple
overlaps commute.

At an internal alignment where the two displayed values have equal
rotated imaginary part, one retains their whole packet. One must not
assert that this particular cut continues to split them there.
The full \(V\)-model and the chamber formulas (10)--(12) remain defined
as a constructible presentation and give the comparison across that
alignment. Thus no separate monodromy cancellation is assumed at
the cusp or introduced when its punctured neighborhood is covered
by Airy charts and Morse charts.

Actual value-preserving coordinate changes, common-domain excision,
and quadratic Thom comparisons intertwine the projectors and the
full real-height maps. They consequently conjugate (15) and preserve
(16). This statement requires those supplied actual comparisons to
the same ancestor Milnor tube; it is not a comparison between
unrelated global choices of a tube.

## 7. Interaction of an incoming and an outgoing column

There is also an explicit noncommutative check that retains the
whole cusp cohomology. Add two external lines \(ke_-\), \(ke_+\).
Suppose both directions below have uniform positive action, and put
\[
 A=t^n v e_-^*:ke_-\longrightarrow V_K,\qquad
 B=t^m e_+\ell:V_K\longrightarrow ke_+.
\]
The composite is the actual cohomological pairing
\[
 BA=t^{n+m}\ell(v)e_+e_-^*,\qquad AB=0.
 \tag{23}
\]
All these are genuine lattice maps. In this triangular block algebra,
\[
 (1+B)(1+A)=(1+A)(1+BA)(1+B).
 \tag{24}
\]
Thus the outgoing external-to-external correction has coefficient
\(\ell(v)\). The pairing is independent of the thimble coordinates,
so the corrections computed through either route in (19) agree.
Its complex action is the sum of the two supplied actions, with
the actual connectors concatenated; no phase has been discarded.

More finite acyclic block interactions are handled by the actual
finite factorization of [the branch packet note](finite_branch_packet_completion.md).
Equations (15), (22), and (24) supply, respectively, the additive
transfer, its coordinate covariance, and the first interacting
composition at this cusp.

The remaining global input is precise: one must bring actual
incoming transports with their connectors into these common local
packet models and verify their agreement on shared incoming faces.
The local operator computes and coherently glues the response once
those data are supplied. It does not prove that an arbitrary global
collection of incoming faces has such an agreement.
