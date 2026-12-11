# Simultaneous equivariant and finite-boundary lifts for double line galleries

5 September 2026.

For a rank-two ambient space and at most four crossings, one can
simultaneously lift the exact cyclic-cut equivariance and impose
finite transverse microlocal monodromy. The construction preserves
all relations of the original finite matrix image and can be made
over the unramified Witt ring itself.

**Complete line-packet extension.** The
[even-cut theorem](even_cut_double_gallery_exact_boundary_lifts.md)
now treats all remaining cut subgroups, including wild order.
Combined with the cases below, every double line gallery with actual
cyclic-cut equivariance has an exact lift with finite transverse
monodromy after allowing total ramification. The unramified and
prescribed-target refinements in this note remain stronger in their
stated cases.

This refines
[cyclic_cut_actions_and_two_packet_equivariant_lifts.md](cyclic_cut_actions_and_two_packet_equivariant_lifts.md),
whose general two-packet result left the transverse boundary
monodromy uncontrolled. The present result concerns two
one-dimensional packets. Sections 1--4 give the unramified result
for \(N=2,3,4\). Section 5 adds every odd crossing number,
every even crossing number with an odd cut in the actual
equivariance, all alternating galleries, and trivial cut
equivariance. The odd-\(N\) and odd-cut extensions may
require ramification.

## 1. Statement and boundary conventions

Let \(k\) be a finite field, \(V=k^2\), and let
\[
                 \mathcal L=(L_0,\ldots,L_{N-1}),\qquad
                         L_i\oplus L_{i+1}=V
 \tag{1}
\]
be a closed line gallery of \(\sigma_1^N\), with indices modulo
\(N\). Suppose a group \(\Gamma\) has actual equivariance data
\[
 \rho:\Gamma\longrightarrow\operatorname{GL}_2(k),\qquad
 c:\Gamma\longrightarrow\mathbb Z/N,\qquad
                         \rho(\gamma)L_i=L_{i+c(\gamma)}.
 \tag{2}
\]
Write \(R=\rho(\Gamma)\), a finite group of matrices.

Raw transverse transport is the literal inclusion/projection
transport on successive associated-graded lines. For odd \(N\)
its one boundary component has monodromy \(-1\). For even
\(N\), its two components have monodromies \(T,T^{-1}\).
These are the exact conventions and formulas of
[rank_two_gallery_fixed_boundary_monodromy.md](rank_two_gallery_fixed_boundary_monodromy.md).

**Theorem.** For \(N=2,3,4\), there are a gallery
\(\widehat{\mathcal L}\) of free complementary lines in
\(W(k)^2\) and a representation
\[
                    \widehat\rho:R\longrightarrow
                                           \operatorname{GL}_2(W(k))
 \tag{3}
\]
with the following properties.

1. Every line and every matrix reduce to the exact data (1)--(2).
2. Equation (2) holds for the lifted data with the original
   cut map \(c\).
3. All original finite-image group relations are preserved;
   in particular all matrices in (3) have finite order.
4. For \(N=2,4\), the raw transverse units are exactly
   \([T],[T]^{-1}\). For \(N=3\), the raw unit is \(-1\).

Here \([a]\) denotes the Teichmüller lift of a nonzero element
of \(k\). Thus all transverse units have finite order.

In the normalization-extending half-form convention, the
transverse normalized local system is precisely its Teichmüller
lift in every case. For even \(N\), the two normalization
components are unramified, so the normalization sign is \(+1\).
For \(N=3\), the one component has degree two and the sign is
\(-1\); its normalized unit is \(1\) before and after lifting.
This last interpretation uses the specified convention in
[puiseux_normalization_half_form_monodromy_sign.md](puiseux_normalization_half_form_monodromy_sign.md),
not an assertion of a canonical global half-form choice.

## 2. Alternating galleries

If the gallery has only two distinct lines, it alternates between
them; \(N\) is even. Choose a basis identifying those lines with
the coordinate axes. Every matrix in \(R\) is monomial: it is
diagonal or antidiagonal according to whether it preserves or
exchanges the two lines.

Lift its nonzero entries by Teichmüller lifting and retain its
zero entries. Multiplication of monomial matrices uses only
multiplication of their nonzero entries, with no addition.
Consequently this is a group homomorphism
\[
             R\longrightarrow\operatorname{GL}_2(W(k))
 \tag{4}
\]
and preserves every finite-group relation. Lift the two lines
by the coordinate axes and repeat them at their original
occurrences. The equivariance is exact, and every two crossings
have transverse monodromy one.

This handles every \(N=2\) gallery and every alternating
\(N=4\) gallery, in all characteristics. It does not require
the Schur condition.

## 3. Three crossings

A closed three-crossing line gallery has three distinct lines.
An endomorphism preserving them is scalar, so the gallery is
Schur. If the cut image is trivial, all holonomy matrices
are scalar and lift by Teichmüller lifting; the lines may
be lifted arbitrarily.

Otherwise the cut image is \(C_3\). Its projective action
is faithful: a scalar cannot cyclically move three distinct
lines. The group \(R\) is therefore a central extension of
\(C_3\) by its scalar subgroup. It is abelian.

When \(p\ne3\), the order of \(R\) is prime to \(p\).
The representation lifts over \(W(k)\) by decomposing the
commutative semisimple algebra \(k[R]\) into its character
fields, lifting their characters by Teichmüller lifting,
and restricting the corresponding unramified coefficient
extensions back to \(W(k)\). Every scalar element remains
its original Teichmüller scalar. This is the tame part
of the representation-lifting lemma in the cut-action note;
no ramified extension is needed.

When \(p=3\), the \(3\)-Sylow subgroup of \(R\) is \(C_3\),
since the scalar subgroup has order prime to three.
Its generator acts as a nontrivial unipotent Jordan block.
Every commuting element of order prime to three is scalar:
the centralizer of a nontrivial \(2\)-by-\(2\) unipotent
matrix consists of \(aI+bJ\), where \(J^2=0\), and its
prime-to-three torsion has \(b=0\).

Lift the tame scalar character by Teichmüller lifting.
For the \(C_3\)-generator use the companion matrix of
\[
                                 X^2+X+1.
 \tag{5}
\]
It has order three over \(W(k)\), and its reduction is
a single nontrivial unipotent Jordan block in characteristic
three. Lift a residual change of basis to obtain the exact
original action. The commuting scalar and \(C_3\) actions
define a representation of the exact finite group \(R\).

In either case, choose \(\gamma_0\) whose cut is \(1\),
and put \(g=\widehat\rho(\rho(\gamma_0))\).
Its cube is scalar, because this relation holds in \(R\)
and scalars have been preserved. Lift \(L_0\) arbitrarily
and define the other two lifted lines by \(gL_0,g^2L_0\).
They close and remain pairwise complementary after reduction.
All the other equivariance relations follow because two
elements with the same cut differ by a scalar matrix.

The transverse raw monodromy of every three-crossing
gallery is exactly \(-1\) over every coefficient ring.
There is therefore no additional transverse constraint
to impose.

## 4. Four crossings: the explicit parameter

Suppose now that \(N=4\) and at least three distinct lines
occur. Choose a basis such that
\[
 \begin{split}
 L_0&=k(1,0),\qquad L_1=k(0,1),\\
 L_2&=k(1,p),\qquad L_3=k(q,1),
                  \qquad T=1-pq\in k^\times.
 \end{split}
 \tag{6}
\]
At least one of \(p,q\) is nonzero, since the gallery
is not alternating. Its common endomorphism algebra
is \(k\).

The transverse units are \(T,T^{-1}\). A one-crossing
cut sends \(T\) to \(T^{-1}\). The matrix
\[
                         G=\begin{pmatrix}-1&q\\-p&1\end{pmatrix}
 \tag{7}
\]
effects a two-crossing cut and satisfies
\[
                                    G^2=TI.
 \tag{8}
\]

There is an explicit lift of (6) with
\[
                             1-\widehat p\,\widehat q=[T].
 \tag{9}
\]
If \(p\ne0\), take
\[
                       \widehat p=[p],\qquad
                       \widehat q=\frac{1-[T]}{[p]}.
 \tag{10}
\]
If \(p=0\), then \(q\ne0\), and use the analogous
formula with \(p,q\) interchanged. These formulas reduce
to the exact original \(p,q\), and every complement
determinant remains a unit.

There are just three possibilities for
\(C=\operatorname{im}c\subset C_4\).

### Trivial cut image

All matrices in \(R\) preserve three distinct lines and
are scalar. Lift them by Teichmüller lifting and use
(9)--(10). This proves the theorem in this case.

### Two-element cut image

Choose \(\gamma_0\) with cut \(2\), and write
\[
                           \rho(\gamma_0)=\alpha G,
                                  \qquad\alpha\in k^\times.
 \tag{11}
\]
Such an \(\alpha\) exists because both matrices implement
the same shift and their ratio preserves at least three
distinct lines.

A scalar cannot implement this shift in a nonalternating
gallery. Thus \(R/Z=C_2\), where \(Z\) is the full scalar
subgroup of \(R\). Every element of \(R\) has a unique
form \(z\) or \(z\rho(\gamma_0)\), with \(z\in Z\),
and the only additional multiplication relation is
\[
                         \rho(\gamma_0)^2=z_0I,
                             \qquad z_0=\alpha^2T\in Z.
 \tag{12}
\]

Choose (9), form \(\widehat G\) by (7), and define
\[
       zI\longmapsto[z]I,\qquad
       \rho(\gamma_0)\longmapsto[\alpha]\widehat G.
 \tag{13}
\]
Then
\[
                    ([\alpha]\widehat G)^2
                          =[\alpha]^2[T]I=[z_0]I.
 \tag{14}
\]
Scalars commute and all their multiplicative relations
lift. Equations (12)--(14) therefore give a representation
of the exact group \(R\), not merely a lift of one of
its generators. The matrix \(\widehat G\) implements
the cut on the lifted gallery by the same calculation
as (7). Its transverse units are exactly those in (9).
No division by two has been used, so this works also
in characteristic two.

### Four-element cut image

A four-cycle of the index occurrences preserves their
equality pattern. A nonalternating gallery invariant
under such a cycle must have four distinct lines.
In particular \(p,q\ne0\) and \(T\ne1\).

Since the one-crossing cut sends \(T\) to \(T^{-1}\),
equivariance implies
\[
                               T^2=1,\qquad T\ne1.
 \tag{15}
\]
Therefore \(T=-1\), and necessarily \(\operatorname{char}k\ne2\).
The projective image of \(R\) has order four, so \(R\)
is abelian of order prime to \(p\): its remaining scalar
subgroup has order dividing \(|k|-1\).

Lift this tame representation over \(W(k)\), preserving
the scalar subgroup, as in Section 3. Choose an element
with cut \(1\), lift \(L_0\), and propagate it through its
four-element orbit. Its fourth power is scalar, ensuring
closure and full equivariance. All four lines remain
distinct after reduction.

Let \(\widehat T\) be the transverse parameter of this
lifted gallery. Exact one-crossing equivariance gives
\(\widehat T^2=1\). The ring \(W(k)\) is a domain, and
\(\widehat T\) reduces to \(-1\ne1\). It follows that
\[
                            \widehat T=-1=[T].
 \tag{16}
\]
Thus the transverse condition follows automatically from
equivariance in this last case.

The three cut cases, together with Section 2, exhaust all
four-crossing galleries and prove the theorem.

## 5. Automatic finite-boundary extensions

**Proposition.** For a rank-two line gallery with actual
equivariance (2), the exact gallery and the exact finite matrix
image admit a simultaneous equivariant lift with finite
transverse monodromy in each of the following additional cases:

1. \(N\) is odd;
2. \(N\) is even and \(\operatorname{im}c\) contains an odd shift;
3. the gallery alternates between two lines;
4. the cut image is trivial.

In the first two cases a finite totally ramified extension of
\(W(k)\) is allowed. In the last two, \(W(k)\) itself
suffices.

**Proof.** A closed odd gallery cannot alternate between only
two lines. It therefore has at least three distinct lines and
is Schur. Apply the exact equivariant lifting theorem in
[Section 7 of the cut-action note](cyclic_cut_actions_and_two_packet_equivariant_lifts.md#7-exact-equivariant-lifting-of-the-two-packet-gallery).
For every odd line gallery, over every coefficient ring, the
single raw boundary unit is \(-1\): the two graded lines
are exchanged after one passage around the gallery, and the
inclusion/projection factors telescope over the second passage.
The normalized boundary unit is \(+1\). Thus the exact
equivariant lift already has the required finite transverse
monodromy, with no further deformation.

For even \(N\), an odd shift exchanges the two boundary
components. Their raw units are \(T,T^{-1}\), and raw
transport is natural under every ambient linear isomorphism.
Consequently odd-cut equivariance implies \(T=T^{-1}\).
If the gallery is nonalternating it is Schur, so apply the
same equivariant lifting theorem. The lifted odd-cut relation
gives
\[
                              \widehat T^2=1.
\tag{17}
\]
Thus \(\widehat T\) has finite order. When \(p\ne2\),
this also implies \(\widehat T=[T]\). When \(p=2\),
both \(+1\) and \(-1\) reduce to \(1\); the argument
gives finite order but does not prescribe which lift occurs.
The normalized sign is \(+1\) on the two unramified
components, so this distinction is not removed by that
normalization.

Finally, Section 2 works for an alternating gallery of any
even length. Its monomial matrix group lifts by entrywise
Teichmüller lifting, its two lines lift to the coordinate
axes, and \(T=1\) before and after lifting. This also
handles the alternating case in item 2.

For item 4, the nonalternating case has scalar holonomy,
which lifts by Teichmüller lifting. For even \(N\), the
[rank-two fixed-boundary lemma](rank_two_gallery_fixed_boundary_monodromy.md)
lifts the exact gallery with \(T\) replaced by \([T]\):
some consecutive triple has distinct outer lines, and
varying its middle line changes \(T\) by a fractional
linear function with unit derivative. All other line
occurrences may be lifted arbitrarily. Scalar holonomy
preserves every chosen lift. The odd and alternating
cases were already treated. \(\square\)

The unramified construction of Section 3 for \(N=3\)
is stronger than this proposition's general odd-\(N\)
construction. No claim that the latter always descends to
\(W(k)\) is needed here.

## 6. Consequence in the rigid double-collision model

Here is a precise geometric consequence of the finite-boundary
conclusion. Suppose the parameter family is the rigid model of
[double_collision_schur_divisor_descent.md](double_collision_schur_divisor_descent.md):
after subtracting the invariant mean phase, the two primitives
have square \(G\), with \(\operatorname{div}(G)=ND\);
local coordinates \(w_i^N=G\) differ by constant \(N\)-th
roots of unity; and the coefficient transitions are exactly
the finite matrix and cyclic-cut data (2). No additional
scalar descent local system is being left unspecified.

Pass to the finite étale cover killing both the matrix
representation and this coordinate-cut cocycle. There the
coefficients are constant, \(w\) is global, and the sheaf
is the pullback of the fixed transverse model with heights
\(\pm\operatorname{Re}(w^{N/2})\). For even \(N\) each
smooth spectral branch has the global transverse parameter
\(w\); for odd \(N\), its normalization uses \(u^2=w\).
The normalized microline on the cover is therefore pulled
back from the fixed punctured-disk microline. It has finite
monodromy whenever the transverse unit has finite order.

It follows that the entire smooth microline has finite
monodromy in this model, including continuation along the
divisor: a character whose restriction to a finite-index
subgroup has finite image itself has finite image. If the
inverse-image spectral normalization is disconnected, apply
this argument to each component.

This conclusion uses the specified rigid geometric model,
not merely finiteness of an ambient matrix group and one
chosen transverse unit in an arbitrary family.

## 7. What this does and does not resolve

The theorem supplies actual simultaneous coefficient data:
the exact original finite representation relations, the
exact original residual gallery, and finite transverse
monodromy. It does not first lift one part and then
replace it by an unrelated lift to solve the other.

It applies to any group \(\Gamma\) satisfying (2);
finiteness is required only of its residual matrix image,
which is automatic over a finite field. In an actual
geometric application one still has to identify the
parameter action with this specified cyclic-cut model.

The even-\(N\) line-gallery case with a nontrivial even-only
cut image is treated in the subsequent note
[even_cut_double_gallery_exact_boundary_lifts.md](even_cut_double_gallery_exact_boundary_lifts.md).
Its twisted-block argument supplies exact Teichmüller
boundary lifting in every residue characteristic. Together
the two notes therefore give simultaneous exact equivariance
and finite-boundary lifting for all double line galleries.
No such general simultaneous statement is asserted here
for packets of dimension greater than one.
