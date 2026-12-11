# Witt lifts for higher-rank homogeneous gallery residues

5 September 2026.

There is an arbitrary-rank extension of the cyclic \(A_2\) gallery
argument. The key is a full turn of a spherical geodesic, rather
than a choice of one lifted subspace for every residue label.
This gives a lift of the actual spatial sheaf for the homogeneous
germs specified below, in every residue characteristic.

The stronger
[Puiseux full-twist argument](puiseux_full_twist_actual_norm_residue_lifts.md)
now removes the common-leading-exponent restriction for actual
curve residues and also treats repeated primitive packets.
The proofs here retain the simpler direct gallery constructions.

The theorem does not assert that every harmonic norm germ on a
complex curve has this homogeneous model. Persistent partial flags
and passage from a tangent map to the actual germ are separate
issues.

Section 6 removes exact homogeneity for actual curve residues whose
Puiseux primitives have a common leading exponent and pairwise distinct
leading coefficients. Its proof lifts the actual wall diagram on the
base disk, including sectors absent from the leading homogeneous model.

## 1. A lifting lemma for closed flag galleries

Let \(k\) be a finite field, \(\mathcal O=W(k)\), and \(V=k^r\).
A full flag is
\[
 0=E_0\subset E_1\subset\cdots\subset E_r=V,
                      \qquad\dim E_i=i.
 \tag{1}
\]
Two full flags are adjacent of type \(j\) if they agree at every
rank other than \(j\), and their rank-\(j\) subspaces differ.
A gallery is a sequence of such adjacent flags, with the types
recorded. Repeated visits to the same flag are distinct
occurrences unless spatial continuation identifies them.

Two full flags \(E,H\) are opposite when
\[
                    E_i\oplus H_{r-i}=V
                       \quad(0\leq i\leq r).
 \tag{2}
\]
The same definition makes sense for full flags by direct summands
in \(\mathcal O^r\). These conditions are open determinant
conditions; if they hold after reduction, they hold over
\(\mathcal O\).

We need two elementary facts about full flags.

**Open-path lifting.** A gallery with no closing condition lifts
to \(\mathcal O\), starting from any lift of its first flag.
For a step of type \(j\), the new rank-\(j\) space is a line in
the free rank-two quotient \(E_{j+1}/E_{j-1}\). Lift that line
and keep all other spaces. Distinctness from the previous line
holds because it holds after reduction. Repeat.

**Minimal-gallery uniqueness.** A gallery of a specified reduced
type from a flag to an opposite flag is uniquely determined by
its endpoints. To see this explicitly, opposite flags give the
decomposition
\[
 V=\bigoplus_{i=1}^r D_i,\qquad
                D_i=E_i\cap H_{r+1-i}.
 \tag{3}
\]
Both flags are coordinate flags for these lines. Every minimal
gallery between them lies in this apartment; a specified
reduced sequence of adjacent transpositions gives exactly one
sequence of its coordinate flags. Equivalently, elementary
Gaussian elimination for a reduced expression of the reversing
permutation gives the unique gallery. The construction uses
direct sums and intersections of transverse direct summands,
so it works over \(\mathcal O\) and commutes with reduction.

**Lemma 1.** Suppose a closed flag gallery contains a consecutive
segment
\[
              E\ \rightsquigarrow\ H\
                         \rightsquigarrow\ F,
 \tag{4}
\]
where both subgalleries are minimal and their endpoint pairs
\((E,H)\), \((H,F)\) are opposite. Then the entire closed gallery
lifts to a closed gallery of the same type in \(\mathcal O^r\).

**Proof.** Cut out (4). Lift the complementary open gallery,
which runs from \(F\) back to \(E\), by open-path lifting. This
fixes lifts \(\widetilde F,\widetilde E\). Choose any lift
\(\widetilde H\) of \(H\). It is opposite both endpoint lifts
because both transversality conditions hold after reduction.
Fill the two missing minimal galleries by (3), using their
original reduced types. Minimal-gallery uniqueness ensures that
their reductions are exactly the two original subgalleries.
Thus the result closes and lifts every prescribed adjacency
and spatial equality. \(\square\)

This proof also works over a complete local ring with residue
field \(k\), provided the relevant flags are free direct
summands. No restriction involving \(r\) and the residue
characteristic is used.

## 2. Why a spherical full turn supplies the lemma

Let \(\mathscr B_k\) be the spherical building of
\(\mathrm{GL}_r(k)\), with its usual piecewise spherical metric.
Suppose
\[
                 \gamma:\mathbf R/\ell\mathbf Z
                               \longrightarrow\mathscr B_k
 \tag{5}
\]
is a unit-speed closed local geodesic. Assume its direction lies
in an open chamber except at finitely many parameter values.
At those exceptional values several walls may be crossed at
once; an interval contained in the walls is excluded.

A nonconstant closed local geodesic in a CAT(1) space has length
at least \(2\pi\), so \(\ell\geq2\pi\). Choose a regular starting
point such that the points at parameters \(\pi\) and \(2\pi\)
are regular as well. This is possible because the exceptional
set and its two translates are finite.

Each half-turn has a minimal chamber gallery with opposite
endpoint chambers. Here is one way to check the boundary case
of length exactly \(\pi\). Trim a sufficiently small interval
from each end; the endpoints remain in the same chambers.
The shortened path has length less than \(\pi\), hence is a
geodesic contained in an apartment. There are only finitely
many apartments because \(k\) is finite. For a sequence of
trimming lengths tending to zero, pass to a subsequence with
one fixed apartment. That apartment is closed and therefore
contains the whole half-turn. Its developed path is a
great-circle arc of length exactly \(\pi\); its endpoints
are antipodal. Since both endpoints are regular, their
chambers are opposite. The arc crosses each separating
wall once, giving a reduced gallery.

If several walls are crossed simultaneously, choose a minimal
gallery in the residue of that face to refine the crossing.
The actual partial flag at the crossing is held fixed during
this refinement. The two half-turns thus give precisely (4).
Lemma 1 lifts the resulting closed gallery.

The building facts used here are metric convexity of apartments
and minimal-gallery convexity. In type \(A\), the description
of the apartment of opposite flags is the explicit
decomposition (3). For the metric facts see, for example,
Bridson--Haefliger, Appendix 10A, especially Lemma 10A.5, in
[the authors' book](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf).
The strict inequality needed in that lemma is the reason for
the trimming argument above.

## 3. Actual harmonic germs to which the argument applies

Let \(K\) be a nonarchimedean local field with residue \(k\).
At the standard vertex of its reduced \(\mathrm{GL}_r\)
building, a sufficiently small ball is a ball in the cone on
\(\mathscr B_k\). Put
\[
 \alpha=\frac{\ell}{2\pi},\qquad
 u(re^{i\theta})
       =\bigl(r^\alpha,\gamma(\alpha\theta)\bigr).
 \tag{6}
\]
After shrinking the disk, this is a map into the actual
building. Locally off the origin its development in an
apartment is a holomorphic map \(z\mapsto z^\alpha\) into a
real two-plane, after an oriented isometric identification of
that plane with \(\mathbf C\). It is conformal and harmonic.
Its energy is finite at zero, and removability makes (6)
harmonic on the whole disk. The precise removable-singularity
input is Theorem 3.1 or Theorem 3.6 of
[Breiner--Fraser--Huang--Mese--Sargent--Zhang](https://arxiv.org/pdf/1701.02350).

Conversely, a homogeneous harmonic germ whose unit circle stays
at a fixed nonzero distance from the vertex gives a closed
local geodesic of this form after rescaling. This is
Breiner--Dees, Lemmas 3.2 and 4.2, in
[On the Possible Orders of Harmonic Maps into Euclidean Buildings](https://arxiv.org/pdf/2604.16608).
To apply the present argument one still assumes that the
resulting link path is regular except at finitely many
crossings, as in Section 2.

The use of a complete lattice vertex gives a full
\(\mathrm{GL}_r(k)\) flag model. A norm with several central
phases should instead be separated into its phase graded
pieces before applying the theorem to a piece satisfying
these hypotheses.

## 4. From lifted flags to the entire residue sheaf

Remove the common scalar norm coordinate. Shrink the disk and
the central real height window so that its ordinary residue
sheaf has the form
\[
 \mathcal F\subset V_M,\qquad
                    M=\Delta\times(-\varepsilon,\varepsilon).
 \tag{7}
\]
On a chamber sector its stalk is the appropriate step of the
corresponding full flag, selected by the height \(t\). If the
ordered real weights are
\[
 h_1(z)\geq\cdots\geq h_r(z),
 \tag{8}
\]
then the strict filtration has stalk \(E_j\) whenever
\[
                  h_{j+1}(z)\leq t<h_j(z),
 \tag{9}
\]
with the evident conventions for \(j=0,r\).

Use Lemma 1 to lift the closed chamber gallery. On each sector
replace every \(E_j\) in (9) by its lifted direct summand
\(\widetilde E_j\), keeping the actual real height functions.
At a wall use the common partial flag. At the origin use
\[
 \widetilde{\mathcal F}_{(0,t)}
  =\begin{cases}\mathcal O^r,&t<0,\\0,&t\geq0.\end{cases}
 \tag{10}
\]

These assignments define a subsheaf of the constant sheaf
\((\mathcal O^r)_M\). More explicitly, its sections are the
locally constant ambient sections whose value at every point
lies in the assigned submodule. To verify the prescribed
stalks, one checks that every vector in the assigned submodule
at a point remains allowed on a neighborhood of that point.

There are only the following local checks:

* At a single weight front the stalk is the smaller flag
  step, contained in both neighboring stalks, because the
  threshold is strict.
* When adjacent chambers meet, their flags agree at every
  rank that remains visible at the wall. The changing
  rank-\(j\) interval has collapsed, and its neighboring
  ranks are common to both flags.
* At a simultaneous crossing, every changing interval lies
  within one of the collapsed equal-weight blocks. The
  surviving partial flag is common throughout the minimal
  refinement used in Section 2.
* At \((0,0)\) the assigned stalk is zero. Above or below
  that point it is locally zero or locally the full ambient
  module, respectively.

Consequently all assigned stalks occur, and all generization
maps are their actual inclusions into one constant ambient
module. Every composition therefore agrees. This is a finite
constructible sheaf diagram, not just a list of lifted flags.
Its stalks are free, and reduction gives the original
inclusions and hence the original sheaf:
\[
          \widetilde{\mathcal F}
                \otimes^L_{\mathcal O}k
                      \simeq\mathcal F.
 \tag{11}
\]

**Theorem 2.** For the homogeneous harmonic norm germs (6)
whose link path is regular except at finitely many crossings,
the actual central ordinary residue sheaf has a constructible
Witt lift (11) with finite free stalks, in arbitrary rank and
every residue characteristic.

The lift preserves clean microsupport and generic microranks
after passing to characteristic zero. For the finite
constructibility assertion, \(\alpha\) is rational by
Breiner--Dees, Theorem 1.1. The finitely many sector weight
functions are therefore real parts of branches of a constant
multiple of \(z^\alpha\), and are subanalytic. Thus the finite
subanalytic local Morse tests are perfect \(\mathcal O\)
complexes, and their reductions are the tests of
\(\mathcal F\). Derived Nakayama preserves every vanishing
test and every generic rank-one test. This is the same
argument as in
[divisorial_double_clusters_and_rank_two_residue_lifts.md,
Section 3](divisorial_double_clusters_and_rank_two_residue_lifts.md).

## 5. Scope and the remaining local question

The argument works with spatial occurrences throughout. It does
not require all occurrences of a residue subspace to have the
same lifted subspace. The flag equalities that *are* forced by
continuation across actual walls are preserved by the closed
gallery lift. Thus this theorem is not a lifting theorem for an
arbitrary finite matroid or an arbitrary finite incidence
diagram.

The genuinely additional hypothesis is the spherical gallery
structure with its two opposite half-turns. Homogeneous germs
with persistent partial flags, and general nonhomogeneous
germs, have not been reduced to this model here. In particular,
closeness to a tangent map does not by itself identify the
actual sheaf attachment maps with those of the tangent map.
One needs a constructible identification or a separate
relative lifting argument.

As in the \(A_2\) example, the characteristic-zero smooth
microline is not prescribed by this construction. Matching a
chosen character lift on a global complement, and comparison
with a holomorphic quantization, remain separate requirements.

## 6. Nonhomogeneous germs with pairwise distinct leading coefficients

The exact homogeneity hypothesis can be removed for a substantial
class of actual curve germs. The proof uses the actual wall
diagram, including narrow sectors invisible in the tangent
diagram.

Let \(z\) be a coordinate on the base disk. Work with an actual
central phase residue
\[
                       \mathcal F\subset(k^r)_M
 \tag{12}
\]
of a locally harmonic norm map, with that phase translated to
zero. Assume its \(r\) spectral sheets, counted here without
identical repetitions, admit a common Puiseux cover \(z=w^e\)
and primitives
\[
 H_i(w)=c_iw^n+O(w^{n+1}),\qquad
       c_i\ne c_j\quad(i\ne j),\qquad H_i(0)=0.
 \tag{13}
\]
The coefficients and primitives may be permuted by the deck
transformation. A zero coefficient is allowed, provided it is
distinct from the other coefficients.

The actual heights in this phase are the multiset
\(\{\operatorname{Re}H_i\}\), with the fixed common harmonic
normalization absorbed into the \(H_i\). The norm map is
apartment-regular off zero, and its flag steps are locally
constant on the regions where these heights are strictly
ordered. These are statements about the actual norm sheaf.
For the building spectral data they follow from the
reduced-étale regularity and phase continuation arguments in
[clean_harmonic_norm_microsupport_arbitrary_spectra.md,
Sections 4--5](clean_harmonic_norm_microsupport_arbitrary_spectra.md).
Indeed
\[
 \frac{dH_i-dH_j}{dz}
  =\frac ne(c_i-c_j)w^{n-e}
                         +O(w^{n-e+1})
 \tag{14}
\]
is nonzero off the origin after shrinking. Thus the distinct
spectral sheets remain distinct there.

Finite spectral support over the original disk implies
\[
                              n\geq e.
 \tag{15}
\]
To see this directly, each eigen-covector is \(f_i(w)\,dz\)
with \(f_i\) holomorphic on the Puiseux disk: its scalar
coefficient is integral over \(\mathbf C\{z\}\). Hence
\(dH_i=e w^{e-1}f_i(w)\,dw\), so every nonzero \(H_i\)
has order at least \(e\). In particular (15) follows from
any nonzero coefficient in (13).

### The actual walls have a stable finite diagram

Write \(w=\rho e^{i\vartheta}\). For each pair, its wall is
\[
 \operatorname{Re}(H_i-H_j)
  =\rho^n\left(
      \operatorname{Re}((c_i-c_j)e^{in\vartheta})
                             +O(\rho)\right)=0.
 \tag{16}
\]
Every angular zero of the leading term is simple, since
\(c_i-c_j\ne0\). The real analytic implicit function theorem
therefore expresses each nearby wall arc as
\[
                 \vartheta=\vartheta_{ij,a}(\rho),
 \tag{17}
\]
real analytic at \(\rho=0\). The corresponding angular
derivative stays nonzero. Away from small neighborhoods of
these finitely many leading zeros, uniform convergence in
(16) excludes other walls.

There are finitely many functions (17). Two with the same
limiting angle either agree identically or have a difference
with a nonzero leading Taylor coefficient. Thus, after one
further shrinking, they are either identical or disjoint
for \(0<\rho<\rho_0\). Their cyclic order is fixed.
Passing to \(z=w^e\) gives the same conclusion on the base,
with arcs analytic in \(|z|^{1/e}\).

Consequently the actual punctured disk is divided into a
finite set of connected sectors with fixed full flags.
The partial flags on the wall arcs are fixed as well.
This includes thin sectors between walls sharing one
leading ray. Those sectors are retained in the construction;
they are not collapsed to the tangent model.

### Two actual opposite half-turns

Choose an unwrapped base angle \(\theta\); along an interval,
use the branch \(w=\rho e^{i\theta/e}\). Put
\[
 \alpha=\frac ne,\qquad
 \theta_1=\theta_0+\frac{\pi}{\alpha},\qquad
 \theta_2=\theta_0+\frac{2\pi}{\alpha}.
 \tag{18}
\]
Choose \(\theta_0\) so that every leading weight difference
has nonzero real part at these three angles. Only finitely
many choices are excluded. Since \(\alpha\geq1\), both
intervals in (18) fit in one turn
\([\theta_0,\theta_0+2\pi]\) of the **base** circle.

On each of the intervals
\([\theta_0,\theta_1]\) and
\([\theta_1,\theta_2]\), the leading difference of each pair
changes sign exactly once. Equations (16)--(17), uniformly
away from the regular endpoints, show that the actual
difference also changes sign exactly once for every small
positive radius.

At a single crossing, apartment regularity supplies a fixed
splitting basis on a neighborhood. Exchanging the order of
two adjacent weights therefore changes precisely the
corresponding flag step, and changes it to a different
subspace. Thus the actual gallery has no folded step.

The reduction of this basis really is a basis of the fixed
ambient residue space. In the lattice-vertex model, write
\(\mu\) for the central lattice norm and shrink until
\(\lvert\nu-\mu\rvert<\delta<1/2\), with one valuation
step normalized to \(1\). Normalize every vector of a
\(\nu\)-orthogonal basis to have \(\mu\)-value \(0\).
If their reductions were dependent, a combination with
some unit coefficient would lie in the maximal ideal
times the central lattice. Its \(\nu\)-value would be
at least \(1-\delta\) by comparison with \(\mu\), but
at most \(\delta\) by orthogonality. This contradiction
proves independence over \(k\). It justifies the flag
exchange over the residue field in every characteristic.

If several pairs cross at the same angle, separate the
distinct equal-height blocks. Within each block all its
pairs change sign, so its order reverses. Refine that
crossing by a minimal gallery inside the common partial
flag. This introduces no new condition on the actual
stalk at the coincident wall.

Here the crossing point is off the origin. Apartment regularity at
that point supplies one splitting basis on both sides of the crossing,
and the preceding reduction argument makes it a residue basis.
The two flags within a reversed block are therefore opposite flags
of that block's quotient. This justifies both the stated minimal
refinement and its common surviving partial flag.

After these refinements, each interval of (18) contains
exactly \(\binom r2\) adjacent exchanges and reverses the
order of all \(r\) labels. Its word is therefore a reduced
expression for the reversing permutation \(w_0\).
The actual endpoint flags are opposite, and the two
intervals form the segment (4) required by Lemma 1.

### Lifting the actual germ

Take the complete closed gallery on one small **base**
circle and apply Lemma 1. The cyclic order of the actual
wall arcs is independent of the radius, so use these
same lifted flags throughout their sectors. Keep the
actual nonhomogeneous height functions
\(\operatorname{Re}H_i\). The wall checks in Section 4
construct a subsheaf
\[
 \widetilde{\mathcal F}\subset(\mathcal O^r)_M,\qquad
 \widetilde{\mathcal F}\otimes_{\mathcal O}^Lk
                         \simeq\mathcal F,
 \tag{19}
\]
with finite free stalks.

This is performed on the base. Although the Puiseux labels
can be permuted after a full base turn, the actual norm
flags return to their initial value, and the lifted
gallery is closed in that same base diagram. No
deck-equivariant lift on the Puiseux cover, followed by an
unproved descent, is being used.

All domains are subanalytic: the \(H_i\) are holomorphic
on a finite analytic cover and the diagram has finitely
many arcs. The finite Morse-complex argument therefore
preserves clean microsupport and generic microranks.

**Theorem 3.** An actual central curve norm residue
satisfying (13), with pairwise distinct leading
coefficients and the actual height and apartment
properties stated above, has the lift (19) in every
residue characteristic. Exact homogeneity is unnecessary.

Pairwise distinctness, rather than general position of
the complex numbers \(c_i\), is what the proof uses.
Collinearity or simultaneous leading crossings cause
no problem: they are handled by the actual wall arcs
and their minimal refinements.

This theorem does not cover arbitrary higher-order
clusters whose pairwise differences have different
leading exponents. In such a cluster there need not
be a common pair of angular intervals crossing every
pair exactly once, so the two-opposite-half-turn
argument has not been established. Nor does (19)
prescribe the complex smooth monodromy or supply
compatibility with a fixed global complement.
