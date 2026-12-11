# Completion from inward packets on a transverse circle

September 2, 2026.

The incoming semicircle in
[the finite packet construction](finite_branch_packet_completion.md)
can be replaced by the actual inward crossings on a full
transverse circle. Different ordered block pairs may enter on
different halves of that circle. Their inward cohomology
projections still form a direct-sum decomposition, and a finite
recursion reconstructs the unique total comparison from its
complete inward packet data.

This is a statement about the transverse circle. The final
section states the additional issue for an already prescribed
diagram on the entire three-sphere around the branch point.

## 1. The algebra and the coefficient convention

Use the finite aligned algebra \(N\), group \(G=1+N\), and
constant Milnor spaces \(V_a\) of the preceding note. Its
labels satisfy
\[
 \gamma_{ab}+c_a-c_b=e^{i\theta}A_{ab},\qquad A_{ab}>0,
 \quad
 \Gamma\cap e^{i\theta}\mathbb R=\{0\}.
 \tag{1}
\]
The graph of allowed block maps is acyclic, closed under
composition, and \(N^q=0\), where \(q\) is the number of
critical source clusters. Every coefficient has its specified
endpoint connector. A uniform real-height gap makes all the
resulting polynomial maps ordinary lattice sheaf morphisms.

Primarily keep complex-period labels in \(\Gamma\). For each
ordered block pair there is at most one such aligned label,
so specialization
\[
 e^{\gamma_{ab}}M\longmapsto
       t^{\operatorname{Re}\gamma_{ab}}M
 \tag{2}
\]
is faithful on this finite algebra. One can instead keep
universal abelian path labels. All arguments below then take
place in that labelled algebra before specialization; the
resulting homomorphism \(G\to\operatorname{Aut}(\mathcal F)\)
need not be injective. Two path labels with the same complex
period have the same specialization.

Choose an acyclic numbering of the blocks. The filtration by
block distance will be used for finite recursion. All geometric
projections below preserve each block Hom and its labels,
and hence preserve that filtration.

## 2. A complex transverse disc and the inward sign

Take local holomorphic coordinates centered at \(x_0\).
Choose a complex line \(L\subset T_{x_0}X\) distinct from
the finitely many tangent lines of the branch curve and from
the kernels of all allowed central covector differences
\(\xi_a-\xi_b\). A sufficiently small holomorphic line disc
then meets the branch curve only at \(x_0\).

For \(v\in L\setminus\{0\}\), consider the positively oriented
circle
\[
 x(u)=x_0+\epsilon e^{iu}v,\qquad u\in\mathbb R/2\pi\mathbb Z.
 \tag{3}
\]
Its critical endpoints are unramified and their relative
critical points are Morse. Track a source-target pair and
write
\[
 Z_{\alpha\beta}(x)=
 \gamma_{ab}
   +H_a(y_{a,\alpha}(x))-H_b(y_{b,\beta}(x)),
 \qquad
 \eta(Z)=\operatorname{Im}(e^{-i\theta}Z).
\]
Since \(dH_a=\lambda_Y\), differentiation along (3) gives the
exact identity
\[
 \frac{d}{du}\eta(Z_{\alpha\beta}(x(u)))
 =
 \operatorname{Re}\!\left(
 e^{-i\theta}
 [\xi_{a,\alpha}(x)-\xi_{b,\beta}(x)](x-x_0)
 \right).
 \tag{4}
\]
Here \(x'(u)=i(x-x_0)\) is essential. Denote the right side
by \(r_{\alpha\beta}(x)\).

At an alignment crossing, call the root inward if
\(r_{\alpha\beta}<0\) and outward if \(r_{\alpha\beta}>0\).
Thus an inward crossing is exactly a decreasing crossing
of imaginary action through zero; it adds that root to
the negative-imaginary subspace. In the Euclidean metric
of these coordinates, the same sign tests the radial
component of the increasing-real-action gradient against
the enclosing sphere.

For an allowed ordered cluster pair put
\[
 d_{ab}=e^{-i\theta}(\xi_a-\xi_b)(v)\ne0.
\]
The uniform primitive and derivative estimates in the
semicircle proof give, over every tracked critical pair,
\[
 \epsilon^{-1}\eta(Z_{\alpha\beta}(x(u)))
      =\operatorname{Im}(d_{ab}e^{iu})+o(1)
       \quad\text{in }C^1.
 \tag{5}
\]
For small \(\epsilon\), every critical pair therefore has
one inward and one outward crossing. All inward crossings
for the same ordered block pair lie in one small arc, and
all outward crossings lie in the opposite small arc.
Their radial signs are uniformly strict. The two arcs
may depend on the ordered block pair.

Group simultaneous crossings into the finitely many
packets \(p\). Use whole relative-cohomology summands at
a repeated imaginary value, including when an internal
Picard--Lefschetz change occurs there.

## 3. The inward and outward groups of one packet

Let \(N_p\) be the full packet algebra in the preceding
construction. It consists of the block maps between
critical-value summands aligned in that packet, with
their actual coefficient transports.

Split it using the radial sign:
\[
 N_p=N_p^{\mathrm{in}}\oplus N_p^{\mathrm{out}},
 \qquad
 G_p^{\mathrm{in}}=1+N_p^{\mathrm{in}},\quad
 G_p^{\mathrm{out}}=1+N_p^{\mathrm{out}}.
 \tag{6}
\]
For small \(\epsilon\), the sign is the same for all the
critical pairs of one ordered cluster pair inside that
packet, by (5). These are therefore intrinsic subspaces
of the whole block Hom, independent of an internal
thimble basis.

Both are subalgebras. A nonzero composition uses the
same intermediate value summand, and its radial
derivative is the sum of the two radial derivatives.
Two negative signs, or two positive signs, remain of
that sign. The corresponding outer value pair is in
the same alignment packet. Different imaginary packets
at the same circle parameter have zero mixed products.

Finite block-distance recursion consequently gives
a unique factorization, in the stated order,
\[
 G_p^{\mathrm{in}}\times G_p^{\mathrm{out}}
       \xrightarrow{\sim}G_p.
 \tag{7}
\]
This order is our convention for specifying incoming
data at a mixed packet. Prescribing an unordered list
of noncommuting root coefficients is not a prescription
of the full incoming factor in (7).

## 4. The inward projections partition the entire algebra

Let \(\Pi_{ab}(u)\) be the intrinsic negative-imaginary
projector on the \((a,b)\) block Hom, built from relative
cohomology value cuts. It is a map on the fixed bottom
cohomology spaces, not on a chosen list of sheet vectors.

For this one ordered pair, start just before its
inward arc. Its projector is then zero. While crossing
that arc it increases, in the sense
\[
 \Pi_{\mathrm{old}}\Pi_{\mathrm{new}}
 =\Pi_{\mathrm{new}}\Pi_{\mathrm{old}}
 =\Pi_{\mathrm{old}},
 \tag{8}
\]
and after the arc it is the identity. To verify (8),
use common regular cuts around the colliding source
and target value packets. The changing piece is their
whole Hom, previously outside the negative summand and
subsequently inside it. All other pieces are unchanged.
This uses the actual relative restriction decompositions.

It follows that the successive inward jump projections
for \((a,b)\) are mutually orthogonal and sum to the
identity on that block Hom. The statement is unchanged
by internal ramification comparisons, which preserve
the full value-cut projectors.

Different ordered pairs may start their inward arcs
at different points. The argument is blockwise, so no
single incoming semicircle is required. Denote the
global inward jump at packet \(p\) by \(D_p^{\mathrm{in}}\).
We obtain
\[
 \boxed{\quad
 N=\bigoplus_p N_p^{\mathrm{in}},\qquad
 D_p^{\mathrm{in}}D_{p'}^{\mathrm{in}}=0\ (p\ne p'),
 \qquad \sum_pD_p^{\mathrm{in}}=1.
 \quad}
 \tag{9}
\]
All these projections preserve individual matrix
blocks and action labels.

## 5. The map from a total comparison to its incoming factors

For \(U\in G\), use the canonical chamber factorization
\[
 U=L_C(U)P_C(U)
\]
into negative- and positive-imaginary subgroups.
Across packet \(p\), from \(C^-\) to \(C^+\) in the circle
orientation, let
\[
 W_p(U)=L_{C^-}(U)^{-1}L_{C^+}(U)\in G_p.
 \tag{10}
\]
These are column-frame transitions. Factor them as in (7):
\[
 W_p(U)=I_p(U)\,O_p(U).
 \tag{11}
\]
Define
\[
 \Phi:G\longrightarrow\prod_p G_p^{\mathrm{in}},
       \qquad U\longmapsto(I_p(U))_p.
 \tag{12}
\]

**Proposition.** The map (12) is a polynomial bijection.
Thus arbitrary complete incoming packet factors on
this transverse circle determine one total \(U\), all
outgoing factors, and a consistent local chamber response.

Here is the finite inverse algorithm. At the linear
level, (10) is the jump of the negative-imaginary
projection. Its inward part is
\[
 \operatorname{gr}(\Phi_p)(u)=D_p^{\mathrm{in}}u.
 \tag{13}
\]
More precisely, at a fixed block distance \(d\), the
unknown distance-\(d\) entries of \(U\) enter (12)
through (13); every nonlinear term is a product of
entries of strictly smaller block distance. The
chamber and packet factorizations are polynomial
recursions with this same property.

Suppose \(U\) has been reconstructed through distance
\(d-1\). Compute its current incoming factors, compare
them with the prescribed ones, and take the
distance-\(d\) part of each normalized error. It lies
in \(\operatorname{gr}_dN_p^{\mathrm{in}}\).
By (9), the sum of those errors is the unique correction
to the distance-\(d\) entry of \(U\). Add that correction
and continue. After at most \(q-1\) steps the incoming
factors agree exactly. The same recursion proves
uniqueness.

This proof uses (9), not an assumption that all
incoming packets occur in one half-circle. Acyclic
numbering is only a way to run the algorithm; its
unique result is independent of that choice.

All operations occur in the finite labelled algebra.
Their specializations are ordinary lattice sheaf maps.
Actual stable generating-family comparisons conjugate
the projections, the factors, and this inverse
algorithm, so the response respects the corresponding
ramification and Picard--Lefschetz comparisons.

## 6. Loop relations and the limit of the boundary conclusion

The outgoing data are the factors \(O_p(U)\) in (11).
For the complete circle, as for every loop in the
local chamber arrangement, the products of the full
transports (10) are the identity:
\[
 \prod_{\text{circle, in order}}W_p(U)=1.
 \tag{14}
\]
The fixed bottom cohomology spaces extend over \(U\),
so returning to the same chamber returns to the same
\(L_C(U)\), even when individual critical sheets have
permuted. Equation (14) follows by telescoping.
It is a consequence of the constructed response,
not a compatibility assumption on the incoming tuple.

For a pre-existing incoming diagram on the full
three-sphere \(\partial U\simeq S^3\), this theorem
proves matching of its restriction to the chosen
transverse circle. It does not yet prove matching
on the entire three-sphere. One still needs a
boundary propagation statement establishing that
the circle's sampled packet transports determine
every prescribed inward face and its comparisons.

In particular, the proof does not show that every
connected inward face is met by the circle, that
different intersections with a face are related
by the required cohomology transport, or that
the comparisons around the link of the branch
curve are determined by this one-dimensional
sample. The circle itself avoids that branch
link. Extra packet data or holonomy on unsampled
parts of the boundary cannot be discarded.

If each prescribed connected face is met and
its given transport is locally constant in the
same actual cohomology frames, agreement at a
sampled point extends along that face. Those
coverage and transport hypotheses have not been
proved here for a general singular branch curve.
Thus (12) resolves the complete circular
incoming problem and supplies a local response,
while full \(S^3\)-boundary matching remains a
separate geometric step.
