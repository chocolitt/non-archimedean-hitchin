# Full twists and Witt lifts of actual Puiseux norm residues

5 September 2026.

The [coherent bidisk extension](bidisk_puiseux_gallery_coherent_witt_lifts.md)
also lifts the full family along a parameter disk, after removing only
discrete complex parameters where pairwise orders change.
[The divisorial reduction](generic_divisorial_norm_residue_puiseux_reduction.md)
checks its hypotheses for actual generic divisorial spectral clusters.

For pairwise distinct primitive germs, the common-leading-exponent
restriction can be removed. The actual wall braid is positive,
and is positively divisible by a full twist. Positive braid
relations transport the actual residue flag gallery, so this
divisibility suffices to construct its Witt lift.

The factorization is made in one based braid group on the original
base circle. It requires neither a chosen lift on a ramified cover
nor an equivariant descent assertion.

## 1. Analytic and norm-sheaf hypotheses

Let \(z\) be a coordinate on a complex disk. On a common finite
Puiseux cover \(z=w^e\), let
\[
 H_1(w),\ldots,H_s(w)\in\mathbf C\{w\},
                  \qquad H_i(0)=0,
 \tag{1}
\]
be pairwise distinct germs. Their multiset is invariant under
the deck transformation. Suppose
\[
       dH_i=f_i(w)\,dz,\qquad f_i\in\mathbf C\{w\}.
 \tag{2}
\]
Thus the associated eigen-covectors are finite and holomorphic
over the original base disk. Equation (2) implies
\[
 H_i\in w^e\mathbf C\{w\},\qquad
 H_i-H_j=a_{ij}w^{m_{ij}}\bigl(1+O(w)\bigr),
        \quad a_{ij}\ne0,\quad m_{ij}\geq e.
 \tag{3}
\]
Put \(\nu_{ij}=m_{ij}/e\geq1\). The numbers \(\nu_{ij}\)
may be different for different pairs.

Assume these primitives describe an actual central phase
of a locally harmonic norm family. After subtracting its
common scalar height, the actual jump heights are
\(\operatorname{Re}H_i\). For the first theorem assume each
jump has multiplicity one, so that the ordinary residue is
\[
                      \mathcal F\subset(k^s)_M,
          \qquad M=\Delta\times(-\varepsilon,\varepsilon).
 \tag{4}
\]
The repeated-block case is discussed in Section 7.

The norm map is apartment-regular on the punctured disk.
Indeed (3) makes the distinct derivatives \(dH_i\) remain
distinct off zero after shrinking, and the reduced-étale
regularity argument applies. On a region where the real
heights are strictly ordered, their filtration is a fixed
full flag in \(k^s\). At a wall the actual partial flag is
the common filtration obtained by merging the equal heights.
These facts about the actual norm object, including the
identification of the heights with the primitives, are
proved in
[clean_harmonic_norm_microsupport_arbitrary_spectra.md,
Sections 4--5](clean_harmonic_norm_microsupport_arbitrary_spectra.md).

## 2. Every actual crossing is positive

Set \(z=z_0e^{it}\), where \(z_0\ne0\) is small. Continue
the Puiseux labels along \(0\leq t\leq2\pi\). The individual
labels may be permuted at the end, but the unordered
configuration returns to its starting value.

For the difference \(D_{ij}(t)=H_i-H_j\) on this interval,
(3) gives uniformly
\[
 \frac{d}{dt}\arg D_{ij}(t)
                    =\nu_{ij}+O(|z_0|^{1/e})>0.
 \tag{5}
\]
Here the derivative of the argument is unambiguous even
when the difference has nontrivial Puiseux monodromy.
At a wall of the real projection,
\[
 \operatorname{Re}D_{ij}=0,\qquad
 \frac d{dt}\operatorname{Re}D_{ij}
    =-\operatorname{Im}D_{ij}\,
                       \frac d{dt}\arg D_{ij}.
 \tag{6}
\]
The difference is nonzero. Thus (6) is a transverse crossing
of the sign obtained by counterclockwise rotation of the
difference vector. We use the standard positive braid
generator for this sign. Every crossing in the actual
height diagram is consequently positive.

One may choose a regular initial base angle. When several
real heights meet at once, (5)--(6) say that every pair in
the equal-height block crosses positively and changes
order. Resolve that event into a positive reduced
permutation braid on the block. Apartment regularity
gives a common splitting basis at the event, so the
corresponding minimal refinement of its actual partial
flag is available. Distinct equal-height blocks at the
same angle are resolved independently.

We therefore obtain a positive word \(P\) in the Artin
generators \(\sigma_1,\ldots,\sigma_{s-1}\), together with
a closed nonfolded flag gallery of precisely that word.
This is the actual spatial gallery, with only minimal
refinements of simultaneous crossings.

The active vectors of a local splitting basis reduce
to a basis of the fixed phase-graded residue space.
Let \(\mu\) be the central norm, translate the chosen
phase to zero, and let \(\eta>0\) be smaller than its
gap to the other central phases, including adjacent
valuation translates. Shrink until the varying norm
\(\nu\) satisfies \(\lvert\nu-\mu\rvert<\delta\),
with \(2\delta<\eta\), and the active splitting-basis
weights lie within \(\delta\) of zero. Those basis
vectors have \(\mu\)-value zero, since the possible
\(\mu\)-values are in the discrete central phase
set. A dependence in the phase-graded residue would
give a unit-coefficient combination of \(\mu\)-value
at least \(\eta\). Its \(\nu\)-value would be at
least \(\eta-\delta\), whereas orthogonality makes
it at most \(\delta\), a contradiction. The number
of active vectors is the dimension of the phase
quotient, by norm-phase continuity. Thus a crossing
really changes the required residue flag step.
For a single lattice phase one can simply take
\(\eta=1\), with valuation step normalized to \(1\).

## 3. Dividing by the base coordinate leaves a positive braid

Choose
\[
                       z_0=\rho e^{i\theta_0}.
 \tag{7}
\]
For every pair with \(\nu_{ij}=1\), choose \(\theta_0\)
so that
\[
                  \operatorname{Re}(a_{ij}e^{i\theta_0})
                                  \ne0.
 \tag{8}
\]
Only finitely many angles are excluded. Also avoid the
finitely many leading angles for which the initial
configuration \(H_i(z_0)\) has coinciding real parts.

On the original base circle define the unordered loop
\[
 \widetilde G(t)
      =\left\{\frac{z_0}{z_0e^{it}}\,
                       H_i(z_0e^{it})\right\}_{i=1}^s.
 \tag{9}
\]
Crucially,
\[
                    \widetilde G(0)=\{H_i(z_0)\}.
 \tag{10}
\]
Thus this loop and the actual height loop have the
same base configuration.

For a pair of exponent \(\nu_{ij}>1\), the argument
derivative of its difference in (9) is
\[
                   \nu_{ij}-1+O(\rho^{1/e})>0.
 \tag{11}
\]
It therefore contributes only positive crossings.
For a pair of exponent exactly \(1\), that difference
has the uniform expansion
\[
                  z_0a_{ij}\bigl(1+O(\rho^{1/e})\bigr).
 \tag{12}
\]
By (8), its real part never vanishes when \(\rho\) is
small enough. Such a pair contributes no crossings.

After resolving any simultaneous crossings, the loop
\(\widetilde G\) therefore has a positive braid word
\(Q\), in the same Artin generators and with the same
base configuration as \(P\). This proves positivity
directly; a general quasipositivity theorem for
algebraic links is not being substituted for it.

## 4. A full twist in the same based braid group

Let \(\operatorname{Conf}_s(\mathbf C)\) denote the
space of unordered configurations of \(s\) distinct
points. Scalar rotation is a continuous map
\[
 S^1\times\operatorname{Conf}_s(\mathbf C)
                  \longrightarrow\operatorname{Conf}_s(\mathbf C).
 \tag{13}
\]
The actual configuration loop is
\[
                   H(z_0e^{it})=e^{it}\widetilde G(t).
 \tag{14}
\]
In the fundamental group of the product, the loop
\((e^{it},\widetilde G(t))\) is the product of the
two factor loops. Applying (13) therefore gives
\[
                         [P]=\Delta_s^2[Q]
                              \quad\text{in }B_s,
 \tag{15}
\]
where \(\Delta_s^2\) is the positive full-rotation
braid. One may take
\[
 \Delta_s=(\sigma_1\cdots\sigma_{s-1})
          (\sigma_1\cdots\sigma_{s-2})\cdots\sigma_1.
 \tag{16}
\]
The rotation loop is central, as is also immediate
from the product action (13).

The factor \(z_0\) in (9) matters. Without it the two
configuration loops would generally have different
basepoints, and an unspecified conjugation could
destroy the claimed positivity in a fixed positive
braid monoid. Equations (8)--(10) address both issues
at once.

Both sides of (15) are positive words. Garside's
positive-monoid embedding theorem implies that (15)
can be achieved using only
\[
 \sigma_i\sigma_j=\sigma_j\sigma_i
                    \quad(|i-j|>1),\qquad
 \sigma_i\sigma_{i+1}\sigma_i
       =\sigma_{i+1}\sigma_i\sigma_{i+1}.
 \tag{17}
\]
There is no insertion of inverse generators.
The exact primary statement is F. A. Garside,
*The braid group and other groups*, Theorem 4,
printed page 242, in
[the original paper](https://nsalter.science.nd.edu/teaching/braidsspring2024/garside.pdf);
see also its [publication record](https://doi.org/10.1093/qmath/20.1.235).

## 5. Transporting the actual gallery through the braid relations

Each relation (17) replaces a reduced length-two or
length-three gallery by the other reduced gallery
with the same endpoints. This operation is defined
over the integers and commutes with reduction.
For the length-three move, work in the rank-three
quotient containing the changing flag steps.
Opposite endpoint flags determine its three
coordinate lines by intersection, and hence both
minimal galleries. The disjoint-rank commuting
move is immediate.

Starting from the actual \(k\)-gallery of \(P\),
perform the positive relations to obtain a closed
\(k\)-gallery of \(\Delta_s^2Q\). Its first copy
of \(\Delta_s\) is a minimal gallery between
opposite full flags.

Cut out that one minimal gallery. Lift the
complementary open gallery to \(W(k)\), one
rank-two quotient at a time. Its two endpoint
lifts are opposite because their reductions are
opposite. The unique minimal gallery of the
specified reversing type fills the gap over
\(W(k)\). Reverse the moves (17) over \(W(k)\).
The resulting closed gallery reduces to the
original, prescribed gallery of \(P\).

The details of this flag-space statement are in
[positive_braid_flag_gallery_witt_lifts.md](positive_braid_flag_gallery_witt_lifts.md).
Only one opposite subgallery is needed to close
the lift; the full-twist factor in (15) supplies
two.

## 6. Restoring every actual wall and stalk

The finite wall diagram stabilizes on a sufficiently
small punctured disk even when the exponents
\(m_{ij}\) differ. For each pair, divide its real
wall equation by \(|w|^{m_{ij}}\). Its leading
angular zeros are simple. The implicit function
theorem gives finitely many wall arcs analytic
in \(|w|\). Any two such arc germs are either
identical or have a nonzero leading difference.
After shrinking they therefore do not intersect
off zero unless they coincide identically.

Use the lifted gallery in these actual sectors,
with the original height functions and the
original common partial flags at coincident
walls. In particular all narrow sectors created
by higher-order terms remain present. The
construction of Section 4 of
[higher_rank_homogeneous_gallery_residue_lifts.md](higher_rank_homogeneous_gallery_residue_lifts.md)
now gives an ordinary constructible sheaf
\[
 \widetilde{\mathcal F}\subset
       (W(k)^s)_M,\qquad
 \widetilde{\mathcal F}\otimes^L_{W(k)}k
                            \simeq\mathcal F.
 \tag{18}
\]
Its stalks are finite free, and all attachment
maps are the prescribed inclusions after
reduction. Finite subanalytic Morse complexes
and derived Nakayama preserve clean
microsupport and the generic microranks after
passing to characteristic zero.

**Theorem.** Under (1)--(4) and the stated
actual height and apartment properties, the
ordinary residue sheaf has the Witt lift
(18), in arbitrary rank and every residue
characteristic. No common leading exponent
is required.

This is a local statement about the full
ordinary residue sheaf. It does not specify
the resulting characteristic-zero smooth
monodromy, produce compatible lifts on all
global overlaps, or supply the comparison
with holomorphic quantization.

## 7. Repeated primitives: preserve the actual blocks

If several spectral sheets have the identical
primitive, the actual residue has a jump of
higher rank at that height. Such a block must
not be replaced silently by distinct
perturbed primitives.

There is instead a natural formulation using
colored partial flags. Give each distinct
primitive a color \(m_i\), its actual jump
rank. At a crossing of adjacent colors
\(a,b\), the changing partial flag replaces
an \(a\)-dimensional summand by a
complementary \(b\)-dimensional summand in
their \((a+b)\)-dimensional quotient.
The analytic proof of (15) is unchanged:
it concerns the distinct primitive strands.

The complementary-block condition is supplied
by the actual apartment splitting. In the
quotient between the surrounding common flag
steps, the two root packets are fixed
complementary subspaces. On the two sides
their real heights reverse order. The
resulting partial flags therefore satisfy
precisely the complement condition, not
merely an unspecified change of partial
flag. The residue-basis check in Section 2
applies to the union of the packet bases.

The colored version of Section 5 holds
over the integers; it is Proposition 4 of
[positive_braid_flag_gallery_witt_lifts.md](positive_braid_flag_gallery_witt_lifts.md).
For clarity, its two essential calculations
are as follows.

For three blocks of sizes \(a,b,c\), a
gallery of the first braid-relation type
has subspaces satisfying
\[
 U=A\oplus B,\qquad
 V'=B\oplus C,\qquad
 U\cap V'=B,\qquad U+V'=V.
 \tag{20}
\]
Thus \(V=A\oplus B\oplus C\). Its two
endpoint partial flags determine these
three summands and hence the gallery of
the other braid-relation type. The formulas
are transverse sums and intersections;
they work over \(W(k)\) and commute with
reduction.

For a whole reversing braid on the packet
strands, the opposite partial endpoints
similarly determine a decomposition into
the packet summands. One can see uniqueness
by using the reduced expression which
moves the first packet to the last position,
and then reverses the others. If \(A=E_1\)
is the first packet and \(W\) is its
complement supplied by the final opposite
flag, the new prefixes during that first
run are forced to be \(E_{j+1}\cap W\).
The remainder is the same problem inside
\(W\), proving uniqueness by induction.

A colored open gallery lifts one crossing
at a time in the open complement locus of
\(\operatorname{Gr}(b,a+b)\). A closed one
with a reversing segment lifts by cutting
that segment and filling it from its
opposite lifted endpoints, just as in
Section 5. The factorization
\(P=\Delta_s^2Q\) is on the \(s\) distinct
primitive strands; colors follow the
strands through every move. Their ordered
sequence returns to its starting value,
because the actual multiplicities are
preserved by spectral monodromy.

Let \(N=\sum_i m_i\). Use the resulting
lifted partial flags and the original
height functions to reconstruct the
actual residue, exactly as in Section 6.
No choice of individual lines inside a
packet is made.

**Theorem, with multiplicities.** Suppose
an actual central phase residue
\(\mathcal F\subset(k^N)_M\) has the
distinct primitives (1)--(3), with
constant packet ranks \(m_i\), and the
actual height and apartment properties
stated in Section 1. Then it has an
ordinary constructible lift
\[
 \widetilde{\mathcal F}\subset(W(k)^N)_M,
 \qquad
 \widetilde{\mathcal F}\otimes^L_{W(k)}k
                           \simeq\mathcal F
 \tag{21}
\]
with finite free stalks. The lift preserves
clean microsupport and the generic
microranks after passage to
characteristic zero.

When there is only one primitive, the
claim is immediate: the phase residue is
the constant packet extended by zero
from its strict height subgraph. Thus the
argument includes that case as well.

This retains the actual repeated packets
and all their partial-flag attachment
maps. It does not perturb identical
primitives or replace their monodromy
representations by semisimplifications.
The limitations at the end of Section 6
remain: in particular the complex smooth
monodromy and the global overlap data
are not prescribed.
