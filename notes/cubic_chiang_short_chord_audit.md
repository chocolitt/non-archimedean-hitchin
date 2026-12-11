# Audit of the cubic shortest-chord relation

September 4, 2026.

**Subsequent independent audit.** The original sentence about regular
gluing needed an explicit treatment of the degenerate asymptotic operator.
The fixed-weight argument at the minimum is now supplied below and in
[the disk audit](audit_cubic_disk_relation_2026_09_04.md). The categorical
and finite-characteristic details are expanded in
[the comparison audit](audit_microlocal_comparisons_2026_09_04.md).

This audits the argument in
[the candidate note](cubic_chiang_short_chord_candidate.md). The geometric
calculation is sound. The conclusion uses the geometric comparison maps,
including their local continuation maps, and does not follow from an
abstract isomorphism of endomorphism algebras alone.

The coefficient statement to prove is that the norm element

\[
N_H=1+r+r^2\in k[H],\qquad H=\mu_3,
\]

maps to zero in the degree-zero homology of the based-loop
Chekanov--Eliashberg algebra of the link. This formulation is sufficient;
an equality of particular chain representatives is unnecessary.

## Geometry and loop labels

Write \(I\) for the original complex structure on \(\operatorname{Sym}^3
\mathbf C^2\), and

\[
J(a,b,c,d)=(-\bar d,\bar c,-\bar b,\bar a).
\]

For the real part of the Hermitian form with diagonal weights
\((1,3,3,1)\), one has \(g(Jv,w)=\operatorname{Re}\Omega(v,w)\), where
\(\Omega=da\wedge dd-3db\wedge dc\). Thus the underlying real symplectic
space is standard complex four-space for \(J\). The real linear isometry
\((1-IJ)/\sqrt2\) conjugates \(J\) to \(I\), commutes with \(SU(2)\), and
sends \(e_0\) to \((e_0-i e_3)/\sqrt2\). The latter binary cubic has an
equilateral triple of roots on the equator.

The pure-cube unit link is \(SU(2)/H\). Its \(J\)-Hopf circle through
\(e_0\) meets the link at exactly \(\pm e_0,\pm Je_0\): vanishing of the
two middle pure-cube coordinates forces \(u=0\) or \(v=0\). Consequently
the Hopf quotient is the Chiang orbit and the covering has degree four.
Its stabilizer is

\[
\Gamma=\langle r,q\mid r^3=1,\ q^4=1,\ qrq^{-1}=r^{-1}\rangle,
\quad q^2=-1.
\]

Here \(H=\langle r\rangle\) is normal, and \(\Gamma/H=\mathbf Z/4\).
The orbit and stabilizer on the Chiang side agree with
[Evans--Lekili, Section 5.1](https://homepages.math.uic.edu/~lekili/chiang.pdf).

Choose one lifted disk boundary from \(e_0\) to the endpoint of its
shortest chord and lift it to a path \(1\to q\) in \(SU(2)\). The three
axial disks are permuted by \(H\). Their lifted paths end at
\(q,qr,qr^2\), since \(rqr^{-1}=qr\). Following the \(i\)-th path by
the reverse reference path closes it on \(SU(2)/H\); the reverse path
lift starting at \(qr^i\) is the reference reverse lift multiplied on
the right by \(r^i\). It ends at \(r^i\). Hence the three loop labels
are exactly \(1,r,r^2\), up to a common unit and inversion. Both changes
preserve the vanishing condition for \(N_H\).

With \(d\alpha=\omega\), the positively oriented horizontal boundary
lift has holonomy minus the disk area. It can therefore run from the
positive chord endpoint to its start; the paths above are then its
reversals. This inverts all three labels and leaves their sum unchanged.

The base abelian disk potential cannot recover these labels. Indeed,
\(H\) maps trivially to \(\Gamma_{\rm ab}=\mathbf Z/4\).

## The low-degree disk count

Normalize a Hopf period and a projective line area to one. The positive
chord actions are \(m/4\), \(m\ge1\), and the shortest chord manifold is
the link. The Maslov-two disks have area \(1/4\).
[Evans--Lekili, Example 6.1.1 and Lemma 6.1.2](https://homepages.math.uic.edu/~lekili/chiang.pdf)
give exactly three regular simple disks through each prescribed point;
their signed count is \(\pm3\), as recorded in Theorem A(a).

In homological conventions a chord from the \(m\)-th family with Morse
index \(j\) has degree

\[
2m-1+j.
\]

One can compute the shift from the constant special-Lagrangian grading
of the rotated cone: a quarter rotation changes the grading of its real
four-plane by two, and the chord shift subtracts one. This agrees with
[Blakey--Chanda--Sun--Woodward, Definition 3.8 and Example 3.10](https://arxiv.org/html/2401.13021v3).
Thus a minimum in the shortest family has degree one. Every Reeb
generator has positive degree. In the based-loop model, loop chains
have nonnegative homological degrees. The differential of this minimum
can therefore contain only degree-zero loop chains, with no Reeb chord
word. This observation concerns the based-loop model, not a cobar model
that also retains classical generators of degree minus one.

The three base disks lift uniquely after choosing their shortest
asymptotic chord and quotienting positive real scaling. The hypotheses
of [BCSW, Theorem 2.9](https://arxiv.org/html/2401.13021v3) apply: the base
projection is embedded and chord angles lie in \(\frac14\mathbf Z\).
Their Proposition 2.11 and Lemma 2.12 identify the vertical deformation
problem.

Here that deformation problem also gives a direct integral orientation
check. Divide a vertical variation by the nonzero lift. It becomes a
holomorphic scalar with real boundary values and bounded asymptotics
when the chord and exponential rate are fixed. Removal of the puncture
gives the usual disk operator with real boundary condition. Its kernel
is \(\mathbf R\), its cokernel is zero, and its kernel is canonically
oriented by positive radial translation. Removing this translation
identifies the determinant line with that of the base disk. There is
no infinitesimal phase freedom, since the Hopf stabilizer is discrete.
Thus each lift has weight \(\pm1\), with the same relative signs as the
base disks. BCSW Lemma 2.13 explicitly gives the orientation-preserving
comparison, which is a more precise reference for this point.

Equivalently, the order-three isotropy cyclically permutes the disks
and preserves the brane data and determinant orientations. The link
has a unique spin structure because \(H^1(\Lambda;\mathbf Z/2)=0\).
There is no nontrivial sign character of its order-three isotropy.

To pass from this clean computation to the ordinary chord-generic CE
model, use a small Morse--Bott perturbation. The open swept segment
\(\Lambda\times(0,1/4)\) embeds in the contact sphere. A contact-form
perturbation supported there, with coefficient \(\beta(t)F(x)\), can
therefore prescribe the first-order action function \(F\) on the clean
family. Choose \(F\) Morse with a unique global minimum at the desired
point. Its perturbed chord remains the least-action chord, which also
excludes negative chords before taking a limit. The fixed-point-constrained
three disks are regular, so each persists. Compactness introduces no
additional nonconstant limit at this action: a negative chord already
costs \(1/4\), a closed Hopf orbit costs one, and a projective sphere
costs one. Zero-area levels are Morse trajectories or trivial strips;
there is no descending trajectory from the chosen minimum. The
oriented continuation of the zero-dimensional moduli spaces therefore
preserves the three loop labels and their coefficients, with the
following analytic justification for the degenerate-to-nondegenerate
passage. No assertion
identifying the entire BCSW completed algebra with the based-loop CE
algebra is used.

Fix the asymptotic point of a clean disk and slice the domain
automorphisms and target translation. The free-asymptote evaluation map
is locally a diffeomorphism with three sheets, so the resulting
Fredholm operator has index zero and is surjective. Choose an exponential
weight `delta>0` below its first nonzero asymptotic eigenvalue, excluding
the three zero modes tangent to the clean chord family. The weighted
operator is invertible.

One must check that this fixed weight describes the natural perturbed
problem. Take the action function `F>=0` with its unique minimum of
value zero, and perturb the contact form by `(1+epsilon h)alpha`, with
`h` and its first derivatives zero along that chord. In contact
coordinates `alpha=dz-p dq`, the return image of the zero section is
`graph(-epsilon dF+O(epsilon^2))`. At the positive end the endpoint
boundary condition is pulled back by the **inverse** return map; its
linearization is therefore `graph(+epsilon Hess F+O(epsilon^2))`.
A decaying mode `exp(-lambda s) exp(-lambda J t)v` satisfies
`tan lambda=-epsilon a+O(epsilon^2)` for each positive Hessian
eigenvalue `a`. All split center eigenvalues are negative. There are
no new positive decay eigenvalues below `delta`.

After adjusting the reference chord and exponential rate, the weighted
operators are small perturbations of the invertible one. The implicit
function theorem gives one disk near each of the three clean disks.
The complementary asymptotic modes have a uniform spectral gap. A
possible slow neck follows ascending gradient flow toward the positive
end; one ending at the global minimum is constant. Thus no asymptotic
drift survives. Together with the action exclusions above, compactness
and local uniqueness show that these are all contributing disks. The
full sign, spectral-gap, and exhaustion discussion is recorded in
[the independent disk audit](audit_cubic_disk_relation_2026_09_04.md).

It follows that the image of \(N_H\) in \(H_0(CE)\) is zero.

## Why it acts on an arbitrary microsheaf

[Asplund--Ekholm, Theorems 1.1--1.2 and Lemma 4.2](https://arxiv.org/pdf/2102.04858)
identify the stopped linking-disk algebra with based-loop CE. Lemma 4.2
also verifies that the coefficient map is the standard cotangent-fiber
loop map: its proof gives \(\alpha=\psi\circ\beta\). This compatibility
must be retained when using the theorem.

For finite-field coefficients, one uses the oriented chain construction
and the proof of the comparison, not merely AE's notation with complex
coefficients. Ekholm--Lekili permits arbitrary characteristic; Ekholm's
[surgery analysis](https://arxiv.org/pdf/1906.07228), printed p.2 and
Theorems 1.1 and 1.3(1), removes anchoring-plane automorphisms by asymptotic
markers and supplies integer counts and diagonal coefficients `+/-1`.
AE Remark 3.3 and the proof of Theorem 1.2 use action-triangular maps
with these units. Their argument works over every field and requires
no division by group orders. See Section 3 of
[the comparison audit](audit_microlocal_comparisons_2026_09_04.md).

The arithmetic input initially gives a germ near the vertex. The
Liouville-equivariance statement for singular conic microsupport in
[Nadler--Shende, Remark 9.23](https://arxiv.org/pdf/2007.10154v4)
provides the radial continuation needed here. On each finite flow
interval it identifies the restrictions to overlapping dilated balls;
descent gives a global object on the full cone while retaining the
original neighborhood of the vertex. This creates neither a sphere
boundary conormal nor a new local-system character. The explicit
germ-to-global construction is in Section 1 of the comparison audit.

There is a path version: [Ekholm--Lekili, Theorem 86 and equations
(41)--(42)](https://arxiv.org/pdf/1701.01284) use distinct cotangent fibers
and chains of paths between their base points, and identify composition
with concatenation up to the specified chain homotopy. The later AE
theorem supplies the quasi-isomorphism absent from the earlier
conjectural comparison.

[Ganatra--Pardon--Shende, Theorem 1.4](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf)
sends the linking disk to a corepresentative \(D_x\) of the microstalk.
For loop compatibility use the construction, not only this objectwise
statement: Theorem 3.6 says that these Morse characters form a local
system over the smooth Legendrian locus. Theorems 4.28 and 5.36 identify
its two realizations with microstalk corepresentatives and linking
disks. Proposition 5.14 and Corollary 5.30 identify
local continuation elements with the corresponding sheaf maps.
Corollary 6.1 gives the based-loop identification with its local
naturality, and Proposition 7.24 preserves that description in the
microlocal embedding. Remark 5.27 isolates the possible sign ambiguity
as the Pin obstruction.

Concretely, subdivide a path in the smooth link into Darboux charts in
which the support is a flat Lagrangian. In each chart, moving the
linking disk is the cotangent-fiber continuation, times the fixed
normal linking disk. The local integral generator goes to the
microstalk continuation. The path versions of the maps respect
composition, so this identification glues along the subdivision.
The grading and spin data fix the shifts and signs. Opposite-category
conventions may invert the loop, which does not change \(N_H\).

For any microsheaf \(\mathcal F\), compact or not,
\(R\operatorname{Hom}(D_x,\mathcal F)\) is therefore a CE module whose
based-loop action is its microlocal transport. A boundary in the algebra
acts nullhomotopically on every module. Consequently

\[
1+T+T^2=0
\]

on the cohomology of every microstalk. This argument never replaces the
module by a one-dimensional scalar augmentation.

## Normalization and scope

The half-form comparison must use a trivialization with its square
identification, rather than an arbitrary rank-one microlocal object.
On the cubic smooth locus \(U\), the explicit root is \(M_2|_U\).
Any two such roots differ by a \(\mu_2\)-local system, and
\(H^1(U;\mu_2)=\operatorname{Hom}(\mu_3,\mu_2)=0\). Thus the
square-root-compatible brane normalization cannot differ from this
one by an order-three character. This argument does not assert that
the unrestricted analytic Picard group of \(U\) is \(\mathbf Z/3\).

In rank one, \(T^3=1\), so the relation excludes \(T=1\) whenever
\(\operatorname{char}k\ne3\). For the intended odd-residue application
it gives the explicit range \(p>3\). The relation concerns the full
microlocal category of the embedded cubic cone and requires no ordinary
stalk bound. Radial continuation and the already audited normalization
under symplectic coordinate change let it apply to the corresponding
germ. It proves no statement for other normal surface singularities.
