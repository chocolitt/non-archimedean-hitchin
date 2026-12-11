# Audit of the remaining local spectral-defect proof

September 4, 2026.

## Verdict and precise scope

The geometric classification was audited separately in
[`normal_lagrangian_classification_correctness_audit.md`](normal_lagrangian_classification_correctness_audit.md).
This audit checks the rest of the proof: construction of the singular
arithmetic microsheaf, its cubic disk relation, the categorical comparison,
normalization, and the local Riemann--Roch calculation.

No further false numerical claim or counterexample was found. One analytic
step in the written disk argument needed a substantive expansion: ordinary
regularity at a clean chord does not alone justify passage to a
nondegenerate perturbation. The fixed-weight argument at the minimum,
including the sign of its small asymptotic eigenvalues, supplies the missing
justification. The comparison over finite fields also needs its oriented
chain construction and unit diagonal coefficients to be stated explicitly;
it should not be described as merely applying a theorem written with complex
coefficients and then changing fields.

With these additions, this audit finds no remaining gap in the following
local assertion. Assume that the actual pluriharmonic norm map of a local
system over a discretely valued locally compact field has an embedded
normal reduced spectral **surface**, with generic microstalk rank one.
Let `k` be its finite residue field, of characteristic `p>3`. Use the
ordinary integral spin normalization of its coefficient microline on a
punctured singular germ `U`. Write its monodromy as

\[
 \rho:\pi_1(U)\longrightarrow k^\times.
\]

For a multiplicative character `chi:k^* -> C^*`, the coherent module
under discussion is

\[
 M_\chi=j_*\left(S\otimes_{\mathcal O_U}
           (L_\chi\otimes_{\mathbf C}\mathcal O_U)\right),
 \qquad S^2=\omega_U.
\]

Then `pi1(U)=mu3`, and `T=rho(gamma)` has order three. Consequently

\[
 d_y(M_\chi)=
 \begin{cases}
 0,&\chi(T)\ne1,\\
 1/3,&\chi(T)=1.
 \end{cases}
\]

In particular, a faithful character gives zero. The coherent half-form
factor is essential; the assertion is not about the reflexive extension
of the coefficient line alone. Nothing here replaces a finite-field
sheaf by a complex sheaf through extension of scalars.

## 1. The arithmetic object really includes the singular point

The Gromov--Schoen input was checked against its original statement.
Theorem 6.3(ii), together with Lemma 6.2, gives containment of the entire
nearby image in a local product consisting of its derivative flat and a
residual factor. The residual map has order greater than one; their
Lipschitz estimate makes its Lipschitz constant tend to zero on shrinking
balls. These are stronger assertions than existence of a tangent map.
See [Gromov--Schoen, pp.221--224 and Theorem 2.4](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/785.pdf).

For a `GL_r` norm building, opposite flags in a residue space give the
weight blocks. In a sufficiently small building neighborhood, fixed
compatible lattice lifts split the actual norms, not just their associated
graded spaces. At a nonvertex one works in each piece of the periodic
lattice chain and chooses the radius below half the smallest jump gap.

The phase of an irreducible normal spectral germ is unique modulo one:
its derivative is the real part of the tautological form, and after
subtracting a holomorphic primitive it is locally constant on the
connected etale part. Covector and phase together isolate exactly the
chosen spectral block, even when the original projection degree exceeds
three.

The ordinary lattice quotient

\[
 F=\mathcal P/L_+\subset (L_-/L_+)_B
\]

is a sheaf of finite-dimensional `k`-spaces. It is not a derived reduction
modulo a uniformizer. A finite resolution indexed by subspaces of
`L_-/L_+` reduces the microsupport estimate to strict subgraphs of
Lipschitz functions. The sign is the positive height covector:

\[
 \operatorname{SS}(F)\subset
 \{\tau\ge0,\ |\xi|\le L\tau\}.
\]

Applying this after subtracting the flat height and shrinking forces the
singular covector to be the actual limiting spectral covector. No extra
directions are left over at the vertex. Dense rank-one microstalks and
closedness give equality with the full spectral lift. Finite stalks and
subanalytic isotropic microsupport then give constructibility.

The detailed audit is
[`audit_arithmetic_microsheaf_2026_09_04.md`](audit_arithmetic_microsheaf_2026_09_04.md).
Its output is initially a germ; the next section checks the additional
globalization needed for the link calculation.

## 2. A germ can be used in the full conical category

The needed statement is Liouville equivariance for objects with singular
conic microsupport, not merely local constancy along the smooth locus.
[Nadler--Shende, Remark 9.23](https://arxiv.org/pdf/2007.10154v4)
provides it: quantization of the flow has zero time-covector on this
support, hence gives a locally constant family in the flow parameter.

Apply that local argument on finite flow intervals and glue the transported
objects on increasing dilated balls. The original ball containing the
vertex is retained throughout. There is no extension across a deleted
vertex and no extension by zero across a sphere. The gluing identifies
microstalk transport on the different links, so it introduces no new
character.

The resulting relative core for the stopped pair `(C^4,Lambda)` is exactly
the full cubic cone. The GPS theorem applies to this real analytic
Weinstein pair with its constant stable polarization. Its linking disk
maps to a compact microstalk corepresentative `D_x`. The arithmetic
microsheaf itself need not be compact: `RHom(D_x,F)` still has the
endomorphism-algebra action.

## 3. The cubic disk relation, including the analytic expansion

The quaternionic rotation of the complex Lagrangian cone was checked
directly. Its real Legendrian link is `SU(2)/mu3`, and its Hopf projection
is the fourfold cover of the Chiang Lagrangian. The shortest chord action
is `1/4` when a Hopf period is one.

[Evans--Lekili, Example 6.1.1 and Lemma 6.1.2](https://homepages.math.uic.edu/~lekili/chiang.pdf)
give three regular Maslov-two disks through a point. Their lifts are
covered by [BCSW, Theorem 2.9 and Proposition 2.11](https://arxiv.org/html/2401.13021v3).
BCSW Lemma 2.13 explicitly supplies the orientation comparison. Closing
the three lifted boundary paths by one common reference path gives
classes `1,r,r^2` in the lens-space fundamental group. The signs agree;
the order-three isotropy preserves the integral brane data and permutes
the three disks. Each disk is simple, so there is no automorphism
denominator in these three terms.

The subtle point is passing from the clean chord family to a chord-generic
ordinary CE model. Here is the argument supplied in this audit.

1. With the asymptotic chord fixed, and translations and domain
   automorphisms sliced, each clean curve is a regular index-zero
   Fredholm problem. Choose a fixed positive exponential weight below
   the first nonzero clean asymptotic eigenvalue, excluding the three
   zero modes tangent to the chord family.
2. Perturb the contact form to make the desired chord the unique global
   minimum of the chord action. In contact coordinates `alpha=dz-p dq`,
   the return image is `graph(-epsilon dF)`, to first order. The positive
   end uses the **inverse return map** for its endpoint boundary
   condition, hence `graph(+epsilon Hess F)`.
3. A mode `exp(-lambda s)exp(-lambda Jt)v` therefore has
   `tan lambda=-epsilon a+O(epsilon^2)` for a positive Hessian
   eigenvalue `a`. All split center eigenvalues are negative. No new
   allowed slowly decaying mode enters the natural perturbed problem.
4. In the fixed weighted spaces the operator stays invertible. After
   adjusting the reference asymptotic model, the implicit-function
   theorem produces one nearby disk for each clean disk. A possible
   slow neck follows ascending gradient flow toward the positive end;
   one ending at the global minimum is constant. Action excludes
   negative chords, closed-orbit anchors, and every other nonconstant
   level. Compactness and local uniqueness give exhaustion.

Thus the least-action degree-one generator has the three based-loop
terms with one common sign. Invariantly,

\[
 [1+r+r^2]=0\quad\text{in }H_0(CE(\Lambda)).
\]

This is an integral calculation in ordinary based-loop CE. The
abelianized, completed, characteristic-zero disk-potential formula in
BCSW Theorem 3.38 is not being used as a comparison theorem for that
algebra. See
[`audit_cubic_disk_relation_2026_09_04.md`](audit_cubic_disk_relation_2026_09_04.md)
for the analytic details and sign check.

## 4. The actual loop action, with finite-field coefficients

An abstract algebra isomorphism would not identify the norm element's
action on the arithmetic line. The following specific maps were checked:

* AE Lemma 4.2 identifies the coefficient map with the cotangent-fiber
  loop map, through `alpha=psi beta`.
* Ekholm--Lekili's path version, equations (41)--(42) in Appendix B.3,
  identifies composition with path concatenation.
* The GPS continuation construction takes the corresponding local
  linking-disk generator to microstalk continuation. Subdividing a loop
  into such charts retains that identification around the whole loop.

The based-loop group element therefore acts by the actual microstalk
transport `T`, up to inversion; inversion preserves its norm element.
The unit acts by the identity. A boundary acts trivially on module
cohomology, proving `1+T+T^2=0`.

The finite-field scope must be established at chain level. EL explicitly
allows arbitrary characteristic and uses oriented fundamental chains.
[Ekholm's surgery analysis, p.2 and Theorems 1.1, 1.3(1)](https://arxiv.org/pdf/1906.07228)
uses asymptotic markers to remove anchoring-plane symmetries, permitting
integer counts. The comparison maps in AE Remark 3.3 and the proof of
Theorem 1.2 are action-triangular with diagonal coefficients `+/-1`.
Thus their proof works over every field; no group averaging, factorial,
or characteristic-zero semisimplicity is used. This is a deduction from
the oriented construction and its proof, rather than an all-fields
quantifier in AE's printed theorem statement.

The full comparison audit, including the non-simply-connected ribbon,
is [`audit_microlocal_comparisons_2026_09_04.md`](audit_microlocal_comparisons_2026_09_04.md).

## 5. Normalization and the final numerical implication

On the punctured cubic,

\[
 H^1(U,\mathbf Z/2)=H^2(U,\mathbf Z/2)=0.
\]

Consequently the ordinary integral spin structure exists and is unique.
The square-compatible holomorphic half-form has type `M_2`, since
`omega_U=M_1|U`. This agrees with the positive half-canonical symbol
transitions in D'Agnolo--Schapira's Theorem 6.1. It is essential to keep
this integral normalization: arbitrary `k`-spin trivializations can
differ by cubic characters.

The local Riemann--Roch audit independently checks resolution independence,
the finite-cover/Deligne-extension interpretation, and the cubic
derivative complex. On `Tot O_(P1)(-3)`, its two cohomology sheaves are
`O_E(-1)` and `O_E(-2)`, so `C_y=-1`. The three line extensions have no
pushforward correction, and

\[
 d_y(M_j)=\frac{(j-1/2)^2}{6}-\frac1{24}
         =\frac{j(j-1)}6,\qquad j=0,1,2.
\]

The proof of all signs and independence is in
[`audit_local_riemann_roch_2026_09_04.md`](audit_local_riemann_roch_2026_09_04.md).

Finally `T^3=1` because the punctured germ has fundamental group `mu3`.
The relation `1+T+T^2=0` excludes `T=1` when `p>3`. A faithful
multiplicative character preserves its order. Tensoring either nontrivial
cubic coefficient line with `S=M_2|U` gives `M_0` or `M_1`, both of
defect zero. A character that kills `T` instead gives `M_2`, of defect
`1/3`. This completes the audited local implication under the precise
hypotheses at the start of this note.

The assertion remains a surface statement. This audit constructs no
global projective arithmetic example with a singular spectral surface,
and proves no higher-dimensional replacement for the scalar defect.
