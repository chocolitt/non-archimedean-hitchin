# A linear sheet and a quadratic pair in rank three

Let \(X\) be smooth projective over \(\mathbb C\) and \(K/\mathbb Q_p\)
finite. A trace-free spectrum with a global linear sheet has roots
\[
        \alpha,\qquad -\alpha/2+\eta,\qquad-\alpha/2-\eta ,
        \qquad q=\eta^2.
\]
Here \(\alpha\) is a holomorphic one-form on \(X\), and \(q\) is a
holomorphic symmetric tensor of pointwise rank at most one. The three
sheets can span two generic cotangent directions. We give three
pointwise statements in this locus.

1. If \(q\) has a square root on a finite étale cover, the ternary
   datum belongs to both fixed-scale images.
2. If \(q\) is the pullback from an effective compact orbicurve, the
   explicit parity test below gives the same conclusion in both
   theories, without assuming either original realization.
3. For a datum in the complex image there is a second sufficient
   condition for membership in the building image. It uses a
   finite-index test separating the singleton from the pair,
   or codimension at least two for their coincidence locus.

## The determinant may be absorbed by the singleton

An honest \(\mathrm{GL}_2\) realization of the trace-free quadratic
pair suffices. Translate both sheets by a rank-one character so that
their mean is \(-\alpha/2\). Add the inverse determinant as the third
line; its sheet is exactly \(\alpha\). On the complex side an
arbitrary holomorphic one-form is obtained from its exponentiated
real periods. On the nonarchimedean side simultaneous approximation
of finitely many real periods by rational multiples of \(\log p\),
using a basis of the free abelianization, gives classical-point
approximants. Their determinant and its inverse cancel exactly at
every stage. Closedness of the Berkovich image gives the asserted
value at fixed scale. All rank-one conversions use compatible
log-norm coordinates. The same reasoning allows a sequence of
classical quadratic systems converging to the prescribed \(q\).

If the two roots split on an étale double cover \(Y\to X\), the
tautological form \(\eta\) on \(Y\) gives a rank-one character, and
its induction to \(X\) has the two required sheets. The character
approximation above applies on \(Y\) as well. Its mean can always be
corrected on \(X\). A split pair on \(X\) itself is immediate. A
finite étale splitting cover gives either of these cases, by taking
the quotient corresponding to a sheet stabilizer.

## A parity criterion for holomorphic orbifold quadratics

Let \(\mathcal D\) be a compact effective orbicurve with orientable
coarse curve \(D\), and
\(q_D\in H^0(\mathcal D,K_{\mathcal D}^2)\). As a coarse quadratic
it has at most simple poles at the cones. Call an order-two cone
active if this pole is present, equivalently if the quadratic has
nonzero value on its uniformizing chart at the centre.

**Proposition.** There are complex and fixed-\(p\) honest
\(\mathrm{GL}_2\) realizations with trace-free pair
\(\pm\sqrt{q_D}\), except precisely when there are an odd number
of order-two cones, every order-two cone is active, and all the
remaining cone orders are odd. The obstruction in that case holds
already on \(\mathcal D\); a pullback to \(X\) may remove it.
In the other cases pullback along \(X\to\mathcal D\), followed by
the singleton construction, realizes the ternary datum on \(X\).
The fixed-\(p\) statement uses a Berkovich point or, equivalently for
these spectra, a limit of finite-extension classical points.

For necessity, an order-two cyclic action on a characteristic-zero
two-dimensional vector space is scalar or has eigenvalues \(1,-1\).
At an active cone it must be nonscalar. A scalar projective inertia
makes the harmonic map descend to the coarse disk, where the
quadratic has no pole. For the complex Higgs bundle the same follows
from equivariance of its trace-free Higgs field. For nonclassical
points use the open-and-closed torsion conjugacy sectors and
continuity. Hence the determinant is \(-1\) at each of the indicated
cones. Every odd-order cone has odd-order determinant. The product
of the local determinants must be one by the oriented surface-group
presentation, also on positive-genus coarse curves. This proves the
obstruction in both theories.

For sufficiency use the cones at which \(q_D\) has a genuine pole.
At poles of order \(m\ge3\) choose the two distinct characters with
exponents \(1,-1\) modulo \(m\), of product one. At active order-two
cones choose \(0,1\). If their count is odd, choose one further even
cone. At order \(m\ge4\) use the pair \(0,m/2\) there, even if it
was already a pole. At an inactive order-two cone use \(0,1\) and
include this cone among the markings. All other unused cones can be
omitted. These local determinants, with values in \(\{1,-1\}\), now
multiply to one. Extend them by one on handle generators to a finite
determinant character \(\delta\) on the resulting effective orbicurve.
Write \(R\) for the markings retained by these choices.

The vector space of trace-free quadratic data allowing poles along
\(R\) is \(V=H^0(D,K_D^2(R))\). The distinct weights above give a
full two-step flag at each such point. They admit a stable complex
orbifold construction for every generic integral polynomial in
\(V\), with determinant the holomorphic torsion line of \(\delta\).
Indeed use the rank-two weighted companion for the polynomial,
adjust coarse determinant degree at an unmarked smooth spectral
point, and twist by a coarse Jacobian line to fix the degree-zero
part. The determinant exponents agree with those of \(\delta\)
at all markings. Irreducibility gives stability, and degree zero
gives an actual flat linear connection with unitary determinant
\(\delta\). See the [weighted companion construction](weighted_companion_parabolic_realization.md).
For genus at least two, and for genus one with \(|R|\ge2\), the
determinant line has base-point-free positive degree and admits
a simple unmarked zero, giving an integral polynomial. On a
genus-zero coarse curve any nonzero member of \(V\) gives an
irreducible polynomial: a rational square root of a quadratic with
at most simple poles would be a holomorphic one-form on the coarse
curve. For genus one with \(|R|\le1\), every quadratic is a
constant multiple of the square of an elliptic one-form. The
diagonal character construction suffices in that case, as it does
for the zero datum without markings.

Apply the marked compactly supported degree theorem on the ordinary
smooth projective model of the orbicurve lifting extension. Explicitly
write \(E=\{(g,u):u^2=\delta(g)\}\). Determinant-\(\delta\)
rank-two systems on the orbicurve are equivalent to determinant-one
systems on \(E\) with central scalar \(-1\), by tensoring the
pullback with the tautological scalar \(u^{-1}\). Its finite inverse
twist restores the original determinant and leaves the spectrum
unchanged. The chosen local conjugacy classes are open-and-closed
conditions on the corresponding torsion lifts and may be retained.
For the orbicurve with exactly the retained markings, \(V\) is the
full invariant orbifold quadratic space, hence a common upper bound.
The complex component dominating \(V\) gives every point of \(V\)
in the fixed-\(p\) image and in the complex image by properness.
The only Euclidean sphere with nonzero quadratic base is the
four-involution sphere; equivalently there one may induce from its
étale elliptic orbifold double cover. Spherical orbicurves have only
zero holomorphic quadratic data. Enlarging the marking set back to
the original orbicurve is pullback.
[Relative degree theorem and central extension model](fixed_scale_hitchin_image_by_compactly_supported_degree.tex)

## Extracting a linear summand from the complex system

If the locus on \(X\) where \(q=(3\alpha/2)^2\) has codimension at
least two, the singleton spectral projector is holomorphic on its
complement. Locally choose a tangent vector whose contraction
separates it from the other two; the primary-space decomposition
is independent of the separating contraction by Higgs integrability.
Hartogs extends this section of \(\operatorname{End}(E)\) across
the omitted locus. The extended projector still commutes with the
Higgs field and has rank one. Nonabelian Hodge gives an actual
linear summand and an actual complementary \(\mathrm{GL}_2\)
system. Its trace-free datum admits fixed-\(p\) realization with a
linear lift: in the non-elementary case the complex rank-one
projector argument on fibres factors the projectivization of this
rank-two system through a compact orbicurve in its original lifting
class. The corresponding marked orbicurve degree theorem applies
there. In the elementary or bounded cases use respectively induced
characters or the zero trace-free datum. The scalar character on the
original marked lift extension transports the linear lift as in the
[rank-one spectral comparison](rank_one_locus_fixed_scale_hitchin_images.tex).
Equivalently use that comparison for the full determinant-one
triple on a scalar/projective factor, keeping its determinant
character during induction.

The same extraction applies if a finite-index projective test on
the splitting resolution separates the singleton from the pair,
even when they collide divisorially elsewhere. By the
[ambient separation lemma](ambient_spectral_separation_complex_to_building.md)
each irreducible constituent on the cover of connected monodromy
has all its sheets in just one of these parts. The sheets of the
constituents containing the singleton are all equal to \(\alpha\).
Their conjugates likewise have only \(\alpha\), since it is defined
on \(X\). Their orbit sum in the representation therefore has rank
one by the generic multiplicity of \(\alpha\) and is invariant
under the whole fundamental group.

For example let \(A_+\) and \(A_-\) be minimal abelian quotients
of the Albanese of the smooth Galois splitting resolution through
which \(\alpha\) and \(\eta\), respectively, come from invariant
one-forms. Suppose the sheets generically span two cotangent
directions and the two quotients have no common simple isogeny
factor. For any divisorial component \(E\) of the zero locus of
\(3\alpha/2+\eta\) or \(3\alpha/2-\eta\), the abelian image of
\(\operatorname{Alb}(\widetilde E)\) in \(A_+\times A_-\)
is isogenous to the product of its two projections by Poincaré
reducibility and the lack of any common factor. The vanishing
linear combination therefore vanishes on its two projections
separately. By minimality these are zero, so the joint Albanese
map contracts every crossing divisor. Its image has dimension at
least two by independence of the forms. The Albanese separator
criterion applies, giving the asserted fixed-\(p\) realization.

## A finite list of exceptional crossing ratios

Fix the global form \(\alpha\) and the nonsplit quadratic pair
\(\pm\eta\) on the smooth spectral double resolution \(Y\).
Assume \(\alpha\wedge\eta\not\equiv0\); forms pulled back to \(Y\)
are denoted by the same letters. Consider the algebraic family
\[
          b(c)=\{c\alpha,-c\alpha/2+\eta,-c\alpha/2-\eta\},
                  \qquad c\in\mathbb C .
\]
Let \(E_1,\dots,E_m\) be the divisorial components of the zero
locus of the fixed ambient two-form \(\alpha\wedge\eta\) on \(Y\).
Make a set \(S\subset\mathbb C^\times\) as follows. Include \(c\)
if, at the generic point of one of these divisors,
\[
            3c\alpha/2=\eta\quad\text{or}\quad 3c\alpha/2=-\eta
              \quad\text{in }\Omega_Y^1\otimes\mathbb C(E_j),
\]
and the tangential pullback of \(\alpha\) to a resolution of \(E_j\)
is nonzero. This is a finite test involving only the given forms.
Every contributing component gives at most two values of \(c\).

**Theorem.** If \(c\notin S\cup\{0\}\) and \(b(c)\) is a complex
Hitchin value, its realizing representation has an actual global
rank-one summand with sheet \(c\alpha\). Consequently the quadratic
pair is realized by an honest \(\mathrm{GL}_2\) system on \(X\),
and **every** \(b(c')\) is in both images. In particular, if the
quadratic pair has no such complex linear realization, the only
possible complex parameter values are in \(S\cup\{0\}\), even for
spectral families with divisorial crossings for all parameters.

Indeed a crossing divisor for nonzero \(c\) must occur in the
finite list above. Outside \(S\) the pullbacks of both forms to its
resolution vanish, including the case of a common ambient zero.
Hence the abelian image of every crossing divisor is annihilated
by both corresponding invariant forms. On the quotient of
\(\operatorname{Alb}(Y)\) by the sum of these images **both** forms
survive. Their nonzero wedge forces the image of \(Y\) there to have
dimension at least two. The partition-separating Albanese test in the
preceding section applies; the actual linear summand and the
fixed-scale \(\mathrm{GL}_2\) transfer follow. A further scalar line
shift then gives every parameter \(c'\). This argument does not
require the \(\alpha\)- and \(\eta\)-Albanese quotients to have
disjoint simple factors. The test is sufficient; a parameter in
\(S\) can still have a finite-index separator by another argument.

## A normal fibre criterion in both directions

Suppose \(X\), possibly after a smooth projective modification, has
a pencil with connected fibres and effective orbicurve group \(\Pi\).
Write \(N\) for the image of a smooth general fibre; this is the
kernel of \(\Gamma\to\Pi\). Assume \(N\) has no representation with
Zariski-dense image in \(\mathrm{PGL}_3(\mathbb C)\); for example
it suffices that \(N\) be virtually solvable. Equivalently the
same exclusion holds over any algebraically closed characteristic-zero
field, because the finitely generated matrix coefficient field embeds
into \(\mathbb C\). The latter uses finite generation of \(N\).

**Theorem.** Under this hypothesis an \(\mathrm{SL}_3\) datum whose
sheets generically span two dimensions and whose quadratic pair
is ramified belongs to one fixed-scale image if and only if it
belongs to the other. In either case it is produced by a true
linear-plus-quadratic decomposition (or finite-extension limits of
such systems). This places no restriction on any crossing divisor,
the coarse genus, or the residue prime.

To prove it, start with a semisimple representative over an
algebraically closed coefficient field, taking a valued extension
at a Berkovich point. Let \(H\) be the reductive Zariski closure.
If the representation is irreducible, its \(H^\circ\)-isotypes are
transitively permuted. In dimension three, if \(H^\circ\) acts
reducibly then it acts by scalars on the whole space or there are
three permuted lines. In the first case the projective image is
finite and the trace-free spectrum zero. In the second it splits
into characters on a finite étale cover, contradicting ramification
of the quadratic pair. If \(H^\circ\) acts irreducibly, its
connected projective group is either \(\mathrm{PGL}_3\) or the
principal \(\mathrm{PGL}_2\). Indeed the centre acts by scalars,
and the nontrivial simple factors of the derived group act by a
tensor product of irreducibles of total dimension three. The only
simple groups with a nontrivial irreducible representation of
dimension three in characteristic zero are of type \(A_1\)
(symmetric square) and \(A_2\) (standard or dual). The principal
\(\mathrm{PGL}_2\) is its own normalizer projectively, by innerness
of all its algebraic automorphisms and Schur's lemma. Its
trace-free spectrum has the form \(0,\pm\beta\) by the
symmetric-square rule and has generic span at most one. Finally,
in the \(\mathrm{PGL}_3\)-dense case the closure of the projective
image of \(N\) is normal and either trivial or the whole group.
By hypothesis it is trivial. The projective action thus factors
through the orbicurve group, giving spectral span at most one by
holomorphic pullback. This excludes every irreducible possibility.

On a full Berkovich point the spectral assertions also follow by
continuity on the corresponding representation loci. In the
permuted-line case use the actual finite-index subgroup stabilizing
a line and induction of its characters. On the normal core the
classical approximants split into characters. The space of sheet
tuples split into global one-forms on this fixed cover is closed,
by the pointwise root bound and compactness in the finite-dimensional
space of sections. For the symmetric-square case approximate in
the subgroup which is the inverse image of the principal
\(\mathrm{PGL}_2\) in \(\mathrm{SL}_3\), after conjugation and
choosing the standard symmetric-square subgroup. This group is
\(\mu_3\) times the symmetric-square image, and the finite scalar
has zero differential. In the dense case the valued framed point
lies in the closed locus where every generator of \(N\) is scalar.
All classical characters in this locus have projectively factored
spectra, so the same is true for the limit. These approximations
may be made in the algebraic parameter variety for the indicated
representation before passing to its character.

The remaining representation splits as a line and a two-dimensional
block. A ramified quadratic pair has only one globally defined
singleton, so the line corresponds to \(\alpha\). On the
nonarchimedean side a reducible valued character is approximated
in the framed block-diagonal variety by classical such systems.
Their degree-two blocks transfer with their scalar parts to complex
systems, and adding the inverse determinants gives the required
limit. In the complex-to-building direction use the rank-two marked
construction of the preceding section. Conversely any quadratic pair
already realized with a linear lift gives the ternary datum by the
singleton construction. This proves the claimed pointwise comparison.

## Independent quotient maps on the splitting resolution

There is a bidirectional geometric criterion which allows crossing
divisors and puts no restriction on the fundamental group of a
general fibre. Keep \(\alpha\wedge\eta\ne0\) and suppose the
quadratic pair is ramified. On the smooth splitting resolution \(Y\)
suppose \(\operatorname{span}_{\mathbb C}(\alpha,\eta)\) has a basis
\(\delta_i=g_i^*\omega_i\), \(i=1,2\), for morphisms to connected
smooth projective \(Z_i\) and holomorphic one-forms \(\omega_i\)
on them. Suppose \(g=(g_1,g_2):Y\to Z=Z_1\times Z_2\) is
dominant with connected general fibre. At every divisor \(D\) of
critical values assume the gcd of the multiplicities of the
components of \(g^*D\) dominating \(D\) is one.

**Theorem.** Under these conditions, for each \(c\ne0\),
\(b(c)\in B_K(X,3)\) if and only if \(b(c)\in B_{\mathbb C}(X,3)\).
In either case the pair is obtained from an honest quadratic
block as in the preceding theorem. In particular, if any such
nonzero parameter occurs, every \(b(c')\) is realized in both
fields. This applies, for example, when the splitting surface is
birational by \(g\) to a product of curves carrying the indicated
forms. The splitting map \(Y\to X\) itself is permitted to ramify.

First, for a general smooth fibre \(F\) of \(g\), its fundamental
group has image precisely \(\ker g_*\). Over the regular-value open
\(Z^\circ\) this is Ehresmann's homotopy sequence. On passing from
\(g^{-1}Z^\circ\) to \(Y\), the image of \(\pi_1F\) stays normal.
After killing it, a meridian about a component of \(g^*D\) of
multiplicity \(m_j\) kills a conjugate of the \(m_j\)-th power
of the base meridian about \(D\). The gcd condition kills that
base meridian. Thus the normal closure of the divisor meridians
of \(Z-Z^\circ\) is killed; since \(\pi_1Z^\circ\to\pi_1Z\)
has this kernel and \(g_*\) exists on all of \(Y\), the quotient
is exactly \(\pi_1Z\). Higher-codimension omitted sets do not
contribute meridian generators.

It suffices to exclude a realizing representation with Zariski-dense
projectivization in \(\mathrm{PGL}_3\), by the ternary subgroup
classification above. It stays projectively dense on \(Y\), since
the map to \(X\) has finite-index fundamental-group image. Write
\(J=\operatorname{im}\pi_1F\) and take the general fibre over a
point where both forms on the base factors are nonzero and \(g\) is
smooth on the whole fibre. All three sheets are then distinct
everywhere along \(F\) as ambient covectors. On the complex side the
three ambient spectral projectors restrict to nontrivial flat
projectors on \(F\), as above. Its monodromy is reducible, so its
projective closure cannot be dense. Since \(J\) is normal and
\(\mathrm{PGL}_3\) is simple, its projective image is trivial.

On the nonarchimedean side all the sheets restrict to zero as
intrinsic covectors on \(F\). Hence every word in \(J\) has absolute
trace at most one. For a Berkovich point this follows by approximating
the character by classical points, controlling both the word and
the restricted spectral coefficients. The ordinary root estimate
on \(F\) bounds the derivative on regular apartment charts by the
largest restricted root; its essential bound controls the Lipschitz
constant. The displacement along each fixed loop tends to zero.
If \(J\) had dense projective image, choose elements of its linear
image forming a basis of \(M_3\). Bounded traces against every such
basis element bound the entire subgroup uniformly, by the trace
pairing. The larger group normalizing it is then projectively
bounded, by bounding conjugation on these basis elements and their
inverses. Determinant one and the finite index of the image of
\(\pi_1Y\) make the whole image bounded, contradicting the nonzero
datum. Thus again the projective action of \(J\) is trivial.
[Trace bound on vanishing restrictions](spectral_rank_geometric_restriction_and_companions.tex)

It follows that the projective representation on \(Y\) factors
through \(\pi_1Z_1\times\pi_1Z_2\). The closures of the two images
are commuting normal subgroups; a Zariski-dense image in the adjoint
simple group consequently kills one factor. On a smooth general
fibre of the other projection \(g_i\), the linear monodromy is
therefore scalar of order dividing three and has zero restricted
spectral differential, also for a Berkovich character by continuity
on the closed scalar locus. But \(\delta_{3-i}\) restricts nontrivially
on this fibre by dominance of the joint map. The restricted sheets
span its restriction, since the original sheet span contains both
\(\delta_i\). This contradiction excludes dense projective monodromy
and proves the theorem.

If the joint map is only generically finite of degree greater than
one, its general fibre need not be connected. If it has true
divisorial multiple fibres, the quotient by fibre monodromy can
retain orbifold meridians. In either situation the projection onto a
product need not give the exact fundamental-group sequence just used.

**Coordinate discriminant variant.** The same pointwise equality holds
under either of the following weaker hypotheses on the joint map.

* Its general fibre is connected and the divisorial gcd is one at
  all critical divisors **except possibly coordinate divisors**.
* Its general fibre may be disconnected and its divisorial
  multiplicities arbitrary, but all divisorial critical values are
  coordinate divisors.

Here a coordinate divisor is \(D_1\times Z_2\) or \(Z_1\times D_2\).
For the first case the general fibre argument still kills its image
projectively in a hypothetical dense realization. On the regular
open \(Z^\circ\) the dense representation then comes from \(\pi_1
Z^\circ\). The gcd-one calculation kills each noncoordinate
meridian. After filling those divisors one has, up to omitting sets
of complex codimension at least two, a product of smooth opens
\(U_1\times U_2\). The dense action therefore factors through a
single coordinate on that open. Every loop in a general smooth fibre
of this coordinate map on \(Y\) may be represented away from the
deleted locus in the fibre, because that locus is proper complex
analytic there. Its projective image is consequently trivial. This
again contradicts the nonzero other differential. Any further
exceptional-divisor relations on \(Y\) only give a quotient of the
group acting on the regular open.

For the second case the regular base open itself has the fundamental
group \(P_1\times P_2=\pi_1U_1\times\pi_1U_2\), since further
deletions have complex codimension at least two. The total-space
regular open is connected. Ehresmann's sequence with possibly
disconnected fibre gives image \(H\) of finite index in \(P_1\times
P_2\), the stabilizer of the chosen connected component of the
general fibre; compact algebraic fibres have finitely many
components. Its kernel is the image of the fundamental group of
that component. The fibre tests above apply on this compact smooth
component, and its image remains normal after passage to \(\pi_1Y\)
by surjectivity of the regular open on fundamental groups. Thus a
dense realization induces a dense action of \(H\).

The subgroup \(H\) contains a finite-index product \(P_1^0\times
P_2^0\) with \(P_i^0\) of finite index in \(P_i\), obtained from
the normal core of \(H\). Its projective image is still Zariski
dense in the connected simple group. One of these two coordinate
subgroups has dense projective image. The intersection of \(H\)
with the other full coordinate group centralizes it and hence is
killed projectively. For a general regular fibre of the corresponding
map \(g_i\) to the dense coordinate, choose a component on which
the other differential restricts nontrivially. Such a component
exists by dominance and generic smoothness of \(g\). Any loop on
it is represented in its dense regular open as above, with trivial
coordinate in \(P_i\). This proves the same contradiction.

## Testing a crossing divisor itself

Let \(j:F\to X\) be a morphism from a smooth connected projective
variety, for instance the resolution of a crossing divisor. Suppose
that \(N=j_*\pi_1F\) is normal in a finite-index subgroup of
\(\pi_1X\) and the nonzero restricted sheets are constant multiples
of one global holomorphic one-form \(\omega\) on \(F\). Assume that
at least one restricted sheet is nonzero and \(\omega\) does not
come from a pencil on \(F\). A ramified ternary datum of generic
span two then belongs to either fixed-scale image if and only if it
belongs to the other. At a singleton/pair crossing the restricted
sheets are \(c\alpha_F,c\alpha_F,-2c\alpha_F\). On a ramification
divisor of the quadratic pair they are
\(c\alpha_F,-c\alpha_F/2,-c\alpha_F/2\).

In a hypothetical projectively dense realization the projective
closure of \(N\) is normal in \(\mathrm{PGL}_3\), hence trivial or
the whole group. The former would give zero restricted spectrum
by compact holomorphic functoriality (also by approximation on
the closed scalar locus for an analytic character). In the latter
case the complex rank-one separation lemma on \(F\) excludes dense
monodromy if \(\omega\) does not come from a pencil: all the
restricted sheets are globally labelled constant multiples of it.
[Complex rank-one factorization and separation](spectral_rank_geometric_restriction_and_companions.tex)

On the building side Simpson's Lefschetz theorem for integral
leaves of \(\omega\) gives a connected regular level of the
holomorphic primitive in its period-kernel cover, whose
fundamental group maps onto that of the cover. A loop in the
level has zero building length in the sense proved below. Thus
every commutator word of \(\pi_1F\) has unit-modulus eigenvalues.
Under projective density these commutators span the matrix algebra
on the three-dimensional module, by Burnside. The trace pairing
bounds their entire image. Its normalizer acts boundedly on the
matrix algebra by conjugation, by testing on a basis of commutator
word matrices. This bounds \(N\) projectively, contradicting the
nonzero restricted spectrum. With density excluded, the ternary
subgroup classification and block comparison above finish the proof.
[Simpson, Theorem 1](https://www.numdam.org/item/CM_1993__87_1_99_0/)

The no-pencil hypothesis can be checked by requiring that the
image of \(F\) in its minimal Albanese quotient supporting
\(\omega\) have dimension at least two. Indeed a pullback from
a curve factors the minimal quotient map, up to isogeny and
translation, through the Abel--Jacobi image of that curve. A
one-dimensional image conversely gives a pencil by normalization
and Stein factorization. For a smooth ample divisor \(F\subset X\)
of dimension at least two, Lefschetz gives the group condition.
If \(\alpha\) on \(X\) has minimal Albanese image of dimension
at least two, its restriction also has this property. In fact
\(\operatorname{Alb}(F)\to\operatorname{Alb}(X)\) is onto, and
the integral on \(F\) of the square of the pulled-back invariant
Kähler form on the minimal quotient, wedged with an ample form
to complementary degree, is positive by ampleness of \(F\) and
generic rank on \(X\). For a curve crossing the indicated
repeated spectrum can occur with dense building monodromy.
[Explicit curve example](repeated_spectral_roots_dense_monodromy.tex)

## A joint real period fibre test

On a smooth splitting resolution \(a:Y\to X\) of an actual building
spectrum write its global holomorphic sheets \(\lambda_i\) with
multiplicity. On \(\widetilde Y\) set
\(D=(\operatorname{Re}\int\lambda_i)_i\). If one level of \(D\)
has a piecewise-smooth path component with finite orbit under
\([\pi_1Y,\pi_1Y]\), then all the sheets of this spectrum split
on a finite **étale** cover of \(X\). A nonempty smooth level
with finitely many components suffices. For a ramified quadratic
pair the criterion excludes an actual building spectrum.

For a path \(\xi\) from \(y\) to \(\gamma y\) in \(\widetilde Y\)
the largest absolute log-eigenvalue of the word \(a_*\gamma\) is
at most a fixed normalization constant times
\[
  \int_\xi\left(\sum_i
          (\operatorname{Re}\lambda_i(\dot\xi))^2\right)^{1/2}.
\]
For a classical point with these data the integrand is the metric
speed on apartment-regular paths. Approximate the projected loop
in its free homotopy class by loops missing the harmonic singular
set of real codimension at least two. Continuity of the root
multiset on compact sets gives the asserted bound for the
original path. For a Berkovich point approximate its spectral
tuple and the characteristic polynomial of this word by classical
characters. Each integrand is still defined continuously from the
unordered roots, and converges uniformly on bounded tangent
vectors above a compact neighbourhood of the loop. Apply the
path estimate to the actual harmonic maps on \(Y\) of those
approximants and pass to the limit.

A power of each commutator word preserves the specified component.
A path within it and the estimate show that the word has all
eigenvalues of absolute value one. Choose a finite-index normal
subgroup \(J\) of \(\pi_1X\), contained in \(a_*\pi_1Y\), with
connected algebraic monodromy in the semisimple representation.
Every commutator product in \(J\) lifts to a commutator product
in \(\pi_1Y\). On each simple \(J\)-module the derived group of
the connected algebraic closure acts irreducibly, since its
centre acts by scalars. Apply the trace-pairing and normalizer
argument to the commutator word matrices in this constituent.
It bounds \(J\) projectively, so each constituent has a single
scalar sheet determined by its determinant log-periods, repeated
with its dimension. For analytic points this identification
follows by bounded framed approximation on determinant-normalized
lifting extensions, or by comparison with the projectively
fixed-norm map and scalar harmonic coordinate. The finite étale
cover corresponding to \(J\) thus splits all sheets.
[Finite-index commutator and scalar-sheet calculation](rank_one_locus_fixed_scale_hitchin_images.tex)
