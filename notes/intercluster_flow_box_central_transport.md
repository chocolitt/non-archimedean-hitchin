# A flow box for one intercluster coefficient layer

September 2, 2026.

A common constant base vector gives an actual entrance-to-exit
construction for one Hom block. It transports the intrinsic
coefficient layer, including its changes at real-action thresholds.
For finite chains with actual collar representatives, the product
prism gives a relative contraction. There is no first-exit or
grazing-boundary term.

The entrance datum in this statement is a complete coefficient
section, torsor, or chain with its incidence relations. Isolated
values on some resolved walls do not specify that datum. Compatibility
with other spatial faces and the finer complex action labels is not
asserted.

## 1. A box inside one fixed Milnor packet

Let \(F^a,F^b\) be the ordinary periodic Milnor lattice models for two
distinct central source points. Their bottom cohomology spaces have
their fixed constant trivializations. Write
\[
 \mathcal H=\underline{\operatorname{Hom}_K(V_b\otimes K,V_a\otimes K)},
 \qquad
 I_d=\{M\in\mathcal H:M(F^b_s)\subset F^a_{s+d}\text{ for all }s\}.
 \tag{1}
\]
These are sheaves of actual flat ambient maps. Membership at a point
means membership on a whole neighborhood, not just the pointwise
lattice inequality.

Choose the constant base vector \(Q\) and the constants
\(\beta<\alpha\) in
[the gain-transport theorem](intercluster_constant_field_gain_transport.md).
Put \(c=\alpha-\beta>0\). Thus positive transport through time \(r\)
is the identity on \(\mathcal H\), and sends
\[
 I_d(x)\longrightarrow I_{d+cr}(x+rQ).
 \tag{2}
\]
This statement holds for germs and their whole neighborhoods, even
when the segment passes through ramification.

Choose real coordinates \((r,z)\), with \(Q=\partial_r\), and a
compact product box
\[
 D=[0,T]\times\Sigma\Subset U,\qquad \Sigma\subset\mathbf R^3.
 \tag{3}
\]
Here \(\Sigma\) is a ball or a polytope, and the models and the
inequalities hold on a neighborhood of \(D\). Its entrance and exit
are \(E_0=\{0\}\times\Sigma\) and \(E_T=\{T\}\times\Sigma\).
The lateral faces are \(L=[0,T]\times\partial\Sigma\).

The entire box, including its ramification locus, uses the same
Milnor models. No portion is removed by a first-exit condition.
The vector is transverse to \(E_0,E_T\) and tangent to \(L\).

Fix \(d<d'\) and let
\[
 \mathcal A=I_d/I_{d'}.
 \tag{4}
\]
For a finite central step one takes \(d=m\epsilon\),
\(d'=(m+1)\epsilon\), with the further quotient by \(I_N\) if
needed. The same argument passes to that further quotient.
The sheaf \(\mathcal A\) generally is constructible rather than
locally constant. In particular a nonzero class can become zero
under positive transport.

## 2. The actual entrance transport map

Let \(i_0:E_0\hookrightarrow D\) and \(p:D\to E_0\) be the inclusion
and the product projection. There are natural sheaf homomorphisms
\[
 p^{-1}i_0^{-1}I_d\longrightarrow I_d,\qquad
 p^{-1}i_0^{-1}I_{d'}\longrightarrow I_{d'},
 \tag{5}
\]
given by the identity in the constant ambient Hom space. Consequently
there is a natural homomorphism
\[
 \eta:p^{-1}i_0^{-1}\mathcal A\longrightarrow\mathcal A,
 \qquad i_0^{-1}\eta=1.
 \tag{6}
\]

To prove (5), represent an entrance germ by a constant matrix \(M\)
on an actual open collar. At \((r,z)\), translate that collar by
\(rQ\). Equation (2) shows that \(M\) belongs to \(I_{d+cr}\),
hence \(I_d\), on the translated neighborhood. The construction
commutes with restriction. The same argument applies to \(I_{d'}\),
so differences of representatives in \(I_{d'}\) remain zero in (4).
This proves (6), rather than merely a rule on individual fibers.

The analogous map between times \(r_0\le r_1\) is induced by the same
ambient identity. These maps compose exactly. In particular they
also apply when the starting time varies with the point of a source
chain.

If \(cr>d'-d\), the map (6) is zero near the time-\(r\) slice. Indeed
every entrance representative in \(I_d\) lies in
\(I_{d+cr}\subset I_{d'}\) there. The strict inequality gives an
open terminal collar. A pointwise equality at a threshold would
not give that collar.

## 3. What entrance data extend

A section \(s\in\Gamma(E_0,i_0^{-1}\mathcal A)\) extends by (6):
\[
 \widetilde s=\eta(p^{-1}s).
 \tag{7}
\]
This extension need not be induced by one constant ambient matrix
on all of \(E_0\). Local actual representatives suffice: their
differences are in \(I_{d'}\), and remain so after transport.

More generally an additive \(i_0^{-1}\mathcal A\)-torsor extends
by pulling it back and extending its structure group using (6).
Concretely, choose an entrance cover and write its transition
cocycle as
\[
 a_{ij}\in\mathcal A(U_i\cap U_j),\qquad
 a_{ij}+a_{jk}=a_{ik}.
 \tag{8}
\]
On \([0,T]\times U_i\), use the images of these same sections under
(6). The equality in (8) is preserved, giving an actual cocycle
with values in the constructible additive coefficient sheaf on
the box. This is a statement about the given central layer; it
does not identify an abstract group quotient with an ordinary
finite sheaf model.

For a finite wall presentation, (8) can be written using finitely
many actual collar matrices \(M_{ij}\). Its relations say that
their appropriate sums lie in \(I_{d'}\) on the joint collars.
Those sums continue to lie in \(I_{d'}\) by (2). Therefore the
extended finite presentation has exactly the same relations.
In a single off-diagonal block the matrices also satisfy \(MN=0\),
so \(1+M\) are actual lattice automorphisms with additive
multiplication. At a general central step the same calculation
holds modulo the next filtration level.

Thus complete entrance coefficient data extend. Data only at
generic wall points, without their packet and joint restrictions,
are insufficient to invoke this statement.

## 4. Product prisms and the relative contraction

Work with a finite piecewise analytic chain presentation whose
coefficients are actual constant matrices on neighborhoods of the
closed panels. On a common face use the restrictions of those
same matrices. Quotient by coefficient chains that belong to
\(I_{d'}\) on their whole panel neighborhoods.

For clarity this is the coefficient complex supplied by a finite
actual wall presentation. It is not an assertion that an arbitrary
constructible sheaf has homotopy-invariant singular homology.
Sheaf classes can be used after a finite local refinement supplies
their actual collar representatives.

Define the forward homotopy
\[
 h_u(r,z)=((1-u)r+uT,z),\qquad 0\le u\le1.
 \tag{9}
\]
Let \(K(C)\) be the pushforward of the product of a decorated panel
with the parameter interval, retaining its constant ambient
coefficient. The coefficient is allowed everywhere by (2).
The same is true for a coefficient in \(I_{d'}\), so \(K\) is
well defined after quotienting by the next layer.

All maps and source domains are compact and piecewise analytic.
After a finite compatible subdivision, the prism identity is
\[
 \partial K(C)+K(\partial C)=C+T(C),
 \tag{10}
\]
where \(T=h_{1*}\) includes the forward coefficient transport.
The maps on a common face agree literally, because both the base
field and the bottom cohomology trivialization are common.
Thus a boundary relation that is zero in the acting layer stays
zero. For example, if the sum of the chosen lifts on a face lies
in \(I_{d'}\), the same sum on its entire prism lies in \(I_{d'}\).
A globally closed lift with coefficients in \(\mathcal H\) is not
required for this assertion about (4).

Critical values of a projected source panel introduce no additional
boundary in (10): this is the boundary identity for proper
pushforward of the parameterized chain. There is also no grazing
shadow. The parameter domain is the full product; it is not cut
by a survival or first-hit condition.

The homotopy fixes \(E_T\) and preserves \(L\). Therefore (10)
is a chain contraction relative to
\[
 E_T\cup L.
 \tag{11}
\]
The entrance is deliberately not part of (11). Including all of
\(\partial D\) and claiming the same contraction would be false.
Prescribed lateral data are retained as boundary data, not set to
zero by this argument.

There is also an absolute acting-layer conclusion with a gain
buffer. Suppose every source panel lies in \(r\le T_0<T\), its
coefficient is in \(I_d\), and
\[
 c(T-T_0)>d'-d.
 \tag{12}
\]
Then \(T(C)\) is zero on a whole exit collar in the acting layer.
For a closed source \(C\), equation (10) becomes
\(\partial K(C)=C\), with any prescribed lateral boundary still
retained. If the source is supported away from \(L\), its product
prism stays away from \(L\) as well.

Condition (12) is a quantitative condition on the box and the
width of the central layer. It is not automatic for a previously
fixed layer in an arbitrarily thin box. One can choose a smaller
layer width when setting up a finite local problem.

## 5. Interior defects with an incoming wall chain

In real dimension four let \(C\) be the complete interior
codimension-two defect chain, and let \(B_{\rm in}\) be its
prescribed incoming wall trace, a two-chain on \(E_0\). Suppose
\[
 \partial(C+i_{0*}B_{\rm in})=0
 \quad\text{relative to }L.
 \tag{13}
\]
All coefficients and the equality are in the actual central
coefficient layer, with the same collar representatives as above.
Set
\[
 W=K(C+i_{0*}B_{\rm in}),\qquad
 B_{\rm out}=T(C+i_{0*}B_{\rm in}).
 \tag{14}
\]
Then
\[
 \partial W=C+i_{0*}B_{\rm in}+B_{\rm out}
 \quad\text{relative to }L.
 \tag{15}
\]
If the interior source stays away from the entrance, \(W\) agrees
on an entrance collar with the product extension of \(B_{\rm in}\).
Thus (14) respects the supplied incoming data rather than replacing
them by a chosen zero condition.

If (12) holds for the whole source in (14), then \(B_{\rm out}=0\)
in the acting layer on a terminal collar. Otherwise (14) determines
the outgoing data that must be supplied to the next box. An
independently prescribed outgoing chain need not equal this one.

## 6. The remaining coefficient distinction

There is no further local coefficient obstruction to (6)--(15)
once the complete entrance data and actual collar realization
are supplied. There can still be an obstruction to replacing an
entrance layer section by one globally constant ambient matrix.
The exact sequence
\[
 0\longrightarrow I_{d'}|_{E_0}
 \longrightarrow I_d|_{E_0}
 \longrightarrow\mathcal A|_{E_0}\longrightarrow0
\]
gives the precise obstruction
\[
 \delta(s)\in H^1(E_0,I_{d'}|_{E_0}).
 \tag{16}
\]
Its vanishing means that \(s\) has a global \(I_d\)-representative.
Contractibility of the entrance does not by itself make (16)
zero, since \(I_{d'}\) need not be locally constant.

A simple local graph example shows the distinction. On a thin
entrance box with coordinates \((x,y,v)\), let
\[
 g(x,y)=2+\operatorname{Re}(((x+iy)^2-1)^2),\qquad
 -2<x<2,\quad |y|,|v|\ll1.
\]
Take a scalar Hom summand with gain \(g\), \(d=3/2\), and
\(d'=9/4\). These gains are realized by the two holomorphic graphs
with primitive difference
\[
 S_a-S_b=w+(z^2-1)^2+2,\qquad
 z=x+iy,\quad w=r+iv,\quad Q=\partial_r.
\]
The covector difference is nowhere zero because its \(dw\)
coefficient is one. After making the entrance thin, \(g>d\)
throughout, so in this scalar coefficient summand \(I_d=k\).
Meanwhile \(I_{d'}\) is the extension by zero from \(\{g>d'\}\).
The closed set \(\{g\le d'\}\) has two components, one near each
of \(x=-1\) and \(x=1\). Consequently the quotient has two
independent constant sections. Only their diagonal pairs come
from a single constant ambient scalar on the connected entrance.
The section taking values \(1\) and \(0\) on the two components
has nonzero (16).

Nevertheless that section extends by (6): increasing \(r\)
increases every gain. This example separates the extension of
complete central-layer data from the stronger demand for a single
global ambient representative.

The packet-data sheaf in
[the normal-sweep note](intercluster_boundary_coefficient_sheaf.md)
is a different, more structured object. Its complete imaginary-value
projection relations reconstruct a unique full Hom coefficient.
If that coefficient also satisfies the required intrinsic gain
condition on the whole entrance, (2) transports it through the
box. The present lemma does not replace that entrance filtration
check by conditions on isolated wall values.

Finally, all these arguments occur in one fixed Hom block and one
actual Milnor trivialization. They do not show that a collection of
such boxes has compatible side data, that block changes preserve a
chosen complex connector, or that arbitrary central defects possess
the bounded positive histories required by the finite-period
argument. Those are separate global compatibility questions.
