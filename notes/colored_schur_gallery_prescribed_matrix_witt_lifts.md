# Colored Schur galleries with prescribed matrix monodromy

5 September 2026.

This note extends the decorated full-flag calculation in
[the prescribed-boundary theorem](closed_gallery_prescribed_monodromy_witt_lifts.md)
to packets of arbitrary positive dimensions. At a **Schur** colored
gallery, any prescribed lifts of the boundary monodromy matrices are
realized over a complete DVR, provided their total determinant has the
required exact sign. The proof is integral and works in every residue
characteristic. It does not require a full-twist hypothesis.

The Schur condition concerns endomorphisms preserving every partial
flag, not only endomorphisms of the decorated flags. A full twist does
not imply that condition for packets. Section 7 gives an elementary
countertest to dropping it.

## 1. The exact colored gallery and its decorations

Let \(k\) be a field and let \(V\) have dimension \(r\). A partial
flag of type \(\mathbf m=(m_1,\ldots,m_s)\), with all \(m_j>0\), is
\[
 0=F_0\subset F_1\subset\cdots\subset F_s=V,
 \qquad \dim(F_j/F_{j-1})=m_j.
 \tag{1}
\]
Its decoration is a basis of each graded packet \(F_j/F_{j-1}\).
Over a ring, all flag terms and all graded packets are locally free
direct summands; our DVR-valued points have free packets with actual
bases. Writing \(G=\operatorname{GL}_r\), the scheme of decorated
flags is \(G/U_{\mathbf m}\), where \(U_{\mathbf m}\) is the
unipotent radical of the corresponding parabolic. Equivalently it is
the product of the graded frame bundles over the partial-flag scheme.
In particular it is a smooth scheme over \(\mathbf Z\).

At a crossing of adjacent packets of dimensions \(a,b\), the common
rank-\(a+b\) quotient \(W\) has an old subspace \(A\) of rank
\(a\) and a new subspace \(B\) of rank \(b\), with
\(W=A\oplus B\). The ordered dimensions change from \((a,b)\)
to \((b,a)\). All other terms of the flags agree. Transport their
graded bases by the actual quotient maps
\[
 A\longrightarrow W/B,
 \qquad W/A\longrightarrow B,
 \tag{2}
\]
the first being inclusion followed by projection and the second the
inverse of the projection from \(B\). Unaffected graded bases are
unchanged. No sign is inserted in these linear maps.

Consider a closed sequence of such nonfolded complementary crossings,
\[
 F^{(0)},F^{(1)},\ldots,F^{(\ell)}=F^{(0)}.
 \tag{3}
\]
The intermediate partial-flag types may differ. The final ordered
dimension sequence is required to equal the initial one. The packet
permutation \(\sigma\) therefore preserves dimensions on its cycles.
We assume \(\ell>0\) until the empty-word discussion in Section 7.

Transport an initial decoration through (3). There is a unique
endpoint multiplier
\[
 \widetilde F^{(\ell)}=\widetilde F^{(0)}h,
 \qquad h=(h_1,\ldots,h_s)\in L(k),
 \qquad L=\prod_{j=1}^s\operatorname{GL}_{m_j}.
 \tag{4}
\]
Right multiplication means multiplying the ordered graded basis by
the indicated matrix. This right Levi action commutes with the left
\(G\)-action. It does not change the underlying partial flag.

Let \(a_t,b_t\) be the crossing dimensions at step \(t\), and set
\[
 \varepsilon_t=(-1)^{a_tb_t},\qquad
 \varepsilon=\prod_{t=1}^{\ell}\varepsilon_t.
 \tag{5}
\]
The determinant volume of a decorated flag is the wedge of any
adapted lifts of all its graded bases. Moving a basis of size \(a\)
past a basis of size \(b\) changes this volume by \((-1)^{ab}\).
Consequently the literal transport (2) gives
\[
 \operatorname{vol}(\widetilde F^{(t)})
   =\varepsilon_t\operatorname{vol}(\widetilde F^{(t-1)}),
 \qquad \det h=\varepsilon.
 \tag{6}
\]
Here \(\det h\) means \(\prod_j\det h_j\). The sign is an
integer unit before any reduction; characteristic two does not remove
the corresponding equality in a mixed-characteristic lift.

## 2. Compatible decorated crossings are smooth integral orbits

For a partial flag \(F\), put
\[
 \mathfrak p_F=\{X:X(F_j)\subset F_j\text{ for all }j\},
 \qquad
 \mathfrak n_F=\{X:X(F_j)\subset F_{j-1}\text{ for all }j\}.
 \tag{7}
\]
The first is its parabolic Lie algebra; the second is the Lie algebra
of the group acting identically on every graded packet.

For fixed adjacent dimensions \(a,b\), the scheme \(R_{a,b}\)
of decorated pairs satisfying (2) is a single diagonal \(G\)-orbit.
Indeed, choose the transported bases of \(A\) and \(B\) in
\(W=A\oplus B\), and extend them to an adapted ambient basis.
Both decorated flags then become the standard swapped pair. Its
stabilizer is \(U_F\cap U_{F'}\), and
\[
 R_{a,b}\simeq G/(U_F\cap U_{F'}).
 \tag{8}
\]
For the standard pair, this intersection consists of block upper
unipotent matrices with the changing \(a\)-by-\(b\) block omitted.
It is a smooth split unipotent group over \(\mathbf Z\).
One can also see smoothness without a quotient argument: over a first
decorated flag, choose a complement to \(A\) in \(W\); this is
locally an affine space of dimension \(ab\), and its decoration is
then forced by (2). Thus \(R_{a,b}\) is smooth over \(\mathbf Z\)
and is a locally closed subscheme of the product of the two decorated
flag schemes.

Let \(\mathfrak g=\operatorname{End}_k(V)\). Left translation
identifies the tangent space at a decorated flag with
\(\mathfrak g/\mathfrak n_F\). The orbit tangent is the image of
\(X\mapsto(X,X)\), so the normal space at a compatible pair is
\[
 N_{F,F'}=\mathfrak g/(\mathfrak n_F+\mathfrak n_{F'}),
 \tag{9}
\]
with normal projection given by the difference of the two left tangent
vectors. This also describes the error of a lifted pair across a
small square-zero extension. To check this, compare the lifted pair
with any lift in the smooth orbit; changing that orbit lift changes
the comparison only by its tangent space. In particular, vanishing of
the normal error is sufficient to satisfy the crossing equation to
that order.

## 3. The cyclic derivative with a fixed Levi matrix

Fix the full matrix \(h\) in (4), and vary only the first \(\ell\)
decorated flags, setting the last one equal to the first times \(h\).
In left tangent coordinates the last variable is exactly the first
variable. There is **no** \(\operatorname{Ad}_h\) correction: this
is the equality
\((1+uX)(\widetilde F^{(0)}h)=((1+uX)\widetilde F^{(0)})h\),
where \(u^2=0\). The underlying final flag, and hence its
\(\mathfrak n\), also equals the initial one.

Writing \(\mathfrak n_t=\mathfrak n_{F^{(t)}}\) and reading
indices cyclically, the derivative of the crossing equations is
\[
 \delta:\bigoplus_{t=0}^{\ell-1}\mathfrak g/\mathfrak n_t
 \longrightarrow
 \bigoplus_{t=0}^{\ell-1}
           \mathfrak g/(\mathfrak n_t+\mathfrak n_{t+1}),
 \qquad (X_t)\longmapsto(X_{t+1}-X_t).
 \tag{10}
\]
The full matrix trace pairing is perfect over every field, and
\(\mathfrak n_t^\perp=\mathfrak p_t\). The dual edge space is
therefore \(\mathfrak p_t\cap\mathfrak p_{t+1}\). The dual
map takes its edge labels \(Y_t\) to \(Y_{t-1}-Y_t\) at the
vertices. Its kernel consists exactly of one constant endomorphism
preserving every partial flag.

**Differential proposition.** For a closed decorated partial-flag
gallery with its full endpoint multiplier fixed,
\[
 (\operatorname{coker}\delta)^\vee
     =\mathcal A_F:=\bigcap_t\mathfrak p_t.
 \tag{11}
\]
In particular, if \(\mathcal A_F=kI_V\), then
\[
 \operatorname{im}\delta
   =\ker\left(\bigoplus_t N_{F^{(t)},F^{(t+1)}}
                    \xrightarrow{\ \sum_t\operatorname{tr}\ } k\right).
 \tag{12}
\]
The trace functional is well defined because the strictly lowering
spaces have trace zero. It is nonzero: put a matrix unit of trace one
on any one edge. No use is made of a trace splitting by division by
\(r\), nor of the Killing form on a special-linear Lie algebra.

## 4. Schur lifting with a prescribed endpoint matrix

Let \(\mathcal O\) be a complete DVR with uniformizer \(\varpi\)
and residue field \(k\). Suppose the gallery (3) is Schur,
\(\mathcal A_F=kI_V\), and fix an arbitrary lift
\(\widehat h\in L(\mathcal O)\) of (4) satisfying
\[
                         \det\widehat h=\varepsilon.
 \tag{13}
\]

**Theorem.** There is a lift of the exact original decorated gallery
over \(\mathcal O\), with compatible transports (2) and endpoint
\(\widetilde F^{(\ell)}=\widetilde F^{(0)}\widehat h\).
The statement applies to \(\mathcal O=W(k)\) for every finite
field \(k\), including characteristic two and primes dividing any
packet dimension.

**Proof.** Suppose a compatible lift has been constructed modulo
\(\varpi^n\). Smoothness of all the decorated flag schemes gives
arbitrary lifts of its vertices modulo \(\varpi^{n+1}\); define
the last endpoint using \(\widehat h\). The errors of the edges
are elements
\[
 e_t\in N_{F^{(t)},F^{(t+1)}}
                  \otimes_k(\varpi^n/\varpi^{n+1}).
\]
The determinant ratio
\[
 R_t=\frac{\operatorname{vol}(\widetilde F^{(t+1)})}
              {\varepsilon_{t+1}\operatorname{vol}(\widetilde F^{(t)})}
\]
equals one on the compatible crossing orbit. Its first-order normal
derivative is the trace, so \(R_t=1+\operatorname{tr}(e_t)\)
in this square-zero extension. The exact telescoping identity is
\[
                    \prod_t R_t=\frac{\det\widehat h}{\varepsilon}=1.
 \tag{14}
\]
It gives \(\sum_t\operatorname{tr}(e_t)=0\). Equation (12)
now supplies vertex corrections canceling every edge error without
changing the endpoint multiplier or the previous reduction.

Repeat. Choose affine neighborhoods of the original residual vertices
in their decorated flag schemes. The compatible coordinate sequences
converge in \(\mathcal O\). Their incidence equations hold by
separatedness of the \(\varpi\)-adic topology, and the required
complement determinants remain units. This gives actual
\(\mathcal O\)-valued decorated flags. \(\square\)

## 5. Prescribing boundary matrices, with their order retained

Use the initial graded bases to identify each packet with \(k^{m_j}\),
and let \(T_j\) denote one-turn transport from packet \(j\) to
packet \(\sigma(j)\). With the convention (4), its matrix is
\(h_{\sigma(j)}\). For a cycle
\[
 C=(j_0,j_1,\ldots,j_{e-1}),\qquad j_{a+1}=\sigma(j_a),
\]
the raw monodromy based at packet \(j_0\), in its chosen basis, is
\[
             M_C=h_{j_0}h_{j_{e-1}}\cdots h_{j_1}
                   \in\operatorname{GL}_{m_{j_0}}(k).
 \tag{15}
\]
This is an ordered matrix product, not a product in an abelian group.
Changing the basis at \(j_0\) conjugates \(M_C\). In particular,
\[
                         \prod_C\det M_C=\det h=\varepsilon.
 \tag{16}
\]

**Matrix-monodromy corollary.** Under the Schur hypothesis, prescribe
matrices \(\widehat M_C\in\operatorname{GL}_{m_C}(\mathcal O)\)
reducing to the actual based matrices (15). If
\[
                          \prod_C\det\widehat M_C=\varepsilon,
 \tag{17}
\]
then the original colored gallery has a lift with exactly these based
raw boundary matrices.

To prove this, for each cycle choose arbitrary lifts of all the factors
in (15) except \(h_{j_0}\). Their ordered product is invertible;
define \(\widehat h_{j_0}\) to be \(\widehat M_C\) times its
inverse. Its reduction is the required \(h_{j_0}\). Equation (17)
gives (13), so the theorem applies. This realizes specified based
matrices, and consequently also their specified conjugacy classes.
No commutativity or scalar nature of the endpoint blocks is needed.

## 6. Integral braid transports preserve these matrix transports

The complementary block braid maps of
[the coherence note](positive_braid_gallery_coherence_over_Z.md)
preserve more than the partial flags. In a three-block relation, the
opposite endpoint flags give \(W=A\oplus B\oplus C\). Each map
(2), throughout either reduced reversal, identifies the relevant
graded packet with this same summand. The two composites on each
packet agree as actual linear maps, including their entire bases.
Disjoint commuting swaps have the same property. There is no extra
sign on these linear maps; the signs in (5) concern their ordered
determinant volumes.

Thus the coherent integral positive-braid maps also preserve the raw
matrix local systems, with their packets and cycles identified by
the strands. This is an algebraic compatibility statement. Applying
it to a sheaf on a parameter family still requires the actual
geometric gallery identification, a fixed cut or controlled cut
transport, and the central attachment checks.

### Normalized matrix targets

Suppose a specified integral smooth normalization changes the raw
matrix on a packet cycle of length \(e_C\) by
\[
 \rho_C=\bar\epsilon_C M_C,\qquad
                   \epsilon_C=(-1)^{e_C-1}.
 \tag{18}
\]
The sign acts as a scalar on its entire packet of dimension \(m_C\).
This is the normalization-extending relative half-form convention of
[the sign note](puiseux_normalization_half_form_monodromy_sign.md).
Using a different extension convention requires its actual signs.

Expand each packet into \(m_C\) internally ordered formal labels,
only for this permutation calculation. A crossing of sizes \(a,b\)
exchanges \(ab\) pairs of labels. A packet cycle of length \(e_C\)
becomes \(m_C\) label cycles, each of length \(e_C\). Hence
\[
                \prod_C\epsilon_C^{m_C}=\varepsilon,
 \qquad                   \prod_C\det\rho_C=1\quad\text{in }k.
 \tag{19}
\]
No internal refinement of the actual sheaf or gallery is used.

Assume now that \(k\) is finite and that \(\mathcal O\) is a
complete mixed-characteristic DVR with this residue field and its
coefficient map \(W(k)\to\mathcal O\). Choose any matrix lifts
\(\widehat\rho_C\) of the normalized residual matrices such that
\[
                    \det\widehat\rho_C=[\det\rho_C],
 \tag{20}
\]
where brackets denote Teichmuller lifting of the scalar determinant.
Then the raw targets
\(\widehat M_C=\epsilon_C^{-1}\widehat\rho_C\) satisfy (17),
because their total determinant is
\[
 \left(\prod_C\epsilon_C^{m_C}\right)^{-1}
          \left[\prod_C\det\rho_C\right]=\varepsilon.
 \tag{21}
\]
The Schur theorem consequently realizes all these specified normalized
matrix targets, including at residue characteristic two. More generally
it suffices that their total determinant be one. Existence of targets
with an additional property, such as finite order, is a separate matrix
construction; there is no entrywise Teichmuller assertion about matrices.

## 7. What the theorem does not say

The common-endomorphism algebra need not be scalar or even commutative
for partial flags. Opposite partial flags put it inside
\(\prod_j\operatorname{End}(D_j)\), whose factors have the packet
dimensions; they do not put it inside \(k^r\). Consequently the
full-flag idempotent argument cannot automatically make every colored
full-twist gallery Schur.

There is a concrete countertest to an unrestricted determinant-only
claim. Take two packets of equal dimension \(m\ge2\) and word
\(\sigma_1^2\). A closed gallery is just two complementary
subspaces \(A,B\), followed by \(A\) again. The two raw packet
monodromies are identically the identity, over every coefficient
ring, since both compositions in (2) are identities on the fixed
summands. Its common algebra is
\(\operatorname{End}(A)\times\operatorname{End}(B)\).
The targets
\[
             \widehat M_A=I+\varpi E_{12},\qquad
             \widehat M_B=I
\]
reduce to its actual monodromies and have total determinant one,
the correct sign \((-1)^{2m^2}\), but cannot occur in any lift of
this word. This does not refute a particular finite-order or
normalization-corrected target: it shows exactly why the Schur
hypothesis is substantive for arbitrary prescribed matrices.

For an empty word the monodromy is the identity on every packet, not
an arbitrary matrix of determinant one. In the Schur case an empty
word is possible only in total rank one; its target must be one.
It is handled directly, outside the nonempty cyclic derivative.

The result does not supply a canonical Teichmuller lift of a matrix
representation, or an additive coefficient functor from finite
fields to characteristic zero. A prescribed finite-group action,
global parameter monodromy, integral half-form normalization, and a
comparison with holomorphic quantization remain separate questions.
No global spectral-realization consequence is asserted here.
