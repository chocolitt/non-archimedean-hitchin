# Packet comparisons on a central real-gain layer

September 2, 2026.

Actual approximate lattice comparisons already glue the ordinary
central real-gain layers. Gluing their action-labelled packet
decompositions requires one additional estimate: an actual comparison
must agree, to a uniformly positive gain, with the preferred comparison
defined by complex value cuts. For the admissible Milnor models, the
central-residue value-excision theorem supplies this estimate. This
note gives the exact algebra, the Airy test, and the resulting
finite-cover descent theorem.

The geometric input in the criterion is an identification on the
central active residues. It is weaker than a global comparison of the
two ancestor value sheaves and stronger than matching individual
microstalks only on a punctured chamber.

## 1. What the approximate cocycle already implies

Let \(F_i\) be actual periodic Milnor lattice models, with actual
normalized comparisons \(g_{ij}:F_j\to F_i\). Use the intrinsic
ideals \(I_a(F_i)\) of
[the real-gain filtration](intrinsic_real_gain_filtration.md).
Suppose
\[
 g_{ij}g_{jk}g_{ik}^{-1}\in1+I_\epsilon(F_i).
 \tag{1}
\]
For \(n\ge1\), put
\[
 C_{n,i}=
 \frac{I_{n\epsilon}(F_i)+I_N(F_i)}
      {I_{(n+1)\epsilon}(F_i)+I_N(F_i)}.
 \tag{2}
\]
These are sheaves of additive groups, including the restriction maps
at gain thresholds. They are not assumed to be local systems.

Every actual comparison preserves all the ideals. If \(u=1+A\),
where \(A\in I_\epsilon\), then
\[
 \operatorname{Ad}_u(B)-B=[A,B]u^{-1}
       \in I_{(n+1)\epsilon}
       \qquad(B\in I_{n\epsilon}).
 \tag{3}
\]
The same calculation preserves the additional quotient by \(I_N\).
Thus \(\operatorname{Ad}_{g_{ij}}\) satisfies the strict cocycle
identity on (2). The ordinary sheaves \(C_{n,i}\) already descend.

This does not yet identify their complex-action packet operators.

## 2. The precise sufficient comparison estimate

On a fine Morse chamber \(C\), match the critical branches and their
full complex primitive germs. Let
\[
 h_{ij,C}=B_{i,C}B_{j,C}^{-1}:F_j|_C\longrightarrow F_i|_C
 \tag{4}
\]
be the preferred graph comparison: the \(B_{i,C}\) are the actual
inverse relative restrictions to the rank-one value pieces.
The comparison (4) preserves the selected complex action labels and
intertwines every regular bin projector on that chamber.

The needed estimate is
\[
 g_{ij}h_{ij,C}^{-1}-1\in I_\epsilon(F_i).
 \tag{5}
\]
It is a condition on whole chamber neighborhoods, with a uniform
bound as the chambers approach a branch stratum. Equations (3) and
(5) give
\[
 \operatorname{Ad}_{g_{ij}}
       =\operatorname{Ad}_{h_{ij,C}}\quad\hbox{on }C_n.
 \tag{6}
\]

For a bin operator \(P(M)=E_aME_b\), or a sum of such operators,
the \(E\)'s are actual lattice endomorphisms of gain zero. Therefore
\[
 P(I_d)\subset I_d
 \tag{7}
\]
for every real \(d\), and \(P\) induces an operator on (2).
Combining (6) with the exact covariance under (4) yields
\[
 P_i\operatorname{Ad}_{g_{ij}}
       =\operatorname{Ad}_{g_{ij}}P_j
       \quad\hbox{on }C_n.
 \tag{8}
\]
This applies to the negative-imaginary projections, their packet
jumps, and all common-refinement maps.

No action-homogeneous lift of the whole matrix \(g_{ij}\) is asserted.
The action-labelled transport on the selected layer is provided by
(4); (6) says its underlying ordinary transport is the given one.

## 3. The Airy test and a counterexample to using (1) alone

Use the Airy and split-graph models in
[the common-ancestor note, §4](common_ancestor_refinement_and_stokes_descent.md).
On a small internal Stokes-wall collar their preferred frames differ
by
\[
 S=1+E_{12},\qquad \delta=h_1-h_2>0.
 \tag{9}
\]
Both the identity comparison and \(S\) are actual lattice comparisons
there. Add an external graph with index \(0\), and take
\[
 Q=t^mE_{20},\qquad w=m+h_2-h_0.
 \tag{10}
\]
The gain of \(Q\) is \(w\). Since the external summand is fixed,
\[
 \operatorname{Ad}_S(Q)=Q+t^mE_{10}.
 \tag{11}
\]
The additional term has gain \(w+\delta\).

Equivalently, on the chamber where the Airy frame is \(S\), the
projector onto its second preferred line is
\[
 E^{A}_2=SE_{22}S^{-1}=E_{22}+E_{12},
\]
whereas the split projector is \(E_{22}\). Applying the two
external-column projections to \(Q\) gives the same discrepancy
\(t^mE_{10}\).

If \(\delta\ge\epsilon\), this discrepancy vanishes in (2) whenever
\(Q\in I_{n\epsilon}\). If
\[
 n\epsilon<w<w+\delta<(n+1)\epsilon,
 \tag{12}
\]
it survives. All inequalities can hold strictly on a whole small
collar. For instance one may take
\(\epsilon=0.1,\ \delta=0.02,\ w=0.12,\ n=1\).
The external primitive can be chosen with this height and with
distinct cotangent vector; its imaginary constant can arrange the
desired external alignment at a chosen point. Rotate the local Airy
phase if a different fixed angle is required.

Take the actual comparison \(g=1\). Its triple defects can all be
identically one, but the packet projectors still disagree on this
layer by (11)--(12). Thus (1) alone does not prove (8) for an already
fixed \(\epsilon\). One must also bound the pairwise preferred-cap
discrepancies, or decrease the common step.

## 4. A uniform estimate from the central active residues

Fix \(x_0\) in an overlap. Choose a common circle cut avoiding all
central phases. Write their lifts as
\[
 c<h_1<\cdots<h_s<c+1.
\]
After an actual recentering, the two models have fixed lower
lattices and fixed central lattice chains
\[
 \Lambda_{i,0}\supset\Lambda_{i,1}\supset\cdots
       \supset\Lambda_{i,s}=t\Lambda_{i,0}.
 \tag{13}
\]
Their active quotients are
\(\Delta_{i,a}=\Lambda_{i,a-1}/\Lambda_{i,a}\).
The entire ordinary residue sheaf in the \(a\)-th phase window has
zero central stalk. Hence it has the canonical normalized Sato
comparison
\[
 a_{ij,a}:\Delta_{j,a}\longrightarrow\Delta_{i,a}.
 \tag{14}
\]
Several critical source points of the same central phase belong
to this whole quotient.

Here is the geometric condition needed for uniformity:

**Central-residue compatibility.** After shrinking about \(x_0\),
every preferred comparison (4), on every fine chamber meeting that
neighborhood, induces the SAME map (14) on all the fixed central
active residue diagrams.

The statement includes the complex-cap comparisons defining those
preferred frames. A normalized ordinary isomorphism of the residues
does not prove it without that cap compatibility.

For the stated admissible Milnor tubes and matched primitive germs,
central-residue compatibility follows from the reduced value-excision
construction in
[the central-cluster comparison note](central_cluster_value_excision_and_uniform_comparisons.md)
as follows. Restrict an ancestor's active real-phase residue to small
discs around its central complex critical values and re-reduce the
regional value sheaves to remove their regular background. Excision
then identifies them with the disjoint small critical-point models.
These are actual restriction and relative-cohomology maps.

Critical values with the same central real part but different
imaginary parts already have distinct rotated imaginary parts, since
\(\cos\theta>0\); regular cuts separate their discs. Equal complex
values are handled by the critical-ball excision. The regional
restriction maps commute with the Mayer--Vietoris maps defining every
regular \(\theta\)-cut projector. Stable germ comparisons therefore
identify the local critical-point pieces, with their caps, in the two
ancestors. Their rank-one comparisons on a fine chamber are the
preferred graph comparisons. The resulting map of each whole active
residue is the normalized Sato map (14), by its uniqueness.

This geometric argument is applied to the generating families and
their reduced relative models. It is not an attempted lift of the
arbitrary ordinary comparison \(g_{ij}\) to a value-sheaf map.

Using central-residue compatibility, put
\[
 u_C=g_{ij}h_{ij,C}^{-1}.
 \tag{15}
\]
The lower and intervening gap lattices in (13) are constant on the
whole center neighborhood. Since \(h_{ij,C}\) identifies them on a
nonempty chamber, its flat matrix identifies these same lattices
everywhere. The map \(g_{ij}\) induces (14), by normalization and
zero-stalk uniqueness. The assumption therefore says that \(u_C\)
preserves (13) and induces the identity on every \(\Delta_{i,a}\).

Choose an adapted \(B\)-basis for (13). In this basis the condition
just obtained says that every nonzero coefficient \(t^mM_{ab}\) of
\(u_C-1\) has strictly positive CENTRAL gain
\[
 m+h_a-h_b>0.
 \tag{16}
\]
There is one common positive lower bound
\[
 d_0=\min\{m+h_a-h_b>0:
                   a,b\in\{1,\ldots,s\},\ m\in\mathbb Z_{\ge0}\}.
 \tag{17}
\]
It is positive because this is a finite union of integer translates.
The bound does not depend on the chamber or on its matrix entries.
For one central phase, \(d_0=1\).

Shrink once so that every nearby critical height in central phase
block \(a\) differs from \(h_a\) by less than \(d_0/8\). The same
min--max calculation as in
[the positive-kernel proof, §5](microlocal_kernel_positive_gain.md)
then gives
\[
 u_C-1\in I_{d_0/2}
       \quad\hbox{for EVERY such chamber }C.
 \tag{18}
\]
Indeed, if an input coefficient in block \(b\) survives at real
height \(s\), then \(s<h_b+d_0/8\). For a term satisfying (16),
\[
 s+d_0/2-m<h_a-d_0/8,
 \]
so the target coefficient space is the entire block \(V_a\).
The argument is coefficientwise and applies to arbitrary \(B\)
matrices, not only polynomial ones.

This also shows that the constant matrix \(u_C\) extends separately
as an actual lattice automorphism of the center neighborhood.
Alternatively use the pullback presentation of each phase-window
lattice from its active residue: preserving the endpoint lattices
and acting identically on their quotient preserves every intermediate
lattice. Individual \(h_{ij,C}\)'s therefore extend separately too;
they need not agree with one another across a Stokes wall.

The important point is that no compactness claim about open chamber
closures was used. Small intracluster Stokes gains may tend to zero
at ramification. Central-residue compatibility removes their
discrepancy before taking the uniform bound (17).

## 5. Packet stalks and gain thresholds

It is not enough to prove equality only on a dense Morse locus:
the sheaves \(C_n\) may have additional restriction behavior at a
gain threshold.

Instead, at any packet point choose coarse regular value bins around
its critical-value groups. Their cohomology projections are constant
ambient operators on a whole common star. Choose a nonempty fine
chamber in this star. The corresponding \(h_{ij,C}\) intertwines the
matched coarse operators there exactly. This is an identity of
constant matrices, so it holds on the full star, including its
degenerate packet stalks.

Equation (18), with \(\epsilon\le d_0/2\), is also an inclusion of
actual map sheaves on that whole star. Applying (3) now proves (8)
on the genuine quotient sheaves, including the threshold and branch
strata. Common-refinement identities are sums and compositions of
the same operators, so they are preserved as well.

## 6. The finite-cover descent theorem

Take a finite actual admissible Milnor atlas on a compact base,
with matched complex primitive germs and supplied actual normalized
comparisons. The central-residue theorem applies at every point
of every overlap. Shrink the atlas relatively compactly.
Apply §4 on a finite collection of
center neighborhoods covering the compact pair overlaps. Together
with the uniform triple-defect bound, choose one
\[
 0<\epsilon<\min\{\epsilon_{\mathrm{triple}},
                         d_{0,\nu}/2\}_{\nu}.
 \tag{19}
\]
Decreasing the step preserves all preceding positive-gain bounds.

Then the ordinary central layers (2), their actual bin and packet
operators, and their refinement maps descend by
\(\operatorname{Ad}_{g_{ij}}\).

Here is a precise degree-zero coefficient object covered by this
statement. Fix a FINITE supplied family of genuine action labels and
the packet refinements under consideration. Choose a finite local
stratification of their real alignment loci \(\eta(Z)=0\).
For each root or packet face \(f\), retain its
actual bin operator \(D_{i,f}\), including its coarse-bin
restriction and refinement data. Define
\[
 \mathcal K_{n,i}(O)=
 \{c\in\Gamma(O,C_{n,i}):
       D_{i,f}c|_{O\cap f}=0\text{ for every }f\},
 \qquad
 \mathcal A_{n,i}=C_{n,i}/\mathcal K_{n,i}.
 \tag{20}
\]
All restrictions in (20) are restrictions of sheaves; one does
not substitute a pointwise valuation test at a threshold.
Equation (8) identifies the two kernel sheaves exactly, so it
identifies their quotients (20). Images of individual packet
operators and finite face complexes whose differentials are the
actual restriction and refinement maps descend by the same
argument. This is the version of
[the boundary coefficient construction](intercluster_boundary_coefficient_sheaf.md)
formed from the genuine gain layer instead of a constant full
Hom space.

On preferred graph chambers, the comparison (4) matches full
critical primitive germs and endpoint labels. It therefore gives
action-labelled versions of these transition maps. Generic-angle
uniqueness gives at most one surviving period label per aligned
ordered root; specialization is strict on the real-gain quotient,
as in [the aligned-specialization note](aligned_specialization_and_bianchi.md).
The ordinary cocycle identity consequently implies the labelled
cocycle identity on these selected packet layers. At ramification
the coarse-bin comparisons retain the whole critical clusters and
their actual unfolding comparisons.

This conclusion does not turn an arbitrary ordinary comparison into
a complex-cap comparison. It says that its unwanted contribution
has gain at least \(\epsilon\), and hence acts trivially on the
specified central layer. The reduced value-excision and cap
naturality in §4 are what justify this statement for different
ancestors.

The descended objects above are sheaves and finite coefficient
diagrams on the real base and its alignment loci. They are not
normalized value sheaves on \(X\times\mathbb C\). No morphism or
higher coherence between such value sheaves has been constructed
from (6). In particular this argument does not identify a real-action
band reduction of a difference-value complex with \(C_n\), or prove
that matrix transport on \(C_n\) lifts to transport of that complex.
It also does not prove finiteness of all possible period labels below
a real-action cutoff; that requires the separate bounded-history
input when it is used in a global construction.
