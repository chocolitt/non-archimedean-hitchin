# Finite packet completion at a branch point

September 2, 2026.

The positive-action separation and two-block Hom theorems supply the
geometric hypotheses for finite noncommutative factorization. There
is also a useful initial-data statement: complete transports on a
small incoming semicircle determine a consistent local response.
This does not assert that arbitrary prescriptions on several faces
are compatible, or construct the incoming transports globally.

## 1. The actual finite algebra of positive sheaf maps

Fix \(x_0\) and its finitely many critical source clusters \(a\).
Let \(V_a\) be their constant lower-collar Milnor cohomology spaces
on a small ball \(U\), and \(c_a\) the calibrated central primitive
values. Let \(\Gamma\) be the group of complex periods, including
the geometric circle period, and choose
\[
 \cos\theta>0,\qquad
 \Gamma\cap e^{i\theta}\mathbb R=\{0\}.
 \tag{1}
\]
Start with finitely many supplied labelled block maps. Their
central actions are assumed to be
\[
 \gamma_{ab}+c_a-c_b=e^{i\theta}A_{ab},\qquad A_{ab}>0.
 \tag{2}
\]
Every coefficient has an actual endpoint connector. The maps are
homogeneous over \(k=\mathbf F_2\); an ordinary group-ring matrix is
first separated into its labelled terms.

The directed graph of these maps has no cycle: summing (2) along
one would give a nonzero period on the forbidden ray. Close the
graph and its labels under directed composition. There are only
finitely many paths, all of length less than the number \(q\) of
clusters. For each reachable \(b\to a\), include the entire
\(\operatorname{Hom}_k(V_b,V_a)\) with each resulting path label.
This gives a finite-dimensional nonunital algebra \(N\), with
\[
 N^q=0.
 \tag{3}
\]
Products are ordinary composition with concatenation of the
specified endpoint paths.

One may retain universal abelian path labels. Distinct labels with
the same complex period are then kept separately and added when
the same monomial occurs. Their finite path closure still gives
(3). There is no inversion of a zero-real-action expression.

For every ordered cluster pair, all labels in this closure have
the same complex period: their difference lies in
\(\Gamma\cap e^{i\theta}\mathbb R\). On each connected component of
the underlying graph there are consequently period potentials
\(q_a\in\Gamma\) with
\[
 \gamma_{ab}=q_a-q_b.
 \tag{4}
\]
Indeed the signed sum on any undirected cycle is a period on
the same line, hence zero. Equation (4) concerns complex periods;
it does not identify distinct universal path labels of period zero.

[Branch separation](positive_action_branch_separation.md) gives,
after one common shrinking, a uniform strict height gap for all
the finitely many terms in \(N\), including their composites.
[The full two-block Hom theorem](two_block_positive_action_continuation.md)
therefore realizes every element of \(N\) as an ordinary sheaf map
between the local lattice models after specialization. Thus
\[
 G=1+N
 \tag{5}
\]
has a homomorphism to the group of actual local lattice
automorphisms. Inverses are finite polynomials. This verifies
the geometric preservation condition that was previously an
assumption in the matrix factorization statements.

For the primary complex-period-labelled version this
homomorphism is injective: there is only one aligned
\(\gamma_{ab}\in\Gamma\) for each ordered block pair, and
\(e^{\gamma_{ab}}M\) maps to
\(t^{\operatorname{Re}\gamma_{ab}}M\), without losing its
\(k\)-matrix coefficient. This assertion is particular to this
finite aligned algebra; it is not true for an arbitrary
\(\Gamma\)-labelled Novikov algebra.

With universal path labels the homomorphism need not be
injective. If distinct labels \(\alpha,\beta\) have the same
complex period and both occur for one block pair, then
\((T^\alpha+T^\beta)M\) is a nonzero labelled element which
specializes to zero over \(k=\mathbf F_2\). The corresponding
element of \(G\) acts as the identity on the ordinary lattice.
Universal-labelled inputs and conclusions retain their labels
before specialization; uniqueness of those labelled inputs
cannot be inferred from the ordinary \(B\)-maps alone.

## 2. Intrinsic chamber factorization

Write \(\eta(z)=\operatorname{Im}(e^{-i\theta}z)\), and shift each
block's critical values by \(q_a\). At a parameter away from the
finitely many external alignment walls, use their actual
relative-cohomology cuts to split
\[
 N=N_-^C\oplus N_+^C
 \tag{6}
\]
according to the sign of the difference of the shifted imaginary
critical values. Within a block, coincident imaginary values can
remain in one packet. No individual thimble basis is needed.

Both summands are subalgebras. To check this geometrically,
refine the value cuts simultaneously in every block. Composition
through an intermediate block vanishes unless its two relative
projections match. In the nonzero case the two imaginary
differences add, so a common sign is preserved. This is exactly
the product-bin construction of the two-block theorem.

Choose an acyclic numbering of the blocks. The block-distance
filtration is preserved by the projections in (6). The finite
recursion of
[the factorization note](finite_block_stokes_factorization.md)
therefore gives a unique polynomial factorization
\[
 U=L_C P_C,\qquad
 L_C\in1+N_-^C,\quad P_C\in1+N_+^C
 \tag{7}
\]
for each supplied \(U\in G\).

Use column frames \(e_C=eL_C\). Their transition is
\[
 T_{CD}=L_C^{-1}L_D.
 \tag{8}
\]
At a simple wall it is one root shear. At a simultaneous
alignment packet it belongs to the group of all the roots in
that packet. One way to verify the latter statement is to choose
a temporary basis inside each whole packet. The orders on its
two sides differ only within a consecutive group of imaginary
values. Resolve that change by adjacent swaps; their ratios lie
in the packet algebra, which is closed under composition.
Outside comparisons are unchanged.

All factors in (7)--(8) specialize to ordinary sheaf
automorphisms, by §1.
Loop products are strictly the identity, since (8) telescopes.
For maps acting on section coordinates one uses \(T_{CD}^{-1}\);
equivalently take the left gauges \(g_C=L_C^{-1}\).
The order in (8) matters in the noncommutative case.

Actual stable coordinate and Thom comparisons conjugate the
entire algebra and its projections, by the two-block theorem.
Uniqueness in (7) then conjugates both factors. In particular
internal ramification and Picard--Lefschetz changes preserve
positivity and (7): the gap holds for every pair of sheets in
the two whole blocks. Numerical entries must be transported
with their cohomology frames.

## 3. A complete incoming semicircle and its packet groups

Here \(X\) is a complex surface. A generic real two-plane through
\(x_0\) is transverse to every complex tangent line of the branch
curve. A sufficiently small real disc in it meets the branch
curve only at \(x_0\). Choose this plane also so that the real
linear forms
\[
 \ell_{ab}(v)=
 \eta\bigl((\xi_a-\xi_b)(v)\bigr)
 \tag{9}
\]
are nonzero on it for every allowed pair, where
\(\xi_a\ne\xi_b\) are the central cotangent vectors. Embeddedness
of \(Y\subset T^*X\) is used here.

Choose vectors \(v,w\) spanning the plane, with
\(\ell_{ab}(v)\ne0\), and take the small semicircle
\[
 x_\epsilon(u)=x_0+\epsilon(v\cos u+w\sin u),
       \qquad 0\le u\le\pi.
 \tag{10}
\]
All critical endpoints can be tracked without ramification on
this arc. Their generating-family critical points are Morse,
although their imaginary critical values can coincide.

Every tracked allowed pair crosses its alignment wall exactly
once when \(\epsilon\) is sufficiently small. Here is the
estimate that controls this assertion even near ramification.
For a lifted critical endpoint \(y_{a,\alpha}(x)\),
\[
 dH_a(y_{a,\alpha}(x))
       =\xi_{a,\alpha}(x)\,dx,\qquad
 \xi_{a,\alpha}(x)\longrightarrow\xi_a
 \tag{11}
\]
uniformly over the finite cluster. Radial integration on the
punctured transverse disc gives
\[
 H_a(y_{a,\alpha}(x))=c_a+\xi_a(x-x_0)+o(|x-x_0|).
 \tag{12}
\]
Along (10), (11) also controls the derivative of the error:
after division by \(\epsilon\), the imaginary action is
\(C^1\)-close to
\[
 \ell_{ab}(v\cos u+w\sin u).
 \tag{13}
\]
This nonzero sinusoid has exactly one simple zero in
\((0,\pi)\). There are finitely many pairs, so one common
choice of \(\epsilon\) suffices. All pairs in the same two
clusters cross in the same direction.

Group simultaneous crossings into packets, indexed in the
order \(1,\ldots,m\) along the arc. Each packet is treated with
the whole relative-cohomology summands having that imaginary
value. Internal alignments need not be artificially separated.
Let \(D_i\) be the sum of the corresponding jump projections
on \(N\), and put
\[
 N_i=\operatorname{im}D_i,\qquad G_i=1+N_i.
 \tag{14}
\]

For a fixed ordered block pair, its negative projector changes
monotonically from zero to the identity, or conversely: all its
critical pairs cross exactly once in the same direction.
At a crossing the changing piece is the entire Hom between the
two colliding value packets. It is orthogonal to the unchanged
pieces by the actual relative restriction decompositions.
Thus its successive jump projections are mutually orthogonal
and sum to the identity. Block by block this proves
\[
 N=\bigoplus_{i=1}^m N_i.
 \tag{15}
\]

Each \(N_i\) is a subalgebra. A nonzero composition of two maps
in its packet has the same intermediate imaginary value, so
the two outer endpoints also belong to that packet. Different
imaginary-value packets crossing at the same arc parameter have
zero mixed compositions. The labels are closed under the same
path composition. All projections in (15) preserve the
block-distance filtration.

It follows by the same finite recursion that multiplication is
a polynomial bijection
\[
 G_1\times\cdots\times G_m\xrightarrow{\sim}G.
 \tag{16}
\]
For clarity, this does not require all packet spaces to be
coordinate root spaces in one fixed thimble basis. At a given
block distance the product's remaining entry is the sum of the
unknown entries in its factors; all nonlinear terms use smaller
block distances and are already known. Apply the direct-sum
projections \(D_i\) to that remaining entry. This determines
the factors uniquely, and their entries stay in \(N_i\) because
the projections preserve blocks.
This assertion remains valid when the individual packet lines
have undergone internal Picard--Lefschetz changes: (14)--(15)
were constructed from relative-cohomology projections in the
fixed bottom spaces, not from permanently chosen sheet vectors.

## 4. Completion from incoming data, without assuming a total map

**Proposition.** Specify a full packet transport \(g_i\in G_i\)
at each crossing of the incoming semicircle (10), in the
column-frame convention. These data determine a unique total
map for the normalization (7), and hence determine consistent
outgoing transports on all other local chambers. The resulting
ordinary sheaf maps reproduce every prescribed \(g_i\).

The word "full" matters at a simultaneous packet: its transport
is an element of \(G_i\), not an unordered list of noncommuting
scalar coefficients.

Here is the explicit construction. Form the known product
\[
 T=g_1g_2\cdots g_m.
 \tag{17}
\]
Let \(A=1+N_-^{C_0}\) and \(B=1+N_+^{C_0}\) at the initial
endpoint. At the final endpoint these two groups are exchanged.
Indeed (13) changes sign between \(u=0,\pi\), and there are
no roots inside a single original critical cluster.

Factor the given \(T\) in both orders:
\[
 T=ab=b'a',\qquad a,a'\in A,\quad b,b'\in B.
 \tag{18}
\]
Define
\[
 \boxed{\ U=a^{-1}b'=b(a')^{-1}.\ }
 \tag{19}
\]
Both factorizations and (19) use only finite polynomial
operations. The initial negative factor of \(U\) is \(a^{-1}\);
its final negative factor is \(b\). Their ratio is therefore
\[
 L_{C_0}^{-1}L_{C_m}=ab=T.
 \tag{20}
\]
Now construct all chamber factors (7). Along the incoming arc
their successive ratios lie in \(G_1,\ldots,G_m\), by §2, and
have product \(T\). Uniqueness in (16) identifies every one of
these ratios with the specified \(g_i\), not merely their product.

Regrouping a packet or refining it into consecutive factors
with the same prescribed product changes neither (17) nor
(19), and hence changes none of the final chamber maps.
The construction is therefore natural under those actual
refinements and under the stable comparisons of §2.
It does not assume that an arbitrary change of incoming path
leaves its supplied product unchanged.

Equation (8) supplies the outgoing coefficients and all strict
joint relations, including noncommuting interactions of three
or more clusters. The number of possible labels, paths, and
alignment loci in this calculation is finite, and nilpotence
(3) bounds every expression. Ordinary sheaf maps are obtained
before any formal completion.

The claim concerns this complete half-link presentation of the
incoming data. If incoming regular faces are connected and
their given transports are locally constant in the same
relative-cohomology frames, matching at the sampled crossing
matches their continuation along that face. Additional
prescriptions on other faces must be checked against the
constructed response.

## 5. What arbitrary wall coefficients do not supply

At a simple Morse crossing, the actual relative projections and
the specified endpoint transport embed its one-dimensional
microlocal Hom into the full block Hom. Thus a genuine scalar
wall coefficient gives a supplied block map there. At a
multiple packet the corresponding whole packet Hom is needed.
The strict height gap then extends these maps through the
branch point.

If several wall coefficients are asserted to be projections of
one block map, they must obey its linear cohomology relations.
For example, with a graph source and an Airy target, write the
ambient vector as \(Ae_1+Be_2\). The three coefficient
functionals \(\ell_1,\ell_2,\ell_1+\ell_2\) give
\[
 c_1=A,\qquad c_2=B,\qquad c_3=A+B.
 \tag{21}
\]
Prescribing \((c_1,c_2,c_3)=(1,0,0)\) cannot define one such
map, although each scalar separately has positive action.
In general this is a finite linear system in the actual
\(\operatorname{Hom}_k(V_b,V_a)\). Positivity does not remove it.

There is also a noncommutative compatibility condition on
fully prescribed boundary transports. For three ordered
clusters take
\[
 P:V_2\to V_1,\qquad Q:V_3\to V_2.
\]
Their positive labelled sheaf maps satisfy
\[
 (1+P)(1+Q)
   =(1+Q)(1+PQ)(1+P).
 \tag{22}
\]
The label and action of \(PQ\) are the concatenation and sum
of the given ones. If \(PQ\ne0\), prescribing both routes
around a square as \((1+P)(1+Q)\) and \((1+Q)(1+P)\),
with no free outgoing correction, is inconsistent.
This example remains at a branch point: take the middle
block to be Airy, \(V_2=k^2\), and
\[
 V_1=V_3=k,\qquad P=(1,0),\qquad Q=(1,0)^{\mathsf T}.
\]
Then \(PQ=1\). These are actual local sheaf maps by the
uniform gap, so the obstruction is not a failure of their
individual ramification continuations.

The half-link construction handles this correctly: it regards
the outgoing \(PQ\)-factor as unknown and forces it by
factorization. If a nonidentity loop product has already been
fully prescribed, changing chamber gauges only conjugates
that holonomy and cannot make it the identity.

Thus complete normal-form incoming data admit a finite,
coherent local response through arbitrary branch singularities.
Arbitrary additional wall prescriptions require the linear
Milnor comparisons and the noncommutative boundary relations;
neither is silently assumed by the construction.
