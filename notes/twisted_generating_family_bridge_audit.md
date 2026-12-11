# Twisted generating functions and the periodic construction

This note checks the proposed use of Abouzaid–Courte–Guillermou–Kragh
(ACGK) for a compact holomorphic Lagrangian \(Y\subset T^*X\) with a
circle-valued primitive of \(\operatorname{Re}\lambda|_Y\).
The topological calculation below is independent of any quantization theorem.

## 1. The complex Gauss map does not become trivial after forgetting complex structure

The stable Grassmannian of complex Lagrangian planes is
\(\operatorname{Sp}/U\). Forgetting complex structure, and taking the real
part of the complex symplectic form, gives
\[
 j:\operatorname{Sp}/U\longrightarrow U/O.
\]
After the usual stabilization, the relative real Gauss map of \(Y\) factors
through \(j\). This is a lift of its structure group, not a nullhomotopy.

Indeed, restrict \(j\) to
\(\operatorname{Sp}(1)/U(1)=\mathbf{CP}^{1}\). The real Lagrangian
plane bundle classified by this restriction is the underlying oriented
real plane bundle of the tautological complex line
\(\mathcal O_{\mathbf{CP}^{1}}(-1)\). Hence
\[
 w_2\bigl(\mathcal O(-1)_{\mathbf R}\bigr)
   =c_1\bigl(\mathcal O(-1)\bigr)\bmod 2\ne0.
\]
It remains nonzero after stabilization, so \(j\) is not nullhomotopic.
Equivalently, the exact sequences of the two Grassmannian fibrations give
\[
 \pi_2(\operatorname{Sp}/U)=\mathbf Z
   \xrightarrow{\,j_*\,}
 \pi_2(U/O)=\mathbf Z/2,
 \qquad j_*(n)=n\bmod2.
\]
The map on the boundary groups is realification
\(\pi_1(U)=\mathbf Z\to\pi_1(O)=\mathbf Z/2\).

For the relative Gauss map of the cotangent embedding, its underlying
stable real bundle is
\[
 TY_{\mathbf R}-\pi^*TX_{\mathbf R}.
\]
Both summands are oriented. Consequently its second Stiefel–Whitney class is
\[
 \begin{aligned}
 w_2(TY_{\mathbf R}-\pi^*TX_{\mathbf R})
  &=c_1(TY)-\pi^*c_1(TX)\pmod2\\
  &=c_1(\omega_{Y/X})\pmod2.
 \end{aligned}
\]
Thus a nullhomotopy would already force the parity class sought in the
original argument to vanish. Holomorphicity does kill the Maslov class:
\(\operatorname{Sp}/U\) is simply connected. It does not kill this
degree-two obstruction.

This distinction persists with coefficients \(k=\mathbf F_2\).
For ordinary \(k\)-complexes, invertible objects are shifts of \(k\), and
their scalar automorphism group is \(k^\times=\{1\}\). Thus
\(B\operatorname{Pic}(k)\simeq K(\mathbf Z,1)\).
The associated microlocal coefficient twist only detects the Maslov
class here. Its triviality does not imply that the stable Gauss map in
\(U/O\) is trivial, or produce full sublevel sheaves.

## 2. What the ACGK theorems actually provide

In [ACGK, Theorem C](https://arxiv.org/pdf/2011.13178), for closed
\(L,M\), a Legendrian immersion \(L\to J^1M\) has a twisted generating
function exactly when its stable Gauss map factors through \(L\to M\).
Factorization through \(\operatorname{Sp}/U\) is a different condition.
Remark 2.3 extends the formal discussion of Section 2 to generating
one-forms. Remark 2.2 warns that this germ-level construction gives no
control at infinity.

[Theorem 3.13](https://arxiv.org/pdf/2011.13178) replaces a twisted
generating function by one linear at infinity for a small double of the
Legendrian. Theorems D and 3.26 obtain a single-copy tube construction for
closed exact embedded Lagrangians. Their proof uses the projection's
homotopy equivalence, separates the two copies to heights
\(\pm s\) with \(s>\max|z|\), and cuts at height zero.
Neither the factorization hypothesis nor this last separation follows
from a finite holomorphic projection.

## 3. The precise periodic difficulty

Write the circle lift as
\[
 \Lambda=\{(y,\phi(y)):y\in Y\}
       \subset T^*X_{\mathbf R}\times\mathbf R/\mathbf Z,
\]
using the real cotangent identification and the compatible contact sign.
Because \(Y\to T^*X_{\mathbf R}\) is an embedding, the two translates
\(\Lambda+s\) and \(\Lambda-s\) coincide at a point precisely when
\(2s\in\mathbf Z\). At these parameters they coincide everywhere.

For \(0<s<1/2\) a double therefore makes sense as two disjoint Legendrians.
Increasing \(s\) through \(1/2\) is not an isotopy of their embedded union.
Nor is there a circle level that separates one entire periodic family
from the other as the level zero does for a bounded real primitive.
Passing to the infinite cyclic cover displays infinitely many such
translates; it does not turn them into two bounded families.

Accordingly, a periodic analogue must add a construction through these
returns, or an independent coherent identification of the relevant
sublevel complexes. Characteristic two simplifies the Thom orientation
lines in any such construction; it does not provide those identifications.
This is an applicability check on the published theorem, not a
nonexistence claim for the desired periodic sheaf.

## 4. A useful separation of the remaining inputs

The route would become concrete after supplying:

1. A factorization of the relative Gauss map through \(X_{\mathbf R}\),
   or a replacement that directly constructs coherent generating data.
2. Periodic Morse domains and comparison maps that cross the return
   parameters while preserving the full filtered sublevel complexes.

A mere trivialization of the microlocal \(k\)-coefficient twist supplies
neither item. Conversely, these requirements do not rule out a more
flexible sheaf construction that never passes through a global twisted
generating family.
