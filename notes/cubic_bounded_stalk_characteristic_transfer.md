# Bounded arithmetic lattice sheaves and characteristic transfer at a fixed cubic front

September 4, 2026.

This note proves a bounded-stalk transfer statement for **ordinary real
constructible sheaves** on a fixed front model. It does not assert a finite
presentation of the entire singular microlocal category. Its application to
complex microdifferential nonextension has a separate category-comparison
requirement, discussed at the end.

## 1. A precise transfer statement

Fix the following data, independent of the coefficient field:

* a relatively compact subanalytic neighborhood `B` of a point in a real
  analytic manifold;
* a closed subanalytic conic Lagrangian `Lambda` in `T*B \ 0`;
* a finite subanalytic Whitney stratification `S` of a compact neighborhood
  of the closure of `B`, with
  `Lambda` contained in the union of its conormals;
* a connected smooth part `Lambda_reg` on which a grading and orientation
  trivialization have been chosen over `Z[1/2]`, and a fixed loop `gamma`
  in this smooth part;
* an integer `R` and a fixed degree `d`.

Assume there are ordinary sheaves `F_i` over finite fields `k_i`, whose
characteristics are pairwise distinct, such that:

1. `F_i` is `S`-constructible and every stalk has dimension at most `R`;
2. `SS(F_i) \ 0` is contained in `Lambda`;
3. the normalized microstalk on `Lambda_reg` is one-dimensional in degree
   `d`, with monodromy `1` along `gamma`.

Then there is an ordinary complex `S`-constructible sheaf `F_C` with the
same three properties and the same stalk bound. If each `F_i` is a
subsheaf of the constant sheaf `k_i^R`, this additional property can also
be retained.

Here all microsupport conditions concern the interior of the compact
neighborhood. Restriction to a compact neighborhood creates boundary
conormals, which are irrelevant to this local statement.

### Proof and the actual bound

Choose a finite subanalytic triangulation `T` refining `S`. Let `N` be its
number of simplices. An ordinary sheaf constructible for the open
simplices is encoded by its finite face-poset diagram of stalk vector
spaces and generization maps. After passing to an infinite subsequence,
the dimensions at every simplex are fixed, because there are at most
`(R+1)^N` possible dimension vectors. Choose bases. The diagram now
consists of a fixed finite list of matrices of sizes at most `R` by `R`,
satisfying the face-composition identities. Thus the stalk spaces in the
entire diagram have total dimension at most `RN`. This is the uniform
bound needed here; finite presentation of a category alone would not
provide it.

Take a nonprincipal ultraproduct `K` of the fields `k_i`. It has
characteristic zero. Entrywise ultraproducts of the finitely many matrices
give a finite-dimensional diagram over `K`, hence an ordinary
`T`-constructible sheaf `F_K`. The maps along faces contained in a single
stratum of `S` remain isomorphisms, so `F_K` is `S`-constructible. A
subsheaf of a constant `R`-space can be encoded by compatible injective
maps into that space; their full-rank conditions pass to the ultraproduct
as well.

We record why microsupport is preserved; stalk dimensions alone would
not establish this. Fix any subanalytic local Morse test in the interior.
For sheaves constructible with respect to `T`, its local cohomology is
computed by a finite cellular cochain complex after refining a small
compact test pair compatibly with `T`. Subanalytic local triviality lets
one choose this test pair small enough independently of the sheaf and
of its coefficient field. Every term is a finite sum of diagram stalks;
the differentials are sums of generization maps with integer incidence
signs. Consequently its cohomology vanishing and dimensions commute with
the ultraproduct: they are rank conditions on fixed finite matrices.
The same reasoning applies to the finite continuation diagrams along
`gamma` and to the chosen local orientation normalizations.

Equivalently, one can use the integral compact Morse representatives of
Ganatra--Pardon--Shende, Proposition 4.20. For a subanalytic Whitney
triangulation, each microstalk at a smooth conormal point is
corepresented by a perfect complex in the finite diagram category of
their Lemma 4.7. Their Proposition 4.10 and Corollary 4.22 characterize
the smaller microsupport condition by vanishing against the tests at
smooth conormal points outside `Lambda`. Each such perfect test is a
finite complex of the same stalk data; a direct summand, if used in a
perfect representative, is handled by its fixed idempotent matrix.
These constructions use integral incidence maps before scalar
extension, so the test complexes can be chosen independently of `k_i`.

Apply this to every test covector in the fixed open complement of
`Lambda`. Since every `F_i` passes every such test, `F_K` passes them.
Subanalytic tests suffice for the microsupport criterion of a
constructible sheaf. This gives `SS(F_K) \ 0 subset Lambda`; microstalk
rank, degree, and the prescribed monodromy also pass. No assertion that
there is a finite list of all Morse tests is needed: the *sheaf diagram*
has finitely many bounded-size matrices, and each individual test is a
finite complex of that same diagram.

Finally, `K` has cardinality at most the continuum, because it is an
ultraproduct of a countable sequence of finite fields. It admits a field
embedding into `C`: embed a transcendence basis, and then its algebraic
extension, into the algebraically closed field `C`. Exact scalar
extension gives `F_C`. All the finite cellular tests and continuation
maps commute with this extension. This proves the statement.

This preserves the actual finite-field monodromy matrices. It does not
apply an arbitrary group homomorphism `k_i^* -> C^*` to their entries.
For example, a nontrivial character of order three remains nontrivial
under this construction: its scalar satisfies `T^2+T+1=0` and `T != 1`
outside characteristic three. A separately chosen character of
`k_i^*` could kill that element. To exclude the normalized trivial
microcharacter using this proposition, the finite-field normalized
microcharacter itself must be trivial (or the separately chosen
character must be faithful on its order-three subgroup).

The sheaf-theoretic ingredients are the subanalytic constructibility
criterion, triangulation, and local Morse descriptions in
[Kashiwara--Schapira, *Sheaves on Manifolds*, Chapters 5 and 8](https://doi.org/10.1007/978-3-662-02661-8).
For the finite triangulation/diagram framework and finite Morse
representatives, see also
[Ganatra--Pardon--Shende, *Microlocal Morse theory of wrapped Fukaya categories*, Section 4](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf).
In particular, their Proposition 4.8 gives the fixed-stratification
criterion `Sh_S(B)=Sh_(N*S)(B)` for any Whitney stratification `S`:
no coefficient-dependent refinement is required when the same `Lambda`
is contained in `N*S`.
The ultraproduct argument above is our deduction from these finite
constructions, not a theorem attributed to those references.

### Consequence

If the specified real microlocal rank-one object has no complex ordinary
sheaf representative of the stated bounded type, then it has no such
representative over a finite field of characteristic `p` outside a
finite set of primes. This is a non-effective statement for the fixed
front and bound `R`; it supplies neither an explicit prime threshold nor
a threshold uniform over all singular spectral germs.

## 2. The actual local coefficient bound from a norm filtration

Let `K_0` be a discretely valued local field, `O` its valuation ring,
`varpi` a uniformizer, and `k` its residue field. Near a chosen point
`(x_0,t_0)`, consider the strict norm-lattice sheaf

`P_(x,t) = {v : nu_x(v) > t}`.

Choose the adjacent lattices `L_plus subset L_minus` at the jump
`t_0` of the central norm `nu_(x_0)`. For a sufficiently small
neighborhood, continuity of the norm map and the positive gaps to the
other jumps give

`L_plus subset P_(x,t) subset L_minus`.

Here `varpi L_minus subset L_plus`, so `W=L_minus/L_plus` is a
`k`-vector space. Therefore

`F=P/L_plus subset W_B`

is an **ordinary `k`-sheaf**, and every stalk has dimension at most
`dim_k W`, hence at most the rank of the original local system.
The constant sheaf `L_plus` has zero microlocalization away from the
zero section, so `F` and `P` have the same microlocal object there.

This construction does not take the derived tensor product
`P tensor_O^L k`. The latter would give two adjacent copies of `k`
at a microstalk already equal to `k`, and is not the required operation.

For a rank-three norm map whose entire local spectral variety is the
irreducible cubic below, all three heights meet at the vertex phase.
One may then take `L_minus=O^3`, `L_plus=varpi O^3` after a central
normalization, so `R=3`. The same conclusion holds for an already
isolated rank-three norm block. Isolating such a block from an arbitrary
higher-rank representation must be justified; it is not a consequence
of the mere existence of a cubic component.

## 3. Clean microsupport at the cubic vertex: a local proof

Consider the standard embedded cubic cone

`a=u^3, b=u^2 v, c=u v^2, d=v^3`,

with symplectic form `da wedge dd - 3 db wedge dc`, in a fixed finite
Lagrangian polarization. The primitive

`lambda_0 = (a dd - d da - 3b dc + 3c db)/2`

restricts to zero on the cone. For any linear cotangent polarization,
the cotangent primitive differs from `lambda_0` or `-lambda_0`, according
to the convention for the cotangent symplectic form, by the differential
of a quadratic polynomial. Hence its restriction to `Y`
has a regular primitive `H`. For example, for cotangent coordinates
`(a,b;p=d,q=-3c)`, the form `p da+q db` restricts to
`-d(u^3 v^3)=-d(ad)`; this example displays the primitive, although
that particular projection is not finite at the vertex.

Suppose this fixed finite embedded germ is the full degree-three
spectral support of an actual pluriharmonic norm map. On its étale
locus, apartment coordinates give three fronts, phases `theta`, and
microstalks `k`. Since the normal cubic germ is locally irreducible,
the complement of the inverse discriminant in a sufficiently small
representative is connected. Consequently

`theta - Re(H) = constant mod Z`

on that locus. This supplies a unique continuous, indeed real-analytic
on the normal analytic space, phase extension across the vertex.
Continuity of the finite norm filtration identifies the common limiting
phase with all three jumps at the central point.

Here is the microsupport check, rather than an inference from generic
microstalks. An `L`-Lipschitz family of additive norms has

`SS(P) subset {tau >= 0, |xi| <= L tau}`.

Locally trap `P` between two constant lattices. Each finite quotient
is a subsheaf of a finite constant module. Resolving it by the finite
bar complex of its submodules reduces the estimate to extension by
zero from strict subgraphs `t<h(x)` of `L`-Lipschitz functions. The
usual cone criterion gives the displayed estimate. This proof applies
in every residue characteristic.

Here is the resolution, including its variance. For a subspace
`S subset W`, put `U_S={z : S subset F_z}`. Then `S subset T` implies
`U_T subset U_S`. The degree `q` term is

`C_q = direct_sum_(S_0 < ... < S_q) k_(U_(S_q)) tensor S_0`,

with extension by zero used for `k_(U_(S_q))`. The initial face uses
`S_0 -> S_1`; the final face uses the natural map
`k_(U_(S_q)) -> k_(U_(S_(q-1)))`; internal faces delete a node. The
augmentation `C_0 -> F` is induced by the inclusions. At a point `z`,
this is the simplicial replacement of the diagram `S -> S` over the
subspaces of `F_z`. That index category has terminal object `F_z`, so
its homology is `F_z` in degree zero and zero otherwise. There are
finitely many subspaces over the finite residue field, and strict
chains have bounded length, so this is a finite resolution.

For any basis of `S`, choose lifts of its vectors to the constant
lattice `L_minus`. The condition defining `U_S` is
`t<min_v nu_x(lift(v))`. The lifts give the correct condition because
`L_plus subset P` on the whole neighborhood. This minimum is
`L`-Lipschitz. Consequently every term of the resolution has the
asserted microsupport cone, and the same follows for `F` and then
for the microlocalization of `P`. The number of terms may depend on
the residue field; the later transfer bound uses only `dim W <= R`,
not the size of this auxiliary resolution.

At the cubic vertex, all spectral covectors tend to zero. On the dense
apartment-regular locus, the differential of the norm map consists of
their real parts, with a fixed rank-dependent comparison of metrics.
Thus its energy density tends uniformly to zero off the singular set.
That singular set has real codimension at least two. The local gradient
estimate for the harmonic map then shows that the Lipschitz constants
on shrinking balls tend to zero. Intersecting the displayed cone
estimates leaves only the positive vertical ray at the vertex phase.
This ray is precisely the ray in the closed cubic lift, not additional
vertical microsupport.

For completeness, away from the vertex the spectrum is smooth, including
its ramification points. The required local argument is as follows.
Gromov--Schoen's local product theorem puts the nearby image in the
parallel set of its derivative flat, with a residual harmonic map of
order greater than one. Opposite residue flags of this flat decompose
the relevant finite norm-filtration quotient into its distinct weight
blocks. Arbitrary compatible lattice lifts give a local splitting of
the lattice sheaf. After subtracting each block's smooth flat height,
the residual Lipschitz constants tend to zero. The cone estimate
therefore leaves only the derivative-weight conormals. Comparing with
nearby apartment points identifies each such conormal, together with
its phase, with a point of the spectral lift. Generic nonzero
microstalks and closedness of microsupport give equality.

The precise analytic inputs are
[Gromov--Schoen, Lemma 6.2 and Theorem 6.3(ii), pp.221--224; Theorem 2.4, p.196; Theorem 6.4, p.225](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/785.pdf).
The block/cone argument is elaborated in the repository's
[smooth-support proof](harmonic_lattice_microsupport.tex); the preceding
paragraphs explain the additional vertex argument here. Neither the
source paper nor the smooth-support theorem is being cited as a
ready-made singular clean-microsupport theorem.

Thus the local ordinary residue-field sheaf has exactly the singular
positive cubic lift as its nonzero microsupport. The lift is
semialgebraic in the fixed polynomial model, and the constructibility
criterion gives a common finite front stratification. Weighted
dilations `(x,t) -> (s x,s^2 t)`, `s>0`, preserve this model and allow
field-dependent germ radii to be normalized to one fixed compact
neighborhood. The transfer theorem therefore applies in this fixed
polarization with `R=3`.

An arbitrary field-dependent analytic symplectic change of polarization
does not automatically preserve this ordinary-sheaf bound. That
additional uniformity is not included in the assertion.

## 4. The real-versus-complex category requirement

The preceding result supplies a complex **real-contact** microsheaf
on the positive lift in the real jet/contact space. To contradict a
nonextension theorem for regular holonomic complex microdifferential
modules, one must additionally relate this object to the category on
the complex contactification.

This distinction is explicit in
[Côté--Kuo--Nadler--Shende, *Perverse microsheaves*, immediately after Theorem 1.5 and in Theorem 5.16](https://arxiv.org/html/2209.12998v3).
Their comparison with the real supported category requires a weight-one
`C*` Liouville action. The newer Riemann--Hilbert theorem
[arXiv:2406.16222v2, Theorem 8.27](https://arxiv.org/html/2406.16222v2)
allows every nonzero integer weight, but its right-hand category
`mu_C sh` is a complex-contact equivariant category embedded in ordinary
real microsheaves. The weight-two theorem alone does not identify its
essential image with all real microsheaves.

There is a cubic-specific route through the weight-one theorem, written
out in [the comparison note](cubic_real_complex_microlocal_comparison.md).
The action

`(a,b,c,d) -> (r^2 a,r b,c,r^(-1) d)`

preserves the cubic and has symplectic weight one. Its Liouville
primitive differs from the radial primitive by `d(3(ad-bc)/2)`, and
this quadratic vanishes on `Y`. A contact translation therefore
identifies the categories supported on the zero-height cubic for these
two primitives. One must first globalize the germ, because the mixed
action has a negative weight and a small ball is not invariant.

Here this globalization can be checked directly on the ordinary
representative. Its full microsupport in the open germ lies in the
zero section together with the positive homogeneous front. Every such
covector annihilates the weighted Euler field
`E=x partial_x+y partial_y+2t partial_t`: along the front the identity is
`2H=dH(E_base)`. Away from the origin, the radial action is a submersion
with contractible one-dimensional orbits. The microsupport condition
says that the sheaf is locally pulled back from the orbit space.
Radial continuation therefore extends it over the entire punctured
base; glue to the original germ at the origin. This construction uses
open overlaps, not extension by zero from a closed ball, and introduces
no boundary microsupport. Its microlocal version is also proved in
[Nadler--Shende, arXiv:2007.10154v4, Remark 9.23](https://arxiv.org/html/2007.10154v4).

The comparison note uses the weight-one theorem on the whole affine
space, after this continuation. Its product construction with a constant
rank-one local system on `C*` preserves the normalized microline and
produces a regular holonomic complex object after Riemann--Hilbert.
Together with the complex cubic nonextension theorem, this excludes a
trivial normalized arithmetic microcharacter outside a finite set of
primes for the fixed front and stalk bound above. This is a conclusion
of three separate arguments: clean arithmetic microsupport, bounded
coefficient transfer, and the cubic-specific real/complex comparison.
It is not a general singular extension theorem.

The restriction to a fixed finite front remains necessary here.
A field-dependent nonlinear analytic symplectomorphism to this cubic
can require a sheaf integral transform; the argument above supplies no
uniform bound on the stalks of its transformed ordinary representative.
