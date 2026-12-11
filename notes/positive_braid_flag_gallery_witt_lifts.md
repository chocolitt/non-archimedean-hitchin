# Positive braid relations and integral lifts of closed flag galleries

5 September 2026.

This note proves the algebraic flag-lifting step. Positive braid
relations transport actual galleries, including their intermediate
flags, over the integers. A single reduced longest-element segment
then suffices for an integral lift. The analytic full-twist input and
the passage back to the actual norm sheaf are treated separately in
[the Puiseux note](puiseux_full_twist_actual_norm_residue_lifts.md).

## 1. Gallery spaces and the integral braid moves

Let \(\mathrm{Fl}_r\) be the full flag scheme of a free rank-\(r\)
module over \(\mathbb Z\). For a positive word
\(\beta=\sigma_{i_1}\cdots\sigma_{i_\ell}\), define its gallery
scheme by
\[
 \mathrm{Gal}(\beta)=
 \{(F_0,\ldots,F_\ell):
        \operatorname{pos}(F_{a-1},F_a)=s_{i_a}\}.
 \tag{1}
\]
Here relative position is **exactly** the indicated simple reflection.
Over a field, adjacent flags agree at every rank except the indicated
one, where they differ. Over a general base, (1) means the usual
locally closed relative-position locus, so this condition holds
fiberwise. Merely having unequal submodules over a local ring, whose
reductions could be equal, would not be the same condition.

Let \(\mathrm{Gal}^{\mathrm{cl}}(\beta)\) be the closed-gallery
subscheme given by \(F_\ell=F_0\). Repeated appearances of the same
flag in a field-valued gallery are separate occurrences unless an
equality is part of (1) or of this closing condition.

**Proposition 1.** Each positive Artin relation
\[
 \sigma_i\sigma_{i+1}\sigma_i
       =\sigma_{i+1}\sigma_i\sigma_{i+1},\qquad
 \sigma_i\sigma_j=\sigma_j\sigma_i\quad(|i-j|>1)
 \tag{2}
\]
gives an endpoint-preserving isomorphism of the corresponding gallery
schemes over \(\mathbb Z\). It consequently gives an isomorphism
after inserting the segment in any larger gallery, including a closed
one. All these constructions commute with arbitrary base change.

**Proof for the length-three relation.** All flags in the segment
have the same ranks outside \(i,i+1\). Pass to their common rank-three
quotient \(F_{i+2}/F_{i-1}\). Write a flag there as a line inside a
plane. The original segment has the form
\[
 (L_0,P_0),\quad (L_1,P_0),\quad
 (L_1,P_2),\quad (L_3,P_2).
 \tag{3}
\]
Over every geometric fiber,
\[
 L_1=P_0\cap P_2,\qquad L_0\not\subset P_2,
 \qquad L_3\not\subset P_0.
 \tag{4}
\]
Indeed, distinct planes intersect in \(L_1\), and both line changes
in (3) are nontrivial. Thus the endpoint flags are opposite. There
is a unique segment of the other type with these endpoints:
\[
 (L_0,P_0),\quad (L_0,L_0+L_3),\quad
 (L_3,L_0+L_3),\quad (L_3,P_2).
 \tag{5}
\]
All sums and intersections have constant ranks and are transverse
direct-summand constructions. Thus (4)--(5) are defined over the
base scheme, are compatible with base change, and define regular
morphisms over \(\mathbb Z\). The reverse construction recovers the
middle line \(P_0\cap P_2\) and hence exactly (3). This proves the
isomorphism, not merely a bijection on algebraically closed points.

For commuting generators, the two changing ranks are nonadjacent.
Their choices are independent, with the intervening flag steps
fixed, so interchange the order of those changes. This again gives
inverse morphisms over \(\mathbb Z\). \(\square\)

In particular, a nonfolded gallery of type \(s_i s_{i+1}s_i\)
cannot have an endpoint degeneration that obstructs the braid move:
the three changes themselves force (4). If folds were allowed, the
statement would fail in this form. The construction concerns the open
relative-position gallery spaces, not all of a closed Bott--Samelson
resolution. It is the elementary type-A version of the flag
correspondence formalism in
[Deligne, Introduction, Application 2, and Section 1.11](https://publications.ias.edu/sites/default/files/Number74.pdf).

## 2. One opposite segment is enough

Let \(A\) be a commutative local ring with residue field \(k\).
A lifted flag is a full flag of free direct summands in \(A^r\).
Let \(w_0\in\mathfrak S_r\) be the reversing permutation, and let
\(\Delta\) denote any positive reduced expression for it.

An open field-valued gallery lifts starting from any lifted first
flag. At a step of type \(i\), choose a lift of the new line in
the free rank-two quotient \(F_{i+1}/F_{i-1}\). The two adjacent
lines remain fiberwise distinct because their reductions are
distinct. This is an explicit finite procedure; completeness of
\(A\) is not required.

Opposite lifted flags \(E,H\) satisfy
\[
                E_j\oplus H_{r-j}=A^r.
 \tag{6}
\]
If their reductions are opposite, these conditions hold by the
invertibility of the corresponding determinant minors. They yield
the decomposition into free lines
\[
 A^r=\bigoplus_{j=1}^r D_j,
             \qquad D_j=E_j\cap H_{r+1-j}.
 \tag{7}
\]
For a specified reduced expression of \(w_0\), (7) constructs its
unique minimal gallery from \(E\) to \(H\), by successive
permutations of the coordinate lines. Its reduction is the unique
gallery of that type between the reduced endpoints. Equivalently,
the endpoint map for a reduced longest-word gallery is an
isomorphism onto the opposite-pair locus; Gaussian elimination
in the transverse flags proves this over \(A\) as well.

**Lemma 2.** Every closed nonfolded gallery over \(k\) containing
a consecutive reduced \(w_0\)-segment lifts to \(A\).

**Proof.** Delete that segment, leaving the complementary open path
from its last flag to its first flag. Lift this open path. The two
endpoint lifts are opposite since their reductions are opposite.
Fill the deleted segment uniquely using (7) and its original reduced
type. Its reduction is the original deleted segment, so the whole
gallery closes and reduces to the prescribed gallery. \(\square\)

Thus the two-half-turn hypothesis in
[the homogeneous-gallery note](higher_rank_homogeneous_gallery_residue_lifts.md)
can be weakened to one opposite minimal segment for the purely
algebraic lifting step. The two-half-turn construction there remains
a sufficient geometric way of finding such a segment.

## 3. Positive-word transport gives a Witt-lifting criterion

**Theorem 3.** Let \(\beta\) be a positive braid word and suppose
that it can be transformed by positive braid relations, possibly
after cyclically rotating the word, into
\[
                         u\Delta v
 \tag{8}
\]
with \(u,v\) positive words. Then every closed nonfolded full-flag
gallery over \(k\) of type \(\beta\) lifts to \(A\). In
particular the result applies when
\[
                         \beta=\Delta^2\gamma
 \tag{9}
\]
in the positive braid monoid, with \(\gamma\) positive, and it
applies to \(A=W(k)\) for every finite field \(k\).

**Proof.** Cyclic rotation simply changes the starting occurrence
of a closed gallery. Transport the prescribed field-valued gallery
through the isomorphisms of Proposition 1 until its word is (8).
Apply Lemma 2 to lift it. Transport the lifted gallery back through
the inverse integral braid moves. Because the maps commute with
reduction, the final gallery reduces to the original gallery at
every original flag occurrence and along every adjacency. \(\square\)

The lift is an existence result. Neither open-path lifting nor the
resulting integral gallery is asserted to be unique.

Equality (9) in the braid **group** also suffices if both sides have
been exhibited as positive words with the same based identification.
[Garside, Theorem 4, printed page 242](https://nsalter.science.nd.edu/teaching/braidsspring2024/garside.pdf)
states that equal positive words are related through positive words
by the defining relations. Thus group equality between these
positive words is exactly the monoid equality needed above.

Arbitrary braid conjugacy is a different matter: it has not been
identified here with an isomorphism preserving an actual gallery.
Cyclic rotation and positive braid relations are the operations
proved above. The same-basepoint full-twist identity in the Puiseux
argument is what avoids an uncontrolled conjugacy step.

Finally, Theorem 3 lifts the original resolved flag diagram. To
conclude that it lifts a norm residue sheaf one still uses the actual
strict-height inclusions, verifies the common partial flags at
simultaneous crossings, and retains the stalk and attachment data
at the center. It does not replace those sheaf checks by an abstract
identification of braid words.

## 4. Blocks of arbitrary multiplicity

The same argument applies to partial flags whose successive blocks have
prescribed positive dimensions \(m_1,\ldots,m_s\), with
\(\sum m_i=r\). The braid group here has \(s\) strands, one for each
block; a braid move permutes these block dimensions. A flag of ordered
type \((m_1,\ldots,m_s)\) is a filtration
\[
 0=F_0\subset F_1\subset\cdots\subset F_s=A^r,
 \qquad \operatorname{rank}(F_j/F_{j-1})=m_j.
 \tag{10}
\]
Every term is a direct summand. An adjacent swap of blocks of dimensions
\(a,b\) fixes all outer terms. In the common rank-\(a+b\) quotient
\(V=F_{i+1}/F_{i-1}\), the old rank-\(a\) subspace and the new
rank-\(b\) subspace must be **complementary**. This open complement
condition is the definition of block adjacency. Merely changing a
partial flag, or merely requiring two subspaces to be unequal, does
not suffice.

A block gallery is closed when its final ordered dimension sequence is
the initial one and its final partial flag equals its initial partial
flag. The individual strand labels need not return in their original
order; this definition retains the dimensions and actual subspaces.

**Proposition 4 (block-gallery lifting).** Positive Artin relations
give endpoint-preserving, base-change-compatible isomorphisms over
\(\mathbb Z\) of block-gallery schemes with complement adjacency.
Suppose a positive word on \(s\) block strands can be transformed,
using these relations and possibly a cyclic rotation, into a word
containing a reduced block reversal \(\Delta_s\). Then every closed
block gallery of that word over \(k\) lifts to any local ring \(A\)
with residue field \(k\). In particular this holds if the positive
word equals \(\Delta_s^2\gamma\) in the positive braid monoid. No
restriction on the block dimensions or the characteristic is needed.

**The three-block relation.** Work in the common quotient of rank
\(a+b+c\). For a gallery of type \(121\), denote the first
rank-\(a\) space by \(A_0\), the first rank-\(a+b\) space by
\(U\), the new rank-\(b\) space by \(B_1\), the new
rank-\(b+c\) space by \(V'\), and the final rank-\(c\) space by
\(C_2\). Complement adjacency says
\[
 U=A_0\oplus B_1,\qquad U\cap V'=B_1,\qquad
 U+V'=V,\qquad V'=B_1\oplus C_2.
 \tag{11}
\]
Thus \(V=A_0\oplus B_1\oplus C_2\). The original path is
\[
 (A_0,U),\ (B_1,U),\ (B_1,V'),\ (C_2,V'),
\]
and the other path with the same endpoints is
\[
 (A_0,U),\ (A_0,A_0\oplus C_2),\
 (C_2,A_0\oplus C_2),\ (C_2,V').
 \tag{12}
\]
The inverse recovers \(B_1=U\cap V'\). These are transverse
direct-summand operations, defined over \(\mathbb Z\) and compatible
with arbitrary base change. Swaps involving disjoint pairs of blocks
commute by independence. This proves the asserted integral braid moves.

**Opposite endpoints determine a reversal gallery.** Let \(E\) have
ordered type \((m_1,\ldots,m_s)\), and let \(H\) have the reversed
type. They are opposite when
\[
 E_j\oplus H_{s-j}=A^r\qquad (0\leq j\leq s).
 \tag{13}
\]
Opposition is open and is preserved under arbitrary lifts from \(k\)
to a local ring: the relevant determinants reduce to nonzero elements.
The intersections
\[
 D_j=E_j\cap H_{s+1-j},\qquad
 A^r=\bigoplus_{j=1}^sD_j,\qquad \operatorname{rank}D_j=m_j
 \tag{14}
\]
give the unique block gallery of any specified reduced reversal type
between these endpoints.

For clarity, uniqueness can be proved without introducing flags inside
the blocks. Choose a reduced word which first moves the first block
\(E_1\) to the last position. Put \(W=H_{s-1}\), the complementary
sum of the other final blocks. During that first sequence of swaps,
the new prefix of dimension \(m_2+\cdots+m_{j+1}\) must be
\(E_{j+1}\cap W\): it is a complement to \(E_1\) in
\(E_{j+1}\) and survives inside the eventual \(W\). The remaining
reversal is a reversal of the induced opposite partial flags in
\(W\), so induction proves uniqueness. Existence follows from (14).
Every other reduced reversal expression is connected to this one by
the elementary braid relations for the symmetric group; the already
proved integral moves transfer the assertion to it. In particular a
gallery of a reduced reversal type itself forces opposite endpoints.
For the chosen word, the first sequence of complement swaps gives
\(A^r=E_1\oplus W\) and writes every initial prefix as \(E_1\)
plus the corresponding prefix in \(W\); induction for the remaining
reversal in \(W\) gives (13). The braid moves then give the same
conclusion for every reduced expression.
The endpoint map is therefore an isomorphism onto the opposite-pair
locus, rather than just a pointwise uniqueness assertion.

**Lifting.** An open block gallery lifts one step at a time. In a
rank-\(a+b\) free quotient with its already lifted rank-\(a\)
summand, lift a basis of the prescribed complementary rank-\(b\)
space. The combined determinant is a unit because it is so modulo the
maximal ideal. Delete one reversal segment, lift the complementary
open path, and fill the omitted segment using (14). Finally apply the
inverse integral braid moves, exactly as in Theorem 3. All original
partial flags and block adjacencies reduce to the prescribed ones.
\(\square\)

This proposition does not refine a repeated block into one-dimensional
subspaces and does not diagonalize any monodromy inside it. In a norm
sheaf application the complement condition must come from the actual
local apartment: its equal-height quotient is the direct sum of the
crossing root blocks. The strict-height attachments and simultaneous
crossing checks remain geometric inputs, as in the final paragraph of
Section 3.
