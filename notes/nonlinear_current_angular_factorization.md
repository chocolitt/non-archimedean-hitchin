# Nonlinear angular factorization in the current frames

September 2, 2026.

The additive projector formula \(1+P^+_{\rm current}M\)
does not in general preserve exact physical wall provenance.
Angular factorization of the entire automorphism repairs it.
The construction below gives compatible finite-precision
factorizations, exact wall identities at that precision, and
actual full-lattice representatives on whole Milnor collars.
It does not assert one finite angular chamber decomposition
valid at every formal order.

## 1. An actual additive counterexample

Work on a two-graph chart with
\[
 S_1=0,\qquad S_2=\tfrac12-\tfrac52i+x,
       \qquad\theta=-\pi/4,\qquad k=\mathbf F_2.
 \tag{1}
\]
The two covectors are distinct. This difference of phases can
also be obtained on an unramified chart of a connected Airy
model by a local base coordinate and a common base-phase
translation. Only this local graph comparison is at issue.
Its period labels can be taken in \(\Gamma=\mathbf Z\).

Let the prior current frame and the chosen ordinary lift be
\[
                     P=1+tE_{12},\qquad M=t^2E_{21}.
 \tag{2}
\]
At \(x=0\) their gains are respectively \(1/2\) and
\(5/2\). The latter action lies on the positive \(\theta\)-ray.
For example, the current band
\(a=12/5,b=13/5\) has width less than the prior gain bound
\(a_0=2/5\). Both maps are actual graph-lattice maps on a
small complete neighborhood.

In the current frame put \(q=t^2,c=t^3,d=t^4\). Then
\[
                  N=P^{-1}MP=qE_{21}+cI+dE_{12},
                         \qquad N^2=0.
 \tag{3}
\]
Near the \(E_{21}\) alignment, the last two terms have
strictly positive \(\eta\) on both sides. Only the \(qE_{21}\)
term changes sign. Thus linear positive projection gives
\[
      G_-=1+cI+dE_{12},\qquad
      G_+=1+N
 \tag{4}
\]
in these current coordinates. The resulting ratio is
\[
 G_+G_-^{-1}
    =1+\frac{q}{1+c}E_{21}
                    +\frac{qd}{(1+c)^2}E_{22}.
 \tag{5}
\]
In particular its determinant is \((1+t^3)^{-2}\ne1\).
It cannot be a word of off-diagonal roots, irrespective of
how such a word is ordered. The diagonal term has a nonzero
period action and is not aligned at the generic angle.

All terms causing the problem are above the current band.
The example therefore respects the earlier additive-band
calculation. Its defect is exact wall purity at later orders:
positive projection of a conjugated square-zero matrix need
not remain an oriented square-zero block. A pure additive
jump is not sufficient to make the multiplicative ratio pure.

## 2. The genuinely labelled filtered algebra

Fix a current graph frame \(B\), initially on a fine chamber,
and an actual positive automorphism
\[
                  U=B^{-1}(1+M)B\in1+I_a,
                              \qquad a>0.
 \tag{6}
\]
Retain its genuine monomials. A homogeneous entry from \(j\)
to \(i\) has action
\[
                 Z_{ij,\gamma}=\gamma+c_i-c_j.
 \tag{7}
\]
Its real gain is \(\operatorname{Re}Z_{ij,\gamma}\), and
its angular degree is \(\eta Z_{ij,\gamma}\). Matrix
composition adds both quantities, since the intermediate
phase cancels. These are the actual connector compositions.

At a fixed value of the parameter, split the matrix algebra
into strictly positive, zero, and strictly negative angular
degrees. Each of the three pieces is closed under products.
Its intersection with \(I_a\) defines a group
\(G_+,G_0,G_-\) by adding the identity. Inverses are the
convergent geometric series for positive-real-gain matrices.
The angular projections preserve every real gain filtration
step in these graph coordinates.

The coefficient completion is the real one:
\(B_\Gamma=k[\Gamma_0][[t]]\), with finite imaginary-label
support in each \(t\)-coefficient. Locally, bounded phase
heights make real-gain completion equivalent to this
\(t\)-adic completion. No completion or summation in the
imaginary period subgroup is introduced.

**Factorization lemma.** Multiplication gives a bijection
\[
          G_+\times G_0\times G_-
                    \longrightarrow1+I_a,
 \qquad U=U_+U_0U_-.
 \tag{8}
\]
Off every retained alignment the middle factor is absent.
The factorization is functorial under algebra isomorphisms
preserving the real filtration and the three angular pieces.

Here is a recursion requiring no logarithm or characteristic
zero denominators. If the current product \(L=PZN\) agrees
with \(U\) modulo \(I_{na}\), split
\[
                       L^{-1}U-1=r_++r_0+r_-.
 \tag{9}
\]
Replace \(P,Z,N\) by \(P(1+r_+),Z(1+r_0),N(1+r_-)\).
Moving one correction past an old factor changes it by
\(I_{(n+1)a}\), so the new product agrees modulo that
next step. Start from the identity factors and iterate.
Every correction has gain tending to infinity; the factors
therefore converge. For uniqueness, compare two products
modulo successive gain steps. At the first remaining step,
their three differences lie in the direct sum of the three
angular pieces and sum to zero, so all three vanish.
Iteration proves uniqueness and hence functoriality.

At any prescribed real cutoff, only finitely many input
coefficients are relevant. Each recursive term is a finite
sum of words in those coefficients and angular projections;
word length is bounded by the cutoff divided by a positive
lower gain. Thus only finitely many genuine labels are
generated at that cutoff. Their labels are sums of supplied
connector labels, never a post hoc decoration of an ordinary
matrix.

## 3. Positive factors give the correct current-frame jump

Off alignment write \(U=U_+U_-\), positive factors first,
and update the graph-to-Milnor frame by
\[
                              B'=B U_+.
 \tag{10}
\]
The ambient gauge is \(G=BU_+B^{-1}\). To first current
order,
\[
      U_+=1+P^+_{\rm graph}(B^{-1}MB)\pmod{I_{2a}}.
 \tag{11}
\]
Consequently this gives the same packet side lift as the
additive construction on a band \(b\le2a\), and the same
intrinsic side lift whenever the current/intrinsic frame
difference has gain greater than \(b-a\).

At a regular new wall, use (8). Suppose its zero bin changes
from the negative side to the positive side, while all
strict bins retain their signs. The two positive factors are
\[
                  U_+^-=U_{\rm pos},\qquad
                  U_+^+=U_{\rm pos}U_{\rm zero}.
 \tag{12}
\]
The old frame is the same on the two sides of this new panel.
Hence the new matched wall word is
\[
                  (B'_+)^{-1}B'_-
                    =(U_+^+)^{-1}U_+^-
                    =U_{\rm zero}^{-1}.
 \tag{13}
\]
It lies in the genuine aligned group. Reversing the crossing
uses the inverse word. This is an exact multiplicative
identity, rather than an assertion about the linear jump.

On a fine regular wall with only one zero root, (13) is its
actual matrix root. At a simultaneous wall retain the full
zero-bin group and use a generic finite sequence of its fine
crossings. The factors at a fixed precision are unique and
their products telescope, so different subdivisions give
the same complete packet comparison. One does not assume
that several different zero roots necessarily cross to the
same side simultaneously.

More explicitly, factor the same \(U_0\) inside its
zero-bin group on the two sides as
\(U_0=Z_{+,\sigma}Z_{-,\sigma}\). The full positive
factor on that side is \(U_{\rm pos}Z_{+,\sigma}\), so
the new matched ratio is
\(Z_{+,\tau}^{-1}Z_{+,\sigma}\in G_0\). This is the
appropriate statement when coincident carriers have roots
whose signs change in different directions.

The generic angle has a useful additional consequence. At
one parameter there is at most one positive aligned action
for each ordered endpoint pair, and none for a diagonal:
two choices differ by a period in the chosen real ray.
A directed cycle would sum to a nonzero positive aligned
period, which is excluded. The zero-bin graph is therefore
acyclic. At ramification use whole central source-point
blocks; the same argument applies to their vertices.
Its positive zero-bin algebra is a finite strictly triangular
block algebra, hence nilpotent. Its aligned factor is an
actual finite word of these block root maps.

## 4. Old walls are handled by conjugation equivariance

Use the exact current framing convention on an old panel:
\[
                    B_\tau=B_\sigma S,
 \tag{14}
\]
where \(S\) is its prescribed aligned word in the matched
current graph coordinates. The same argument permits an
actual degree-zero whole-bin comparison with its matched
primitive recut. The comparison must be this actual frame
ratio; an unrelated physical transition is not substituted
in (14).

For a fixed ambient \(1+M\), equation (6) gives
\(U_\tau=S^{-1}U_\sigma S\). On the panel, conjugation
by \(S\) preserves each angular sign: its incident root
degrees are zero there and angular degrees add under every
composition. It also preserves the actual real filtration.
By uniqueness in (8),
\[
                   U_{+,\tau}=S^{-1}U_{+,\sigma}S,
          \qquad B'_\tau=B'_\sigma S.
 \tag{15}
\]
Thus the old matched word is retained. At a fixed precision,
away from a new zero-bin crossing, the finitely many strict
degrees involved have a common nonzero sign margin; these
are actual collar identities. At an old/new joint keep the
entire zero-bin factorization instead. Full packet
refinements and matrix associativity give its finite
coherence identities.

Equation (15) is the needed covariance statement. It does
not require two differently expressed current-coordinate
positive factors to be literally the same matrix.

## 5. The counterexample is repaired exactly

In §1 put \(Q=1+qE_{21}\), and let \(U=1+N\).
On the negative side of the new root,
\[
 U_+^-=UQ=
 \begin{pmatrix}
 1+c+c^2&d\\ qc&1+c
 \end{pmatrix},\qquad U_-^-=Q.
 \tag{16}
\]
Every nonidentity term in the first matrix has positive
angular degree near the wall. On the positive side all
terms of \(N\) are positive, so
\(U_+^+=U,U_-^+=1\). Consequently
\[
                         (U_+^+)^{-1}U_+^-=Q.
 \tag{17}
\]
The new word is exactly the original aligned root, and all
the displayed matrices have determinant one. The extra
\(c^2\) and \(qc\) terms in (16) are the necessary nonlinear
correction that the additive projector omitted.

## 6. Whole-block extension uses the central real flag

We now verify the collar claim, rather than extending graph
projectors on the basis of their ranks. Fix a complete star
centered at \(x_0\), with its actual Milnor end space and
all central source-point blocks. Let \(h_i\) be the central
real critical heights, repeated with their multiplicities.
The actual central real gap flag defines a periodic lattice
\(F^0_s\). Choose a splitting solely to write its operator
order:
\[
 \nu_0(A)=\inf\{n+h_i-h_j:
             \text{the }t^n(i,j)\text{ coefficient of }A
                                      \text{ is nonzero}\}.
 \tag{18}
\]
The definition as the all-height operator order is independent
of that splitting. It satisfies
\(\nu_0(AB)\ge\nu_0(A)+\nu_0(B)\).

For a supplied current graph frame on a chamber approaching
\(x_0\), the frame and its inverse preserve this limiting
flag. Indeed at every regular central gap the original
real-cap subspace is constant on a neighborhood, and the
graph-lattice comparison identifies it with the graph
subspace of the same gap. Taking the central heights gives
the assertion. A full-period positive current gauge is also
an isometry of this central lattice, since it and its
inverse preserve it. Hence entrywise angular projection in
the current graph coordinates cannot decrease \(\nu_0\).
This uses the given actual graph-lattice comparisons and
their inverses, not a decomposition of moving ramified
microstalks.

Choose the packet lift \(M\) in the active separated whole
source-target blocks. The fixed-slice lower-endpoint result
gives a strict central margin
\[
                              \nu_0(M)\ge g>a.
 \tag{19}
\]
For several such blocks take their finite minimum. Same-point
constant-period terms are not needed to lift the aligned
packet class. Prior current frames preserve (19), and every
degree-\(\ell\) term in the recursion (9) has central
order at least \(\ell g\), because multiplication adds
orders and each angular projection preserves them. One may
organize this assertion by replacing \(M\) with a formal
variable times \(M\) in (9), constructing the homogeneous
terms in that variable, and then setting the variable to
one in the convergent real-gain topology.

The actual fixed-gap comparison is uniform for all these
terms. If all critical heights move by less than
\(\varepsilon\), then in the common marked end space
\[
                 F^0_{s+\varepsilon}\subset F^x_s
                           \subset F^0_{s-\varepsilon}.
 \tag{20}
\]
Therefore a constant matrix of central order at least \(c\)
has actual gain at least \(c-2\varepsilon\) throughout
that neighborhood. This follows by composing the two
inclusions with \(AF^0_u\subset F^0_{u+c}\), for every
real \(u\). It holds for whole ramified flags; no splitting
of their varying internal subspaces is used.

Take \(2\varepsilon<g-a\). Every chamber factor from (8),
carried to the ambient end space by \(B\), is an actual
full-period \(B_\Gamma\)-lattice automorphism on this
smaller whole star. Its positive series converges there:
the degree-\(\ell\) terms have actual gain at least
\(\ell g-2\varepsilon\), tending to infinity. The same
argument applies to its inverse. At any fixed precision the
finitely many needed chamber representatives share one
such star.

An internal coalescence causes no loss of (18)--(20): the
coalescing indices have one central height and their entire
Milnor block is retained. Regular angular cuts on whole bins
are the supplied cochain projectors. Where a zero bin splits,
use its full matrix factor from §3 and then the actual
complete-bin refinement maps. This establishes the
whole-block extension and finite comparison identities
without claiming that an individual graph-line projector
extends through the branch point.

## 7. Finite precision, periods, and the maintained datum

For an actual target precision \(I_N\), compute the
factorization with a strict spare central margin above
\(N+2\varepsilon\). Equations (19)--(20) then put its
discarded tail in the actual sheaf ideal \(I_N\), including
every ramified threshold stalk. Retain the finitely many
input and generated monomials below that working cutoff.
Their alignment loci and the supplied complete packet
refinements admit a common finite subanalytic refinement
on the relatively compact star. All wall and overlap
identities (8), (13), and (15) are then exact modulo the
actual \(I_N\) on the retained collars.

This is compatible as \(N\) increases: keep the recursive
factorization and its genuine labels, and refine its finite
presentations. An arbitrary choice of a full-lattice lift at
one finite precision must not replace that maintained rule
at later orders. That would reintroduce uncontrolled tails.
The full-lattice representatives provided by §6 are witnesses
of ordinary collar realization; their finite-precision
factorization data are the ones being retained.

Closed products of labelled roots can create nonzero period
terms, including diagonal ones. They remain in the strictly
positive or negative angular factors according to their
actual period. They are not discarded. A nonzero positive
period cannot occur in the aligned factor at the chosen
angle, and zero period has no positive real gain. This is
why such side terms are consistent with the absence of
diagonal physical walls.

The construction supplies the nonlinear local replacement
for the additive realization at every prescribed precision.
It preserves the original packet correction modulo its
current band, its matched old wall words, and the genuinely
aligned new wall groups. It does not prove one finite
all-order chamber decomposition, a uniform future support
bound, or a global packet-primitive existence theorem.
