# Mixed-characteristic diagram lifts and the arithmetic carry obstruction

Date: 2026-09-05.

This note gives a pointwise, all-prime sufficient criterion for lifting
a clean finite sheaf diagram with arbitrary prescribed microranks,
provided each microstalk test is concentrated in one degree. It also identifies why the
existence of actual \(p\)-adic norm lattices does not by itself meet
that criterion. It does not prove the criterion for arbitrary harmonic
building maps, nor construct the required global complex quantization.

## 1. Flat diagram lifts preserve pure microlocal tests automatically

Fix a finite face poset \(P\), together with integral perfect test
objects \(Q_a\) as in
[the finite microsupport-test theorem](finite_microsupport_tests_for_fixed_triangulation.md).
The poset, tests, and any descent conditions encoded in the diagram
are fixed throughout. Let \(\mathcal O\) be a complete
mixed-characteristic DVR, with uniformizer \(\pi\), finite residue
field \(k\), and fraction field \(K\). Write
\(A_{\mathcal O}=\mathcal O[P]\) for the incidence algebra.

Let \(F\) be an ordinary finite-dimensional \(k[P]\)-diagram.
Assume the relevant test indexed by \(a\) is
\(k^{m_a}[-d_a]\), for prescribed integers \(m_a\geq0\)
and degrees \(d_a\). Thus every test is concentrated in one degree,
with acyclic tests included by taking \(m_a=0\). These tests may
include both the exclusions needed for clean microsupport and
microstalks of any prescribed ranks. Rank one is a particular case.

**Proposition.** If \(F\) has a diagram lift \(M\) over
\(\mathcal O\) whose module at every vertex is finite free, then
the generic diagram \(M_K\) has test results
\(K^{m_a}[-d_a]\). In particular, if the chosen
tests characterize the desired clean support and microranks, the
generic diagram is clean with those microranks.

**Proof.** For each test,
\[
 C_a=R\operatorname{Hom}_{A_{\mathcal O}}
       (Q_a\otimes\mathcal O,M)
\]
is perfect over \(\mathcal O\): a projective representative of
\(Q_a\) evaluates in finite sums and summands of the vertex modules
of \(M\). It commutes with derived reduction, so its special fiber
is the corresponding test of \(F\).

A bounded finite free complex over a local ring can be simplified by
canceling every unit matrix entry in its differentials. Its remaining
minimal complex has all differential entries in the maximal ideal.
After reduction, its differentials are therefore zero. If its reduced
cohomology is \(k^{m_a}\) in degree \(d_a\) and zero elsewhere,
the minimal complex has precisely \(m_a\) copies of
\(\mathcal O\) in degree \(d_a\) and no other terms. Hence
\[
 C_a\simeq\mathcal O^{m_a}[-d_a],
\]
including the zero complex when \(m_a=0\). Tensoring with
\(K\) proves the assertion.

Only finitely many matrix entries occur in the generic diagram and
its tests. They lie in a finitely generated characteristic-zero
subfield of \(K\), which embeds in \(\mathbf C\). Scalar
extension along such an embedding supplies a complex diagram with
the same test results. No continuous field embedding is required.
\(\square\)

Thus **no separate torsion-freeness assumption on the microstalk
cohomology is needed** once the whole vertexwise flat lift exists.
The single-degree hypothesis is material: the perfect complex
\([\mathcal O\xrightarrow{\pi}\mathcal O]\) has two nonzero
special-fiber cohomology groups and an acyclic generic fiber.

## 2. A computable sufficient condition for a flat lift

**Proposition.** If
\[
 \operatorname{Ext}^2_{k[P]}(F,F)=0,
 \tag{1}
\]
then \(F\) has a vertexwise finite-free diagram lift to
\(\mathcal O\). Therefore the conclusion of Section 1 holds at
this prime, without an exceptional-prime exclusion.

One may apply the flat-module obstruction theorem
[Stacks, Lemma 91.12.1, tag 08VW](https://stacks.math.columbia.edu/tag/08VW)
on the finite Alexandrov space associated to \(P\), with the
constant sheaves of rings \(\mathcal O/\pi^{n+1}\to
\mathcal O/\pi^n\). The following explicit description also
shows precisely what must vanish.

Choose bases for the vertex spaces. Write \(\rho_{ij}\) for
the transition map whenever \(i<j\). The standard poset bar
resolution computes self-Ext by the finite complex
\[
 C^q(F,F)=\prod_{i_0<\cdots<i_q}
          \operatorname{Hom}_k(F_{i_0},F_{i_q}).
\]
On a one-cochain \(b\), its differential is
\[
 (\delta b)_{ijk}
 =\rho_{jk}b_{ij}-b_{ik}+b_{jk}\rho_{ij}.
 \tag{2}
\]
Suppose a free diagram lift has been constructed modulo \(\pi^n\).
Lift all its matrices arbitrarily modulo \(\pi^{n+1}\). The
composition defects define a two-cochain
\[
 o_{ijk}=\frac{
   \widetilde\rho_{jk}\widetilde\rho_{ij}
                  -\widetilde\rho_{ik}}{\pi^n}
       \pmod\pi.
 \tag{3}
\]
Associativity implies \(\delta o=0\). Changing the matrix lifts
by \(\pi^n b_{ij}\) changes \(o\) by \(\delta b\).
Thus its self-Ext class is the obstruction at that stage. Assumption
(1) kills every stage. Compatible choices of bases and completeness
give transition matrices over \(\mathcal O\) satisfying all
composition identities, on free modules of the original vertex
ranks. This proves the proposition.

Vanishing of self-Ext is sufficient, not necessary. More generally
one can compute the actual classes (3) and show they vanish
successively. This distinguishes the mixed-characteristic question
from an equicharacteristic deformation over \(k[[t]]\): the latter
does not test the integral composition defects in (3).

## 3. A geometric case where a flat lift is explicit

Suppose the arithmetic residue diagram is a subsheaf of one constant
\(k^r\), and there is a single basis of \(k^r\) in which every
vertex subspace is a coordinate subspace and every map is its evident
inclusion. Lift the same coordinate subspaces and inclusions over
\(\mathcal O\). All composition identities hold integrally, and
the vertex ranks are unchanged. Section 1 applies.

For a norm-filtration diagram, a sufficient geometric hypothesis is
that all the norms involved in this finite model are split in one
common apartment, with the one-period quotient and its identifications
taken in that same basis. The result is local to that simultaneous
splitting. Separate apartment choices at separate points do not
supply a common coordinate lift of the full diagram.

This gives a directly verifiable all-prime criterion. It does not
assert that a singular harmonic image lies in one apartment.

## 4. Actual mixed-characteristic lattices are not a flat residue-diagram lift

Let \(L=\mathbf Z_2^3\), with reduction
\(q:L\to\mathbf F_2^3\). For every residue subspace \(W\), set
\[
 L_W=q^{-1}(W).
\]
These are genuine \(2\)-adic lattices, with
\(2L\subset L_W\subset L\). They satisfy all the expected
inclusions and the exact identities
\[
 L_W\cap L_{W'}=L_{W\cap W'},\qquad
 L_W+L_{W'}=L_{W+W'}.
\]
In particular, the seven points and seven lines of the Fano plane
are realized by an actual finite family of lattices adjacent to one
vertex of the Bruhat--Tits building. Each point-to-line incidence has
a one-dimensional residue quotient.

This does not lift the residue subspace diagram in the sense of
Section 1. Every \(L_W\) has rank three over \(\mathbf Z_2\),
while the residue diagram has vertex ranks one, two, or three.
The quotient \(L_W/2L=W\) is killed by two; it is not a flat
\(\mathbf Z_2\)-module deforming that vertex space. After
inverting two all the lattices become the same \(\mathbf Q_2^3\).
Replacing the quotients by these lattices therefore loses exactly the
rank and incidence conditions that the finite microstalk model uses.

There is an explicit first-order obstruction. Use the seven primitive
columns
\[
 v_1=e_1,\ v_2=e_2,\ v_3=e_3,\quad
 v_4=e_1+e_2,\ v_5=e_1+e_3,\ v_6=e_2+e_3,\quad
 v_7=e_1+e_2+e_3.
\]
Here the diagram's poset has seven point vertices, seven plane
vertices, and one common ambient vertex. It includes every
point--plane--ambient chain and its transitive point--ambient arrow.
These composition relations are essential: the bare bipartite
point--plane incidence quiver has no relations and lifts freely.

The Fano line triples are
\(124,135,167,236,257,347,456\). The first six incidence
planes lift as honest rank-two direct summands containing their three
columns. For the last plane, choose the direct summand spanned by
\(v_4,v_5\). Its incidence map from point six lifts the residue
coordinates \((1,1)\), but
\[
 v_4+v_5-v_6=2e_1.
 \tag{4}
\]
Thus a triangle in the lifted point--line--ambient diagram has
nonzero divided composition defect \(e_1\) in (3).

This defect cannot be removed by changing the lifts. If a lift of the
whole diagram with vertex ranks \(1,2,3\) existed over
\(\mathbf Z/4\), every inclusion would remain a split injection,
since its reduction has full rank. Normalize points one, two, and
three to the coordinate lines, then normalize point seven to
\((1,1,1)\). The six first incidences force points four, five,
and six to be \((1,1,0),(1,0,1),(0,1,1)\), up to units. The
remaining incidence would force
\[
 \det(v_4,v_5,v_6)=-2=0\quad\text{in }\mathbf Z/4,
\]
which is false. This is the same elementary normalization used in
[the finite-flag obstruction](finite_flag_pattern_characteristic_obstruction.tex),
now applied over the first mixed-characteristic infinitesimal
thickening. Hence (4) represents a nonzero obstruction class, not
merely an unfortunate choice of integral representatives.

Ramification can delay, but cannot remove, this obstruction: if
\(2=u\pi^e\), the same argument fails at
\(\mathcal O/\pi^{e+1}\). The actual lattice family exists
nevertheless. Therefore an actual mixed-characteristic realization
of the norm lattices does not force the fixed-rank residue diagram's
moduli point to be horizontal.

The earlier flag note realizes the pattern within an actual rational,
unbounded, Zariski-dense surface-group representation. Neither that
note nor this one proves that the pattern occurs in the clean local
diagram of its harmonic spectral map. This is consequently **not** a
counterexample to arithmetic spectral transfer. It isolates the
additional statement that such a transfer would have to prove.

## 5. What the criterion does and does not transfer

A mixed-characteristic diagram lift supplies some characteristic-zero
clean object with the prescribed microranks and degrees in the
**same verified finite model**. In the rank-one case, its
microline has \(\mathcal O^\times\)-valued monodromy reducing to
the given residue monodromy. This need not be the finite-order
Teichmüller lift: factors in \(1+\pi\mathcal O\) may occur.
After passage to \(\mathbf C\), it need not equal a previously
chosen multiplicative character of \(k^\times\).

Holding a specified microline lift, half-form trivialization, or
boundary object fixed is a **relative** deformation problem. Ordinary
\(\operatorname{Ext}^2(F,F)=0\) is not asserted to settle those
extra constraints. They must be incorporated into the actual diagram
and its deformation complex. Likewise, a local diagram lift does not
provide unspecified global descent data.

The new precise arithmetic target is therefore to produce a
vertexwise flat lift of the actual clean diagram, or to annihilate its
mixed-characteristic obstruction classes (3), compatibly with the
required descent and normalization. The p-adic lattice realization
alone does not do this. Harmonicity or another property special to the
spectral construction would have to supply the missing strictness or
obstruction vanishing.

Even a successful diagram lift remains distinct from the subsequent
complex microlocal Riemann--Hilbert, untwisting, and integral-lattice
steps in the global realization criterion. No general theorem
establishing these additional arithmetic hypotheses has been proved
here.
