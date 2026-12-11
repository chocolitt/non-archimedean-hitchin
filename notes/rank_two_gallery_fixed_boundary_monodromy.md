# Rank-two galleries with prescribed boundary monodromy

5 September 2026.

This note proves a fixed-monodromy refinement of the rank-two part of
[the Puiseux residue lifting theorem](puiseux_full_twist_actual_norm_residue_lifts.md).
The monodromy convention is specified by literal subspace-to-quotient
maps. It is called **raw quotient monodromy** below. Identifying this
convention with an integrally spin-normalized complex microlocal
coefficient is a separate comparison, especially in characteristic two.

## 1. The cyclic line diagram and its transport

Let \(A\) be a commutative local ring, put \(V=A^2\), and consider a
cyclic sequence of free rank-one direct summands
\[
 L_0,L_1,\ldots,L_{m-1},L_m=L_0,
 \qquad V=L_i\oplus L_{i+1}.
 \tag{1}
\]
For a field, this just says that adjacent lines are distinct. The
indices are read modulo \(m\). Such a sequence is a closed rank-two
gallery of the word \(\sigma_1^m\).

In the sector numbered \(i\), the two associated-graded lines are

\[
                         L_i,\qquad V/L_i.
\]

At the crossing between sectors \(i\) and \(i+1\), follow the two
strands using precisely the isomorphisms

\[
 L_i\longrightarrow V/L_{i+1},\qquad
 V/L_i\longrightarrow L_{i+1}.
 \tag{2}
\]

The first is inclusion followed by projection. The second is the
inverse of the inclusion-projection isomorphism

\[
                       L_{i+1}\longrightarrow V/L_i.
\]

These are the associated-graded continuation maps of the actual
injective sheaf diagram at a transverse height crossing. No extra
sign is inserted in (2). The sheaf description by injective stalk
maps and an exact crossing square is the one in
[Shende--Treumann--Zaslow, Proposition 6.2 and Corollary 6.5](https://arxiv.org/pdf/1402.0490).
More precisely, their Definition 5.1 assigns cones to arcs and uses
the maps of cones induced by the crossing square. For the square
with stalks \(0,L_i,L_{i+1},V\), one such map is exactly
\(L_i\longrightarrow V/L_{i+1}\); following the other strand gives
the other map in (2). Thus this citation fixes the quotient-map
sign, rather than just the dimensions of the microstalks. Section 6
of that paper assumes field coefficients. The same calculation for
the free complementary summands in (1) is an elementary cone
calculation over \(A\), which is the ring-valued assertion used here.
All subsequent formulas can also be read purely as calculations of
the explicitly defined diagram (1)--(2).

Choose generators \(v_i\in L_i\), with \(v_m=v_0\), and a volume
form on \(V\). Put

\[
                       D_i=\det(v_i,v_{i+1})\in A^\times.
 \tag{3}
\]

Use \(v_i\) to trivialize \(L_i\), and use

\[
                [w]\longmapsto\det(v_i,w)
\]

to trivialize \(V/L_i\). In these coordinates the two maps in (2)
have factors

\[
                              -D_i,\qquad D_i^{-1}.
 \tag{4}
\]

Changing the generators or the volume form changes intermediate
coordinates, but not the resulting loop monodromies.

## 2. The exact boundary formula

If \(m=2\ell\) is even, each strand closes after one base turn.
The strand starting in \(L_0\) has monodromy

\[
 T=(-1)^\ell\frac{D_0D_2\cdots D_{m-2}}
                         {D_1D_3\cdots D_{m-1}},
 \tag{5}
\]

and the other has monodromy \(T^{-1}\). In particular, the exact
constraint on the two boundary units is that their product be one.

If \(m\) is odd, the strands are interchanged after one base turn.
There is one boundary component, traversed by following a strand
for two base turns, and its monodromy is

\[
                                  T=-1.
 \tag{6}
\]

Indeed, (5) follows by alternating the two factors in (4). For odd
\(m\), over two base turns every crossing contributes both factors,
so their product is \((-1)^m=-1\). This proves (6) over every
commutative ring, not just over a field.

The minus sign in (6) is familiar in rank-two abelianization:
[Hollands--Neitzke, Section 4.2, equations (4.5)--(4.6)](https://arxiv.org/pdf/1312.2979)
obtains the same ramification holonomy for the almost-flat spectral
line. This agreement is a check on the raw convention; it does not
identify it with every possible spin normalization.

## 3. A prescribed-unit lifting lemma

Let \(k\) be a field, let \(A\twoheadrightarrow k\) be a local ring
with residue field \(k\), and fix a field-valued gallery (1).
Its lift must recover each original line occurrence after reduction;
it is not enough to recover the ranks or only the braid word.

**Lemma.** Suppose \(m\) is even. Let \(T_0\in k^\times\) be (5).

1. If the gallery does not alternate between just two lines, then
   every unit \(t\in A^\times\) reducing to \(T_0\) is the raw
   monodromy of a lift of the prescribed gallery.
2. If the gallery alternates between two lines, then \(T_0=1\),
   and it has a lift with raw monodromy exactly \(1\).

If \(m\) is odd, every gallery has a lift, and every lifted gallery
has the raw boundary monodromy \(-1\).

**Proof in the nonalternating even case.** There is an index \(i\)
with

\[
                            L_{i-1}\ne L_{i+1}.
 \tag{7}
\]

Otherwise \(L_{i+2}=L_i\) for every \(i\), which is precisely
alternation between two lines. Lift all lines other than this
occurrence \(L_i\) arbitrarily to \(A^2\), and choose an affine
coordinate \(s\) on a neighborhood of \(L_i\) in \(\mathbf P^1\).
The two neighbors remain complementary by (7). All adjacent
complement conditions remain true in this residue neighborhood.

As a function of \(s\), formula (5) is a unit independent of \(s\)
times either

\[
 \frac{\det(v_{i-1},v_i(s))}{\det(v_i(s),v_{i+1})}
 \quad\text{or its inverse}.
 \tag{8}
\]

Because the two neighbors are complementary, (8) is a fractional
linear coordinate with invertible determinant. Solving \(T(s)=t\)
is therefore one linear equation with a unit coefficient in the
chosen residue neighborhood. It has a unique solution reducing to
the prescribed value of \(s\). No completeness, division by two,
or characteristic assumption is used.

Equivalently, over \(k\), the logarithmic derivative in the \(L_i\)
direction vanishes exactly when its two neighbors agree. Indeed,
put \(v_i=(1,0)\), write \(v_{i-1}=(a,b)\),
\(v_{i+1}=(c,d)\), with \(b,d\ne0\), and vary \(v_i\) in direction
\((0,1)\). Up to the harmless sign \((-1)^{i-1}\), the derivative is

\[
                       -a/b+c/d.
\]

It is nonzero exactly when (7) holds, in every characteristic.

In the alternating case, lift the two lines once, as complementary
summands, and repeat them at their original occurrences. Each two
successive crossings then has monodromy one, proving the claim.

For odd \(m\), lift the finitely many line occurrences arbitrarily,
using one lift for \(L_0=L_m\). All adjacent pairs remain
complementary because this holds after reduction. Formula (6)
then applies. \(\square\)

For \(m=2\), every gallery is alternating, so its raw boundary
monodromies are necessarily \(1,1\).

## 4. Teichmüller targets and the characteristic-two sign

Take \(k\) finite and \(A=W(k)\). Write \([a]\in A^\times\) for the
Teichmüller lift of \(a\in k^\times\).

For even \(m\), the prescribed gallery lifts with the two raw
monodromies

\[
                                [T_0],\quad[T_0]^{-1}
 \tag{9}
\]

in every characteristic. The only exceptional case in the lemma is
alternation, and then \([T_0]=[1]=1\), exactly the available lift.

For odd \(m\), Teichmüller lifting of the **raw** monodromy is
compatible with (6) when \(\operatorname{char}k\ne2\), because

\[
                                  [-1]=-1.
\]

When \(\operatorname{char}k=2\), its Teichmüller lift is instead
\([1]=1\), whereas every characteristic-zero diagram (1)--(2) has
raw monodromy \(-1\). Thus raw Teichmüller monodromy cannot be
preserved for an odd-crossing gallery in characteristic two.

**This is not a counterexample for a fixed integrally normalized
microlocal coefficient.** Suppose a chosen integral comparison says
that the normalized monodromy is

\[
                              \rho=\bar\epsilon\,T_0,
          \qquad \epsilon\in\{1,-1\},
 \tag{10}
\]

on a given component. Prescribing the Teichmüller lift of \(\rho\)
requires the raw target

\[
                                t=\epsilon^{-1}[\rho],
 \tag{11}
\]

not \([T_0]\). For the odd case, (11) must equal \(-1\); in
characteristic two this happens for \(\epsilon=-1\), and fails for
\(\epsilon=1\). For even \(m\), the two raw targets must multiply
to one, and at an alternating residual gallery the explicit lift
above supplies the target \(1\) on each component. The geometric
comparison determining these signs has to be made before applying
this lemma to a prescribed normalized line.

Already the Airy model \(H_\pm=\pm(2/3)z^{3/2}\) warns against
silently identifying the two conventions. Its raw braid is
\(\sigma_1^3\), so (6) gives \(-1\), while its complex spectral
curve \(\xi^2=z\) is smooth through the branch point. The raw
ramification sign alone therefore does not establish a failure of
normalized clean microlocal extension.

## 5. A real limitation for arbitrary prescribed units

Part 2 of the lemma deliberately promises the unit \(1\), rather
than every lift of \(T_0=1\). Consider the four-crossing gallery
near an alternating one and use

\[
 v_0=(1,0),\quad v_1=(0,1),\quad
 v_2=(1,a),\quad v_3=(b,1).
\]

Formula (5) becomes

\[
                                  T=1-ab.
 \tag{12}
\]

Any lift of the alternating residual point over a DVR has
\(a,b\in(\pi)\), after a change of basis taking the first two
lifted lines to the coordinate axes. Consequently its monodromy
is \(1\pmod{\pi^2}\). A target \(1+\pi u\), with \(u\) a unit,
cannot occur. This is a first-order obstruction for a *specified
unit target at that residual diagram*. It does not obstruct the
Teichmüller target \(1\), and it does not assert the nonexistence of
a characteristic-zero object with the same boundary monodromy but
a different reduction or over a ramified coefficient ring.

## 6. Passage back to the actual rank-two norm residue

For an actual two-packet, multiplicity-one Puiseux norm residue
satisfying the hypotheses of
[the Puiseux theorem](puiseux_full_twist_actual_norm_residue_lifts.md),
the resolved wall braid is \(\sigma_1^m\). Since two primitive
branches have monodromy in \(\mathfrak S_2\), \(m\) is even in the
unramified two-branch case and odd in the ramified case. Finite
covectors give \(m\ge2\), with \(m\ge3\) when it is odd.

Apply the lemma to its actual cyclic line occurrences. Use the
resulting lifted lines with the unchanged actual height functions
and all the central attachment data, as in that theorem. The
result is a stalkwise free \(W(k)\)-sheaf whose derived reduction
is the prescribed ordinary residue and whose raw boundary
monodromy is the chosen one above. The finite perfect Morse tests
and derived Nakayama argument preserve its clean microsupport and
generic microrank.

This gives a local prescribed-*raw*-monodromy theorem. A prescribed
integrally normalized microline is covered exactly when its raw
targets (11) meet the conditions just stated. No global overlap
compatibility or real-to-holomorphic comparison is asserted.

## 7. A higher-rank observation, with the remaining step stated

Let \(F_0,\ldots,F_m=F_0\) be a full-flag gallery over \(k\) which
contains opposite flags \(E,H\). Their intersections split

\[
                   V=\bigoplus_{j=1}^r D_j,
         \qquad D_j=E_j\cap H_{r+1-j},\quad\dim D_j=1.
\]

Every endomorphism preserving every flag preserves \(E,H\), hence
acts diagonally in this decomposition. Its algebra \(\mathcal A\)
is consequently a unital subalgebra of \(k^r\), and has the form

\[
                                 \mathcal A\simeq k^c.
 \tag{13}
\]

For completeness, a finite-dimensional subalgebra of \(k^r\) is
reduced and is a product of finite field extensions of \(k\).
Each factor admits a coordinate projection into \(k\), so that
factor is \(k\) itself. Thus its primitive idempotents give an
actual direct-sum decomposition preserving all original flags.
Each summand has scalar common flag-preserving endomorphisms.

The same conclusion holds if an opposite segment is obtained by
positive braid rewrites: their constructions by sums and
intersections identify the common endomorphism algebras of the
two galleries, including the inverse rewrites. The full-twist
Puiseux theorem supplies such a segment.

The remaining differential step is now proved directly in
[closed_gallery_prescribed_monodromy_witt_lifts.md](closed_gallery_prescribed_monodromy_witt_lifts.md).
Its decorated-flag model identifies the dual obstruction space
with these common endomorphisms in every characteristic. The exact
determinant/sign equations kill the obstruction on each Schur
summand, yielding a lift of the prescribed original gallery with
any compatible raw boundary units. No identification with a
multiplicative-preprojective category is required.
