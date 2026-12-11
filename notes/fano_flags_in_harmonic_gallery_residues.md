# Fano flags in harmonic norm germs, and why the spatial diagram still lifts

5 September 2026.

The Fano incidence pattern can occur among the flags visited by an
actual local pluriharmonic norm map. Thus pluriharmonicity does not
exclude that pattern from the image of the map. Nevertheless, the
examples below have integral lifts of their actual residue sheaves.
The reason is that the spatial sheaf diagram distinguishes repeated
visits to a subspace. It does not impose every identification in the
abstract Fano incidence diagram.

The result is local. No occurrence in the harmonic map of a
representation of a projective fundamental group is asserted.

## 1. Closed galleries give harmonic disk germs

Let \(K\) be a nonarchimedean local field with finite residue field
\(k\), and let \(v\) be the vertex of the reduced building of
\(\mathrm{GL}_3(K)\) determined by the standard lattice. Its
spherical link is the incidence graph of lines and planes in
\(k^3\). Each edge, corresponding to a flag \(P\subset L\), has
length \(\pi/3\).

Choose a closed nonbacktracking edge walk in this graph. Write it,
with cyclic indices, as
\[
 P_0,L_0,P_1,L_1,\ldots,P_{N-1},L_{N-1},P_0.
 \tag{1}
\]
Here the symbols denote *occurrences*: two nonadjacent occurrences
are allowed to represent the same subspace. Nonbacktracking says
\[
 P_i\ne P_{i+1},\qquad L_{i-1}\ne L_i.
 \tag{2}
\]
In particular,
\[
 L_i=P_i+P_{i+1},\qquad
            P_{i-1}\oplus P_i\oplus P_{i+1}=k^3.
 \tag{3}
\]
The graph has girth six, so \(N\geq3\).

Let \(\gamma\) be the unit-speed parametrization of (1), of period
\(\ell=2N\pi/3\), and put \(\alpha=N/3\). In the metric tangent
cone at \(v\), define
\[
 u(re^{i\theta})=(r^\alpha,\gamma(\alpha\theta)),
             \qquad u(0)=v.
 \tag{4}
\]
The identity \(2\pi\alpha=\ell\) makes this single-valued. A small
ball about a vertex in this locally finite Euclidean building is
isometric to the corresponding ball in its tangent cone. After
shrinking the disk, (4) therefore takes values in the actual
building.

**Proposition 1.** The map (4) is a locally Lipschitz conformal
harmonic map of a disk to the building.

**Proof.** At a nonzero domain point, a sufficiently short angular
interval meets either one edge of the link or two successive edges.
Those edges lie in an apartment. Nonbacktracking ensures that their
development continues across the wall without folding. In this
apartment a local developing coordinate identifies (4), up to a
rotation and constant scale, with a branch of \(z^\alpha\).
It is consequently conformal and harmonic there. An apartment is
convex and has a distance-nonincreasing nearest-point projection,
so the Euclidean energy-minimizing property is also the
energy-minimizing property with building-valued competitors.

The energy density is a constant multiple of
\(r^{2\alpha-2}\), and its integral near zero is finite. The image
converges to \(v\). The removable singularity theorem for harmonic
maps into a small CAT(1) ball now applies: Breiner--Fraser--Huang--
Mese--Sargent--Zhang, *Existence of harmonic maps into CAT(1)
spaces*, Theorem 3.1; their Theorem 3.6 also applies directly to
this conformal map. See
[the primary paper](https://arxiv.org/pdf/1701.02350).
The extension is harmonic and locally Lipschitz. \(\square\)

On a complex curve harmonicity is pluriharmonicity. Pulling (4)
back along the projection of a bidisk to its first coordinate
therefore gives a local pluriharmonic norm map on a complex
surface, constant in the second coordinate.

There is also an explicit spectral check. For a conformal map into
the trace-free \(A_2\) apartment, the three complex differentials
are constant multiples of
\[
 z^{\alpha-1}dz,\quad
 \zeta_3z^{\alpha-1}dz,\quad
 \zeta_3^2z^{\alpha-1}dz.
 \tag{5}
\]
The constants absorb the fixed convention relating norm
derivatives to spectral one-forms. The quadratic invariant
vanishes, and the cubic invariant is a nonzero constant times
\[
 z^{N-3}(dz)^3.
 \tag{6}
\]
These formulas are Weyl-invariant and hence agree on the
apartment overlaps. Thus (4) has holomorphic building spectral
data at the origin as well.

## 2. A gallery visiting every Fano flag

Take \(K=\mathbf Q_2\). Label the seven points and lines of the
Fano plane by \(\mathbf Z/7\), with incidence
\[
 P_i\subset L_j
       \quad\Longleftrightarrow\quad
                 i-j\in\{0,1,3\}\pmod 7.
 \tag{7}
\]
For example, the points are the nonzero vectors in
\(\mathbf F_8=\mathbf F_2[\omega]/(\omega^3+\omega+1)\),
with \(P_i=\mathbf F_2\omega^i\).

Use the following cyclic list of point occurrences:
\[
 (0,4,2,0,5,3,1,5,2,6,4,1,6,3).
 \tag{8}
\]
The line joining each point to the next is, in order,
\[
 (4,1,6,4,2,0,5,2,6,3,1,5,3,0).
 \tag{9}
\]
Substitution in (7) verifies every incidence. Consecutive points
and consecutive lines are distinct, including at the closing
join. The 28 traversed edges include all 21 distinct Fano flags.
These are finite combinatorial checks; in particular the claim
does not depend on a drawing of the Heawood graph.

Proposition 1 therefore produces an actual harmonic norm germ
which visits every Fano flag. Here \(N=14\), \(\alpha=14/3\), and
the spectral equation, after rescaling the fiber coordinate, is
\[
 \xi^3=z^{11}.
 \tag{10}
\]
On a bidisk it is accompanied by the equation \(\eta=0\).
This is an irreducible plane-curve spectral singularity times a
disk. The construction supplies a local norm family, not a
global projective representation.

The full abstract diagram of the seven Fano points and seven
Fano planes has no flat constant-ambient lift to characteristic
zero preserving all its incidences. Indeed it already fails
over \(\mathbf Z/4\), as explained in
[fano_lattice_extension_obstruction.tex](fano_lattice_extension_obstruction.tex).
This fact does **not** by itself prove that the spatial residue
sheaf associated to (8)--(9) fails to lift.

## 3. The actual residue of every cyclic gallery lifts

Let \(u\) be the germ (4), for any finite \(k\). Choose the
representative additive norms with zero common scalar coordinate.
Shrink the domain so that all three weights have absolute value
less than a fixed small fraction of a valuation step. In the
central height window the lattice quotient is an ordinary sheaf
\[
 \mathcal F\subset (k^3)_{\Delta\times(-\varepsilon,\varepsilon)}.
 \tag{11}
\]
Its stalk at \((z,t)\) is the strict norm filtration at height
\(t\). Write the three ordered real weights as
\[
 h_1(z)\geq h_2(z)\geq h_3(z).
 \tag{12}
\]
In a chamber with flag \(P_i\subset L_i\), this filtration is
\[
 \begin{cases}
 0,&t\geq h_1,\\
 P_i,&h_2\leq t<h_1,\\
 L_i,&h_3\leq t<h_2,\\
 k^3,&t<h_3.
 \end{cases}
 \tag{13}
\]
In the next chamber, through the vertex \(L_i\), the line in
(13) is \(P_{i+1}\). At a point vertex the two lower weights
coincide; at a plane vertex the two upper weights coincide.

For each point occurrence \(P_i\), consider the four-edge
interval
\[
 P_{i-1},L_{i-1},P_i,L_i,P_{i+1}.
 \tag{14}
\]
By (3) this interval lies in the apartment determined by the
three independent lines \(P_{i-1},P_i,P_{i+1}\). On its angular
sector let \(\beta_i\) be the weight of the basis line \(P_i\).
Outside that sector set \(\beta_i=h_3\). At both endpoints of
(14) this basis weight equals \(h_3\), so \(\beta_i\) is a
continuous function on the disk. Give it value zero at the
origin. Define the open subgraph domains
\[
 U_i=\{(z,t):t<\beta_i(z)\},\qquad
 U_*=\{(z,t):t<h_3(z)\}.
 \tag{15}
\]

Their elementary but useful properties are:

* \(U_*\subset U_i\) for every \(i\).
* Outside \(U_*\), at most two \(U_i\)'s contain a point.
* When two contain it, their indices are consecutive, and the
  corresponding lines are independent and span the actual plane
  stalk in (13).
* When exactly one contains it, its line is the actual line
  stalk in (13).

For clarity, the second assertion follows by looking at one
chamber. Only its two adjacent point occurrences have basis
weights above the minimum; all other \(\beta_i\)'s equal \(h_3\).
The same statement, with equalities allowed, holds at the chamber
walls and at the origin.

Let \(\mathcal O=W(k)\). Choose a direct-summand lift
\[
 \widetilde P_i\subset\mathcal O^3
 \tag{16}
\]
for **each occurrence** \(i\). Two occurrences of the same
residue point need not be assigned the same lift. The two lifts
with consecutive indices span a free rank-two direct summand:
this follows from independence after reduction. Define
\[
 \widetilde{\mathcal F}
 =\operatorname{im}\left(
 \bigoplus_i(\widetilde P_i)_{U_i,!}
       \oplus(\mathcal O^3)_{U_*,!}
       \longrightarrow(\mathcal O^3)_M\right),
 \quad M=\Delta\times(-\varepsilon,\varepsilon).
 \tag{17}
\]
All maps in (17) are the indicated inclusions into the constant
ambient module. The four properties following (15) imply that
the stalks of (17) are free of exactly the ranks in (13).

More precisely, (17) has the resolution
\[
 0\longrightarrow\bigoplus_i(\widetilde P_i)_{U_*,!}
 \longrightarrow
 \bigoplus_i(\widetilde P_i)_{U_i,!}
       \oplus(\mathcal O^3)_{U_*,!}
 \longrightarrow\widetilde{\mathcal F}\longrightarrow0.
 \tag{18}
\]
The first map sends each vector to its own line summand and
to its negative in the ambient summand. Outside \(U_*\), the
active line summands are independent, so the kernel is zero.
On \(U_*\), the identity map from the ambient summand gives
exactly the kernel displayed in (18). This proves exactness
stalkwise. Reduction of (18) is the identical presentation of
the actual sheaf (11), including its attachment maps. Hence
\[
 \widetilde{\mathcal F}\otimes_{\mathcal O}^{L}k
                         \simeq\mathcal F.
 \tag{19}
\]

**Proposition 2.** Every homogeneous closed-gallery norm germ in
the \(A_2\) building has a lift (19) of its actual ordinary
residue sheaf, with finite free stalks. In particular this holds
for the Fano gallery in Section 2.

The proof of this proposition uses only the cyclic flag sectors
and the four properties after (15). It also applies to a
constructible deformation retaining those properties; it does
not require the height functions themselves to be homogeneous.
No reduction of an arbitrary harmonic germ to this sector model
is asserted.

The lift has the same clean support and generic microranks after
passing to characteristic zero. Indeed the functions in (15)
are subanalytic on finitely many sectors, so all these sheaves
are constructible on a finite local subanalytic stratification.
The subanalytic local Morse tests detecting microsupport are
finite perfect complexes over \(\mathcal O\). Their reductions
are the corresponding tests of \(\mathcal F\). Derived Nakayama
makes every vanishing test remain zero; a test whose reduction
is \(k\) in a single degree is \(\mathcal O\) in that degree.
Tensoring with \(\operatorname{Frac}W(k)\) and then choosing an
embedding into \(\mathbf C\) gives the corresponding complex
real-constructible object. This is the same finite-Morse
argument used in
[divisorial_double_clusters_and_rank_two_residue_lifts.md,
Section 3](divisorial_double_clusters_and_rank_two_residue_lifts.md).

## 4. What this does and does not establish

The harmonic germ (8) proves that the list of subspaces visited
by a pluriharmonic norm map can contain the entire Fano plane.
The lift (17) proves that this particular occurrence does not
obstruct lifting the actual residue sheaf.

The distinction is concrete. The abstract Fano diagram identifies
all visits to a given residue plane. In (17), the two lifted
lines at a visit span a plane lift which can differ from the
plane lift at a later visit to the same residue plane. The
spatial sheaf has no continuation through a constant
rank-two region that forces those two lifts to coincide.
The common rank-three lower collar imposes inclusion into
\(\mathcal O^3\), not equality of different submodules with the
same reduction.

For example, in the binary coordinates of Section 2,
\[
 P_3=(1,1,0),\qquad P_4=(0,1,1),\qquad P_6=(1,0,1).
\]
These three points lie on the Fano line \(L_3\). The gallery
visits \(L_3\) once between \(P_6,P_4\), and once between
\(P_6,P_3\). Keeping the displayed vectors as integral line
lifts gives two different characteristic-zero planes at these
visits. Their reductions are the same Fano plane. The determinant
of the three displayed vectors is \(2\), so forcing those two
plane lifts to coincide would indeed reintroduce the Fano
obstruction.

A Fano obstruction for an *actual* norm sheaf would therefore
need more than a gallery visiting every flag. It would need
spatial continuation or other attachment maps forcing the
repeated subspace occurrences to share one lift, and thereby
forcing the complete nonliftable incidence diagram. No such
harmonic example, and no theorem excluding it for general
pluriharmonic maps, is established here.

Finally, even the positive lift (19) does not prescribe its
smooth complex microlocal monodromy. It need not be the
Teichmüller lift, or the line obtained from a chosen
multiplicative character of \(k^\times\). Compatibility with a
fixed global complement and the angular comparison with a
holomorphic quantization remain separate requirements.
