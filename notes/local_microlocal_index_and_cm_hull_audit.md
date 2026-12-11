# The local index conjecture: what the standard index class forgets

6 September 2026. Bounded audit of the following proposed implication.

Fix an isolated reduced integral Lagrangian surface germ
\(i:(Y,y)\hookrightarrow T^*(X,x)\), finite over a smooth surface germ.
Suppose there is a clean complex rank-one microlocal extension.
After the required complex enhancement and half-form normalization,
let \(L\) be its holomorphic spectral symbol line on
\(U=Y\setminus\{y\}\). The proposed conclusion is
\[
                 M=j_*L\text{ is coherent and CM},
                 \qquad d_y(M;i)=0,
                 \qquad j:U\hookrightarrow Y.
\tag{1}
\]

No counterexample to (1) is established here. The audit also does not
prove its numerical conclusion. It identifies the coherent statement
that follows, and why the cited index and duality statements do not
yet yield the remaining equality.

## 1. The coherent CM hull exists once a coherent symbol exists

Assume first that the full complex object has produced an actual
regular microdifferential extension and a coherent good lattice \(Q\),
with
\[
               G=Q/\hbar Q
\]
torsion-free of rank one over the reduced ring of \(Y\).
This is the canonical-symbol conclusion reviewed in
[the regular-lattice audit](regular_holonomic_cm_lattice_audit.md);
its primary input is
[Neto--Silva, Theorems 2.3 and 2.7](https://msp.org/pjm/2002/207-2/pjm-v207-n2-p11-p.pdf).
These theorems give torsion-freeness, not CM.

Let \(\nu:\widetilde Y\to Y\) be the finite normalization. Form the
reflexive hull of the torsion-free pullback of \(G\) on the normal
surface \(\widetilde Y\), and push it forward. The result \(M\) is
coherent, CM of dimension two, and agrees with \(L\) on \(U\).
Finite pushforward preserves this depth-two property. Moreover
\[
                 0\longrightarrow G\longrightarrow M
                    \longrightarrow T_y\longrightarrow0,
\tag{2}
\]
where \(T_y\) has finite length. The injection follows from
torsion-freeness and the identification on the dense smooth locus.

The CM extension of this particular line is unique: local cohomology
in degrees zero and one vanishes for a CM module of dimension two,
so restriction and pushforward across the isolated point recover the
module. Thus \(M=j_*L\).

This argument uses the coherent extension \(G\). It does not assert
that every analytic line bundle on a punctured neighborhood admits
a coherent extension.

For the finite projection to the smooth surface, \(\pi_*M\) is locally
free. This makes \(M\) an ordinary spectral module for a local Higgs
bundle. It does not supply a quantization of \(M\) or an index
vanishing statement.

## 2. Finite-colength modifications have a fixed sign

The defect convention in
[the local Riemann--Roch note](finite_order_spectral_local_defects.tex)
has the following additivity. If \(G\subset M\) and the quotient is
supported at \(y\), then the corresponding coherent correction obeys
\[
                 d_y(G;i)=d_y(M;i)+\operatorname{length}(M/G).
\tag{3}
\]
Indeed \(\chi(G)=\chi(M)-\operatorname{length}(M/G)\), whereas
the degree and smooth spectral line are unchanged. Equivalently,
in a resolution formula using a line whose pushforward lies in
both modules, the discrepancy term for \(G\) is smaller by this
length and enters the definition of \(d_y\) with a minus sign.

Consequently a positive defect cannot be removed by replacing \(M\)
with a finite-colength submodule. Such a replacement is generally
not CM anyway. Among CM extensions preserving \(L\), there is no
choice at all.

Also, CM alone does not imply zero defect. For the normal twisted
cubic the three character modules are CM, while their defects are
\(0,0,1/3\). The module with defect \(1/3\) does not admit the
corresponding clean extension, so it is not a counterexample to
(1).

## 3. The local supported index target loses a point correction

The microlocal Riemann--Roch formula of
[Bressler--Nest--Tsygan I, formula 1.2.2 and main theorem](https://arxiv.org/pdf/math/9904121)
identifies the microlocal Euler class with the specified
middle-degree component of the supported Chern character of the
symbol times the Todd class.
[Kashiwara--Schapira, Theorem 7.3.5 and Remark 7.3.6](https://arxiv.org/pdf/1003.3304)
identify the Euler class of a holonomic DQ module with its
Lagrangian cycle; the computation is determined at generic smooth
points. Neither statement supplies (1).

There is a concrete topological reason why forgetting a relative
normalization is consequential. Let \(V\) be a sufficiently small
open ambient ball, of real dimension eight. The representative
of \(Y\) is closed in \(V\), connected and noncompact. Duality gives
\[
       H^8_Y(V;\mathbf C)
                  \simeq H^{\rm BM}_0(Y;\mathbf C)=0,
\tag{4}
\]
where \({\rm BM}\) denotes Borel--Moore homology. In contrast
\[
                        H^8_{\{y\}}(V;\mathbf C)\simeq\mathbf C.
\]
The map from the latter group to the group in (4) is zero.
In particular the point class of a finite-length coherent quotient
vanishes after this change of support.

Thus a Chern-character identity with supports enlarged to all of
\(Y\) does not recover the integer in (3). The periodic-cyclic
refinement of the index theorem does not remove this specific
loss merely by retaining more cohomological degrees: the point
class still maps to zero in the enlarged-support group.

This is a limitation of this deduction, not a claim that no refined
local index theorem can exist. A proof of (1) would need to retain
the relative data on \(U\) which normalizes the vertex correction,
and compare it with the CM hull \(M\), not silently replace the
canonical symbol \(G\) by \(M\). If a proposed identity first
computes the correction of \(G\), the length in (3) must still be
accounted for.

## 4. Why Laurent duality does not force the canonical symbol to be CM

The tempting argument is that a first nonzero higher cohomology
module in the integral dual of \(Q\) would be supported at the
vertex and would contradict the Bernstein dimension bound.
This does not work when that cohomology is \(\hbar\)-torsion.

For example, the one-dimensional module on which
\[
                    a=b=c=d=\hbar=0
\]
satisfies every relation of the parameter-dependent Weyl algebra.
It is supported at the vertex. It disappears upon inverting
\(\hbar\). The Laurent Weyl dimension bound therefore cannot rule
out such an integral torsion layer.

The derived-reduction identity in
[Kashiwara--Schapira, Proposition 2.3.8](https://arxiv.org/pdf/1003.3304)
compares the integral dual with the coherent dual of \(G\).
Their holonomic Laurent-duality result only controls that dual
after inverting \(\hbar\). It does not exclude the torsion just
described. This example refutes the proposed dimension-bound
argument, not the conjecture or the existence of CM canonical
symbols in a particular case.

There is a second restriction on repairs. For a fixed Laurent
quantization, two good lattices having torsion-free rank-one
symbols on the same integral support coincide locally up to a
power of \(\hbar\); the proof is in the regular-lattice audit.
Accordingly one cannot simply take the coherent CM hull in (2)
and claim it is another lattice of the same quantization.

## 5. Exact remaining implication

Once the coherent regular quantization exists, the CM module in
(1) is well-defined and unique. The assertion left to prove is
the numerical equality
\[
                         d_y(j_*L;i)=0.
\]
It is stronger than the Euler-cycle identity and different from
CM of the canonical symbol. The presently cited general results
do not establish it.

Starting instead with a real complex-coefficient microsheaf also
requires the correctly normalized complex enhancement; starting
with a finite-field object additionally requires actual coefficient
transfer. Neither of these constructions is a consequence of
choosing a multiplicative character on its smooth line.
