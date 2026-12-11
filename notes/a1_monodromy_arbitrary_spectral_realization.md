# Spectral realization for reductive monodromy of type A1

5 September 2026. This extends the rank-two construction to representations
of arbitrary dimension whose algebraic monodromy has only rank-one simple
factors in its identity component. It imposes no condition on the spectral
singularities or multiplicities. Sections 1--4 prove the connected case.
Section 6 removes connectedness by retaining the component cover and the
topological lifting data throughout the construction.

## 1. Statement

Let X be a smooth connected projective complex surface, let K be a finite
extension of Q_p, and let rho: pi_1(X) -> GL(V_K) be semisimple. Let G
be its algebraic monodromy group, with the faithful representation
iota: G -> GL(V_K) coming from this inclusion.

**Theorem.** Suppose G is geometrically connected and every almost-simple
factor of its geometric derived group has root system A1. Then the full
building spectral cycle of rho is the spectral cycle of a semisimple
complex local system of rank dim(V_K). This holds for every residue prime.

In particular the theorem allows arbitrary symmetric powers and tensor
representations of the rank-one factors, arbitrary central characters,
and repeated weights. It does not require the given representation to
split into actual two-dimensional representations of pi_1(X).

After a finite extension of K we may split G and identify it with a split
reductive group G_0 defined over Q. We keep the extended valuation equal
to the original valuation on K. The natural scalar-extension embedding
of enlarged GL(V) buildings is then isometric. Its image is closed and
convex, so equivariant nearest-point projection shows that an original
harmonic map remains harmonic in the larger building. Its apartment
differentials are unchanged, and spectral uniqueness therefore preserves
the building spectral datum. Algebraic representations of the split group
in characteristic zero are sums of highest-weight representations, so
iota can also be identified, after a change of basis, with a representation
defined over Q. In what follows write G for this split group.

## 2. The rank-one group input retains topology

The precise input is the [fixed-topological-type PGL2
proposition](pgl2_spectral_realization_with_topological_type.md): given
a Zariski-dense representation pi_1(X) -> PGL2(K), choose an abstract
embedding of its finitely generated coefficient field into C. There is
a reductive complex PGL2 representation with the given building
quadratic differential and with the same topological principal PGL2
bundle as this reference complex representation.

That proposition includes bounded representations: their quadratic
differential is zero, and a zero-limit of the reference Higgs bundle
realizes zero in the same topological type. In the unbounded case,
orbicurve factorization and a parabolic spectral construction preserve
the topological type. The elliptic one-cone case is checked separately.
Thus neither bounded factors nor exceptional orbicurves are discarded.

Only the original arithmetic coefficients are embedded into C. This
embedding supplies topology; it is not asserted to preserve harmonic
differentials.

## 3. A finite central isogeny retains the simultaneous lifting data

For a connected reductive group, put A=G/G_der. The natural map

    f: G -> G_ad x A

is a finite central isogeny. Its kernel is Z(G) intersect G_der,
which is finite; its differential is an isomorphism, and its image
is all of the connected target. Under our hypothesis the target is

    H = PGL2^s x G_m^d.

The isogeny identifies the enlarged real buildings of G and H, with
compatible apartment coordinates and metrics: it identifies the root
groups and is an isomorphism on real cocharacter spaces. The central
directions undergo the linear map induced by the isogeny. In particular
the differential for G is recovered from the projective factor data
and torus differentials by the inverse of df. There is no assumption
that G(K) surjects onto H(K), or that p is prime to the central kernel.

Choose one finitely generated field of definition for rho and all these
group maps, and embed it into C. This gives a complex reference
representation rho_0: pi_1(X) -> G(C), and a topological principal
G(C)-bundle P_0. Let Q_0=P_0 x^G H be its quotient bundle.

Each projection of rho to a PGL2 factor is Zariski dense, because rho
is dense in G. Apply Section 2 to obtain a new flat projective bundle
Q_i, topologically isomorphic to the corresponding factor of Q_0,
with the prescribed arithmetic quadratic differential q_i.

The torus factors can be treated while retaining their topology as
well. Let chi_0: pi_1(X) -> C^* be one reference character and write
chi_u=chi_0/|chi_0|. The positive real character |chi_0| has a
topologically trivial associated complex line bundle. Hence chi_u
has the same topological line bundle as chi_0, including its torsion
first Chern class. If beta is the desired holomorphic one-form from
the corresponding arithmetic valuation character, equip the unitary
line bundle L_u with the Higgs field beta. The resulting harmonic
line bundle gives a complex character with spectral form beta and
the required topological line bundle. Do this independently for the
d chosen torus coordinates.

Take the product of the new projective and torus flat bundles. This
is a reductive flat H(C)-bundle Q: the unipotent radical of the joint
algebraic monodromy projects to a normal unipotent subgroup of each
reductive factor image, hence projects trivially to every factor and
is trivial. Its underlying topological
bundle is isomorphic to Q_0. Transport the existing topological lift
P_0 through such an isomorphism. We obtain a topological G(C)-bundle
P with P x^G H isomorphic to Q.

**Finite central lifting lemma.** If f: G -> H is a finite central
isogeny of complex Lie groups and a principal H-bundle Q has a
topological G-lift P, every flat connection on Q lifts to a flat
connection on P.

Indeed, after choosing compatible local trivializations, apply the
inverse of df to its Lie(H)-valued connection forms. The resulting
forms obey the G transition law: the extra kernel is discrete and
central, so its differential is zero and its adjoint action is
trivial. The curvature also lifts through df, and hence is zero.
Equivalently, the covering P -> Q identifies their tangent spaces
locally and pulls back the horizontal distribution. Smooth
representatives of the topological bundles and isomorphisms may be
used on the smooth manifold X.

Applying the lemma gives a complex representation rho_C into G.
It is reductive: the unipotent radical of its algebraic monodromy
would map into the unipotent radical of the reductive image in H,
and would therefore lie in a finite group, so must be trivial.
The harmonic metric of Q also lifts through the same central
covering. Consequently all its projective quadratic invariants and
torus one-forms remain exactly q_i and beta_j.

This simultaneous lift is essential. Choosing arbitrary linear
lifts of the factors, or taking square roots of determinant
characters, would not account for the original central quotient.

## 4. Recovering the entire representation's spectral cycle

We record the functoriality needed to pass from G to its faithful
representation iota. Choose a maximal split torus T of G. On its
apartment a toral building embedding induced by iota has differential

    v -> (mu(v))_mu,

where the weights mu of V are listed with their multiplicities.
Thus the local apartment differential a for a harmonic G-building
map gives the unordered spectral forms

    { mu(a), with multiplicity dim(V_mu) }.
    (1)

The existence of the requisite equivariant toral isometric embedding
is Landvogt's building theorem, explicitly recalled in
[Kisin--Pappas, Section 1.2.1](https://people.math.harvard.edu/~kisin/dvifiles/parahoric.pdf).
Their subsequent minuscule constructions are not a restriction on
this general embedding theorem. We use only the building theorem,
not any integral-model statement from that paper.

For clarity, the metric on the G apartment is the one pulled back
from the faithful representation. Its Weyl-invariant quadratic form
splits as positive multiples of the metrics on the simple factors,
together with a positive definite form on the central directions.
There are no mixed terms between simple factors or between a
simple factor and the center. Multiplying a factor metric by a
positive constant does not change its harmonic map. In the central
Euclidean factor, the harmonic representative of the translation
class is likewise independent of a constant positive definite
target metric. We may therefore take the product of the individual
factor harmonic maps.

An isometric embedding of complete CAT(0) spaces has closed convex
image: geodesics in the source map to the unique geodesics between
their image endpoints. The product harmonic map, followed by the
building embedding, is therefore harmonic for the original GL(V)
representation. Spectral uniqueness identifies its forms (1) with
the original building spectrum. Choices of apartment origins add
constants to the embedding and do not affect (1).

The analogous complex assertion is the tensor/principal-group
functoriality of nonabelian Hodge theory; see
[Simpson, Higgs bundles and local systems, Sections 1 and 6](https://pmihes.centre-mersenne.org/articles/10.1007/BF02699491/)
and the principal harmonic-bundle formulation in
[Simpson, Moduli of representations II, Section 9 and Lemma 9.14](https://www.numdam.org/item/PMIHES_1994__80__5_0.pdf).
The Higgs bundle associated to iota composed with rho_C is obtained
by applying iota to the G-Higgs bundle. Its generic eigenforms are
given by the same weight formula (1).

It remains to check that q_i and beta_j determine (1), not just its
scalar energy. The Lie algebra isomorphism df identifies the Cartan
of G with the Cartans of the PGL2 factors and the Lie algebra of A.
The Weyl group is (Z/2)^s, acting by independent signs on the s
rank-one Cartan coordinates and trivially on the d central ones.
Locally at a generic point, choose square roots a_i of the pure
quadratic tensors q_i. Together with the beta_j these determine
the Cartan-valued differential a up to precisely that Weyl group.
The weight multiset of every representation is Weyl invariant,
so (1) is independent of all those choices. The original arithmetic
map and the constructed complex Higgs field therefore have the
same full multiset, not merely equal norms.

If some q_i is zero, the corresponding generic semisimple Cartan
coordinate is zero. A possible nilpotent part of the complex Higgs
field changes no joint eigenvalues. If distinct weights take the
same value on a, their multiplicities add on both sides. Equality
on this generic locus gives equality of the global characteristic
coefficients, since they are holomorphic. It also gives equality
of the spectral cycles with all generic multiplicities.

The representation iota composed with rho_C is semisimple and has
dimension dim(V_K). This proves the theorem.

For example, an m-th symmetric power of a standard rank-two factor
has spectral forms m*a, (m-2)*a, ..., -m*a, where a^2=q. For the
four-dimensional representation of
SO4=(SL2 x SL2)/{(1,1),(-1,-1)}, the forms are
a+b, a-b, -a+b, -a-b. The theorem applies even when the original
SO4 representation has no lift to SL2 x SL2. If a=b, two of these
forms coincide at zero; the conclusion retains that multiplicity.

## 5. What remains outside this theorem

The proof does not impose normality, reducedness, smoothness, or
restrictions on intersections between spectral components. It also
does not transport the original arithmetic spectral sheaf or prove
vanishing of its prescribed local defects.

It does not handle an identity component with a simple factor of rank
at least two. A theorem on a finite etale cover by itself would not
handle disconnected monodromy: equivariant descent of the chosen
complex objects would be an additional step. Section 6 supplies that
step for the groups considered here by making the construction on X.

Independent review checked the central torus replacement, the simultaneous
finite-central lift and reductivity, the unrestricted faithful building
embedding theorem, harmonic compatibility, and reconstruction of the
weight multiset from the factor data. A separate independent review checked
the covering homomorphism, induction over a fixed component cover, and
virtually-torus construction used in the extension below.

## 6. Disconnected algebraic monodromy

**Theorem.** The theorem in Section 1 remains true when G is disconnected,
provided every almost-simple factor of the geometric derived group of
G's identity component has type A1. In particular it includes virtually
torus monodromy and finite monodromy. There is no residue-prime restriction.

Write Gamma=pi_1(X). After a finite extension of K, arrange that the
identity component is split and all geometric components are defined
over K and have K-points. Retain the original normalization of the
valuation. Set

    D = (G^0)_der,   B = G/D,   T = B^0,
    Pi = G/G^0 = B/B^0,   D_ad = PGL2^s.

The given representation induces a surjection Gamma -> Pi. Let
X' -> X be the corresponding connected finite etale cover and let
Gamma_0=pi_1(X') be its kernel. Zariski density gives
closure(rho(Gamma_0))=G^0.

Choose one finitely generated field of definition for G, its faithful
representation, the pinning and group maps below, and the finitely many
matrix entries specifying rho on generators. A complex embedding gives
a reference G(C)-representation and reference principal bundle P_0.
There is no assertion that the entire disconnected group, including
its extension cocycle, is defined over Q. Use the same component labels
and the same Pi-cover for all reference and replacement bundles.

### A finite covering which separates the two constructions

Choose labels and pinnings of the factors of D_ad. The pinned splitting

    Aut(D_ad) = D_ad semidirect S_s

is the special case of [Conrad, Theorem 7.1.9(3)](https://math.stanford.edu/~conrad/papers/luminysga3smf.pdf)
for this adjoint group. Conjugation by G defines a permutation action
tau:Pi -> S_s. Write conjugation by g as (c(g),tau(pi(g))). Then

    c(gh) = c(g) tau(pi(g))(c(h)).

Consequently there is an algebraic homomorphism

    phi: G -> H := D_ad semidirect_tau B,
    g |-> (c(g), g mod D),

where B acts on D_ad through Pi. Its kernel is exactly Z(D). It is
surjective: over an algebraic closure, lift b in B to g in G and
multiply g on the left by an element d in D with
d_ad=a c(g)^(-1) to reach any prescribed (a,b). Thus phi is a finite
surjective homomorphism with an isomorphism on Lie algebras.

The kernel need not be central in the disconnected group. This causes
no connection-lifting obstruction once a topological G-lift is supplied:
the map of principal bundles is a covering, and the pullback of a flat
horizontal distribution is G-equivariant and flat. This is the
covering-space proof of the lifting lemma in Section 3, which does not
require global centrality. All of this is in characteristic zero;
the residue prime may divide the order of the finite kernel.

### Induction of the projective factors over the fixed cover

The permutation action partitions {1,...,s} into Pi-orbits. For one
orbit O choose a factor o and let Gamma_o be its stabilizer in Gamma.
The corresponding intermediate cover X_o -> X is finite etale and
projective. The o-coordinate of c on Gamma_o is an honest representation

    sigma_o: Gamma_o -> PGL2(K).

It is Zariski dense because Gamma_o contains Gamma_0, whose image is
dense in G^0. Apply the fixed-topological-type proposition of Section 2
on X_o. It produces a complex projective representation sigma'_o with
the required quadratic differential and with the same full topological
PGL2-bundle as its reference representation.

This representation induces a representation on X with the prescribed
permutation part. Explicitly, choose gamma_i in Gamma with gamma_i o=i
and gamma_o=1. Define

    c'(gamma)_i = sigma'_o(gamma_i^(-1) gamma gamma_(gamma^(-1)i)).

The argument of sigma'_o lies in Gamma_o, and the cocycle identity is
immediate by inserting gamma_(gamma^(-1)i) between two factors. Hence
(c'(gamma),pi(gamma)) is a representation into PGL2^O semidirect Pi.
Every original cocycle on this orbit is conjugate by an element of
PGL2^O to the cocycle induced from its o-coordinate. Thus this procedure
uses the reference representation on X_o with its correct identification.

The same construction retains the required topology **over the identity
of the fixed Pi-cover**. For a fixed principal Pi-bundle Q_Pi on X,
lifts to PGL2^O semidirect Pi are equivalent to principal PGL2-bundles
on the associated cover Q_Pi times^Pi O=X_o. To see this, trivialize
Q_Pi on open sets. A PGL2-bundle on the cover is a tuple of bundles
on the sheets, and the transition permutations and their component
transition maps are precisely the semidirect-product transition maps.
The construction also identifies bundle isomorphisms. Thus an
isomorphism on X_o induces an isomorphism over identity Q_Pi, not
merely an abstract isomorphism of the component covers.

Perform this construction for all factor orbits. It gives the new
D_ad semidirect Pi flat bundle and its reference topological
identification over Q_Pi.

### The virtually-torus factor retains both topology and component data

Here is the required elementary lemma for B. Put

    T_c = Hom(X^*(T), S^1),
    T_+ = Hom(X^*(T), R_(>0)),
    A = Hom(X^*(T), R).

Every component acts on T by an integral torus automorphism, so T_c
and T_+ are normal in B(C). The extension B(C)/T_c of Pi by the real
vector group A splits: H^2(Pi,A)=0 by averaging over the finite group.
The inverse image K_B of a chosen finite splitting is compact, being
an extension of Pi by T_c. Multiplication gives a real Lie group
decomposition

    B(C) = T_+ semidirect K_B.

Indeed T_+ maps isomorphically to the vector subgroup A in B(C)/T_c,
its intersection with K_B is trivial, and the two subgroups generate
B(C). The action of K_B on T_+ factors through Pi. In particular the
compact projection B(C) -> K_B is a group homomorphism.

Compose the reference B-representation with this projection to get
kappa:Gamma -> K_B. It retains the Pi quotient and the full topological
B-bundle. More explicitly, write the reference representation as
(v_0,kappa), where v_0 is an A-valued cocycle for the Pi-action.
The representations (t v_0,kappa), for 0 <= t <= 1, give an explicit
homotopy of flat bundles over the fixed component cover.

On X', the arithmetic B-representation takes values in the split
torus T(K). Its character valuations give the usual vector of
holomorphic building one-forms, denoted beta. Conjugation in Gamma
gives exactly the Pi-action on the character lattice. Consequently
beta descends to a holomorphic one-form on X with values in the
finite-monodromy local system Lie(T)_kappa. This descent is for a
specified differential obtained from the arithmetic representation;
it makes no independent choices of realizations on X'.

Let D_kappa be the compact flat connection and use a K_B-invariant
Hermitian metric. The holomorphic form beta is D_kappa-closed: after
pullback to X' this is the closedness of holomorphic one-forms on a
compact Kähler manifold. All brackets of Lie(T)-valued forms vanish.
It follows that

    D_B = D_kappa + beta + beta^*

is flat and satisfies the harmonic-bundle equations with Higgs field
exactly beta. This construction uses the desired one-forms directly,
so no convention identifying valuation with logarithmic absolute
value is left implicit. The connection is on the compact bundle
extended to B(C); its underlying topological B-bundle is the reference
one, over identity Q_Pi. Its linear monodromy is reductive because
an algebraic subgroup of B has torus identity component.

### Assembly and verification of the full spectral cycle

The new projective and B-representations have the identical Pi
quotient. Since

    H = (D_ad semidirect Pi) times_Pi B,

they combine to an honest H(C)-representation on X. Their topological
isomorphisms over identity Q_Pi combine to an isomorphism with
P_0 times^G H. The reference bundle therefore supplies a topological
G-lift. Pull back the flat connection through the finite covering phi
to obtain a complex G-representation.

Its monodromy is reductive. On the finite-index subgroup Gamma_0,
the projective factor closures are reductive and the B-image lies in a
torus. The unipotent radical of the joint closure maps trivially to
every factor, hence is trivial. Passing through a finite kernel and
then adjoining finitely many components preserves reductivity.

To verify the spectrum, pull back to X'. On this cover the original
and constructed representations take values in the identity components.
The induced projective factors have the prescribed
arithmetic quadratic differentials, including their deck transforms,
and the central differential is beta. The connected-group weight
calculation in Section 4 applies to the original faithful representation
restricted to G^0. It gives equality of all joint eigenforms with
their multiplicities. Pullback of holomorphic characteristic tensors
along a finite etale surjection is injective, so the spectral equality
holds on X as well.

The final connection was constructed on X before making this last
comparison. In particular the proof does not assume that arbitrarily
chosen complex local systems on X' descend. It also needs no building
embedding theorem for disconnected groups: the building comparison
is made on the connected component cover. This proves the theorem.
