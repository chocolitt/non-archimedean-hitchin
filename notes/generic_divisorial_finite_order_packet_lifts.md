# Finite-order complex coefficients at a general spectral collision divisor

5 September 2026.

This note proves a local coefficient construction for arbitrary packet
multiplicities. At a general point of a spectral collision divisor,
the actual finite-field norm residue can be replaced, without changing
its spectral support or generic microstalk dimensions, by a clean
complex sheaf whose smooth microlocal monodromy has finite order.
The replacement is the semisimplification of its complementary flag
gallery. It need not be the original residual sheaf.

The proof combines two algebraic lifting results with a separate
microsupport estimate for replacement galleries. In particular, it
does not assume that taking a subobject or quotient of a clean
constructible sheaf preserves its microsupport.

## 1. The local geometric hypotheses

Use the bidisk and Puiseux cover
\[
 B=\Delta_z\times S,\qquad D=\{z=0\},\qquad z=w^e.
 \tag{1}
\]
Here \(S\) is a small complex disk. Consider one actual norm-phase
cluster at a general point of a divisorial spectral collision. Its
primitives on the cover are holomorphic functions \(H_i(w,s)\),
permuted by the deck group, with constant active packet dimensions
\(m_i\). Identical primitives are treated as one packet. After the
usual common scalar subtraction, they satisfy
\[
 H_i(0,s)=0,\qquad
 \partial_wH_i=e w^{e-1}P_i(w,s),\qquad
 P_i(0,s)=P_0(s).
 \tag{2}
\]
The last equality means that this is a cluster of coincident full
cotangent values, not merely coincident tangential restrictions.
The primitives' tangential restrictions have already been removed.

After deleting the discrete parameters where a first nonzero Puiseux
coefficient vanishes, every difference has the form
\[
 H_i-H_j=w^{n_{ij}}U_{ij}(w,s),\qquad U_{ij}\ne0.
 \tag{3}
\]
The [generic-divisor reduction](generic_divisorial_norm_residue_puiseux_reduction.md)
proves these hypotheses for actual spectral collision clusters,
without assuming normality or reducedness of the spectral cycle.
Distinct central cotangent values are first separated by the actual
norm-block splitting. The construction is then applied separately
to their clusters and to their central norm phases.

Choose one regular angular cut valid throughout the smaller bidisk.
The actual height-order diagrams have a fixed based positive block
braid containing a full twist. Their changes of presentation use
the coherent integral positive-braid maps. At a multiple height
coincidence the surviving partial flags are those of the common
block reversal. These are the geometric and coherence conclusions
of the [Puiseux-family theorem](bidisk_puiseux_gallery_coherent_witt_lifts.md).

Let \(G\) denote one reference actual closed complementary gallery
over the finite residue field \(k\). Its ambient dimension is
\(N=\sum_i m_i\). At \(z=0\), its ordinary phase-residue sheaf
has stalk \(k^N\) for negative height and zero for nonnegative
height. These strict central attachments are retained below.

## 2. Replacement galleries are clean in this cluster

Subtract the additional common holomorphic function \(zP_0(s)\)
and put
\[
 \widetilde H_i=H_i-zP_0(s).
\]
Equation (2) and integration in \(w\) give
\[
 \widetilde H_i\in w^{e+1}\mathcal O,\qquad
 \partial_z\widetilde H_i=P_i-P_0=O(|w|),\qquad
 \partial_s\widetilde H_i=O(|w|^{e+1}).
 \tag{4}
\]
The derivatives in this formula are taken on the labeled sheets
over \(z\ne0\). Their bounds are uniform on smaller products.
Subtracting a common primitive does not change any height ordering,
crossing, braid, or packet identification.

**Clean replacement lemma.** Replace the reference gallery by any
closed complementary gallery over a finite field with the same
packet dimensions. Transport it coherently through the same based
family presentations. With the unchanged strict heights and central
attachments, the resulting ordinary sheaf has no additional
microsupport. Its generic microstalk dimensions are the packet
dimensions.

The assertion also holds for a gallery whose packet dimensions are
smaller, with zeros allowed; its support is the union of the packets
that remain.

**Proof.** Write \(V\) for the replacement ambient vector space and
\(\mathcal F\subset V_{B\times\mathbb R}\) for the assigned
strict-threshold sheaf. Off \(D\), a single crossing is a change
between complementary subspaces in a common quotient. A multiple
crossing is a reduced block reversal and has its canonical common
decomposition. The coherent family formulas therefore give, locally
at every point off \(D\), one decomposition in which
\[
 \mathcal F\simeq
       \bigoplus_i (V_i)_{\{t<\operatorname{Re}\widetilde H_i\},!}.
 \tag{5}
\]
This is a local assertion about the whole nearby family, including
the loci where different braid presentations meet. It follows from
the common-quotient decomposition for those presentations; it is
stronger than checking the sheaf separately on transverse slices.
Equation (5) gives exactly the desired positive front conormals off
\(D\).

For a nonzero \(v\in V\), define its membership threshold
\(\phi_v(x)\) by
\[
       v\in\mathcal F_{(x,t)}\quad\Longleftrightarrow\quad
                                      t<\phi_v(x).
 \tag{6}
\]
In a decomposition (5), \(\phi_v\) is the minimum of the heights
of the nonzero components of \(v\). At a crossing the surviving
partial flag is common to both sides, so these thresholds agree
continuously. At \(D\) every threshold is zero. Equation (4)
implies that on a tube \(|z|<\eta\), each \(\phi_v\) has a
Lipschitz bound \(L_\eta\) with \(L_\eta\to0\). One can
integrate the off-divisor bound along paths avoiding the real
codimension-two set \(D\), with lengths arbitrarily close to a
straight segment, and then use continuity at endpoints on \(D\).
The estimate is uniform in \(v\); there are only finitely many
vectors because the coefficient field is finite.

For a subspace \(A\subset V\), let
\[
 U_A=\{(x,t):A\subset\mathcal F_{(x,t)}\}.
\]
For nonzero \(A\), this is the strict subgraph of
\(h_A=\min_{v\in A\setminus\{0\}}\phi_v\), which has the
same Lipschitz bound. Set \(U_0=B\times\mathbb R\). The finite
augmented bar complex
\[
 C_q=\bigoplus_{A_0\subsetneq\cdots\subsetneq A_q\subset V}
                    (A_0)_{U_{A_q},!}
                      \longrightarrow\mathcal F
 \tag{7}
\]
is a resolution. At a stalk its indexing poset is the subspace
poset of that stalk, with that stalk as terminal object, and the
augmentation is the ordinary derived-colimit resolution.

The strict-subgraph cone estimate consequently gives
\[
 \operatorname{SS}(\mathcal F)
       \subset\{(x,t;\xi,\tau):\tau\ge0,
                                      |\xi|\le L_\eta\tau\}.
 \tag{8}
\]
This is precisely the finite bar argument in
[the norm-sheaf estimate, Section 2](clean_harmonic_norm_microsupport_arbitrary_spectra.md#2-the-cone-estimate-does-not-require-constructibility-in-advance),
applied directly to vector subspaces. The underlying sheaf cone
criterion is [Schapira, Lemmas 2.3--2.4](https://arxiv.org/pdf/2505.10364).
Letting \(\eta\to0\), the only possible nonzero covector on
the central front is a positive multiple of \(dt\). At other
heights on \(D\) the sheaf is locally constant. Restoring the
common scalar heights translates this ray to the ray of the
common full spectral covector. Closedness of microsupport and
(5) give the reverse inclusion wherever a packet is present.
This proves the claim, including parameter covectors. \(\square\)

No preservation-of-microsupport theorem for arbitrary subquotients
is used. This lemma is the reason gallery semisimplification is
legitimate in this particular local geometry.

## 3. Algebraic semisimplification retains the required multiplicities

The [strict-gallery theorem](complementary_gallery_abelian_category.md)
proves that closed complementary galleries for this positive braid
form an abelian category of finite length when packet dimensions
are allowed to vary and be zero. Every morphism is strict for every
flag. In particular, the packet-vector-space functors and the
boundary-monodromy functors are exact.

Take a composition series of \(G\), and put
\[
                           G^{\mathrm{ss}}=\bigoplus_a S_a,
 \tag{9}
\]
where the \(S_a\) are its simple quotients. At every packet,
the sum of the dimensions of the \(S_a\) is the original
dimension \(m_i\). At every normalization component the boundary
representations of \(G\) and \(G^{\mathrm{ss}}\) have the same
characteristic polynomial. They need not have the same Jordan
form, and the boundary of an individual \(S_a\) can be
nonsemisimple. The explicit two-packet example in Section 6 of
that note has simple gallery and boundary \(I+E_{12}\).

Coherent positive-braid transport is an equivalence of these
abelian categories, hence exact. Transporting the chosen (9)
therefore gives a compatible replacement family. Its cleanliness
follows from Section 2, and its spectral multiplicities are the
original ones by exactness of the packet functors.

## 4. Lift each simple gallery with finite-order boundary matrices

For a simple gallery \(S_a\), its endomorphism ring is a finite
division ring, hence a finite field \(k_a\). Every flag is
\(k_a\)-linear. Regarded over \(k_a\), the gallery is Schur:
its full common flag-preserving endomorphism algebra is \(k_a\).
Remove its zero-dimensional strands when applying the following
nonfolded-gallery theorem. Removing zero strands leaves all
nonzero packet transports unchanged; reinsert the zero strands
and their stationary crossings after lifting.

Choose the normalization-extending half-form convention. On a
packet cycle \(C\) of length \(e_C\), its normalized boundary
matrix is
\[
 \rho_{a,C}=\bar\epsilon_C M_{a,C},\qquad
                       \epsilon_C=(-1)^{e_C-1},
 \tag{10}
\]
where \(M_{a,C}\) is literal quotient transport and the sign is
scalar on the packet. The [colored determinant calculation](colored_schur_gallery_prescribed_matrix_witt_lifts.md#normalized-matrix-targets)
gives
\[
                         \prod_C\det\rho_{a,C}=1.
 \tag{11}
\]
If there is no nonzero crossing, a Schur gallery has total rank
one and its boundary transport is the identity; lift it constantly.

The [finite-order matrix lemma](complementary_gallery_abelian_category.md#8-a-finite-order-matrix-lift-with-controlled-determinant)
gives, for every remaining boundary matrix, an exact lift
\(\widehat\rho_{a,C}\) satisfying
\[
 \widehat\rho_{a,C}\text{ has finite order},\qquad
 \det\widehat\rho_{a,C}=[\det\rho_{a,C}].
 \tag{12}
\]
All these lifts can be taken over
\(\mathcal O_a=W(k_a)[\zeta_{p^n}]\), with one sufficiently
large \(n\). For completeness, the matrix construction replaces
each rational-canonical block \(f(T)^d\) by a polynomial whose
roots are the conjugate Teichmuller roots of \(f\), each multiplied
by \(d\) distinct \(p\)-power roots of unity with product one.
These roots coalesce after reduction, preserving the whole Jordan
block, but are distinct roots of unity in characteristic zero.
The companion matrix has finite order and exactly the determinant
in (12). Frobenius descent retains the original residue field.

Set \(\widehat M_{a,C}=\epsilon_C^{-1}\widehat\rho_{a,C}\).
Equation (11) and the integral permutation signs imply
\[
 \prod_C\det\widehat M_{a,C}
        =(-1)^{\sum_t a_tb_t},
 \tag{13}
\]
where \(a_t,b_t\) are the crossing packet dimensions over
\(k_a\). The [colored Schur lifting theorem](colored_schur_gallery_prescribed_matrix_witt_lifts.md)
therefore lifts the exact gallery \(S_a\) over \(\mathcal O_a\)
with these exact based boundary matrices. It works for every
complete DVR and every residue characteristic, including two.

Put \(\mathcal O=W(k)[\zeta_{p^n}]\). Restrict scalars from
\(\mathcal O_a\) to \(\mathcal O\), and take the direct sum
over \(a\). Each extension \(\mathcal O_a/\mathcal O\) is
finite unramified of degree \([k_a:k]\). Thus free packet
modules and their complements stay free, with their original
dimensions over \(k\), and reduction gives exactly (9) over
\(k\). Quotient transports commute with restriction of scalars;
finite-order monodromy remains finite order. No enlargement of
the residue field is necessary.

For clarity, restriction of scalars is compatible with the
determinant signs: its norm sends a scalar sign to its
\([k_a:k]\)-th power, whereas a crossing of underlying packet
dimensions multiplies the exponent \(a_tb_t\) by
\([k_a:k]^2\). These exponents agree modulo two.

## 5. The complete local sheaf and passage to complex coefficients

Transport the lifted reference gallery through the integral coherent
family maps. Those maps preserve the full matrix quotient transports,
as proved in Section 6 of the colored Schur note. Keep every actual
height, all common partial flags, and the original strict central
attachments. This constructs one ordinary \(\mathcal O\)-sheaf
on the full bidisk times the height interval, with finite free
stalks and derived reduction equal to the clean replacement family
of Sections 2--3.

Its finite perfect Morse complexes reduce to those of that family.
Where the latter vanish, Nakayama gives vanishing over the DVR and
its fraction field. Thus the lifted sheaf has no additional
microsupport, including covectors in the parameter directions.
On each regular front its microstalk is a free packet of the
specified rank, so every original generic multiplicity remains.

The construction uses a finite subanalytic diagram with finitely
many coefficient matrices. Take a finitely generated
characteristic-zero field containing their entries, the matrices
used for the finite-order relations, and the relevant roots of
unity. Embed it in \(\mathbb C\). The diagram's linear exactness,
complement conditions, finite-order identities, and generic ranks
are preserved under extension of fields. This gives the asserted
complex constructible sheaf.

Every punctured normalization component on this product is
\(\Delta^*\times S\), with fundamental group \(\mathbb Z\).
Its boundary matrix therefore specifies its whole smooth local
system, and finite order of that matrix means finite monodromy
of that local system.

**Local theorem.** At a general point of a divisorial collision of
the spectral cycle of a p-adic local system, every actual norm-phase
cluster admits a clean complex constructible replacement with the
same support and every generic microstalk dimension, and with
finite-order smooth microlocal monodromy. There is no restriction
on the residue prime or on packet multiplicities. Its integral
model reduces to the gallery semisimplification of the actual
residue. If the actual gallery is already Schur, the construction
can retain its exact original residue instead.

Finite order is unchanged by replacing the specified half-form
object by an integral sign twist. The determinant-normalized
lifting statement itself uses the convention in (10); it does
not assert a global choice of half-form object.

## 6. Remaining limitations for the projective objective

This is a local result over a contractible parameter disk. A
semisimplification and a finite-order matrix lift are not a canonical
coefficient functor. The result does not identify local replacements
on overlaps along a global singular divisor or control its other
fundamental-group generators.

For a nonsimple gallery the reduction is generally changed; equality
of the boundary characteristic polynomials does not recover the
original boundary Jordan forms or singular extension maps. The
theorem gives finite-order smooth complex coefficients, not a
prescribed characteristic-zero representation of an arbitrary
finite group.

Exceptional surface germs where collision divisors meet or the
Puiseux orders change are not handled by the product argument.
Real-to-holomorphic microlocal comparison, global untwisting, and
a global coherent quantization lattice also remain necessary for
the proposed realization route. The unrestricted projective
spectral-realization objective is therefore still unproved.
