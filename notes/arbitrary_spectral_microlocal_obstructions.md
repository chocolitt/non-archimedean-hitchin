# Microlocal extension beyond normal spectral surfaces

Research memorandum, 4 September 2026. This records proved local observations,
precise conditional transfer statements, and limitations. It does **not** prove
the desired realization theorem for arbitrary spectral surfaces of a p-adic
local system, and does not assert a counterexample to that theorem.

## 1. Three different existence questions

For a spectral cycle \(C=\sum_i m_i[Y_i]\), distinguish:

1. Existence of a complex microlocal object with generic microranks \(m_i\).
2. Extension of the **specified** arithmetic microlocal object after replacing
   its smooth-stratum characters by complex characters.
3. Existence of a coherent spectral module \(M\) such that \(\pi_*M\) is a
   polystable Higgs bundle with vanishing rational Chern classes and cycle \(C\).

Question 2 is stronger than Question 1. Neither is, without a further theorem,
Question 3. In particular, a complex microlocal object has not thereby acquired
a coherent symbol with the required Riemann--Roch class. This distinction was
already necessary in the normal case; removing normality adds new phenomena.

## 2. What a root gerbe does not encode

The square-root/Maslov twisting describes how rank-one simple objects are
normalized on the smooth Lagrangian strata. At singular strata, the category
also imposes maps, exactness conditions, and relations between branches. These
are not just multiplicative transition functions for a line bundle.

Here is an elementary coherent illustration. For the transverse node times a
smooth curve, put
\[
 R=\mathbf C[[x,y,z]]/(xy),\qquad
 B=\mathbf C[[x,z]]\oplus\mathbf C[[y,z]].
\]
The normalization sequence is
\[
 0\longrightarrow R\longrightarrow B\longrightarrow
 \mathbf C[[z]]\longrightarrow0,
 \qquad (f,g)\longmapsto f(0,z)-g(0,z).
\]
Both \(R\) and \(B\) are Cohen--Macaulay modules, generically rank one on
each branch; both restrict to the same trivial line on the regular locus.
Their difference in coherent K-theory is the conductor curve. Consequently
the same smooth-stratum line and the same spectral cycle do not determine the
degree-one, let alone degree-two, Riemann--Roch corrections.

This also explains why the former numbers \(d_y\), indexed by isolated normal
singularities, are not the right complete obstruction for an arbitrary
surface. A singular curve can contribute a one-dimensional correction. The
normal-case argument that the half-Chern condition extends across the omitted
set used the fact that its image in the smooth base was finite; it does not
apply after deleting a curve.

There is an important qualification. If only Question 3 is sought, one need
not preserve the arithmetic conductor gluing. A finite pushforward from the
normalizations of the components is an available spectral module. Normal
surfaces and their reflexive modules are Cohen--Macaulay, so their finite
pushforwards to the smooth base surface are locally free. What remains is the
Chern-class calculation for the normalization map, which need not be an
immersion. Thus conductor gluing is indispensable for reconstructing the
specified object, but is not an obligatory choice in every possible
realization of the cycle.

## 3. A genuine positive field-independence theorem in transverse dimension two

Let \(\Lambda\) be a fixed Legendrian link in standard contact
\(\mathbf R^3\), with an integral Maslov potential. Let
\(\mathcal C_1(\Lambda;k)\) be the category of constructible sheaves on its
front plane with microlocal rank one in the prescribed degrees, with the
vanishing condition below the front used in the standard augmentation/sheaf
correspondence. Then
\[
 \mathcal C_1(\Lambda;k)\ne\varnothing
 \quad\Longleftrightarrow\quad
 \mathcal C_1(\Lambda;\mathbf C)\ne\varnothing
\]
for **every field** \(k\), with no large-characteristic qualification.

Indeed, [Ng--Rutherford--Shende--Sivek--Zaslow, *Augmentations are sheaves*,
Theorem 7.1](https://sites.math.duke.edu/~ng/math/papers/augmain.pdf)
identifies this category with the category of graded scalar augmentations of
the Legendrian DGA. The theorem explicitly includes links and requires an
integral Maslov potential. [Leverson, *Augmentations and rulings of Legendrian
links*, Theorem 1.1](https://arxiv.org/pdf/1510.06071) says that an augmentation
over any fixed field exists exactly when the front admits a graded normal
ruling. The latter is a combinatorial condition independent of the field.

Leverson also proves that an even-graded augmentation on an s-component link
satisfies \(\epsilon(t_1\cdots t_s)=(-1)^s\). These variables depend on the
chosen DGA conventions and should not be identified with spectral-line
monodromies without the normalization comparison. For knots, her earlier
[Theorem 1.3](https://arxiv.org/pdf/1403.4982) lifts a specified mod-two
augmentation to an integral augmentation. It does not state an analogous
lifting theorem for every specified mod-p augmentation.

This proves **existence of some object with these microranks**, not a lift of
the given finite-field point, preservation of arbitrary peripheral
monodromies, or compatibility with objects on adjacent neighborhoods. It also
does not automatically cover unequal higher microranks on the components.

### The node

The plane node is a union of two transverse complex lines, hence two
transverse real Lagrangian planes for the real part of the complex symplectic
form. A linear real symplectic map identifies the pair with the zero-section
and the cotangent fiber at the origin in \(T^*\mathbf R^2\). The elementary
sheaf
\[
 k_{\mathbf R^2}\oplus k_{\{0\}}[s]
\]
has generic microrank one on each plane; the shift \(s\) sets the relative
grading. Thus this local support admits such an object over every field.
Taking its exterior product with a constant sheaf treats the product with a
smooth Lagrangian factor. This construction makes an existence statement;
it does not impose a previously specified pair of branch local systems.

### The cusp and algebraic links: a comparison still to prove

For the standard maximal-tb right-handed Legendrian trefoil, Leverson's
explicit DGA has scalar augmentation equation
\[
 t=-1,\qquad a+c+abc=1.
\]
For example \((a,b,c,t)=(1,0,0,-1)\) is an integral point. Hence this
particular trefoil has an integral rank-one model.

It is tempting to apply this directly to the complex cusp \(y^2=x^3\).
However, one must compare the actual real Lagrangian boundary or its
contactification with this Legendrian. [Casals, *Lagrangian skeleta and plane
curve singularities*, Definition 2.4 and Example 2.5](https://www.math.ucdavis.edu/~casals/Viterbo60_RCasals.pdf)
associates to a plane curve its maximal-tb Legendrian approximation of the
usual **transverse** algebraic link; the A2 example is the positive trefoil.
That construction is not, by itself, a proof that the same complex curve,
regarded as Lagrangian for the real part of its holomorphic symplectic form,
gives the required Legendrian approximation. No identification is claimed
here. Fortunately, field-independence needs no classification of the knot
once the actual link is shown to be a graded Legendrian link in standard
contact three-space and the relevant category is identified.

## 4. Why transverse knot calculations do not cover every nonnormal surface

Consider the finite parametrization
\[
 (u,v)\longmapsto(a,b,c,d)
   =\left(u,v^2,uv,\frac23v^3\right).
\]
Its image is Lagrangian for \(da\wedge dd+db\wedge dc\), since its pullback
is \(2v^2du\wedge dv-2v^2du\wedge dv=0\). Its coordinate ring is
\[
 R=\mathbf C[u,v^2,uv,v^3]\subset B=\mathbf C[u,v].
\]
It has normalization \(B\), and \(B/R\) is one-dimensional, generated by
the class of \(v\), supported at the origin. Away from the origin either
\(u\ne0\), when \(v=(uv)/u\), or \(v\ne0\), when \(v=v^3/v^2\);
the normalization is therefore an isomorphism there. The singularity is
isolated and nonnormal.

The cotangent projection \((a,b)=(u,v^2)\) is finite of generic degree two.
Writing \(A=\mathbf C[u,b]\), the image ring is the A-module
\[
 R=A\oplus (u,b)A\,v,
 \qquad B=A\oplus A\,v.
\]
The first has depth one at the origin; the second is free over A. Thus this
is even a finite Lagrangian spectral germ which is not Cohen--Macaulay.
It is not a plane-curve singularity times a smooth factor. Both \(R\) and
\(B\) have the same smooth-locus line and generic cycle, whereas only the
second supplies a locally free pushforward here. This example asserts local
geometry, **not** occurrence for a p-adic representation or a projective base.

## 5. Precisely what bounded moduli give in large characteristic

Here is a useful elementary transfer statement. Fix a finite quiver with
relations over \(\mathbf Z[1/N]\), a dimension vector, and finitely many
polynomial equalities and rank conditions on the maps and on finite complexes
built from them. Suppose this is a model for the relevant sheaf data and all
its required boundary and descent conditions. There is then a finite-type
scheme \(S/\mathbf Z[1/N]\), with a finite affine cover, parametrizing
framed solutions. Exact ranks are imposed by minors and nonvanishing minors;
quasi-isomorphisms and specified finite-dimensional cohomology are treated
the same way.

There is a finite set of primes \(P_S\) such that
\[
 p\notin P_S,\quad S(\overline{\mathbf F}_p)\ne\varnothing
 \quad\Longrightarrow\quad S(\mathbf C)\ne\varnothing.
\]
To prove this, assume \(S(\mathbf C)=\varnothing\). Then \(S_{\mathbf Q}\)
is empty. For each affine in the finite cover, its finitely generated
coordinate ring becomes zero after tensoring with \(\mathbf Q\), so some
nonzero integer annihilates its identity. The product of these integers
vanishes on the entire scheme. Only its finitely many prime divisors can
support a nonempty fiber. The same argument works with a finite-type atlas
for an algebraic stack.

For constructible sheaves one must actually establish the bounded diagram
model; the words ``microlocal rank one'' alone are not a substitute for that
step. As a concrete published boundedness theorem,
[Shende--Treumann--Zaslow, Proposition 5.20](https://arxiv.org/pdf/1402.0490)
proves finite type for rank-r sheaf moduli of a front with a binary Maslov
potential. For fixed finite front and a uniform **ordinary** stalk bound,
the independent finite-diagram/ultraproduct argument in
[the existing transfer memorandum](cubic_bounded_stalk_characteristic_transfer.md)
gives another route.

The quantifiers are crucial. The exceptional set depends on the model,
dimension bound, and prescribed constraints. One cannot replace it by a
uniform rank-only bound merely by saying \(p\gg0\). Uniformity follows if
one proves that all relevant data lie in finitely many such bounded models.
For fixed \(X\) and rank this is a meaningful target, but no proof here
controls simultaneously the contactifications, stratifications, ordinary
stalk bounds, and global descent for all spectral cycles. Local finite-type
models without their overlap data establish only local existence.

### Two algebraic tests of the quantifiers

These examples are not claimed to be Legendrian DGAs.

* For any prime q, the free DGA with one degree-one generator h and
  \(dh=q\) has a scalar augmentation exactly in characteristic q. Thus
  fixed rank and finite presentation alone do not give a uniform exceptional
  prime bound when the defining integer coefficients vary.
* The algebra \(\mathbf Z\langle A,B\rangle/(AB-BA-1)\) has no
  finite-dimensional complex representations, by taking traces. In
  characteristic p it acts on \(k[x]/(x^p)\), with \(A=d/dx\) and
  \(B=x\). The dimension is p. Thus even one fixed algebra is insufficient
  if the dimension bound is allowed to grow with the characteristic.

The search did not locate a verified prime-specific scalar-augmentation
existence counterexample in the actual higher-dimensional complex
Lagrangian spectral class. In standard contact dimension three such an
example is excluded by the theorem above. Higher-rank satellite results are
not automatically all-characteristic replacements: for example,
[Ng--Rutherford, *Satellites of Legendrian knots and representations of the
Chekanov--Eliashberg algebra*](https://arxiv.org/pdf/1206.2259)
works with representations over \(\mathbf Z/2\) in its stated satellite
correspondence. No unproved extension of that result is used here.

## 6. A multiplicative character does not lift the equations

A character \(\mathbf F_p^\times\to\mathbf C^\times\) transfers a
rank-one local system on a fixed smooth stratum because the cocycle equations
there are multiplicative. It is not a field homomorphism and does not
preserve addition. For instance, over \(\mathbf F_5\), \(2+4=1\).
Under the character sending the generator \(2\) to \(i\), the putative
image equality becomes \(i-1=1\), which is false.

The same issue occurs in augmentation equations such as \(a+c+abc=1\),
and in matrix differential and extension equations. Even when the complex
solution set is nonempty, replacing every nonzero scalar by its character
value is not a construction of a solution. One must solve the full complex
extension problem, or prove a lifting theorem that preserves the desired
boundary data. The cubic norm relation had a special cyclotomic consequence;
it is not a general rule that additive relations transfer through characters.

## 7. Consequence for the proposed generalization

The strongest established local progress is favorable: for genuine graded
Legendrian links in standard contact three-space, existence of rank-one
objects transfers to characteristic zero with no exceptional primes. Fixed
bounded sheaf diagrams also give a rigorous large-characteristic existence
principle in any dimension.

What these statements do not yet provide is a global complex object for an
arbitrary spectral surface with all generic multiplicities, nor a coherent
Cohen--Macaulay symbol satisfying the required relative Riemann--Roch
identity. The natural sufficient coherent target remains an actual module
\(M\), finite-flat over the base, with polystable pushforward and
\[
 \pi_*\bigl(\pi^*\operatorname{td}(TX)^{-1}\cap\tau_Y(M)\bigr)
       =r[X].
\]
The correction class can now live on curves as well as points. Trivializing
the smooth-locus root gerbe alone does not establish this identity.
