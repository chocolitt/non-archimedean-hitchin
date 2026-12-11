# Fixed-scale ternary spectra with one quadratic differential of rank two

Let \(X\) be smooth projective over \(\mathbb C\) with
\(H^0(X,\operatorname{Sym}^2\Omega_X^1)=\mathbb C q\), where \(q\) has generic rank two.
In particular \(H^0(X,\Omega_X^1)=0\). Call a ternary spectrum *full* if its sheets
generically span two cotangent directions. Write \(B_K,B_{\mathbb C}\) for the full
building and complex \(\mathrm{SL}_3\) images.

**Theorem.** At every finite extension \(K/\mathbb Q_p\), every building value on
a positive-dimensional geometric Betti component belongs to \(B_{\mathbb C}\).
The two full images agree at every prime where all isolated irreducible ternary
characters are bounded, and hence for all but finitely many rational primes.
Any counterexample in this class must come from an isolated non-cohomologically-rigid
character with a full, ramified cyclic building spectrum.

We use the [zoom theorem](asymptotic_complex_and_building_hitchin_images.tex),
the [compactly supported degree implication](fixed_scale_hitchin_image_by_compactly_supported_degree.tex),
the [period dimension formula](dense_rational_absolute_spectral_periods.tex), and the
[symmetric-group case and full-rank existence theorem](rank_three_single_full_quadratic.md).
The last result implies that a full building value forces some full complex value;
it also realizes every classical nonzero pure cubic value in the complex image.
We may reduce to a surface: successive sufficiently ample smooth hyperplane cuts
induce isomorphisms on the fundamental group and on symmetric differential
spaces in the prescribed degrees by the conormal sequence and Serre vanishing.
The [surface reduction and generic character argument](spectral_rank_geometric_restriction_and_companions.tex)
give details. The case of dimension one cannot have a quadratic of generic rank two.

## The parameter surface and its periods

The full sheet group is transitive, since a fixed sheet would descend to a
holomorphic one-form on \(X\). The \(S_3\) case is already settled. For a
cyclic full triple choose a smooth equivariant splitting resolution \(Y\).
For \(\zeta\) a primitive cube root of unity, every full triple has the form
\[
 P(u,v)=\{\lambda_j(u,v)=\zeta^j u\alpha+\zeta^{-j}v\beta:0\leq j<3\},
 \qquad uv\ne0 .
\]
Indeed the Fourier transforms of any triple factor its quadratic coefficient.
On a common splitting resolution the new factors are \(f\alpha,c f^{-1}\beta\)
by unique factorization in the generic symmetric algebra. Closedness gives
\(df\wedge\alpha=df\wedge\beta=0\), whence \(f\) is constant. All pairs
descend as spectral cycles since the original Fourier forms are sections of
the pulled-back cotangent bundle with inverse deck characters. The coefficients
determine \(uv,u^3,v^3\) up to fixed constants by independence of
\(\alpha^3,\beta^3\). Thus \(P(\mathbb C^2)\) is closed, with parameters
identified precisely by \((u,v)\sim(\zeta u,\zeta^{-1}v)\). In the étale case,
inducing the rank-one character with form \(u\alpha+v\beta\) realizes every
pair in the complex image; use the positive real character so its transferred
determinant is trivial, since the trace is zero and the permutation sign is one.

Assume the splitting cover is ramified and \(B_{\mathbb C}\) does not contain
the whole parameter surface. Any component of the complex image with general
full spectrum is a single weighted line \(P(\mathbb C(u_*,v_*))\) with
\(u_*v_*\ne0\), by irreducibility, properness and conicity. At least one
such line exists if there are full building values. A full complex triple
has irreducible monodromy since it has no fixed sheet. Its normalization
is the cyclic cover itself birationally, hence is constant along this marked
scaling line. The period calculation \(k=2\dim B=2\) on a dominating stable
component and \(b_1(X)=0\) show that the real and imaginary parts of
\(\lambda=u_*\alpha+v_*\beta\) span a rational two-plane on \(Y\). Its
periods form a lattice. The periods of \(\sigma^*\lambda\) are the same.
Integration gives a dominant generically finite map \(a:Y\to A=E^2\) to
an abelian surface, with \(\alpha,\beta\) pulled back from constant forms.
This one surface works for every pair \((u,v)\).

Fix a geometric Betti component \(V\) containing a classical ramified full
point, over a finite extension defining the component. This seed is
\(\mathrm{SL}_3\)-dense: the reducible and the connected type-\(A_1\)
possibilities have a zero sheet after finite étale pullback, and monomial
monodromy splits on a finite étale cover. Every classical point outside
\(P(\mathbb C^2)\) has nonzero pure cubic spectrum. If dense, it factors
projectively through an orbicurve and is reducible on its general fibre.
Otherwise it is reducible on a finite-index subgroup. The seed passes
all these irreducibility tests. For a pencil the fibre subgroup is normal
in a finite-index group. Its Zariski closure for the seed is central or
full; the central case would give projective orbicurve factorization and
spectral rank at most one. Only countably many test subgroups occur. Each
failure locus is algebraic by the invariant Grassmannian incidence. A
nonempty analytic open outside the closed parameter surface would contain
a smooth polydisk of points over one finite extension, which cannot be
covered by countably many such proper algebraic loci by Baire. Consequently
\(h_K(V^{\rm an})\subset P(\mathbb C^2)\). Scalar extensions do not affect
this argument or its image after passing to a field of definition.

Let \(B(V)\) denote the corresponding complex image. The zoom theorem
applies on \(V\): include its defining number-field equations in the
algebraic transfer, fixing the two embeddings of that field, which is
trivially valued after rescaling. Thus \(B(V)\subset P(\mathbb C^2)\).
If \(V\) has positive dimension, \(B(V)\ne\{0\}\) by affineness and
properness of the Dolbeault Hitchin map. It is a single conical curve
in our remaining case. The topological identification of Betti and
Dolbeault irreducible components is explained in the degree note.

## Finite monodromy measurements

For \(0\ne T\in\Lambda=H_1(A,\mathbb Z)\), choose a translate of its
straight circle disjoint from the discriminant and nonfinite locus
of \(a\), possible by real codimension two. A fixed power lifts to a
closed loop in \(Y\) giving a word \(\gamma_T\in\pi_1X\). The unordered
log absolute eigenvalues of the word, divided by this power and in the
common building normalization, equal
\[
          F_T(u,v)=\{\operatorname{Re}\lambda_j(u,v)(T)\}_{j=0}^2.
          \tag{1}
\]
In a small tube of parallel translates take a lifted loop avoiding the
singular set of the classical harmonic map, of real codimension at least
two. The bad translates have measure zero by projection to the three
real transverse dimensions. Along the lifted periodic line the map is
locally straight in an apartment with the indicated fixed coordinate
velocities. It is a global geodesic or constant. Vector displacement of
powers gives its Jordan vector. The tube preserves the word up to conjugacy.
Continuity gives (1) for all Berkovich characters. Compare the [periodic
loop argument](first_nonzero_symmetric_degree_image_equality.tex).

Choose finitely many lattice directions \(T_i\) detecting all homogeneous
polynomials of degrees one through three on \(\Lambda_{\mathbb R}\).
The unordered evaluations recover the polynomial
\(\prod_j(s-\operatorname{Re}\lambda_j(T))\), hence the real linear
forms by factorization and the holomorphic forms by complex linearity.
In particular they recover \(P(u,v)\). The fixed-order evaluation map
\(F:\mathbb R^4\to\mathbb R^{3N}\) is linear and injective. One may avoid
all ties at any prescribed nonzero parameter when choosing the directions.

Let \(S=P^{-1}(h_K(V^{\rm an}))\). Let \(Z\) be the torus image closure
of the finite cover of \(V\) ordering the eigenvalues of these words.
Use the raw row scales in \(F\) to agree with the actual eigenvalue logs.
Let \(G\) be the independent row permutations. Then
\[
             \operatorname{Trop}_p Z=\bigcup_{g\in G}gF(S).           \tag{2}
\]
Indeed classical valuations of the constructible torus image are dense
in its tropicalization, and the right side is closed by properness of
the building Hitchin map on \(V\) and of the parameter evaluation.
The dominating components of the ordering cover are permuted transitively
by \(G\); their translates cover all fibres, since a dominating component
is finite surjective and \(G\) is transitive on each geometric fibre.
The torus images are therefore equidimensional. The recession support
of (2) is \(\operatorname{Trop}_0 Z=\bigcup_g gF(P^{-1}B(V))\), using
the recession theorem and componentwise zoom together with injectivity
and properness of the measurements. One may add any finite collection
of words (1) to this computation. In the curve-image case the ordered
tropicalizations are pure two-dimensional and balanced with positive
weights by the dimension and balancing theorems. \(S\) itself is finite
polyhedral by (2) and reconstruction. Near each nonzero parameter use
tie-free detecting words: locally a chosen ordering identifies \(S\)
linearly with the tropical support, since the only other parameter
preimages differ by global cyclic relabeling. This gives local purity
and balancing in the parameter space off zero.
[Gubler, §§5, 8, 10 and 13](https://arxiv.org/abs/1108.6126)

There is a shorter, independent argument for all but finitely many primes.
For a fixed torus variety \(Z\) over a number field one has
\(\operatorname{Trop}_p Z=\operatorname{Trop}_0 Z\) away from finitely
many residue primes. To see this take a smooth proper resolution of a
compactification with all coordinate divisors in an SNC boundary,
working componentwise and enlarging the number field. Spread it out
smoothly and properly, with relative SNC boundary, deleting finitely many
primes so that every nonempty stratum still has nonempty geometric fibre
and the coordinates have no vertical divisors. At any valued centre the
coordinate valuations are nonnegative linear combinations of the boundary
order vectors of the components through the centre: in a chart each
coordinate is a boundary monomial times an integral unit. Conversely every
such cone is attained after closure by lifting a closed residue point of
the stratum with arbitrarily prescribed positive rational valuations of
its transverse étale parameters. This gives the same cones as in the
trivially valued generic fibre. One may use the dense smooth torus locus
throughout when taking valuation closures.

Consequently (2) is conical at every such prime, so \(S\) is conical
by the reconstruction and its image equals its zoom limit. This argument
works in any rank whenever finitely many words recover all building
spectra by a fixed proper homogeneous map of the parameters as in (1).
Here the testing words can be chosen once using the fixed abelian surface,
and there are only finitely many geometric Betti components. This gives
the all-but-finitely-many-primes assertion without the pure-axis or
tangent-plane arguments below, including for zero-dimensional components.

## A pure value would also occur at a Zariski-generic character

Any tuple of finite-word Jordan vectors attained on \(V^{\rm an}\)
can be attained at a point with kernel zero on the coordinate ring of
\(V\). Base extend a point realizing the tuple to a rational point over
the completed algebraic closure of its residue field. In a sufficiently
small valued-field neighborhood of it, all the word Newton polygons
stay fixed: preserve the norms at their vertices and keep the other
coefficients below their allowed upper norm bounds. Choose a smooth
rational point of \(V\) in the neighborhood and an étale polydisk about
it contained there. The Gauss point of a smaller closed polydisk has
kernel zero by Zariski density, proving the claim after restriction.
By the finite detection it has exactly the starting spectrum.

Neither pure axis away from zero can therefore occur in \(S\). Indeed,
if \(\eta=\alpha\) or \(\beta\) gives such a spectrum at the generic
valued character \(y\), its group on every algebraic pencil fibre and
on every finite-index subgroup passes the irreducibility tests passed
by our seed. Here is the argument for the contradiction, including
nondiscrete valuations. Take a regular leaf of the primitive of \(\eta\)
on its period cover of \(Y\). If \(\eta\) defines an algebraic pencil,
take a regular general fibre instead. For each loop \(h\) in this leaf
one has \(|\operatorname{tr}\rho_y(h)|\le1\). To check this approximate
the character by classical points simultaneously in its spectrum and
the single trace test. On disks in the leaf all the restricted coefficients
tend to zero, so the root bound on the apartment derivative of the
restricted maps makes the displacement around this fixed loop tend to
zero. Use functoriality under holomorphic disks, or perturb the path in
\(Y\) off the real-codimension-two singular set before integrating the
continuous real sheet velocities.

In the no-pencil alternative the leaf maps onto the period kernel by
Simpson's theorem. This kernel contains the commutator of \(\pi_1Y\),
which acts irreducibly for the generic character: the connected Zariski
closure on a suitable finite-index subgroup acts irreducibly by the seed
test and its center is scalar, so its derived group acts irreducibly.
In the pencil alternative the fibre image is irreducible by the same
geometric tests. In either case a normal subgroup \(N\) of a finite-index
subgroup acts irreducibly and all its traces have norm at most one.
Choose matrices of finitely many elements of \(N\) forming a basis of
the full matrix algebra after algebraically closed scalar extension.
The nondegenerate trace pairing applied to products with these basis
words bounds all matrices of \(N\) uniformly. Their conjugates by the
finite-index group again belong to \(N\), so its adjoint action on
the matrix algebra is bounded. Every word of \(\pi_1X\) then has zero
projective Jordan vector, by taking a power in that group. This contradicts
(1) for some \(T\). [Simpson, Theorem 1](https://www.numdam.org/item/CM_1993__87_1_99_0/)

## Tropical two-cells and the two coordinate axes

Suppose first \(B(V)=P(\mathbb C(u_0,v_0))\), \(u_0v_0\ne0\).
By the period argument on this very ray, the constant form
\(\ell=u_0\alpha+v_0\beta\) has elliptic kernel on \(A\):
its periods on \(Y\) are a lattice and \(a_*\pi_1Y\) has finite index.
For any lattice vector \(T\) in that elliptic tangent line, the ordered
one-word eigenvalue image of \(\gamma_T\) has algebraic dimension at
most one. Indeed add the word to (2) and project the trivial-valuation
tropicalization to its row. Its projection is supported on permutations
of \((0,t,-t)\). Tropicalization commutes with projection to the image
closure (or extend the valuation through the corresponding function field
extension). The tropical dimension theorem gives the claim and bounds the
finite-place tropicalization of that single row by dimension one.

Let \(W\) be the tangent plane of any two-cell of \(S\). The map
\(w\mapsto(\operatorname{Re}\lambda_j(w)(T))_j\) has rank at most one on
\(W\) for every such \(T\). Fix a complex generator \(T_0\) of the
elliptic tangent line and put \(Mw=(\lambda_0(w)(T_0),\lambda_1(w)(T_0))\).
This map is complex-linear invertible since \(\alpha(T_0)\beta(T_0)\ne0\).
For a real basis \(w,w'\) of \(W\) we have
\[
       \det_{\mathbb R}(\operatorname{Re}(sMw),\operatorname{Re}(sMw'))=0 .
\]
It holds for all \(s\in\mathbb C\) because it holds on a full real lattice.
Its \(s^2\)-coefficient gives \(\det_{\mathbb C}(Mw,Mw')=0\).
Thus \(W\) is a complex line. If \(B(V)\) is a pure axis, its sheet is
again elliptic by the two-plane calculation. At a nonzero lattice vector
of its kernel the trivial-valuation row is zero, so its algebraic image
is finite. The other parameter then takes only finitely many values by
(1), since the real parts of the three cube-root rotations determine a
complex number up to finitely many choices. This again puts all two-cells
in affine complex lines.

Each two-cell extends to its entire affine complex line in \(S\).
Distinct affine complex lines meet in at most one point. Away from zero
and the finitely many such intersections, an open real boundary edge
would have incident facets in just one plane and on only one side,
contradicting positive balancing. A plane minus finitely many points
is connected and closedness fills in the removed points. Purity accounts
for every nonzero point. An affine complex line missing the origin
meets a coordinate axis away from zero. The pure-axis exclusion therefore
forces all the supporting lines through the origin. Each belongs to the
recession support, hence maps into \(B(V)\). This proves the upper
inclusion on \(V\) at the original scale.

## The remaining characters

Pure classical points are already realized, and classical density and
closedness extend the upper inclusion on all positive-dimensional
components. The case \(P(\mathbb C^2)\subset B_{\mathbb C}\), and the
case of no full points, were covered at the beginning. The degree
implication gives equality of full images as soon as the upper inclusion
holds also for the isolated characters. There are only finitely many
isolated geometric characters; choose number-field representatives for them.
Their generator matrices and inverses are integral away from finitely
many rational primes. At these good primes they all give zero. At every
prime a cohomologically rigid irreducible character is integral by the
[Esnault–Groechenig theorem](https://arxiv.org/abs/1711.06436).

There is also a restriction on the possible bad place of an isolated
character. Let \(E=\mathbb Q(t_\gamma:\gamma\in\pi_1X)\) be its trace
field, \(t_\gamma=\operatorname{tr}\rho(\gamma)\).
Every archimedean conjugate of an isolated irreducible system is fixed
by Higgs scaling and underlies a polarizable complex variation of Hodge
structure. An invariant Hermitian form gives, for every embedding \(\tau\),
\[
             \overline{\tau(t_\gamma)}=\tau(t_{\gamma^{-1}}).
\]
Thus \(t_\gamma\mapsto t_{\gamma^{-1}}\) defines an involution \(c\) on
\(E\), independent of the embedding. If \(c=1\) the representation is
self-dual. Otherwise \(E\) is CM with conjugation \(c\): its fixed field
is totally real and \(E\) has no real embedding. At any finite place
fixed by \(c\), this involution extends isometrically to an algebraic
closure of the completed field. Entrywise field isometry preserves the
building spectral data, whereas the \(c\)-conjugate representation is
the contragredient by equality of characters. Thus all odd coefficients
vanish at that place. In rank three the roots are \(0,\eta,-\eta\)
generically, and the spectrum cannot be full. A possible isolated
exception consequently requires a split place of this CM trace field
over its totally real subfield, as well as nonintegrality at that place.
