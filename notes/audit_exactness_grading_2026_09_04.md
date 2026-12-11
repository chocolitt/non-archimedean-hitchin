# Independent audit: exactness, complete intersections, and conformal grading

Audit date: 4 September 2026.

This audit rereads the arguments from their hypotheses and checks the cited
primary sources. Earlier status assertions and earlier audit conclusions are
not used as evidence. It covers
`normal_lagrangian_exactness_and_tangent_cones.md`,
`normal_lagrangian_complete_intersection_exclusion.md`, and
`normal_lagrangian_conformal_grading.md`, through the reduction to a positive
conformal grading. It does **not** certify the separate weighted rationality
calculation, rational-singularity classification, or arithmetic microlocal
comparison.

## Verdict

I did not find a mathematical error in these reductions under their stated
hypotheses: a **normal singular complex surface germ embedded as a Lagrangian
subvariety of a smooth holomorphic symplectic fourfold**. In particular:

1. The primitive of the ambient Liouville form exists holomorphically on the
   normal germ.
2. An isolated normal Lagrangian complete intersection in dimension two is
   excluded by the argument written in the note.
3. A reduced ordinary tangent cone gives the stated symplectic linearization.
4. Outside the cyclic quotient case, the conformal derivation can be replaced
   by a convergent positive semisimple derivation preserving the surface and
   scaling the ambient symplectic form.

The last assertion is **not** an assertion that every chosen Liouville vector
field has positive spectrum on cyclic quotients. The exception in the proof
is necessary and correctly retained.

## 1. Exactness: the topology and holomorphic descent both work

On a good resolution let \(\beta=(i\mu)^*\lambda\). The equality
\(d\beta=0\) is an equality of holomorphic forms on the smooth resolution:
it holds on the dense complement of the exceptional divisor, hence everywhere.
On every exceptional component the restriction of \(\beta\) is zero, since
the map to the ambient germ is constant there.

A sufficiently small regular neighborhood of the exceptional SNC curve
deformation retracts onto that curve. Its one-dimensional homology is
therefore represented by loops in the components and paths joining their
intersection points. The integral of \(\beta\) is zero on all of these.
This proves vanishing of its periods on the **resolution neighborhood**; it
does not assume that the punctured singularity has vanishing first cohomology.
Path integration therefore gives a holomorphic primitive on the neighborhood.
Properness permits shrinking the target so that its inverse image lies in
that neighborhood. Finally \(\mu_*\mathcal O_Z=\mathcal O_Y\) for normal
\(Y\), which supplies the claimed holomorphic descent.

There is independent historical corroboration. Sevenheck's thesis explicitly
describes the Liouville generating function as holomorphic on a weakly normal
Lagrangian germ; normality implies weak normality. See printed page 20 in
[Sevenheck, *Lagrangian Singularities*](https://cuvillier.de/get/ebook/3143/3898737608.pdf).
Thus the exactness assertion is not based only on the argument in our notes.

The argument would fail for a general reflexive closed one-form on a normal
surface: such a form need not pull back holomorphically with zero restriction
on the exceptional components. Our form is the pullback of an **ambient
holomorphic** one-form, so that obstruction is absent.

## 2. Tangency, minimality, and the complete-intersection contradiction

If \(D=E_0-X_F\), the equality \(dF=\lambda\) on the smooth Lagrangian
locus says that \(\iota_D\Omega\) annihilates its tangent space. A
Lagrangian tangent space is its own symplectic orthogonal, so \(D\) is
tangent there. For each defining equation \(h\), \(D(h)\) vanishes on a
dense open subset of the reduced germ and hence belongs to its ideal. This
is sufficient for the local analytic flow to preserve the germ. A small
normal surface representative has no singular points except its origin;
the flow therefore fixes the origin. The deduction \(D(0)=0\) is valid.

The same argument with the Hamiltonian field of an equation having a
nonzero linear term would produce a nonzero vector field at the origin
whose flow preserves the singular germ. This is impossible. The ambient
embedding is consequently minimal, of embedding dimension four. It follows
that the trace of the ambient linearization, equal to two by
\(\mathcal L_D(\Omega^2)=2\Omega^2\), is the trace of the intrinsic
cotangent derivation. This identification is essential and was checked.

For a complete intersection \(A=S/(f_1,f_2)\), the conormal map
\(A^2\to A^4\) is generically injective and therefore injective, since
\(A\) is a domain. The depth lemma gives
\(\operatorname{depth}\Omega_A^1\geq1\). Its torsion is supported at the
isolated singular point and so has finite length; depth excludes it.
The equality \(dF_Y=\lambda\) therefore holds in the actual Kähler module.

Subtracting suitable multiples of the defining equations from an ambient
lift gives \(F'\) with \(dF'-\lambda\in I\Omega_S^1\). Hence
\(V=E_0-X_{F'}\) vanishes **as an ambient vector field** on \(Y\), while
\(\mathcal L_V\Omega=\Omega\). At the origin its linearization \(B\)
has \(T_0Y\subset\ker B\), and the conformal identity implies that
\(\ker B\) is isotropic. Thus \(\dim T_0Y\leq2\), proving regularity.
There is no replacement of a torsion-free module by its reflexive hull in
this argument.

The historical warning in the original note is correct:
[Sevenheck–van Straten, Theorem 17 and final paragraph](https://www-user.tu-chemnitz.de/~sevc/Rigid.pdf)
prove freeness of the tangent module but leave the nonhomogeneous isolated
surface case open through Lipman–Zariski. Their paper does not state our
complete-intersection exclusion. Its open-problem paragraph is reason to
check our extra primitive argument, but is not itself a contradiction to
that argument. The proof above does not claim the general Lipman–Zariski
conjecture.

## 3. Reduced tangent cones

The flat deformation to the tangent cone is smooth over the parameter near
each smooth point of a reduced central fiber. Thus the scaled equality
\(dF_s=\lambda\) restricts to the central smooth locus. Contraction with
the radial field gives \(F_2=0\) there. Reducedness is exactly what permits
concluding that \(F_2\) belongs to the initial ideal. Without reducedness,
this implication is unavailable.

After subtracting a lifted quadratic relation, the tangent conformal field
has linear part \(E_0\) and nonlinear terms of order at least two. The
negative-flow estimate in the note follows from
\(\dot z=-z/2+O(|z|^2)\) after shrinking the ball. The rescaled maps
\(e^{s/2}\Phi_{-s}\) converge normally; their derivatives converge on a
smaller ball by Cauchy estimates. Each map is symplectic, so the limit is
symplectic. The limit conjugates the field to \(E_0\), and its derivative
is the identity. The image germ is therefore an ordinary cone with the
same tangent-cone scheme. This proves precisely the stated linearization.
The further classification of that cone is a separate argument.

## 4. Formal semisimple part and torus

The derivation preserves powers of the maximal ideal because it vanishes at
the origin. On every finite jet algebra it has an ordinary Jordan
decomposition. Its semisimple parts are compatible with the quotient maps,
and invariant subspaces are invariant under them. Equivalently, after a
formal Poincaré–Dulac normalization, the ideal is preserved by the diagonal
semisimple part. This is exactly the scope of
[Kruff, Theorem 3.2](https://arxiv.org/pdf/1811.02389), whose hypothesis is
that the formal field has already been put in normal form.

Preservation of the symplectic form with eigenvalue one is an additional
tensor statement, not a consequence of ideal preservation alone. It is
provided by
[Jiang–Truong–Zung, Lemma 2.1](https://link.springer.com/article/10.1007/s40306-024-00545-5):
the intrinsic formal semisimple part preserves this eigenvalue. This lemma
has the required formal scope; its use needs none of the convergence
hypotheses of their Theorem 1.3(ii).

The Zariski closure of the diagonal exponential group is a connected
algebraic torus. Its action on every finite jet space is rational, and
closedness of the stabilizer of the ideal image gives invariance. It acts
faithfully on the cotangent space, and has positive dimension because the
sum of the eigenvalues is two. This constructs the formal reductive action
needed by the next source; an arbitrary analytic one-parameter flow alone
would not suffice.

## 5. Primary-source hypotheses for positivity and convergence

There is a shorter route when one only needs an abstract positive grading,
followed by a separate symplectic homogenization argument. In
[Wahl, §3.16, printed page 283](https://www.numdam.org/item/CM_1985__55_3_269_0.pdf),
the Scheja–Wiebe theorem is explicitly stated for a **complete normal
domain of dimension two** with a nonnilpotent derivation. No Gorenstein or
complete-intersection hypothesis is included in that quoted theorem,
despite the title and the surrounding applications of Wahl's paper.
Lemma 3.15 defines nonnilpotence on the cotangent space. The trace-two
derivation satisfies it. Wahl's notation on printed page 272 explicitly
identifies a good action on the complete local ring with an analytic
weighted homogeneous presentation. Thus this direct passage to an
abstract good action is valid also in the non-Gorenstein case. It does
not yet make the original symplectic form homogeneous; that additional
step is the subject of the separately audited homogenization note.

The longer route in the conformal-grading note was checked as follows.

[Hauser–Müller, Theorem 2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/347C44A6020A53B2F8C7E9BA860FE223/S0027763000001343a.pdf/algebraic-singularities-have-maximal-reductive-automorphism-groups.pdf)
does assert that a rational reductive action on the completion of an
algebraic singularity can be realized analytically with the same cotangent
representation. The paragraph immediately preceding the theorem includes
isolated analytic singularities, via Artin algebraization. Thus its scope
is sufficient here. It is not being used to claim that the particular
formal coordinate change or vector field is convergent.

[Müller, *Symmetries of Surface Singularities*, Theorems 1–2](https://arxiv.org/pdf/alg-geom/9604015)
give the two required facts: reductive subgroups lie, up to conjugacy, in
a maximal reductive subgroup, and outside cyclic quotient singularities
the identity component of the latter is the good \(\mathbf C^*\). The
proof of Theorem 1 also records the Scheja–Wiebe implication from a
positive-dimensional reductive subgroup to existence of a good action.
These statements concern normal surface germs, exactly as required here.

Consequently the transferred torus is one dimensional, and its cotangent
weights are those of the good action up to sign. Its Lie algebra element
has eigenvalues \(cw_i\), with \(w_i>0\). The trace forces
\(c=2/\sum w_i>0\). This argument determines the spectrum of the original
field; it does not identify the transferred analytic action with its
possibly divergent formal semisimple part.

The remaining convergence is supplied separately by
[Chaperon, §1.2, printed page 144](https://www.numdam.org/item/PMIHES_1986__64__143_0.pdf).
His definition of an \(S\)-vector field permits a nilpotent linear part,
and the Poincaré–Dulac statement covers all such fields when the convex
hull of the spectrum excludes zero. Positive real eigenvalues meet this
condition. Hence the original field is analytically conjugate to
\(S+N\), with \([S,N]=0\); its intrinsic semisimple part is convergent.

The analytic ideal invariance and conformal identity follow from their
formal versions by faithful flatness and injectivity into completion.
Dividing by \(c\) gives positive integer weights; a nonzero constant
symplectic pairing forces its weight \(k=1/c\) to be an integer. The
equivariant Moser argument then makes the form constant without changing
the Euler field. Its one-form primitive has order at least two, so the
Moser field fixes the origin. All operations are local and preserve
normality, isolatedness, and the Lagrangian condition.

## Boundary of this audit

These checks establish the input to the weighted rationality argument
outside cyclic quotients; cyclic quotients are already rational. They do
not establish that the weighted calculation gives rationality, nor that
every rational Lagrangian surface germ is cubic. In particular, the
all-normal cubic classification must not be described as verified merely
on the strength of this audit.
