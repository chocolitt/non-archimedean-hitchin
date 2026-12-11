# A cross-ratio obstruction to finitely many contact types

5 September 2026. This gives an elementary obstruction to replacing
Hardt triviality by a finite contact-isotopy stratification in a family
of singular spectral supports. It is not an obstruction to a finite
collection of categorical models obtained by another method.

## 1. A local family of actual spectral surfaces

Use complex cotangent coordinates (x,s;xi,eta) on T^*C^2, with
holomorphic Liouville form

    lambda=xi dx+eta ds.

For a real parameter t in (3,4), set

    Y_t = union over a in {0,1,2,t} of {xi=a x, eta=0}.

Each component is a smooth complex Lagrangian surface, and the union
is reduced and finite of degree four over the (x,s)-plane. It is the
spectral support of the diagonal Higgs field with eigenforms

    0, x dx, 2x dx, t x dx.

All four components meet along x=xi=eta=0. The family is algebraic
in t. On the branch with parameter a, lambda has primitive a x^2/2,
and these primitives agree on the common singular curve. Thus in
the real contactization, with contact form dh+Re(lambda), the lifted
branch is

    xi=a x, eta=0, h=-Re(a x^2/2).

This is an actual subanalytic singular Legendrian lift.
In fact all these branch primitives are restrictions of the same
ambient holomorphic function x xi/2, independent of t.

## 2. The tangent configuration is a continuous invariant

At a point of the common singular curve the four real Legendrian
tangent planes share the real two-dimensional s-direction U. The
contact derivative of any C^1 contact equivalence must preserve this
common intersection. It therefore induces a conformal symplectic
linear isomorphism of the reduced vector space

    U^perp/U = C^2_(x,xi),

considered as a real symplectic four-dimensional space with form
Re(dxi wedge dx). The images of the four tangent planes are

    L_a = {(z,a z): z in C},        a=0,1,2,t.

They are real Lagrangian planes, pairwise transverse. Their following
invariant is preserved even by arbitrary real linear equivalences,
so preservation of the contact form is more than is needed here.

Decompose the ambient vector space as L_0 direct-sum L_1. For a not
equal to 1, the plane L_a is the graph of a real linear map

    S_a:L_0 -> L_1,        S_a = a/(1-a) Id,

using the natural complex-coordinate identifications of the two
planes. For the ordered quadruple form the endomorphism

    C_t = S_2^{-1} S_t = t/[2(t-1)] Id_{L_0}.

If a linear map carries one ordered quadruple to another, with
restrictions A_0 and A_1 on the first two planes, the graph maps
transform as S_a -> A_1 S_a A_0^{-1}. Hence C_t transforms by
conjugation. Its scalar eigenvalue t/[2(t-1)] is therefore invariant
and is injective as a function of t in (3,4).

For unlabelled branches, a contact equivalence can also permute the
four branches. There are only finitely many permutations; for any
fixed target configuration each permutation determines at most one
source value of t by the ordered invariant. Thus each contact-equivalence
class contains only finitely many parameters in this family.

There are consequently infinitely many distinct contact-equivalence
types of germs. In particular, no finite partition of (3,4), into
definable strata or otherwise, can make the fibers all contact isotopic
within each stratum. Contact isotopy would give a C^1 contact
equivalence of germs and hence the invariant just computed.

This obstruction persists after choices of local height charts or
compatible additive primitive constants: they do not change the four
tangent planes in the reduced contact vector space. The example
already has agreeing single-valued local primitives, so periods are
not its cause. Compatibility means that the branch primitives still
agree at their common locus, as required for a lift homeomorphic to
Y_t; independently separating the four branches in height would
change that lifting problem.

## 3. Fixed projective X, fixed rank, and normalized data

Choose a smooth projective curve C carrying a holomorphic one-form
omega with a simple zero, and another smooth projective curve C'.
Fix X=C times C' and alpha=pr_C^*omega. Let Y_t be the union of the
four sections of T^*X with values

    0, alpha, 2alpha, t alpha.

These are compact degree-four spectral supports on the same X.
They are the supports of actual complex Higgs bundles on O_X^4,
with the displayed diagonal eigenforms. Each is a direct sum of
rank-one harmonic Higgs bundles, so it corresponds to a semisimple
complex local system with zero rational Chern classes.

Near a simple zero of omega a holomorphic coordinate can be chosen
so that omega=x dx. Thus the preceding local calculation applies
along that zero times C'. A contact comparison in local height
charts would have to identify these four-branch germs, possibly
at another point of the same singular locus, and preserve the same
finite orbit of cross-ratios. No global real-valued primitive of
alpha, or global lift into one fixed real contactization, is assumed.

The family has a fixed finite-dimensional algebraic Hitchin
parameterization. Restricting t to a closed subinterval of (3,4)
already gives a compact real parameter family. Normalizing the
Hitchin data by an overall positive cotangent dilation leaves the
cross-ratio unchanged. More generally a common nonzero scalar
multiplication of all slopes leaves the linear quadruple invariant
unchanged, so projectivizing the spectral data does not remove this
continuous parameter.

There is therefore no general finite contact-isotopy stratification
even for the singular spectral supports of fixed-rank local systems
on a fixed smooth projective surface. Their possible nonnormality
is essential to the scope of this example: four branches meet along
a singular curve. No counterexample confined to normal supports is
claimed.

## 4. The precise consequence for uniformity arguments

Hardt's semialgebraic triviality theorem concerns homeomorphisms.
It can be applied to the proper compact-support family above,
including marked singular loci and branches, but it does not make
those homeomorphisms differentiable at the singular curve. There
is no conflict with the tangent invariant: even an arbitrary C^1
ambient diffeomorphism would have to respect the linear quadruple.

Thus a proposed argument of the form

    finite Hardt partition -> finitely many contact-isotopy types
        -> finitely many GKS-identified microlocal models

fails at its first implication. Passing to finitely many local
height charts does not repair this implication.

The conclusion is limited to that method. The microlocal categories
of different contact types might still admit equivalent finite
integral descriptions; the cross-ratio calculation makes no
categorical inequivalence claim. Finite ambient sheaf models with
complete microlocal tests, or another direct comparison retaining
all descent data, remain separate possibilities. See
[the uniform transfer memorandum](uniform_spectral_microlocal_transfer.md).
