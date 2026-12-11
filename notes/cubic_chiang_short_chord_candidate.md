# Candidate direct monodromy relation from the cubic Legendrian link

September 4, 2026.

**Audit addition.** The clean-to-nondegenerate disk count now includes
an explicit fixed-weight asymptotic argument at the minimum; regularity
alone would not justify that step. See
[the independent disk audit](audit_cubic_disk_relation_2026_09_04.md).
The germ-to-global passage, integral coefficients, loop compatibility,
and half-form convention are checked separately in
[the comparison audit](audit_microlocal_comparisons_2026_09_04.md).

**Status:** the argument below has now passed the separate
[geometric and categorical audit](cubic_chiang_short_chord_audit.md),
and is ready for final review. The
Asplund--Ekholm and Ganatra--Pardon--Shende comparison theorems cited
below are established results. The identification of the particular
Legendrian link, its shortest-chord count with based-loop labels, and
compatibility with the normalized microline are deductions here. The
claim `1+T+T^2=0` is a conclusion about the cubic microlocal category;
its arithmetic application additionally requires the clean
microsupport hypothesis for the norm-lattice object.

## 1. Proposed statement

Let

`Y={(a,b,c,d)=(u^3,u^2 v,u v^2,v^3)} subset C^4`,

with complex symplectic form

`Omega=da wedge dd-3 db wedge dc`.

Equip the underlying real symplectic space with `Re Omega`, its radial
Liouville primitive, and the canonical Maslov datum. Let `k` be a field
of characteristic different from two, and let `F` be a finite
constructible real microsheaf germ supported on the full cone at its
vertex. Suppose its normalized microstalk on `Y_reg` is `k[d]`. Denote
its monodromy along a generator of `pi_1(Y_reg)=mu_3` by `T`.

The proposed conclusion is

`1+T+T^2=0`.

Since `T^3=1` already, this excludes the trivial normalized microline
in every characteristic other than three. For arbitrary finite-rank
microstalks, the same candidate argument would assert that
`1+T+T^2` acts as zero on microstalk cohomology. No assertion that this
relation presents the entire microlocal category is needed.

Radial continuation, as in
[the real/complex comparison note](cubic_real_complex_microlocal_comparison.md),
first turns the germ into a global microsheaf on the cone. The rest of
this proposed argument is entirely real symplectic and does not use
Riemann--Hilbert or change coefficient fields.

## 2. Identifying the link as a Legendrian cover of the Chiang Lagrangian

Use the `SU(2)`-invariant Hermitian norm

`|a|^2+3|b|^2+3|c|^2+|d|^2`.

The unit link of `Y` is the `SU(2)` orbit of `e_0=(1,0,0,0)` in the
real vector space underlying `Sym^3(C^2)`. Its stabilizer is

`H=<r>`, `r=diag(zeta,zeta^(-1))`, `zeta^3=1`,

so the link is `Lambda=SU(2)/H`.

The quaternionic structure induced by the invariant symplectic form
and Hermitian norm commutes with `SU(2)`. Up to a sign it is

`J(a,b,c,d)=(-bar(d),bar(c),-bar(b),bar(a))`.

Choose its sign so that its Kähler form is `Re Omega`; this sign only
reverses the Hopf parameter in the calculation that follows. Then
`J^2=-1` and `J e_0=+/- e_3`. Viewed with this new complex structure,
the ambient real symplectic space is standard `C^4`, and the unit
sphere has its standard contact structure. Its Hopf circles are
`exp(theta J)` orbits.

The Hopf circle through `e_0` consists of

`cos(theta)e_0+sin(theta)J e_0`.

It meets the pure-cube link precisely at `+/- e_0,+/- J e_0`. Indeed,
a pure cube with both middle coefficients zero has either `u=0` or
`v=0`. Thus the Hopf projection of the link has covering degree four.
Its projective stabilizer is

`Gamma=<r,q | r^3=1, q^4=1, q r q^(-1)=r^(-1)>`,

where `q` interchanges `e_0` and `J e_0` and `q^2=-I`. This is the
binary dihedral group of order twelve. The projection is therefore

`SU(2)/H -> SU(2)/Gamma`.

To identify the projective orbit, use the real linear quaternionic
isometry `Q=(1-IJ)/sqrt(2)`, which commutes with `SU(2)` and satisfies
`Q J Q^(-1)=I`. It sends the new complex line through `e_0` to the old
complex line through `(e_0-i e_3)/sqrt(2)` for the displayed choice of
`J`. Its binary cubic
has three equally spaced roots on a great circle of `P^1`. The
resulting projective orbit is the Chiang Lagrangian `L_Delta`.

The group and orbit description on the Chiang side is explicit in
[Evans--Lekili, *Floer cohomology of the Chiang Lagrangian*, Sections 4--5](https://homepages.math.uic.edu/~lekili/chiang.pdf).
The quaternionic rotation and covering identification above are the
additional calculations connecting their example with this cubic;
they and the based-loop labels in Section 4 have passed a separate
algebraic audit.

## 3. Shortest chords, disk areas, and degrees

Normalize the Hopf fiber to have period one and
`integral_(P^1) omega_FS=1`. The preceding fourfold covering shows that
the shortest positive Reeb chords of `Lambda` have action `1/4`.
They form one Morse--Bott family diffeomorphic to `Lambda`, parametrized
by the starting point. The next possible Hopf actions are `1/2,3/4,1`.

The Chiang Lagrangian has minimal Maslov index two. Monotonicity in
`P^3` gives area `mu/8`, so the Maslov-two disks have area `1/4`.
[Evans--Lekili, Lemma 6.1.2](https://homepages.math.uic.edu/~lekili/chiang.pdf)
states that exactly three such disks pass through each point. They
are simple regular axial disks; their boundary paths represent the
three relevant elements of order four in `Gamma`. Their Lemma 3.3.1
gives regularity by the homogeneous group action, and their Theorem
A(a) records the signed count `m_0(L_Delta)=+/-3`.

Choose a Morse function on the shortest-chord family with a unique
minimum at the chord starting at `e_0`. The corresponding generator
`c` has homological contact degree `1`, or cohomological CE degree
`-1`; a disk with only this positive puncture contributes to `dc` in
degree zero. One direct grading calculation is as follows. An
`I`-complex Lagrangian is special Lagrangian for the rotated complex
structure `J`, so its `J`-Lagrangian phase has a constant real lift.
The path of `J`-rotations through `0 <= theta <= pi/2` changes the
grading of a real four-plane by `4 theta/pi=2`. The usual chord shift
is minus one, giving degree `1` at the minimum and `1+j` at a critical
point of Morse index `j`. This agrees with the minimal-action point
generator immediately before BCSW Theorem 3.38. The shift must still
be kept consistent with the CE and microstalk conventions used in
the comparison below.

More explicitly, the Hopf Conley--Zehnder contribution for one full
period is `2 c_1(P^3)[P^1]=8`; a chord of length `k/4` therefore has
Morse--Bott degree `2k-1+j`, where `j` is the Morse index. All Reeb
generators have positive homological degree. Since based-loop chains
have nonnegative homological degree, the differential of the
degree-one generator can have only degree-zero based-loop
coefficients, with no Reeb-generator words. This grading check also
rules out such words in a small nondegenerate perturbation.

There can be no negative Reeb chord in a nonconstant disk contributing
to this differential: its action would be at least `1/4`, exhausting
the positive action. There is no outgoing Morse trajectory to a lower
critical point because the generator is the minimum. There can be no
anchored plane using a Hopf closed orbit, whose action is at least one.
Consequently the differential at this generator should be computed
entirely by lifts of the three Maslov-two Chiang disks with no negative
punctures. Each disk has one lift after its incoming asymptotic and
translation in the symplectization have been fixed.

The general lifting argument is in
[Blakey--Chanda--Sun--Woodward, *Augmentation varieties and disk potentials II*, Theorem 2.9, Proposition 2.11, and Lemma 2.13](https://arxiv.org/html/2401.13021v3).
Here it is only used to identify these simple, minimal-area disks.
Their completed treed-disk algebra is not being identified without
proof with the integral based-loop CE algebra. In particular, the
exponential terms and factorial denominators in their abelianized
formula are not part of the proposed coefficient argument.

The integral orientation comparison for these particular lifts can
be checked directly. A nonzero lift trivializes its vertical complex
tangent line. Dividing a vertical variation by the lift identifies
the vertical linearized operator with the standard disk
`bar(partial)` operator having real boundary values and a bounded
asymptotic limit at the fixed puncture. The puncture is removable for
the quotient variation. This operator has real index one, kernel the
real constants, and zero cokernel. Its kernel is positive real
scaling, hence the canonically oriented translation in the
symplectization. Quotienting that kernel identifies the determinant
line of the lifted fixed-chord problem with that of the base
fixed-marked-point problem. There is no extra continuous phase
kernel, because the Hopf stabilizer of `Lambda` is discrete. BCSW
Proposition 2.11 and Lemma 2.12 also give this vertical exact-sequence
setup. Thus the three base disks lift with the same integral signs,
up to one common orientation convention.

To realize this count in ordinary chord-generic CE, prescribe a small
Morse--Bott perturbation of the shortest chord family. The swept open
segment `Lambda times (0,1/4)` embeds in the contact sphere, because
two distinct times in this interval cannot differ by a quarter Hopf
period. A contact-form perturbation supported in that segment can
therefore prescribe the first-order chord action function. Choose it
to have a unique global minimum at the desired chord. For a small
perturbation this is the least-action chord, so no actual negative
chord can occur in its differential. In a sequence as the perturbation
vanishes, the preceding action bounds exclude sphere bubbles,
anchored planes, and splitting into nonconstant disks. Zero-area
levels give Morse cascades or trivial strips; a descending cascade
from the minimum is constant. Thus the only limits are the three
regular lifts with their fixed boundary-point condition. Local
regular gluing gives one perturbed disk for each and preserves its
sign and loop class. More precisely, the required inverse-return-map
sign, exclusion of slowly decaying center modes at the minimum, and
uniformly invertible fixed-weight operator are proved in
[the independent disk audit](audit_cubic_disk_relation_2026_09_04.md).
That argument supplies the persistence and exhaustion statements;
neither follows from free-asymptote regularity alone. It concerns only
the isolated lowest-action calculation and does not identify the full
completed BCSW algebra with ordinary based-loop CE.

## 4. The three based-loop labels

Fix one disk and denote its lifted boundary path on `Lambda` by
`gamma_0`, going from `e_0` to the endpoint of the chosen shortest
Reeb chord. Lift this path to `SU(2)` starting at the identity; choose
`q` so that it ends at `q`.

This specifies a path-orientation convention. If positively oriented
holomorphic disk boundaries run from the positive chord endpoint back
to its start (as with horizontal holonomy `-integral omega`), take
their reversals for the displayed `gamma_i`. The actual CE boundary
labels are then the inverses of the displayed labels. The norm
element below is unchanged by this simultaneous inversion.

The order-three subgroup `H` fixes the entire Reeb chord and cyclically
permutes the three disks. Using

`r q r^(-1)=q r`

(which follows from `q r q^(-1)=r^(-1)` and `r^3=1`), their boundary
paths lift to paths ending at `q,q r,q r^2`.

Close `gamma_i` by the reverse of `gamma_0`. The resulting loop on
`SU(2)/H` lifts to a path from the identity to `r^i`, after transporting
the reverse reference path by the appropriate right `H` action.
Thus the three based-loop classes are

`1,r,r^2 in pi_1(Lambda)=H`.

Reversing all closing conventions replaces `r` by `r^(-1)`, which
leaves their sum unchanged. A different common capping path multiplies
the sum by a unit in the group ring; this also leaves its vanishing
condition unchanged.

The signs agree. The `H` action fixes the chosen chord and
permutes the disks. It preserves coherent orientations: `SU(2)` is
connected and the link has a unique spin structure, since
`H^1(Lambda;Z/2)=0`. Choosing the orientation of `c` absorbs the one
common sign. Hence the differential, after passing from
degree-zero based-loop chains to the group ring, is

`dc = +/- (1+r+r^2)`.

This computation deliberately retains based-loop classes on the cover.
The three boundary classes become equal in
`H_1(L_Delta;Z)=Z/4`, so the usual *abelian potential on the base*
only remembers `3x` and cannot distinguish the three characters of
`H`. It is not adequate for the present conclusion.

## 5. From the chord relation to a relation on microstalks

The required bridge is available in the following precise form.

* [Asplund--Ekholm, *Chekanov--Eliashberg dg-algebras for singular Legendrians*, Theorems 1.1--1.2](https://arxiv.org/abs/2102.04858)
  identify the wrapped endomorphism algebra of a linking disk at a
  smooth Legendrian stop with its CE algebra with based-loop-space
  coefficients. For the second theorem choose a Weinstein thickening
  `D*T Lambda` with one top handle, which exists for this connected
  closed link. The pair is the standard symplectic ball stopped at
  `Lambda`. These theorems prove the conjecture still stated in
  Ekholm--Lekili's earlier paper.
* [Ganatra--Pardon--Shende, *Microlocal Morse theory of wrapped Fukaya categories*, Theorem 1.4](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf)
  gives a fully faithful functor from the opposite wrapped category to
  compact microsheaves on the relative core, taking the linking disk
  to a corepresentative `D` of the microstalk. In this case the
  relative core is exactly the radial cone `Y`.

Thus for any global microsheaf `F` supported on the cone, compact or
not, `RHom(D,F)` carries the corresponding CE-module structure and is
its microstalk, up to the fixed grading shift. The opposite-category
convention can invert the action of a loop, which does not alter
`1+T+T^2`.

One must check that the based-loop subalgebra acts by the *same*
parallel transport as the normalized microstalk local system. There
are stronger source statements for this than the bare theorem
statements above:

* AE Lemma 4.2 identifies the small-action coefficient map `psi` by
  `alpha=psi beta`, where `alpha` is the standard cotangent-fiber to
  based-loop quasi-isomorphism and `beta` is surgery. Thus the
  coefficient subalgebra has its ordinary cotangent meaning.
* [Ekholm--Lekili, *Duality between Lagrangian and Legendrian
  invariants*, Appendix B.3, equations (41)--(42)](https://arxiv.org/pdf/1701.01284v5)
  extend the map to distinct cotangent fibers, using based **paths**
  between their basepoints, and explicitly compare composition with
  Pontryagin path composition. The later AE theorem supplies the
  general quasi-isomorphism which was conjectural in this earlier
  construction.

Locally the linking disks vary in the cotangent neighborhood of
`Lambda`. GPS Theorem 3.6 explicitly makes its Morse characters a
local system over the smooth Legendrian locus. The two realizations,
Theorems 4.28 and 5.36, identify this same local system with microstalk
co-representatives and linking disks. At the local chain level,
Proposition 5.14 and Corollary 5.30 identify the continuation maps and
their compositions; Corollary 6.1 gives the cotangent-loop map with
local naturality. Proposition 7.24 transports this comparison to the
microlocal embedding used by Theorem 1.4. Subdividing a path into
smooth Darboux charts therefore identifies its loop action with
canonical microstalk transport. The possible Pin signs are exactly
those isolated in GPS Remark 5.27 and are fixed by the brane data.
This conclusion uses these geometric maps, not an arbitrary abstract
isomorphism of endomorphism algebras.

By the shortest-chord calculation and this compatibility, `dc`
acts nullhomotopically on `RHom(D,F)`. Its induced action on cohomology
therefore gives

`1+T+T^2=0`.

This step does not require replacing an `A_infinity` module by a
strict one-dimensional augmentation. A nullhomologous degree-zero
algebra element acts trivially on the cohomology of any module.

## 6. Coefficients, normalization, and audit status

The GPS theorem is formulated over `Z` or any commutative ring.
Ekholm--Lekili set up based-loop CE over a field of arbitrary
characteristic; see their Section 2.1. In the isolated shortest-action
calculation above, only simple regular disks with signs `+/-1` occur.
The perturbation and determinant-line arguments in Section 3 show
that no rational virtual weights or exponential power series enter
this differential.

The link has `H^1(Lambda;Z)=0` and `H^1(Lambda;Z/2)=0`. Thus grading
and spin choices supply no extra order-three twist; a constant degree
shift is harmless. Compare the local brane and half-form
normalizations on one smooth graph chart using the canonical ambient
Maslov datum. The square-root uniqueness below then fixes the
normalization used for `M2|Y_reg` globally.

There is a useful uniqueness check for this last step:
`H^1(Y_reg;mu_2)=Hom(mu_3,mu_2)=0`. Hence two square roots of the
canonical bundle, including their square identifications, are
isomorphic whenever they exist. The explicit `M2` root fixes the
half-form choice uniquely. This uses square-root torsors, not an
assertion that every analytic line bundle on the punctured cone is
algebraic.

The audit status is therefore:

1. The quaternionic orbit identification with the Chiang fourfold
   lift and the three based-loop labels have passed independent
   checks.
2. The shortest chord degree, action exclusions, integral
   determinant-line comparison, and isolated Morse--Bott
   perturbation argument have passed independent checks.
3. The AE coefficient map and its based-path extension have precise
   naturality statements in the sources. The comparison with
   canonical microstalk transport follows from the GPS local system
   of Morse characters, using the maps just specified, and has
   passed the separate audit. Uniqueness of the square root fixes
   the half-form normalization.

With these checks, the argument supplies an explicit cubic
nonextension theorem in every characteristic `p>3`, independent of
the rank or ordinary-stalk bound used in the ultraproduct argument.
It is also invariant under analytic symplectic equivalence of
the embedded germ, since it concerns the full microlocal category.
It remains a theorem about the cubic model, not all normal
spectral surface singularities.
