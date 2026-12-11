# Local contact height does not automatically give a uniform spectral model

5 September 2026. This is a bounded refinement of
[uniform_spectral_microlocal_transfer.md](uniform_spectral_microlocal_transfer.md).
It gives two concrete obstructions to the proposed compact-family shortcut,
and a sufficient uniform statement when actual quantization kernels are
controlled. Neither obstruction is a counterexample to spectral realization
or to the possible existence of a more elaborate finite atlas.

## 1. Vanishing periods obstruct a relative height chart

Work in T* C² with base coordinates (z,s), cotangent coordinates (xi,eta),
and Liouville form lambda=xi dz+eta ds. The family

    Y_t = {xi²=z²-t, eta=0}

consists of degree-two spectral Lagrangian surfaces, finite over the base.
At t=0 its two smooth components meet along a line. For t nonzero it is
smooth near that line.

Put x=z+xi and y=z-xi. On a fiber we have xy=t and

    lambda = d((x²-y²)/8) - (t/2) dx/x.

For t nonzero take the loop x=sqrt(|t|)exp(i theta), y=t/x, with s=0.
It shrinks to the central singular point as t tends to zero, and

    integral_loop lambda = -pi i t,
    integral_loop Re(lambda) = pi Im(t).

Thus every fixed ambient neighborhood of the central point contains, for
arbitrarily small parameters, a smooth loop on which Re(lambda) has nonzero
period.

**Consequence.** There do not exist fixed neighborhoods U of the central
point and V of t=0 and functions c_t on Y_t intersect U, for all t in V,
with dc_t=Re(lambda) on the smooth fibers. No continuity in t is needed for
this contradiction. Such functions would have zero integral around every
closed loop.

The distinction is between a local primitive near each point of each
fixed fiber and a primitive on one neighborhood of the **total central
point**, uniformly for nearby fibers. The former exists; the latter fails.
In fact the central fiber itself has an ambient primitive: z xi/2 restricts
to a primitive of lambda on both components. The failure therefore does
not depend on the previously discussed nonnormal failure of an ambient
primitive for a single fiber.

In the real contactization with form du+Re(lambda), a lift that is a graph
over the entire Y_t intersect U would have height u=-c_t. Hence the same
calculation rules out this uniform family of relative graph lifts.

This is not a claim that there is no finite atlas after cutting fibers,
retaining overlaps and their translations, or using local systems or
Novikov coefficients. Indeed on a cut annulus a primitive uses log(x);
going around its missing cycle changes the primitive by -pi i t. The
calculation identifies data that localization of height must retain.

## 2. Compactness or projective normalization does not eliminate the issue

The exact polynomial model above is local. It also occurs, to first order
in its period, in a fixed global family of spectral curves.

Choose a compact Riemann surface C of genus at least two, a holomorphic
one-form alpha with a simple zero at a point a, and a quadratic differential
beta nonzero at a. Such choices exist by basepoint-freeness of the canonical
and bicanonical systems and the generic simple-zero property. Set

    q_t=alpha²-t beta.

Use a local coordinate z at a with alpha=z dz, and write beta=b(z)dz²,
where b(0) is nonzero. For a small fixed circle |z|=delta and sufficiently
small t, one sheet of the spectral curve above that circle has

    xi=z sqrt(1-t b(z)/z²).

Its Liouville period is

    integral xi dz = -pi i b(0)t + O(t²).

This follows by expanding on the fixed circle and taking the residue.
Every prescribed sufficiently small neighborhood contains such a circle;
for arbitrarily small t the real part of this period is nonzero. Thus
there is no uniform relative real-height chart there either. Pulling this
family back to X=C x C' gives the corresponding fixed projective surface
example.

The section q_0=alpha² is globally nonzero. The family therefore persists
in an affine chart of the projectivized quadratic Hitchin base near
[q_0]. Normalization rescales its nonzero periods; it does not make them
vanish. This addresses projective normalization without pretending that
the exact local polynomial q_t=z²-t is itself a global quadratic
differential on a projective curve.

These are geometric spectral families. No assertion is made that the
particular parameterized family comes from arithmetic representations.
The examples already have ordinary complex curve spectral realizations;
they obstruct the proposed **uniform relative primitive argument**, not
realization.

A finite cover of the compact total family by open sets each carrying such
relative primitives cannot exist, because the set containing the total
central point would contradict Section 1. A parameter stratification that
treats t=0 separately, or more elaborate charts with cuts and translations,
is not ruled out. It requires its own relative and gluing construction.

## 3. Compact contact endpoints do not bound their sheaf quantizations

There is a separate, published caution concerning the choice of isotopies.
Guillermou--Kashiwara--Schapira,
[*Sheaf quantization of Hamiltonian isotopies and applications to nondisplaceability problems*](https://arxiv.org/pdf/1005.1517),
Theorem 3.7 constructs the normalized kernel of a homogeneous Hamiltonian
isotopy over any coefficient ring of finite global dimension, including Z.
Remark 3.8 and Proposition 3.12 give bounded kernels and bounded-category
equivalences on relatively compact time intervals under their compact-base
support hypothesis (3.3).

The interval qualification is substantive. Their Example 3.11 is the
geodesic flow of the round sphere S^n, n>=2. The flow has period 2pi, so its
contact transformation at each time 2pi m is the identity. Nevertheless the
quantization along the actual path is not uniformly bounded as m grows.
The explicit formula in that example gives, at time 2pi m, a diagonal term
in cohomological degree 2m(n-1), as well as terms locally constant on
S^n x S^n in lower degrees. After microlocal localization away from zero,
the diagonal term retains the shift.

This does not prevent choosing the constant isotopy for the identity
transformation. It shows that identical endpoints do not determine the
graded continuation kernel of a specified path. Thus discarding periodic
height winding does not, by itself, control winding of contact isotopies
and its degree shifts. A uniform argument needs compatible isotopies or
grading data, not just finitely many contact endpoints.

## 4. A usable sufficient statement from actual kernels

The following stronger hypotheses do give the desired local boundedness.
They are more concrete than a trivialization of the support alone.

Let M be a compact real analytic manifold, let J be an open interval containing zero, and
choose a compact subinterval I inside J. Suppose an actual homogeneous
Hamiltonian isotopy Phi on the nonzero cotangent bundle is given for all
times in J. Let K_Z be its integral GKS kernel, normalized at time zero.
Assume, on the compact region used for convolution, that K_Z is
subanalytically constructible with perfect integral stalks and that a
single finite constructible model for the kernel and its projection
operations has been fixed. For example, such a model can be verified by
triangulating a specified proper subanalytic kernel correspondence.
Merely smooth Hamiltonian data do not automatically supply this finite
constructibility statement.

Fix a finite ambient Whitney triangulation for input ordinary sheaves.
For any field k and any input sheaf F constructible for that triangulation,
concentrated in degree zero, with stalk dimensions at most r, the family

    K_Z tensor^L k composed with F

has ordinary cohomology in a uniformly bounded degree interval and stalk
dimensions bounded by C r, where C depends only on the fixed finite
kernel/input model. It is constructible for a finite target stratification
independent of F and k.

**Reason.** A sheaf on a finite triangulation has the standard finite
resolution by vertex projectives: its terms are finite sums indexed by
chains of incident cells, tensored with the corresponding stalk vector
spaces. The chain length and number of terms are bounded by the fixed
triangulation. Apply the fixed integral kernel to these finitely many
projectives. The specified finite proper constructible model represents
their images and maps by finite complexes with a uniform integral size.
The resulting total complex has a degree bound and a linear rank bound
C r independent of the field. This is an ordinary-representative bound,
so it avoids inferring bounded representatives from the presentable
Morita quotient.

GKS uniqueness, the normalized initial kernel, and the inverse-isotopy
kernel identify these as the actual contact-transport functors, not just
support-preserving combinatorial correspondences. Coefficient extension
of the fixed perfect integral model gives the same normalized kernels
over fields; support and the initial diagonal condition are preserved,
and GKS uniqueness makes the identification. Compact time intervals
avoid the unbounded-shift example in Section 3.

The same argument works for a **fixed finite diagram** of such kernels,
restrictions, and specified comparison maps: resolve the finitely many
integral operations once. This produces the local bounds and coefficient
compatibility required by the finite-model transfer criterion. It does
not construct the finite atlas or its comparison diagram from Hardt
triviality.

For a varying family of smooth embedded Legendrians, an actual
Legendrian isotopy with the support hypothesis extends to a Hamiltonian
isotopy; the precise input and extension are GKS Appendix A,
Definition A.3 and Proposition A.5, and the resulting categorical
statement is Corollary 3.13. Those statements assume a deformation of a
fixed smooth Lagrangian submanifold. They are not a theorem that a
stratified topological trivialization of singular spectral supports
extends to such a Hamiltonian isotopy.

## 5. Effect on the proposed strategy

Local height charts can remove the explicit large-period winding of a
smooth rank-one front. Sections 1--2 show why they cannot be selected as
one uniformly primitive open family across arbitrary spectral
degenerations merely by compactifying or projectivizing parameters.
Section 3 independently shows why endpoint control must be supplemented
by control of the actual graded continuation.

The finite-test Morita construction becomes applicable once a finite
diagram of the actual local quantizations and their comparisons is
available, with the ordinary bounds in Section 4. It does not itself
create that diagram. The new obstruction isolates the missing
vanishing-period and continuation data; it does not establish that a
finite relative model retaining those data is impossible.
