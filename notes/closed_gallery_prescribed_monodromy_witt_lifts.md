# Closed flag galleries with prescribed boundary monodromy

5 September 2026.

**Packet extension.** The [colored Schur theorem](colored_schur_gallery_prescribed_matrix_witt_lifts.md)
now realizes prescribed matrix monodromy for arbitrary packet dimensions
when the common flag endomorphisms are scalars. For arbitrary actual
galleries at a general collision divisor, a
[finite-order complex replacement](generic_divisorial_finite_order_packet_lifts.md)
is available after gallery semisimplification. That replacement preserves
spectral multiplicities but need not retain the original residue diagram.

We prove that an actual closed full-flag gallery whose positive word
contains a full twist can be lifted over \(W(k)\) with prescribed
boundary units, provided the exact determinant/sign constraint holds
on each common invariant summand. Every original flag occurrence is
recovered after reduction. The argument works in every characteristic
and does not divide by any rank.

The boundary units use the literal associated-graded quotient
transport. A geometric conversion from this convention to a fixed
integral spin normalization is a separate input. Its sign requirement
is isolated in Section 7.

## 1. Flags, decorations, and the actual crossing transport

Let \(V\) have dimension \(r\) over a field \(k\). Fix a positive word
\(\beta=\sigma_{i_1}\cdots\sigma_{i_\ell}\) and a closed full-flag
gallery
\[
 F_0,F_1,\ldots,F_\ell=F_0,
 \qquad \operatorname{pos}(F_{a-1},F_a)=s_{i_a}.
 \tag{1}
\]
The relative position is exactly the simple reflection: at the
changing rank the two lines in the common rank-two quotient are
complementary. Folds are not allowed.

A decorated full flag is a full flag together with a nonzero vector
in each of its one-dimensional associated-graded spaces. Over a ring,
the flag terms are free direct summands and each decoration is a basis
of the corresponding free rank-one quotient. The space of decorated
flags is \(G/U\), where \(G=\operatorname{GL}_r\) and \(U\) is the
strict upper-unipotent subgroup for a reference flag.

At a crossing of rank \(i\), put
\[
 W=F_{i+1}/F_{i-1},\qquad
 L=F_i/F_{i-1},\qquad L'=F'_i/F_{i-1}.
\]
Transport the two graded frames by
\[
               L\longrightarrow W/L',
       \qquad W/L\longrightarrow L',
 \tag{2}
\]
where the first map is inclusion followed by projection and the
second is the inverse of \(L'\longrightarrow W/L\). All other
graded frames are unchanged. The strands exchange their positions,
so that a frame follows its strand. No extra sign is inserted in (2).

This is the crossing transport defined by the injective sheaf
diagram: the cone map for the square with stalks \(0,L,L',W\)
induces \(L\longrightarrow W/L'\). See
[Shende--Treumann--Zaslow, Definition 5.1, Proposition 6.2, and Corollary 6.5](https://arxiv.org/pdf/1402.0490).
The source states the flag description over fields; (2) and the
complementary-free-module arguments below define its integral version
directly. The rank-two calculation, including its sign, is recorded in
[rank_two_gallery_fixed_boundary_monodromy.md](rank_two_gallery_fixed_boundary_monodromy.md).

Choose a decoration \(\widetilde F_0\) of \(F_0\) and transport it
successively through (1). At the endpoint,
\[
                       \widetilde F_\ell=\widetilde F_0\,h,
             \qquad h=(h_1,\ldots,h_r)\in(k^\times)^r.
 \tag{3}
\]
Right multiplication by \(h\) means multiplying the frame in the
\(j\)-th graded quotient by \(h_j\).

Let \(\pi\in\mathfrak S_r\) be the permutation of the braid, and let
\(\mathcal C\) be its set of cycles. Following a strand through the
number of turns needed to close it gives the raw boundary monodromy
\[
                         \mu_C=\prod_{j\in C}h_j
                         \qquad(C\in\mathcal C).
 \tag{4}
\]
Rescaling the initial graded frames changes \(h_j\) by ratios of
successive rescalings on its permutation cycle. Thus (4) is
independent of the initial decorations.

The wedge of the graded frames is a well-defined nonzero element
\(\operatorname{vol}(\widetilde F)\in\det V\): choose any lifts to
an adapted basis and take its wedge. Transport (2) exchanges two
complementary framed lines and therefore gives
\[
           \operatorname{vol}(\widetilde F_a)
                         =-\operatorname{vol}(\widetilde F_{a-1}).
 \tag{5}
\]
Consequently
\[
                  \prod_{C\in\mathcal C}\mu_C
                   =\prod_{j=1}^r h_j=(-1)^\ell.
 \tag{6}
\]
These identities hold over any commutative ring where the flags
and decorations are defined.

## 2. The crossing orbit and its normal space

For a flag \(F\), write
\[
 \mathfrak b_F=\{X\in\operatorname{End}(V):X(F_j)\subset F_j\},
 \qquad
 \mathfrak n_F=\{X:X(F_j)\subset F_{j-1}\}.
 \tag{7}
\]
Thus \(\mathfrak b_F\) preserves the flag and \(\mathfrak n_F\)
strictly lowers it. Write \(U_F\) for the unipotent subgroup fixing
all its graded frames.

Let \(R_i\subset(G/U)\times(G/U)\) be the scheme of decorated
pairs in relative position \(s_i\) whose frames obey (2).
It is a single diagonal \(G\)-orbit. Indeed, in the common
rank-two quotient choose the two complementary framed lines as a
basis; extending to adapted bases makes the pair the standard
decorated pair. Its stabilizer is \(U_F\cap U_{F'}\), so
\[
                         R_i\simeq G/(U_F\cap U_{F'}).
 \tag{8}
\]
For the standard pair the intersection is the upper-unipotent
group with the one changing simple-root coordinate omitted.
It is smooth, of dimension \(r(r-1)/2-1\), over \(\mathbb Z\).
Thus (8) gives a smooth locally closed orbit in the smooth
decorated-pair space, over \(\mathbb Z\).

Put \(\mathfrak g=\operatorname{End}_k(V)\). Left infinitesimal
translation identifies the tangent space at a decorated flag with
\(\mathfrak g/\mathfrak n_F\). At a compatible pair, the tangent
map of the diagonal orbit is induced by \(X\mapsto(X,X)\).
Its normal space is therefore
\[
                       N_{F,F'}=
                          \mathfrak g/(\mathfrak n_F+\mathfrak n_{F'}),
 \tag{9}
\]
via the difference of the two infinitesimal translations.

Smoothness is used here, not merely a tangent-space dimension
calculation. For a lift across a square-zero coefficient
extension, failure to remain in this smooth crossing orbit has a
well-defined class in its normal space tensored with the extension
ideal. Modifying the two decorated flags changes that class by the
normal projection of the difference of their tangent vectors.
One can obtain this description by choosing a lift in \(R_i\)
and comparing it with the given lift in the smooth ambient pair
space; changing the chosen lift in \(R_i\) changes the comparison
only by a tangent vector to \(R_i\).

## 3. The all-characteristic differential lemma

Fix the multiplier \(h\) in (3), and regard the \(\ell\)
decorated flags \(\widetilde F_0,\ldots,\widetilde F_{\ell-1}\)
as variables. The last crossing uses
\(\widetilde F_\ell=\widetilde F_0h\).
Right multiplication by \(h\) commutes with left \(G\)-translation.
Consequently the infinitesimal variable at this last endpoint is
the same \(X_0\) as at the initial endpoint.

With indices taken modulo \(\ell\), the derivative of all the
crossing constraints is
\[
 \delta:\ \bigoplus_{a=0}^{\ell-1}\mathfrak g/\mathfrak n_a
  \longrightarrow
  \bigoplus_{a=0}^{\ell-1}
                \mathfrak g/(\mathfrak n_a+\mathfrak n_{a+1}),
 \qquad
 (X_a)\longmapsto(X_{a+1}-X_a).
 \tag{10}
\]
Here \(\mathfrak n_a=\mathfrak n_{F_a}\); the formula is well
defined because either change of representative lies in the
denominator of the corresponding edge quotient.

The matrix trace pairing on \(\mathfrak g\) is nondegenerate in
every characteristic. It satisfies
\[
                    \mathfrak n_a^\perp=\mathfrak b_a.
 \tag{11}
\]
Hence the dual of the \(a\)-th edge space in (10) is
\(\mathfrak b_a\cap\mathfrak b_{a+1}\), and the dual of the
\(a\)-th vertex space is \(\mathfrak b_a\).
The dual map sends edge labels \(Y_a\) to
\[
                             Y_{a-1}-Y_a
                             \quad\text{at vertex }a.
 \tag{12}
\]
Its kernel consists precisely of a single endomorphism \(Y\)
belonging to every \(\mathfrak b_a\).

**Differential lemma.** There is a natural identification
\[
       (\operatorname{coker}\delta)^\vee
          \simeq \mathcal A_F:=
            \bigcap_a\mathfrak b_a
          =\operatorname{End}(\text{all flags in the gallery}).
 \tag{13}
\]
In particular, if the gallery is Schur, meaning
\(\mathcal A_F=k\,I_V\), then
\[
              \operatorname{im}\delta
                =\ker\!\left(
                    \bigoplus_a N_{F_a,F_{a+1}}
                      \xrightarrow{\ \sum_a\operatorname{tr}\ }k
                         \right).
 \tag{14}
\]
The trace is well defined on each normal space since every element
of \(\mathfrak n_a+\mathfrak n_{a+1}\) has trace zero. The sum
trace is nonzero: the normal class of any diagonal matrix unit at
one edge has trace one. In particular, (14) does not require
\(\operatorname{char}k\nmid r\).

This proof is elementary and concerns the exact decorated gallery.
It does not invoke an unidentified multiplicative-preprojective
presentation or an unspecified microlocal moment map.

## 4. Lifting a Schur gallery with fixed units

Let \(\mathcal O\) be a complete DVR with residue field \(k\)
and uniformizer \(\varpi\). Suppose \(\ell>0\) and the given
gallery is Schur. For each boundary cycle choose a unit
\(t_C\in\mathcal O^\times\) reducing to \(\mu_C\), and assume
\[
                           \prod_C t_C=(-1)^\ell.
 \tag{15}
\]
Choose lifts \(\widehat h_j\) of the \(h_j\) in (3) such that
the product on each cycle \(C\) is \(t_C\). This is elementary:
lift all but one factor on each cycle arbitrarily, and determine
the last by the required product. It follows that
\(\prod_j\widehat h_j=(-1)^\ell\).

**Schur lifting theorem.** There is a lift of the prescribed
gallery over \(\mathcal O\) with raw boundary units \(t_C\).
In fact its transported decorated endpoint is exactly
\(\widetilde F_0\widehat h\).

**Proof.** Inductively suppose compatible decorated flags have
been constructed modulo \(\varpi^n\), with the specified multiplier
\(\widehat h\). Lift the vertex flags and their decorations
arbitrarily modulo \(\varpi^{n+1}\), and put the last endpoint
equal to the lifted first endpoint times \(\widehat h\).
The flag spaces are smooth, so such lifts exist.

For each edge let
\[
                 e_a\in N_{F_a,F_{a+1}}
                      \otimes(\varpi^n/\varpi^{n+1})
 \tag{16}
\]
be the error of its lifted pair in the crossing orbit. Define
the determinant ratio of the lifted pair by
\[
                 R_a=
                \frac{\operatorname{vol}(\widetilde F_{a+1})}
                     {-\operatorname{vol}(\widetilde F_a)}.
 \tag{17}
\]
It is one on \(R_{i_{a+1}}\). Its linearization on the normal
space is the trace in (9). Thus
\[
                           R_a=1+\operatorname{tr}(e_a)
                                  \pmod{\varpi^{n+1}},
 \tag{18}
\]
where the small ideal is retained in the right side.
Telescoping and (15) give the exact identity
\[
                         \prod_a R_a
                         =\frac{\prod_j\widehat h_j}{(-1)^\ell}
                         =1.
 \tag{19}
\]
Since the ideal \(\varpi^n/\varpi^{n+1}\) has square zero,
(18)--(19) imply
\[
                              \sum_a\operatorname{tr}(e_a)=0.
 \tag{20}
\]
By (14), a change of the vertex flags cancels all the errors
simultaneously. This produces the required lift modulo
\(\varpi^{n+1}\), preserving the multiplier and the previous
reduction.

Take compatible affine coordinates around the original decorated
flags. The compatible coordinate sequences converge in the complete
ring \(\mathcal O\); the polynomial incidence equations and the
required unit conditions give actual decorated flags over
\(\mathcal O\), not only unrelated flags at each finite level.
Their raw boundary units are (4), hence are the prescribed \(t_C\).
Every original flag is recovered after reduction. \(\square\)

## 5. Decomposition of a full-twist gallery

Suppose the positive word of the gallery can be rewritten by
positive Artin relations, possibly after a cyclic rotation, into
a word containing a reduced longest-element segment. This includes
every positive word divisible by a full twist.

The integral flag correspondences in
[positive_braid_flag_gallery_witt_lifts.md](positive_braid_flag_gallery_witt_lifts.md)
transport the gallery to one containing opposite flags.
Their formulas are sums and intersections with inverse formulas
of the same kind. Therefore they preserve the common
flag-endomorphism algebra, including as an actual subalgebra of
\(\operatorname{End}(V)\).

For opposite flags \(E,H\),
\[
                  V=\bigoplus_{j=1}^r(E_j\cap H_{r+1-j})
 \tag{21}
\]
is a decomposition into lines. Every common endomorphism is
diagonal in (21). A unital subalgebra of \(k^r\) is a product of
copies of \(k\), so
\[
                              \mathcal A_F\simeq k^c.
 \tag{22}
\]
For example, this last assertion follows because a finite-dimensional
reduced subalgebra is a product of fields and each factor embeds
into \(k\) through a coordinate projection. Thus the primitive
idempotents give an actual decomposition
\[
                             V=\bigoplus_{\alpha=1}^c V_\alpha
 \tag{23}
\]
preserving every original flag.

Each one-dimensional graded line of each flag belongs to exactly
one summand. The canonical maps (2) commute with the idempotents,
so that the summand label follows each strand and is constant
on each boundary cycle.

Restrict the original flags to \(V_\alpha\), deleting repetitions
of terms to obtain full flags there. A crossing has two possibilities:

* Its two strands have different summand labels. The two
  restricted flags on every summand are then unchanged. Only their
  order in the interleaved full flag has changed.
* Both strands belong to \(V_\alpha\). In that summand there is
  a genuine simple-reflection crossing of complementary lines;
  all other summand flags are unchanged.

Delete the first kind of crossing and all stationary steps from
the restricted \(\alpha\)-gallery. It is a closed full-flag
gallery, with length \(\ell_\alpha\), consisting of the
same-color crossings. It is Schur: a common endomorphism of that
gallery extends by zero on the other summands and preserves all
the original flags, so (22) forces it to be scalar on \(V_\alpha\).

The only possible zero-length Schur summand has dimension one.
It has a single strand with raw monodromy one. Higher-dimensional
constant flags have a non-scalar flag-preserving algebra.

The raw boundary monodromies on \(V_\alpha\) are exactly those
of the original cycles assigned to \(\alpha\). The omitted
crossings identify the relevant graded spaces canonically within
the fixed direct summand and contribute no further scalar.
Equation (6) on the compressed gallery gives
\[
                    \prod_{C\ \mathrm{in}\ \alpha}\mu_C
                                      =(-1)^{\ell_\alpha}.
 \tag{24}
\]

## 6. The prescribed-monodromy theorem

**Theorem.** Let \(k\) be a finite field and let a closed
nonfolded full-flag gallery over \(k\) have positive word
divisible by a full twist. Let (23) be its common-idempotent
decomposition, let \(\ell_\alpha\) be the number of crossings
between two strands in \(V_\alpha\), and prescribe units
\(t_C\in W(k)^\times\) reducing to its raw boundary monodromies.
If
\[
                      \prod_{C\ \mathrm{in}\ \alpha}t_C
                                     =(-1)^{\ell_\alpha}
                           \quad\text{for every }\alpha,
 \tag{25}
\]
then the exact original gallery admits a lift over \(W(k)\)
having raw boundary monodromies \(t_C\).

The same statement holds over any complete DVR with residue
field \(k\), and the full-twist hypothesis may be weakened to
the longest-segment rewriting hypothesis of Section 5.

**Proof.** Choose free lifts of the summands in (23), with an
identification of their direct sum with \(W(k)^r\) reducing to the
given decomposition in \(k^r\). For each nonconstant compressed
gallery, apply the Schur lifting theorem using (25). Lift the
one-dimensional constant summands constantly; (25) requires their
one boundary unit to be one.

Reinsert the stationary steps and interleave the lifted component
flags in their original strand order. At a crossing between
different summands, the two changing lines remain complementary
because the summands are a direct sum. At a same-summand crossing,
complementarity holds by its lifted compressed gallery. All
original adjacencies and all original flag occurrences reduce
to those of the prescribed field-valued gallery. Equation (4)
and the canonical identification at omitted crossings preserve
the prescribed units. \(\square\)

Condition (25) is the exact compatibility condition for the
lift that preserves the common-idempotent decomposition.
The theorem does not assert that every lift must preserve that
decomposition. For example, the equation \(T=1-ab\) near an
alternating rank-two gallery shows that characteristic-zero
deformations can join two residual summands and change their
individual monodromies.

## 7. Teichmüller units and normalization

If \(\operatorname{char}k\ne2\), the raw Teichmüller units
\[
                                  t_C=[\mu_C]
 \tag{26}
\]
automatically satisfy (25), since Teichmüller lifting is
multiplicative and sends \(-1\) to \(-1\). Thus every such
gallery has a lift preserving its prescribed raw Teichmüller
boundary local system at every odd prime.

In characteristic two the raw Teichmüller units satisfy (25)
only when all \(\ell_\alpha\) are even. It is essential to retain
this sign, rather than treating determinant compatibility as a
condition only after reduction.

More generally, suppose a fixed integral normalization identifies
the prescribed normalized coefficient with
\[
                         \rho_C=\bar\epsilon_C\,\mu_C,
                         \qquad\epsilon_C\in\{1,-1\}.
 \tag{27}
\]
The raw unit needed to realize its Teichmüller lift is
\[
                               t_C=\epsilon_C^{-1}[\rho_C].
 \tag{28}
\]
The theorem applies when these units satisfy (25).

There is a useful purely combinatorial sign calculation.
Write \(e_C\) for the length of the permutation cycle \(C\).
On the \(\alpha\)-summand the strand permutation has sign
\((-1)^{\ell_\alpha}\), whence
\[
                \prod_{C\ \mathrm{in}\ \alpha}(-1)^{e_C-1}
                                      =(-1)^{\ell_\alpha}.
 \tag{29}
\]
If the integral geometric comparison supplies
\(\epsilon_C=(-1)^{e_C-1}\), then (24) and (27) imply
\(\prod_{C\ \mathrm{in}\ \alpha}\rho_C=1\).
Equations (28)--(29) consequently establish (25) in every
characteristic, including two. This last implication is
conditional only on the stated geometric normalization formula;
the gallery and Witt-lifting calculations require no further
assumption.

## 8. Scope for actual norm residues

Under the actual norm/Puiseux hypotheses of
[puiseux_full_twist_actual_norm_residue_lifts.md](puiseux_full_twist_actual_norm_residue_lifts.md),
when all primitive packets have multiplicity one, its actual
closed flag gallery has a positive full-twist factor.
The theorem therefore lifts that actual gallery with any boundary
units satisfying (25). Reconstructing the sheaf uses the unchanged
actual height functions, common partial flags at simultaneous
crossings, and central attachment data from that note. Its finite
perfect Morse tests and derived Nakayama argument give a clean
stalkwise free residue lift with exactly the prescribed reduction.

This result handles local boundary monodromy in the indicated
all-rank, multiplicity-one curve model. It does not assert
simultaneous global overlap compatibility, a comparison with
holomorphic microlocal modules, or a prescribed-monodromy theorem
for packets of dimension greater than one.

## 9. The prescribed-monodromy lift on a parameter bidisk

The conclusion extends from a transverse slice to the full local
bidisk in
[the coherent Puiseux-family theorem](bidisk_puiseux_gallery_coherent_witt_lifts.md),
provided all active primitive packets have rank one. Remove only the
discrete complex parameters needed to make all pairwise Puiseux orders
constant, as in that theorem. The local parameter disk is then chosen
with one regular angular cut for every small transverse radius.

Choose a lift of one reference actual gallery by Section 6. Transport
it to all the other actual gallery presentations by the coherent
integral positive-braid maps. These maps preserve the raw local system
on the strands, as well as the flags. To verify this additional
assertion, consider a three-strand relation. Its opposite endpoint
flags determine a decomposition of the changing rank-three quotient
as \(A\oplus B\oplus C\). The graded quotient maps (2) identify each
strand with its same summand throughout either reduced reversal.
Their two composites are consequently equal as actual line maps.
For two commuting crossings the maps involve disjoint quotients.
Both assertions are integral and apply also inside a larger flag.
Thus a positive braid rewrite preserves the boundary units (4), with
their cycles identified by the strands.

Coherence and the fixed angular cut now keep the chosen units on
every transverse slice. The sheaf construction of the cited bidisk
theorem retains every actual height, common partial flag, and central
attachment. Its exact derived reduction and finite free stalks imply
clean microsupport also in the parameter directions.

**Corollary.** For an actual generic divisorial norm-phase cluster
whose active primitive packets all have rank one, there is a full
local Witt lift preserving the prescribed raw Teichmüller boundary
monodromy at every odd residue prime. In every residue
characteristic there is such a lift for the signed targets (28)
whenever (25) holds. In particular this applies to Teichmüller
monodromy measured using the
[normalization-extending half-form objects](puiseux_normalization_half_form_monodromy_sign.md).

Indeed, the raw Teichmüller assertion is Section 7. For the last
assertion, the cited half-form calculation gives
\(\epsilon_C=(-1)^{e_C-1}\), so (29) verifies all component
determinant conditions even in characteristic two. The
[generic-divisor reduction](generic_divisorial_norm_residue_puiseux_reduction.md)
checks the analytic and actual norm hypotheses without assuming that
the spectral surface is normal.

The punctured normalization components over this local bidisk have
the form \(\Delta^*\times S\). Their fundamental groups are cyclic.
Consequently specifying these monodromies specifies the ordinary
rank-one local systems there, up to isomorphism. This is why the
corollary controls the whole local smooth microline, rather than
only an unrelated list of numbers.

To pass to complex coefficients, take the fraction field of the Witt
ring and then a finitely generated characteristic-zero subfield
containing the finitely many diagram entries and the relevant roots
of unity. Embed that field into \(\mathbb C\). On \(k^\times\) its
Teichmüller roots give a faithful complex character. A chosen faithful
character can be arranged by choosing the embedding on the cyclotomic
subfield first. This argument does not implement an arbitrary
nonfaithful character of \(k^\times\).

The corollary is local on \(S\). It does not solve descent along
noncontractible loops in a singular divisor, identify different
local singular extensions on overlaps, or supply the comparison
with holomorphic quantization. For repeated primitive packets of
rank greater than one, the earlier bidisk theorem still supplies
an unrestricted-monodromy lift, but the prescribed-monodromy
statement above has not been proved.
