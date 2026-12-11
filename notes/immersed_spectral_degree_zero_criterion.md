# A degree-zero criterion for phase-separated immersed spectra

## Scope

This note isolates a conditional extension of the smooth dyadic argument
to nonnormal spectral surfaces. Its sheaf-theoretic deduction assumes
an actual ambient rank-one quantization and uses the standard isolated
contact-chord Morse calculation stated below.

It does not prove the required Floer quantization theorem. In particular,
the unresolved localization step in the KPS application remains
unresolved, and the admissibility conditions for immersed projection
must also be checked if that comparison is invoked.

## 1. Hypotheses

Let \(X\) be a smooth projective complex surface and let \(P\) be the
ordinary \(\mathbf Z_2\)-flat harmonic lattice sheaf of a semisimple
representation. Its full-period continuation is multiplication by two.
Set \(A=\mathbf Z_2\), \(k=\mathbf F_2\), and \(Q=P/2P\).

Suppose the full reduced spectral cycle has smooth normalization
\(\widetilde Y\), and that its map
\[
i:\widetilde Y\longrightarrow T^*X
\]
is a holomorphic Lagrangian immersion with only isolated transverse
double points. Its map \(f:\widetilde Y\to X\) is finite.
Assume the actual phase distinguishes the preimages of every double
point, so that its Legendrian lift \(\Lambda\) is embedded and smooth.

Assume \(SS(P)\setminus0\) is the cone on \(\Lambda\), and that
\(\mu_A P\) is the residue microline with the natural complex grading.
This is the clean lattice property; the distinct phases allow the
ordinary smooth-microsupport propagation argument at a cotangent
double point.

Finally assume an actual
\[
F\in\operatorname{Sh}_{\Lambda}(X_{\mathbf R}\times S^1;k),
\qquad \mu_kF\simeq k_{\widetilde Y}.
\]

## 2. Why the full smooth adjunction cannot simply be reused

A double point with phase difference \(\delta\in(0,1)\) creates Reeb
chords of lengths \(\delta\) and \(1-\delta\). Thus the full-period gap
used in the embedded argument fails.

It is not enough to choose a small positive \(\epsilon\): factoring
the full period through \(T_\epsilon P\) leaves a negative comparison
of length \(1-\epsilon\), which crosses the intermediate chords.
In general \(Q\) is no longer the entire right-adjoint image of the
microline.

For the square-root argument, however, an isomorphism on degree-zero
Hom groups suffices. The extra chords can be too high in degree to
affect it.

## 3. The local Morse degree

The local microlocal input is the ordinary wall-crossing calculation:
at an isolated transverse contact chord between two graded complex
Lagrangian surface sheets, the change in the Hom complex is
\[
R\operatorname{Hom}_A(k,k)[-2].
\]
This complex has cohomology in degrees \(2,3\).

The shift can be checked in graph coordinates. A local complex
symplectic change of polarization makes the two sheets graphs whose
primitive difference has a nondegenerate holomorphic critical point.
Its real part is equivalent to
\[
\operatorname{Re}(z_1^2+z_2^2)
=x_1^2-y_1^2+x_2^2-y_2^2,
\]
which has real Morse index two. The sheaf Hom wall-crossing is the
corresponding local Morse complex, tensored with the Hom complex of
the two microlocal coefficients. The complex-Lagrangian grading is
important: arbitrary shifts of individual branches would change this
degree assertion.

The passage from this local calculation to a global chord filtration
uses the Sato--Sabloff fiber sequence and positive perturbation:
[Kuo--Li, *Relative Calabi--Yau structure on microlocalization*,
Proposition 3.10 and Theorem 3.15](https://arxiv.org/html/2408.04085v1#S3.SS3).
At a crossing time \(c\), apply Theorem 3.15 to \(H\) and \(T_cP\).
The two Legendrians have a finite intersection, and their sufficiently
small nonzero translates are disjoint. The cone of the comparison
from just before \(c\) to \(c\) is therefore the sum of the local
microlocal Hom complexes at these intersections. Proposition 3.10
identifies the value at \(c\) with the value just afterward.
All supports lie in the compact manifold \(X_{\mathbf R}\times S^1\),
so the compact-support-intersection hypothesis is satisfied.
Neither cited statement requires perfect ordinary stalks.

There are only finitely many interbranch chords in a period under the
isolated-transverse-double-point assumption. Iterating the fiber
sequence gives a finite filtration whose associated terms are the
local complexes computed above. This filtration, and its degree bound,
are deductions from the cited comparison statements, not an additional
theorem asserted in that reference. No assertion is made for clean
positive-dimensional intersections or singular branches.

## 4. Only one long comparison is needed

Choose \(\epsilon>0\) smaller than every positive interbranch chord
length in one period. The actual lattice maps factor two:
\[
P\xrightarrow{a}P_\epsilon:=T_\epsilon P
\xrightarrow{b}P,\qquad ba=2.
\]
Both maps are stalkwise injective. Define
\[
K_\epsilon=\operatorname{coker}(b),\qquad Q\longrightarrow K_\epsilon.
\]
The quotient \(K_\epsilon\) is killed by two, and its microlocalization
along \(\Lambda\) is the microline.

Let \(H\) be \(F\) with its coefficients restricted to \(A\).
The short positive-gap comparison identifies
\[
R\operatorname{Hom}_A(H,P)
\simeq R\operatorname{Hom}_A(H,P_\epsilon).
\]
Taking the cones of the actual square factoring multiplication by two
therefore gives
\[
R\operatorname{Hom}_A(H,Q)
\simeq R\operatorname{Hom}_A(H,K_\epsilon).
\]

Under the period identification,
\(K_\epsilon=\operatorname{Cone}(T_{-(1-\epsilon)}P\to P)\).
Compare it with the short negative cone
\[
K_\eta=\operatorname{Cone}(T_{-\eta}P\to P)
\]
for sufficiently small \(\eta>0\). The cone of the map between the two
Hom complexes is
\[
\operatorname{Cone}\!\left(
R\operatorname{Hom}_A(H,T_{-(1-\epsilon)}P)
\to R\operatorname{Hom}_A(H,T_{-\eta}P)
\right)[1].
\]
Each crossed chord contributes a complex in \(D^{\geq2}\), by Section 3.
The displayed error consequently lies in \(D^{\geq1}\).

The small negative Sato comparison identifies the final Hom complex
with
\[
W_A=
R\operatorname{Hom}_{\mu\operatorname{Sh}_A}
(\mu_AH,\mu_AP).
\]
It is connective because both microlocal objects are degree-zero
residue local systems in the smoothly twisted local-system category.
Thus
\[
V_A:=R\operatorname{Hom}_A(H,Q)\in D^{\geq0},
\qquad H^0(V_A)\simeq H^0(W_A).
\]
The map is the actual microlocalization followed by the quotient
projection \(\mu_kQ\to k_{\widetilde Y}\), not an unspecified abstract
isomorphism.

## 5. The coefficient action is retained

Write \(U\) for coefficient restriction \(k\to A\), and let
\(R=\operatorname{RHom}_A(k,-)\) be its right adjoint.
The fact that \(Q=P\otimes_A k\) has the \(A\)-flat lift \(P\) gives
a genuine \(k\)-linear splitting
\[
RUQ\simeq Q\oplus Q[-1].
\]
For an explicit check, use \(R\simeq(k\otimes_A^L-)[-1]\), retain the
\(k\)-action from the first factor, and resolve the last \(k\) in
\(k\otimes_A^L(P\otimes_A k)\) by \([A\xrightarrow2 A]\).
The first factor kills two, so the resulting differential is zero.

The coefficient unit \(Q\to RUQ\) is the first-summand inclusion: it
is the identity on \(H^0\), and \(\operatorname{Hom}(Q,Q[-1])=0\)
because \(Q\) is ordinary.
Hence, with \(V_k=R\operatorname{Hom}_k(F,Q)\),
\[
V_A\simeq V_k\oplus V_k[-1].
\]
Connectivity of \(V_A\) implies connectivity of \(V_k\), and
\(H^0(V_k)\simeq H^0(V_A)\).
On degree-zero microlocal local systems, restriction of coefficients
also identifies the degree-zero Hom groups.
Therefore the identity of the microline is induced by an actual
\(k\)-linear map \(F\to Q\).

## 6. The conditional algebraic conclusion

Along the smooth \(\Lambda\simeq\widetilde Y\), the coefficient
Postnikov triangle is the same as in the embedded case:
\[
k_{\widetilde Y}[1]\longrightarrow\mu_kQ
\longrightarrow k_{\widetilde Y}
\xrightarrow{\alpha}k_{\widetilde Y}[2],
\qquad
\alpha=c_1(\omega_{\widetilde Y/X})\bmod2.
\]
The preceding degree-zero lifting splits its middle projection.
Thus \(\alpha=0\), and \(\omega_{\widetilde Y/X}\) has a square root \(L\).

An immersion, not an embedding, suffices for the tangent identity:
\[
[T\widetilde Y]+[T^*\widetilde Y]
=f^*([TX]+[T^*X]).
\]
Finite flatness and GRR then imply
\[
\operatorname{ch}(f_*L)=r.
\]
Each connected component of the normalization gives a stable Higgs
bundle, provided it maps generically one-to-one to its distinct reduced
spectral component. Their direct sum is polystable with vanishing
rational Chern classes and the original spectral cycle.

Thus the degree calculation gives a conditional route through
phase-separated transverse double points. It is not a treatment of
normal singularities: there the normalization is itself singular,
and a resolution is not a Lagrangian immersion.
