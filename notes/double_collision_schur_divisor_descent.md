# Complex coefficient descent around a double-collision divisor

5 September 2026.

This note passes from a small parameter disk to a neighborhood of an
entire preserved smooth collision divisor. The actual norm residue,
including its continuation around divisor loops, has an exact
mixed-characteristic lift when its two-packet gallery has only scalar
endomorphisms. The two packets may have arbitrary dimensions, and the
residue characteristic is unrestricted.

Section 7 removes the scalar-endomorphism hypothesis for existence:
one may replace the original gallery by its semisimplification after
a finite residue-field extension and choose new finite cyclic
parameter holonomy. This preserves all generic packet dimensions,
but not the original coefficient local system around the divisor.

The result constructs a complex constructible sheaf in the real
periodic contactification. Its parameter holonomy has finite image.
Its transverse microlocal monodromy is not prescribed and need not be
finite. No holomorphic quantization or global projective realization
is asserted here.

**Direct holomorphic alternative.** The
[generic-divisor matrix construction](generic_divisor_direct_holomorphic_quantization.md)
now gives an actual holomorphic \(\hbar\)-connection when the
individual transverse normalization components have degree at most
two, including many components meeting at one cotangent point. It
does not retain the original coefficient data and needs no preserved
norm block or phase. Global matching remains open.

## 1. Hypotheses and statement

Let \(D\) be a smooth connected divisor in a complex surface. Delete
the exceptional points where the selected collision changes order,
its normalization ceases to have the generic double-cover form, or
another distinct cotangent branch joins it. Let \(U\) be a sufficiently
small tubular neighborhood of the remaining \(D\), retracting onto
\(D\). The radius of the neighborhood may vary along a noncompact
divisor.

Consider an actual pluriharmonic norm map associated with a local
system over a nonarchimedean local field \(K\). Write \(k\) for its
finite residue field and normalize the valuation by
\(v_K(\varpi)=1\). We use eigenforms \(\lambda_i=2\partial a_i\),
so the apartment heights satisfy \(da_i=\operatorname{Re}\lambda_i\).

Assume continuation on \(U\) preserves one selected actual norm block
with exactly two distinct reduced cotangent branches, and one selected
central norm phase of that block. Preservation means that the original
flat transition maps identify these local blocks and phase residues
with each other. It is stronger than merely preserving the unordered
spectral set. The selected phase may contain repeated packets: their
positive dimensions will be denoted by \(a,b\), and its total residue
dimension is \(r=a+b\).

The two branches agree as full cotangent vectors along \(D\). Their
invariant mean is a holomorphic closed base one-form \(\alpha\).
On the local labeling normalization the remaining forms have primitives
\(\pm H\), normalized to vanish over \(D\). Section 2 proves that
\(G=H^2\) is a global holomorphic function on \(U\) and
\[
                         \operatorname{div}(G)=ND
\tag{1}
\]
for a fixed integer \(N\ge3\). Even \(N\ge4\) is the unramified
two-graph case; odd \(N\) is the ramified case.

The actual phase residue on a transverse disk gives a closed gallery
\[
 (L_0,\ldots,L_{N-1}),\qquad
 L_j\oplus L_{j+1}=k^r,
\tag{2}
\]
where indices are taken modulo \(N\). Assume it is Schur, meaning
\[
 \{f\in\operatorname{End}_k(k^r):f(L_j)\subseteq L_j\text{ for all }j\}
                              =kI_r.
\tag{3}
\]
For two line packets, three distinct lines imply (3).

**Theorem.** Under these hypotheses, there is a finite totally ramified
extension \(\mathcal O/W(k)\), with residue field still \(k\), and a
constructible sheaf of finite free \(\mathcal O\)-modules on a relative
phase neighborhood of \(D\), with the following properties:

1. Its reduction is the original ordinary finite-field phase residue,
   including its continuation along divisor loops.
2. Its microsupport is contained in the original two-branch positive
   spectral lift, together with the zero section. Its generic
   microstalk ranks are \(a,b\).
3. Its ambient coefficient local system has finite monodromy, through
   the original finite matrix image of that residue local system.

There is a complex coefficient sheaf with the same geometry and
generic ranks. This last assertion means descent of the finite lifted
coefficient diagram to a finitely generated characteristic-zero field
and extension along an embedding into \(\mathbf C\); it does not
mean that \(\mathbf C\) is an \(\mathcal O\)-algebra preserving its
residue map.

If \(N\) is odd, necessarily \(a=b\). If \(N\) is even and
\(a\ne b\), only even cut shifts can occur. These conditions already
follow from the actual residue; they are not new lifting assumptions.

## 2. A global double-collision normal form

The local calculation in
[the double-cluster note](divisorial_double_clusters_and_rank_two_residue_lifts.md#1-generic-double-clusters-have-a-one-variable-normal-form)
uses only closedness and the full-covector collision. In the ramified
case the normalization is \((t,s)\mapsto(z=t^2,s)\), and the odd
trace-free primitive is
\[
                    H=t^{k+2}A(z,s),
              \qquad k\ge1\text{ odd},\quad A(0,s)\ne0.
\tag{4}
\]
In the unramified case it is \(H=z^mA(z,s)\), with \(m\ge2\)
and \(A\) a unit. Normalized local primitives agree on overlaps
up to the sign exchanging the two sheets: their differences after
label matching are constants, and these constants vanish on the
divisor. Therefore their squares glue to \(G\). Equation (1) has
\(N=k+2\) in (4) and \(N=2m\) in the unramified case.

Locally choose a transverse coordinate \(w_i\) with
\[
                            w_i^N=G.
\tag{5}
\]
It exists by taking a root of the local unit in (1). On a connected
overlap the quotient of two such coordinates is a constant root of
unity:
\[
                  w_j=\zeta_{ij}w_i,
          \qquad\zeta_{ij}\in\mu_N.
\tag{6}
\]
These constants satisfy the exact cocycle condition. The tangential
coordinate changes may depend on \(w_i\); this does not affect (6).
The unordered trace-free heights in these coordinates are
\[
                         \{\pm\operatorname{Re}(w_i^{N/2})\}.
\tag{7}
\]
For odd \(N\) this notation is on the local double normalization.
There are exactly \(N\) height crossings on a transverse circle.

The actual norm map, after subtraction of the mean height, is
independent of the tangential coordinate. Its metric differential
vanishes in those directions because both remaining eigenforms are
multiples of \(dw_i\). Local Lipschitz continuity and absolute
continuity on coordinate lines give independence everywhere. The
derivative-flat block reduction and this argument are detailed in
[Section 2 of the double-cluster note](divisorial_double_clusters_and_rank_two_residue_lifts.md#2-the-actual-norm-block-also-loses-the-smooth-parameter).
The relevant harmonic-map input is the nearby product splitting of
[Gromov--Schoen, Lemma 6.2 and Theorem 6.3(ii)](https://numdam.org/item/PMIHES_1992__76__165_0.pdf).

Consequently the coordinate changes identify the local transverse
diagrams by cyclic shifts together with the residue transition maps.
Section 4 expresses this as one locally constant gallery family on
\(D\). This uses the full norm residue, not just its spectral support.

## 3. The actual central phase removes the mean-period issue

The selected central phase is a smooth circle-valued function
\(\theta_D:D\to\mathbf R/\mathbf Z\). Since all selected covectors
equal \(\alpha\) on \(D\),
\[
                     d\theta_D=\operatorname{Re}\alpha|_D.
\tag{8}
\]
Thus \(\operatorname{Re}\alpha|_D\) has integral periods. The form
\(\alpha\) is closed and \(U\) retracts onto \(D\), so
\(\operatorname{Re}\alpha\) has integral periods on \(U\) as well.
Path integration constructs
\[
 \theta_U:U\longrightarrow\mathbf R/\mathbf Z,
 \qquad \theta_U|_D=\theta_D,
 \qquad d\theta_U=\operatorname{Re}\alpha.
\tag{9}
\]
Integrality here comes from the actual phase (8). It is not obtained
by averaging two integral-period assertions and dividing by two.

Subtracting \(\theta_U\) in the periodic height circle gives a
relative real height \(t\) on a neighborhood of its graph. One may
use a varying positive window width if necessary. Locally the mean
has an ordinary real lift \(a_i\), and on overlaps
\(a_j-a_i=n_{ij}\in\mathbf Z\).

For the norm lattice convention used here,
\[
                 P(x,a_j+t)=\varpi^{n_{ij}}P(x,a_i+t).
\tag{10}
\]
Multiplication by \(\varpi^{-n_{ij}}\) identifies the corresponding
shifted upper and lower lattice quotients. This is an isomorphism
between two different lattice quotients; it is not multiplication by
a nonunit inside one fixed \(k\)-vector space. Integer addition and
centrality of \(\varpi\) give exact triple-overlap compatibility with
the original flat transitions. Hence the relative phase residue has
an honest ambient \(k\)-local system on \(U\).

The phase hypothesis is essential for this construction. If the phase
or block is preserved only after passing to a cover, (8)--(10) apply
there. Descent from that cover has not been supplied merely by the
present argument.

## 4. The exact finite equivariance and its lift

Choose a basepoint and an initial angular cut. The coordinate cocycle
(6) gives a homomorphism
\(c:\pi_1(U)\to\mathbf Z/N\), with a consistent orientation
convention. The ambient residue local system gives
\(\rho:\pi_1(U)\to\operatorname{GL}_r(k)\). Tangential constancy
of the actual diagram implies
\[
                       \rho(\gamma)L_j=L_{j+c(\gamma)}.
\tag{11}
\]
The ordinary residue is defined across \(D\), so this ambient
representation is on \(\pi_1(U)\), not an arbitrary representation
of the punctured transverse neighborhood.

By (3), every element of \(\ker c\) has scalar image under
\(\rho\). Thus the finite matrix image
\(R=\rho(\pi_1(U))\) has cyclic quotient by its scalar subgroup.
It follows that \(R\) is abelian and its \(p\)-Sylow subgroup is
cyclic: the scalar subgroup is central of order prime to \(p\).

The elementary representation lemma in
[Sections 6--7 of the cyclic-cut note](cyclic_cut_actions_and_two_packet_equivariant_lifts.md#6-a-scalar-preserving-finite-representation-lift)
now gives a representation of this same finite group over a totally
ramified extension of \(W(k)\). It has the exact original reduction
and lifts every scalar matrix by its Teichmuller value. Briefly, tame
character summands lift over unramified character fields. A size-\(d\)
Jordan block for a cyclic group of order \(p^e\) lifts to the
companion matrix of
\[
                       \prod_{j=0}^{d-1}(T-\zeta_{p^e}^{\,j}),
                   \qquad d\le p^e.
\tag{12}
\]
This retains the exact finite-group relation. Restriction of scalars
returns to the original residue field. No determinant target is
imposed in this representation lemma.

Write \(C=\operatorname{im}c\), choose a lift \(\gamma_0\) of a
generator of \(C\), and put \(q=|C|\). The lifted matrix
\(\widehat\rho(\gamma_0)^q\) is scalar. Translation by \(C\)
acts freely on the index occurrences \(\mathbf Z/N\). Lift one
subspace in each index orbit arbitrarily and propagate by
\(\widehat\rho(\gamma_0)\). The scalar \(q\)-th power closes
each orbit. Every adjacent pair stays complementary because its
determinant is nonzero after reduction. All lifted transitions obey
the original group law and (11) exactly.

Repeated equal residual subspaces are separate occurrences unless the
equivariance identifies them. Their lifts need not remain equal. This
does not change the reduction and does not obstruct the sheaf: the
required local relation is adjacent complementarity.

## 5. The full sheaf, microsupport, and complex coefficients

In each normal-form chart retain the exact heights (7), the lifted
complementary subspaces, and the strict central attachments: the full
ambient module for \(t<0\) at \(w=0\), and zero for \(t\ge0\).
These are the usual complementary-gallery diagrams for a positive
two-strand front. Across overlaps use (6), the lifted representation,
and the height identifications of Section 3. Equations (6) and (11)
give the actual cocycle, so the sheaves glue. Dependence of the
tangential coordinate transition on \(w\) makes no difference:
the normal-form sheaf is pulled back from the \((w,t)\)-model.

The local sheaves have finite free stalks and free generic
microstalks. Their derived reduction is the exact original residue
diagram. The full microsupport assertion can be checked in each
normal-form chart. Off \(D\), complementary crossings are direct
sums of graph sheaves. At \(D\),
\[
                      |dH|=O(|w|^{N/2-1})\longrightarrow0.
\tag{13}
\]
The strict-subgraph cone argument therefore allows only the central
positive height ray, with no extra tangential covectors. Equivalently,
apply the finite perfect Morse-complex and Nakayama argument to the
exact integral lift of the clean residue. Both justifications are
spelled out in
[the local finite-order packet note, Sections 2 and 5](generic_divisorial_finite_order_packet_lifts.md).
Restoring (9) restores precisely the common cotangent value.

All transition matrices lie in a finite image, and there are only
\(N\) subspace occurrences. Thus only finitely many ring elements
and inverse determinants are used, even if \(D\) requires infinitely
many coordinate charts. Adjoin these elements to \(\mathbf Q\)
inside \(\operatorname{Frac}\mathcal O\), obtaining a finitely
generated field \(F\). The coefficient diagram is defined over
\(F\). Its Morse complexes are exact whenever they become exact
over \(\operatorname{Frac}\mathcal O\), by faithful flatness.
Choose an embedding \(F\hookrightarrow\mathbf C\); exactness and
the generic ranks survive. This proves the complex assertion.

## 6. What this resolves and what it leaves open

The result resolves the actual cyclic-cut compatibility around a
preserved generic double divisor in the Schur case. No tame restriction
on \(N\), the parameter holonomy, or the residue characteristic is
used. It applies to arbitrary two-packet dimensions satisfying (3).

The finite holonomy asserted here is the ambient parameter holonomy
\(\widehat\rho\). Transverse microlocal transport also uses the
successive quotient maps of the gallery. Its matrices need not have
finite order just because \(\widehat\rho\) does. The
[local finite-order theorem](generic_divisorial_finite_order_packet_lifts.md)
and this equivariant theorem cannot be combined without solving their
simultaneous constraints.

For three or more packets, separate seed lifts need not preserve the
unchanged intermediate filtration terms at a crossing. For a
non-Schur gallery, the kernel of the cut action need not be scalar;
Section 7 treats existence by permitting replacement of that action.
Exceptional points
of the divisor, global matching with the smooth spectral object,
the real-to-holomorphic comparison, and the global untwisted
quantization lattice remain part of the unrestricted projective goal.

## 7. Arbitrary two-packet multiplicities with replacement of the coefficients

There is a stronger existence statement when the original parameter
holonomy need not be retained.

**Corollary.** Keep the geometric and phase-preservation hypotheses of
Section 1, but drop (3). There is a complex constructible sheaf on the
same relative phase neighborhood, with no additional microsupport and
with every original generic packet dimension. Its ambient parameter
holonomy may be chosen to factor through the finite cyclic cut group
\(C\subseteq\mathbf Z/N\).

It admits an integral model over a finite extension of a Witt ring.
The reduction is the underlying actual gallery semisimplification
after finite scalar extension, with a newly chosen equivariant
structure. It need not reduce to the original equivariant residue.
Scalar extension of the residue field does not multiply the ranks.

**Proof.** By Sections 2--4, the full actual family has a reference
gallery \(\mathcal G\) with actual cyclic-cut equivariance. Complementary
galleries form an abelian category of finite length, and packet
dimensions are exact functors. Its semisimplification therefore has
the same dimensions. The algebra generated by the projections onto
\(L_j\) along \(L_{j+1}\) identifies its simple constituents with
simple modules for finite-dimensional algebras. A finite extension of
the residue field splits these into absolutely simple galleries.

The cut group permutes these simple types, with equal multiplicities
on each orbit. Let \(T\) denote the rotation by a generator of
\(C\), and write \(Q=|C|\). A simple type \(S\) in an orbit of
length \(d\) has an isomorphism
\[
                 h:S\longrightarrow T^dS,
              \qquad h^{Q/d}=bI.
\tag{14}
\]
The power is scalar because \(T^Q\) is literally the identity and
\(S\) is absolutely simple. After a further finite scalar extension,
rescale \(h\) so that this power is one. The all-prime Schur theorem
then lifts \(S\) with this honest cyclic stabilizer action.

Induce along the \(d\) simple types already present in the orbit.
The cyclic generator permutes their underlying modules, using the
lift of \(h\) at the return. Its \(Q\)-th power is one. Take the
original number of copies of each orbit, with trivial action on the
multiplicity spaces. The resulting gallery has the required cyclic
equivariance and all original packet dimensions. The full algebraic
proof, including the zero-packet cases and the return-map convention,
is in
[the cyclic replacement theorem](two_packet_equivariant_semisimplification_and_replacement.md#4-choosing-a-new-cyclic-equivariant-structure).

Use this replacement in the same geometric charts as in Section 5.
Its finite-field reduction is a complementary replacement gallery,
so it has clean microsupport by the strict-threshold cone estimate
in [the clean replacement lemma](generic_divisorial_finite_order_packet_lifts.md#2-replacement-galleries-are-clean-in-this-cluster).
This estimate is necessary: cleanliness is not being inferred from
a general assertion about subquotients of constructible sheaves.
The lifted cyclic action gives exact overlap compatibility. Local
Morse complexes and scalar extension then prove the claimed integral
and complex statements. \(\square\)

Retaining the original equivariance is a genuinely stronger demand.
There is an explicit equivariantly simple alternating two-packet
gallery with multiplicity representation
\(\operatorname{SL}_2(\mathbf F_7)\curvearrowright\mathbf F_7^2\)
which has no same-dimension lift through that finite group in
characteristic zero. The elementary seventh-root eigenvalue argument
is [Section 2 of the replacement note](two_packet_equivariant_semisimplification_and_replacement.md#2-an-equivariantly-simple-object-with-no-equivariant-lift).
This is an algebraic obstruction to preserving prescribed finite
coefficient data, not a counterexample to the projective objective.

The corollary removes the non-Schur restriction for coefficient
existence around a preserved generic double divisor. It still leaves
transverse microlocal monodromy and matching with a specified smooth
object uncontrolled. Three-or-more-branch clusters and exceptional
surface germs are not covered.

## 8. Finite smooth monodromy for all line-packet families

For two one-dimensional packets, the full result is now available.
The [even-cut theorem](even_cut_double_gallery_exact_boundary_lifts.md),
together with the earlier
[simultaneous calculations](small_double_gallery_equivariant_finite_boundary_lifts.md),
preserves the exact original gallery and finite parameter
representation while making transverse monodromy finite, for every
crossing number and cut subgroup. Total ramification is allowed,
with the original residue field retained. For \(N=3,4\), the
unramified Witt ring itself suffices.

For odd \(N\), the one raw boundary unit is always \(-1\), so
no further boundary equation is required. For even \(N\), the
two raw units are reciprocal, and an odd cut exchanges them. Exact
equivariance therefore forces their squares to be one. For an
even-only cut group, the full boundary parameter is \(T=sB^q\),
where \(g^q=sI\) is the closing matrix relation for one seed
block. A movable internal line sets \(\widehat B=[B]\). In
the exceptional case, a lifted invariant eigenline forces
\(\widehat T=1=[T]\). This works even when \(p\mid q\).

In the present geometric model these conclusions give finite
monodromy for the entire smooth microline near \(D\), not only for
its transverse meridian. Indeed, a finite unramified cover killing
the matrix representation and the coordinate-cut cocycle makes
\(w\) global and all coefficient transitions trivial. The normalized
sheaf is then pulled back from the fixed transverse model. The
smooth microline on this cover is pulled back from a punctured disk,
using \(w\) on an unramified branch and \(u^2=w\) on the
ramified normalization. Its monodromy is finite. Finite-index descent
implies the same downstairs, component by component.

This uses the full specified geometric and coefficient trivialization.
It is not a general inference from a finite ambient matrix group and
one finite meridian. It also does not assert that every loop has the
Teichmuller lift of its original scalar monodromy. In characteristic
two, for example, an odd-cut relation can force a finite lift with a
sign which reduction cannot distinguish.
