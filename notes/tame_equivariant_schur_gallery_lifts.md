# Tame equivariant lifts of a Schur gallery

5 September 2026.

The prescribed-matrix lifting theorem has an equivariant version when
the symmetry is an **actual finite integral action of order prime to
the residue characteristic**. The statement concerns a specified
gallery moduli problem and its specified symmetry. Finite-field
coefficients do not imply that parameter braid monodromy has finite
order, and this note makes no such assertion.

There are two distinct inputs: the determinant equation removes the
ordinary gallery obstruction, and averaging removes the remaining
obstruction to choosing a lift invariant under the given tame action.
For an object given only up to ambient change of basis, a coherent
residual equivariant structure must also be supplied.

## 1. The fixed-endpoint moduli problem

Let \(\mathcal O\) be a complete DVR, with uniformizer
\(\varpi\) and residue field \(k\) of characteristic \(p>0\).
Fix a nonempty closed word of complementary crossings of packets
whose positive dimensions sum to \(r\). Each vertex is a partial
flag in the fixed module \(\mathcal O^r\), together with a basis
of every graded packet. At a crossing of packets of dimensions
\(a,b\), their two submodules in the common quotient are required
to be complementary. The decorations are transported by the actual
inclusion and quotient maps. No sign is inserted into these maps.

Let \(L=\prod_j\operatorname{GL}_{m_j}\) be the Levi group
for the initial ordered packet dimensions. Choose
\(\widehat h\in L(\mathcal O)\), and impose the endpoint
condition
\[
             \widetilde F^{(\ell)}
                    =\widetilde F^{(0)}\widehat h.
 \tag{1}
\]
Write \(P_{\widehat h}\) for this scheme of decorated galleries.
It is the locally closed incidence scheme in the product of the first
\(\ell\) decorated flag schemes; the last vertex is defined by
(1). All its incidence equations and transports are over
\(\mathcal O\). The left ambient action of
\(G=\operatorname{GL}_{r,\mathcal O}\) preserves (1).

If the crossing dimensions at step \(t\) are \(a_t,b_t\), set
\[
                  \varepsilon=\prod_{t=1}^{\ell}(-1)^{a_tb_t}.
 \tag{2}
\]
Fix \(x_0\in P_{\widehat h}(k)\), with underlying partial flags
\(F^{(t)}\), and assume
\[
 \bigcap_t\{A\in\operatorname{End}_k(k^r):
                    A(F^{(t)}_j)\subset F^{(t)}_j\text{ for all }j\}
             =kI_r,
 \qquad                   \det\widehat h=\varepsilon.
 \tag{3}
\]
The first equality is the Schur condition. No full-twist hypothesis is
needed for the result below.

We recall the precise infinitesimal consequence of
[the colored Schur theorem](colored_schur_gallery_prescribed_matrix_witt_lifts.md).
Let \(\mathfrak n_t\subset\mathfrak g=\operatorname{End}_k(k^r)\)
be the endomorphisms strictly lowering \(F^{(t)}\), or equivalently
inducing zero on all its graded packets. Put
\[
 \delta:\bigoplus_t\mathfrak g/\mathfrak n_t
       \longrightarrow
       \bigoplus_t\mathfrak g/(\mathfrak n_t+\mathfrak n_{t+1}),
 \qquad (A_t)\longmapsto(A_{t+1}-A_t),
 \qquad                         T=\ker\delta.
 \tag{4}
\]
The cyclic endpoint in (1) uses the same left tangent vector as the
initial endpoint. Trace duality and the Schur condition give
\[
                   \operatorname{im}\delta
                             =\ker\left(\sum_t\operatorname{tr}\right).
 \tag{5}
\]
For any small extension of local Artinian \(\mathcal O\)-algebras
\(A'\twoheadrightarrow A\), with kernel \(I\) annihilated by
the maximal ideal of \(A'\), every point of \(P_{\widehat h}(A)\)
reducing to \(x_0\) lifts to \(P_{\widehat h}(A')\).
Indeed, the edge errors are in the target of (4), tensored with
\(I\). Their total trace vanishes because the ordered determinant
volumes telescope to \(\det\widehat h/\varepsilon=1\).
Equation (5) cancels the errors. The proof works for any such small
extension, not only for consecutive powers of the DVR uniformizer.

The set of lifts of a fixed point is therefore a nonempty affine
torsor under \(T\otimes_k I\). This last statement is the usual
first-order difference rule for solutions of scheme equations: two
lifts differ by a tangent vector, and the linearized equations say
exactly that this vector lies in \(\ker\delta\).

## 2. Averaging in the torsor of lifts

Let \(\Gamma\) be a finite group of order \(N\), with
\(p\nmid N\). Assume that there is a specified action
\[
           a:\Gamma\longrightarrow
                        \operatorname{Aut}_{\mathcal O}(P_{\widehat h})
 \tag{6}
\]
and that every \(a_\gamma\) fixes \(x_0\). Thus these are
automorphisms of the entire fixed-endpoint problem over
\(\mathcal O\), with the group law holding exactly. An action on
residual galleries alone, or on their set of isomorphism classes,
is not the input in (6).

**Tame fixed-gallery theorem.** Under (3) and (6), there is a point
\(\widehat x\in P_{\widehat h}(\mathcal O)\) reducing to
\(x_0\) and fixed by every \(a_\gamma\).

**Proof.** Suppose a fixed point has been constructed modulo
\(\varpi^n\). By Section 1 its lifts modulo
\(\varpi^{n+1}\) form a nonempty torsor \(\mathscr L\)
under
\(T\otimes_k(\varpi^n/\varpi^{n+1})\). Since the previous
point is fixed, (6) acts on this same torsor by affine transformations.
Choose any lift \(u\in\mathscr L\) and write
\[
                         b_\gamma=a_\gamma(u)-u.
 \tag{7}
\]
If the induced linear action on the tangent space is denoted by
\(\gamma v\), then
\(b_{\gamma\eta}=b_\gamma+\gamma b_\eta\).
The point
\[
                   u'=u+\frac1N\sum_{\gamma\in\Gamma}b_\gamma
 \tag{8}
\]
is fixed: for every \(\eta\), reindexing the sum gives
\(\eta(\sum_\gamma b_\gamma)
=\sum_\gamma b_\gamma-Nb_\eta\).
The factor \(1/N\) exists in \(k\).

Repeat, keeping the preceding reduction at each stage. Choose affine
open neighborhoods of the residual vertices in their decorated flag
schemes. The compatible coordinates have limits in \(\mathcal O\).
Their incidence equations and the finitely many fixed-point equations
hold in the limit, since they hold modulo every power of
\(\varpi\). The complement determinants stay invertible. This
gives the asserted actual \(\mathcal O\)-point. \(\square\)

The average in (8) is an average **inside a square-zero affine torsor**.
It does not mean averaging flags, submodules, matrix entries of group
elements, or points of a nonlinear moduli space. The proof is the
elementary form of tame fixed-locus smoothness; compare the
[complement to SGA 3, Expose XII, Lemma 9.4 and Corollary 9.8](https://grothendiecksga.com/read/sga3/en/XII-9.html).

## 3. Keeping an ambient equivariant representation

There is a useful version for a gallery equipped with isomorphisms
under the symmetries. Assume that the integral action (6) commutes
with the ambient left \(G\)-action. Suppose a representation
\[
                      \rho_0:\Gamma\longrightarrow\operatorname{GL}_r(k)
 \tag{9}
\]
is given and satisfies
\[
                         \rho_0(\gamma)a_\gamma(x_0)=x_0
                  \quad\text{for every }\gamma\in\Gamma.
 \tag{10}
\]
Equation (9), including its group law, is part of the data. The
convention in (10) views \(\rho_0(\gamma)\) as the isomorphism
from the transformed gallery back to the original ambient space.

Every such tame representation lifts to a representation
\(\widehat\rho:\Gamma\to\operatorname{GL}_r(\mathcal O)\).
Here is an elementary verification. Having lifted modulo
\(\varpi^n\), choose arbitrary invertible matrix lifts
\(R_\gamma\) to the next quotient, with \(R_1=I_r\).
Write their multiplication defects as
\[
                R_\gamma R_\eta=(1+c(\gamma,\eta))R_{\gamma\eta},
 \qquad
 c(\gamma,\eta)\in
 \operatorname{End}_k(k^r)\otimes_k(\varpi^n/\varpi^{n+1}).
 \tag{11}
\]
Associativity gives
\[
 c(\gamma,\eta)+c(\gamma\eta,\theta)
       =\gamma c(\eta,\theta)+c(\gamma,\eta\theta),
 \tag{12}
\]
where the linear action is conjugation by \(\rho_0(\gamma)\).
Set \(v_\gamma=N^{-1}\sum_\theta c(\gamma,\theta)\).
Averaging (12) yields
\(c(\gamma,\eta)=v_\gamma+\gamma v_\eta-v_{\gamma\eta}\).
Replacing \(R_\gamma\) by \((1-v_\gamma)R_\gamma\)
therefore kills all defects. Completeness gives
\(\widehat\rho\), with the exact prescribed residual matrices.

Choose any such lift \(\widehat\rho\). Because the two actions
commute, the formulas
\[
                  a'_\gamma(x)=\widehat\rho(\gamma)a_\gamma(x)
 \tag{13}
\]
define an actual \(\Gamma\)-action on \(P_{\widehat h}\).
The residual point is fixed by (10). Applying Section 2 proves:

**Equivariant-gallery corollary.** There is a lift
\(\widehat x\in P_{\widehat h}(\mathcal O)\) with
\[
                  \widehat\rho(\gamma)a_\gamma(\widehat x)
                                   =\widehat x
                  \quad\text{for every }\gamma\in\Gamma.
 \tag{14}
\]
One may prescribe any existing representation lift
\(\widehat\rho\); the averaging proof then keeps it fixed.
The endpoint matrices are still exactly \(\widehat h\), and
the original residual gallery and its ambient equivariant structure
are both retained.

The ordinary fixed-scheme theorem is the case
\(\widehat\rho=I_r\). In general (14) is a coherent equivariant
object in the quotient by ambient changes of basis, whereas
\(a_\gamma(\widehat x)=\widehat x\) is a literal fixed point
in the framed scheme. These are different assertions.

## 4. Coarse invariance does not supply the cocycle

For a Schur **undecorated** gallery, its automorphism group is the
scalar group. Arbitrary isomorphisms between the gallery and its
transforms can then fail the cocycle condition by scalars. Tameness
of \(\Gamma\) does not remove this existing multiplicative
obstruction: averaging in Sections 2 and 3 concerns additive
square-zero modules, not \(k^\times\).

For example, in characteristic different from two the matrices
\[
 A=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
 B=\begin{pmatrix}0&1\\1&0\end{pmatrix}
 \tag{15}
\]
give commuting involutions in \(\operatorname{PGL}_2(k)\),
but \(AB=-BA\). No scalar changes of \(A\) and \(B\)
give commuting lifts to \(\operatorname{GL}_2(k)\). Thus a
tame projective action need not be an honest action on the ambient
vector space. This example distinguishes the two kinds of input;
it is not a counterexample arising from a spectral gallery.

For the fully decorated scheme of Section 1, the stabilizer of a
Schur point under the ambient group is trivial: an automorphism
preserving every underlying flag is scalar, and acting identically
on each decorated graded packet makes that scalar one. Consequently,
if the integral action on this decorated scheme commutes with the
ambient action and the residual orbit is invariant, existing residual
isomorphisms in that orbit are unique and automatically satisfy the
cocycle condition. This observation can supply (9)--(10) in that
particular framed setting. It does not supply an integral action
(6) from a geometric symmetry or from an action on undecorated
isomorphism classes.

## 5. The precise descent consequence and its limitations

Suppose \(\widetilde B\to B\) is a finite unramified cover of
a neighborhood of a portion of a collision divisor, with deck group
\(\Gamma\) and \(p\nmid|\Gamma|\).
Assume a geometric trivialization of the gallery problem on this
cover has supplied all the following data:

- a Schur residual reference gallery and a coherent residual deck
  action as in (9)--(10);
- an actual integral action on the fixed-endpoint gallery scheme,
  including its word transports, decorations, and group law;
- chosen boundary matrix lifts satisfying the determinant equation,
  for which this integral action preserves the fixed-target problem;
- a deck-compatible construction of the family sheaf from these
  galleries, using the actual height functions and central attachments.

Then (14) gives a lift with the required deck action. The family sheaf
therefore descends through this finite unramified cover, retaining
its exact residual equivariant data. If the family construction
upstairs has no additional microsupport, the descended sheaf has no
additional microsupport: the cover is a local diffeomorphism, so
this claim can be checked after pulling back to its evenly covered
neighborhoods.

This is a sufficient descent criterion, not a proof that the inputs
hold along every spectral collision divisor. In particular:

- Finiteness of the residue field or of one residual orbit does not
  make an infinite-order integral braid or cut-transport action finite.
- Positive braid coherence identifies different presentations of a
  fixed positive braid. It does not by itself verify the group law
  for geometric parameter loops, cyclic cuts, or conjugations.
- A family of finite-order boundary matrices need not automatically
  be compatible with a prescribed deck action. That compatibility
  is required before the fixed-target theorem applies.
- The proof needs the Schur hypothesis and tame symmetry. It gives
  no general theorem for modular deck groups or for equivariant
  semisimplification of a nonsimple packet gallery.

The first distinction already occurs for a smooth affine line over
\(\mathbf Z_p\): the automorphism \(t\mapsto t+p\) fixes
every residual point and has a trivial action on that special fiber,
but it has no fixed point over \(\mathbf Z_p\). Its integral
action has infinite order. This is a countertest to an inference from
finite residual monodromy, not a claim about an actual gallery braid.

Thus the additional arithmetic obstruction from a **specified tame
finite descent action** vanishes at a Schur gallery. The existence of
that integral finite action remains a geometric question.
