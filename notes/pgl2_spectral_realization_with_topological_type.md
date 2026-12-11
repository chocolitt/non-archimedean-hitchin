# Dense PGL2 spectral realization with the topological bundle retained

5 September 2026. This strengthens the dense rank-two argument in
[the DM-curve note](rank_two_dm_curve_spectral_realization.md) in the
particular way needed for a finite central covering of a product of
PGL2 groups. It does not require an SL2 lift of the given representation.

## 1. Statement

Let X be a smooth connected projective complex variety, K a finite
extension of Q_p, and

    rho: pi_1(X) -> PGL_2(K)

a Zariski-dense representation. Let q_rho be its building quadratic
differential, using one fixed compatible normalization. Choose an
embedding into C of a finitely generated characteristic-zero field
containing coefficients for rho, and let P_ref be the topological
PGL_2(C)-bundle of the resulting complex representation.

Then there is a reductive complex PGL_2 local system with quadratic
differential q_rho whose underlying topological principal bundle is
isomorphic to P_ref.

The topological type here means the full principal-bundle isomorphism
class, not merely its rational characteristic classes or its SL2
lifting obstruction. The residue characteristic is unrestricted.

## 2. Properness with a fixed topological type, and the zero case

The Hitchin morphism on the Dolbeault moduli of semiharmonic principal
G-bundles on a smooth projective X is projective for every complex
reductive G: see [de Cataldo, *Projective Compactification of Dolbeault
Moduli Spaces*, Set-up 2.0.1, Section 2.1, and Proposition 2.2.2](https://www.math.stonybrook.edu/~mde/MyPublishedPapers/CPT%20DOLBEAULT.pdf).
In particular this applies to G=PGL_2 and to the moduli corresponding
under nonabelian Hodge theory to reductive local systems.

The topological type is locally constant in this moduli problem.
Locally a family is represented by a family of principal bundles;
restriction along a path gives isomorphic underlying topological
bundles. Passing to the polystable representative of a semistable
object does not change the topological type: the unipotent radical
discarded by its Levi reduction is contractible. Thus a fixed
topological type specifies a union of connected components. There are
only finitely many connected components in this finite-type moduli
space, so this union is both open and closed. The Hitchin map restricted
to it remains proper, and its image is closed.

For any reductive reference representation, let (P,theta) be its
nonabelian Hodge correspondent. Scaling theta by t in C^* retains the
topological type. Its quadratic invariant is t^2 q_theta. Properness,
or just closedness of the fixed-type Hitchin image, therefore shows that
zero belongs to that same image.

If rho is bounded, its building map is constant and q_rho=0, so this
proves the assertion. The limiting complex Higgs field need only be
nilpotent; the argument does not claim that its Higgs field is zero or
that the resulting representation is unitary.

## 3. The unbounded projective factorization

A dense unbounded PGL_2(K) action is non-elementary. Apply
[Delzant, *Kahler groups, R-trees, and holomorphic families of Riemann
surfaces*, Theorems 2--3 and the proof of Theorem 3](https://irma.math.unistra.fr/~delzant/KahlerTrees.pdf)
to its minimal Bruhat--Tits subtree. This gives a holomorphic map with
connected fibers to a compact hyperbolic orbicurve,

    f:X -> C_orb,
    pi_1(X) ->> Pi=pi_1^orb(C_orb),

and a factorization of the harmonic differential. The group kernel
fixes the factorization map's image in the minimal tree pointwise, hence
its convex hull, which is the whole tree. A non-elementary subtree has
at least three ends. A projective linear transformation fixing those
three boundary points is the identity. Therefore the projective
representation itself factors:

    rho=psi o f_*,       q_rho=f^* q_orb.

No SL2 lifting assumption enters this argument. This is also the
projective factorization checked in Section 7 of
[the earlier rank-two note](rank_two_arbitrary_spectral.md).

Reduce each orbifold order to the actual projective inertia order and
remove trivial projective inertia. Write C for the coarse curve and D
for the remaining marked divisor. Then

    q_orb in B=H^0(C,K_C^2(D)).

Extend the chosen coefficient embedding to include psi; this is
possible for a further finitely generated field extension. The complex
reference orbifold representation gives a topological projective
bundle P_0 with f^*P_0 isomorphic to P_ref.

## 4. Generic differentials on precisely P_0

The construction in Sections 2--3 of
[the DM-curve note](rank_two_dm_curve_spectral_realization.md) already
retains P_0; its final SL2 lifting step is unnecessary here. We recall
the data that must be kept.

Lift P_0 to a genuine topological U(2) orbifold bundle V_0. The
obstruction lies in H^3(C_orb,Z), which vanishes: for the coarse-space
map the odd positive cohomology of each cyclic stabilizer is zero,
and the even positive direct images are skyscraper sheaves on the
real two-dimensional coarse curve. Local cyclic inertia representations
also lift to U(2), so the smooth U(1) gluing gerbe gives genuine orbifold
bundles, not just a homotopy-quotient class.

Choose a holomorphic structure on V_0. Retain the two exact rational
weights at every point of D and its coarse determinant line L. They
determine the topological rank-two orbifold bundle, hence P_0.

Put A=K_C(D). For generic q in B in the cases

    g>=2;       g=1 and |D|>=2;       g=0 and |D|>=4,

the double cover a:Sigma_q -> C, defined by lambda^2=q in Tot(A), is
smooth and connected. Choose M on Sigma_q with Nm(M)=L tensor A;
surjectivity follows from Nm(a^*T)=T^2 on Pic^0, after first adjusting
the degree. Then E=a_*M, with Higgs field given by multiplication by
lambda, has determinant L. At each marked point its nonzero nilpotent
residue has a unique kernel/image line; give it the prescribed higher
weight. The field is strongly parabolic. Irreducibility of the spectral
polynomial over C(C) proves stability for these exact weights.

The orbifold/parabolic correspondence and the Yang--Mills--Higgs
existence theorem give a flat projective connection with invariant q
on precisely P_0. The relevant primary statements are
[Nasatyr--Steer, Proposition 1.1(3), Theorem 3.3, Proposition 5.2,
and Section 6A](https://arxiv.org/pdf/alg-geom/9504015).
The U(2) bundle may have nonzero degree: its connection has scalar
curvature, and its projectivization is flat.

Pullback gives a reductive projective local system on X on P_ref with
quadratic differential f^*q. Its harmonic metric pulls back, so
reductivity here follows from the metric, without an assertion about
arbitrary subgroup restrictions.

For the desired possibly singular or reducible q_orb, take generic
q_j tending to q_orb. Closedness of the Hitchin image with topological
type P_ref, proved in Section 2, puts f^*q_orb in that same image.

## 5. The elliptic one-cone exception retains inertia

If g=1 and |D|=1, all elements of B are squares of holomorphic
one-forms on the coarse elliptic curve. The smooth connected spectral
cover argument does not apply. A diagonal Higgs bundle would realize
the invariant but would not retain P_0 or the prescribed inertia.

Instead apply [Nasatyr--Steer, Section 5D, Proposition 5.8](https://arxiv.org/pdf/alg-geom/9504015).
For the fixed U(2) orbifold bundle its nonzero determinant fibers are
Jacobian tori. Section 5 has the explicit standing hypothesis that
the fixed bundle admits no reducible Yang--Mills--Higgs pairs.

That hypothesis holds in the present case. A reducible pair would
split into two parallel lines for the associated projectively flat
connection, so its projective holonomy would lie in a torus and be
abelian. The elliptic orbifold relation is [a,b]c=1. Its commutator
would be trivial, forcing the sole cone generator c to have trivial
projective image. This contradicts the prescribed nontrivial projective
inertia. Thus Proposition 5.8 supplies every nonzero q on the required
topological type, and Section 2 supplies q=0 after pullback.

If g=0 and |D|<=3 then B=0 and Section 2 applies. If g=1 and D is
empty, psi factors through the abelian coarse elliptic group and
cannot be Zariski dense. These exhaust the exceptions.

## 6. Consequence for a finite central covering

Suppose a connected complex semisimple group G has

    G_ad=PGL_2^s,

and a complex reference G-local system has underlying bundle Q_ref.
For each factor, apply the preceding fixed-type construction whenever
its quadratic datum comes from a dense p-adic factor; bounded factors
use Section 2. The product of the resulting flat PGL_2 bundles is
topologically isomorphic to the adjoint bundle of Q_ref.

Transfer this flat connection to that adjoint bundle and lift it through
the fixed G-bundle Q_ref along G -> G_ad. A finite central covering is
an isomorphism on Lie algebras, so the connection forms lift uniquely
and their curvature remains zero. This produces a genuine G-local
system, retaining all factor quadratic data. The harmonic metric
lifts as well. The finite center introduces no extra differential.

This is the topological and complex-Hodge part of the product argument.
The [connected A1-monodromy theorem](a1_monodromy_arbitrary_spectral_realization.md)
now checks the building functoriality and reconstruction of every
representation's weight multiset from these quadratic data. It also
handles a central torus through G -> G_ad x G_ab. Thus the assembly
gives spectral realization for connected reductive monodromy with all
simple factors of type A1, without restrictions on spectral singularities
or multiplicities. The present note supplies its fixed-topological-type
rank-one-group input.
