# Reduced Gauss--Manin sheaves and quadratic stabilization over F2

September 2, 2026.

A proper Milnor value tube has a canonical reduced Gauss--Manin
complex with zero global cohomology. Its sections over contractible
caps recover the full relative-cohomology models already used.
Over \(\mathbf F_2\), adding a quadratic variable gives a canonical
isomorphism of these value sheaves. A finite double-cover exact
sequence proves this comparison, including its behavior under
variation of the base and restriction to caps.

This supplies actual local value-sheaf comparisons for coordinate
changes, admissible domain restrictions, and quadratic
stabilizations. It does not imply that an arbitrary comparison
of real-height models lifts to the value plane; Section 7 gives
an explicit counterexample.

## 1. Definition and zero global cohomology

Let \(S:\mathcal M\to U\times D\) be an admissible proper
holomorphic Milnor tube, with \(m\) phase variables. Write
\(r:\mathcal M\to U\) and \(p:U\times D\to U\), and put

\[
 T=Rr_*k_{\mathcal M},\qquad
 F_S=RS_*k_{\mathcal M},\qquad k=\mathbf F_2.
\]

The disc \(D\) is contractible and contains all critical
values of the chosen source cluster. The total phase family
is locally topologically trivial over \(U\), so \(T\) is a
finite complex of local systems there. Define

\[
 \boxed{\quad
 C_S=\operatorname{Cone}(p^{-1}T\longrightarrow F_S)[m-1].
 \quad}
 \tag{1}
\]

The arrow is the adjunction evaluation map. Cones can be
taken in relative cochain complexes, so their functoriality
does not require a choice of a cone in an abstract
triangulated category.

Proper base change identifies its stalk with

\[
 (C_S)_{(x,z)}
   =R\Gamma\bigl(M_x,S_x^{-1}(z);k\bigr)[m].
 \tag{2}
\]

The shift in (1) is therefore exactly \(m-1\). Moreover,

\[
 Rp_*C_S=0.
 \tag{3}
\]

Indeed \(Rp_*p^{-1}T=T\), since the value disc is
contractible, and \(Rp_*F_S=T\). The evaluation arrow
induces the identity under these identifications.

Away from the complex critical values, \(C_S\) is a local
system complex in the value coordinate. Under the usual
Milnor boundary-submersion condition, its nonzero singular
support in \(U\times\operatorname{int}D\) satisfies

\[
 \xi=-\ell(\lambda_y),\qquad
 z=S_x(y),\quad d_{\mathrm{phase}}S_x(y)=0,
 \qquad
 0\ne\ell\in(\mathbf C_{\mathbf R})^*.
 \tag{4}
\]

Here \(\ell\) is any nonzero real cotangent functional on the
complex value plane. There is no quadrant restriction on
\(\ell\), and the base point is the entire complex critical
value. The proper direct-image estimate proves (4): the
phase component of \(\ell(dS)\) vanishes only at a critical
point because \(dS\) is complex linear. The normalization
term \(p^{-1}T\) is locally constant and adds no nonzero
singular support. Phase-boundary strata are excluded by the
boundary-submersion condition, and we work away from the
outer value boundary.

The point-singularity, zero-cohomology description is
consistent with
[Kontsevich--Soibelman, Section 2.6, Propositions 2.6.1--2.6.2](https://arxiv.org/html/2402.07343v2#S2.SS6),
which describes finite-dimensional Betti data using
constructible sheaves with zero global cohomology and
singularities at the complex critical values. The
normalization and comparison calculations here are given
directly below.

## 2. Cap sections recover the previous models

Let \(A\subset D\) be a nonempty contractible closed value
cap, with the usual admissible boundary data. Proper base
change and (1) give a canonical identification

\[
 \boxed{\quad
 R\Gamma(A,C_S)
   =R\Gamma\bigl(M_x,S_x^{-1}(A);k\bigr)[m].
 \quad}
 \tag{5}
\]

The same statement holds in a parameter family as a
derived direct image over \(U\). For (5), the constant
normalization term has sections \(R\Gamma(M_x;k)\), and
the other term has sections
\(R\Gamma(S_x^{-1}A;k)\). Their cone is the relative
cohomology on the right, with exactly the displayed shift.

Taking \(A=D\cap\{\operatorname{Re}z\le a\}\) recovers
the entire original-real finite Milnor sheaf and all of
its level maps. Taking an eta half-cap recovers the
rotated model. A union of the two caps is contractible
when their negative corner intersects, and gives the
quadrant relative pairs as well.

All these identifications commute with inclusions of
caps. Consequently an actual isomorphism of the value
sheaves induces comparisons of the corresponding
relative-cohomology models and their constant ends.
Comparing dimensions of the groups is not being used
as a substitute for these maps.

## 3. Graphs, a quadratic, and the cubic

For a graph phase \(H(x)\), there is no phase variable
and

\[
 C_H=\operatorname{Cone}
    (k_{U\times D}\longrightarrow k_{\Gamma_H})[-1]
    =j_!k_{(U\times D)\setminus\Gamma_H}.
 \tag{6}
\]

For \(S(v)=v^2\), the proper direct image is the
two-sheeted-cover sheaf, with rank two off zero and
rank one at zero. Its diagonal constant subsheaf is
injective. The quotient has rank one off zero and
zero stalk at zero. Over \(\mathbf F_2\) sheet
interchange acts trivially on the quotient. Thus

\[
 C_{v^2}=j_!k_{D\setminus\{0\}},
 \tag{7}
\]

with no extra degree shift.

For \(S(v)=v^3\), the quotient of the rank-three
covering sheaf by its diagonal is rank two off zero
and zero at zero. Its monodromy is the three-cycle
acting on
\(k^3/k(1,1,1)\). Over \(\mathbf F_2\) this has
characteristic polynomial \(X^2+X+1\); it is not a
constant local system on the punctured disc.

These examples keep the full complex monodromy,
which the real-height filtration alone does not
determine.

## 4. The double-cover comparison

Choose a smaller value disc \(D'\Subset D\), still
containing every critical value. Proper isotopy over
the regular annulus gives

\[
 R\Gamma(M_x;k)\xrightarrow{\sim}
 R\Gamma(S_x^{-1}D';k).
 \tag{8}
\]

This comparison, and its relative family version,
is part of an admissible common-domain restriction.
In particular \(Rp_*C_S|_{U\times D'}=0\).

Consider the stabilized phase

\[
 H(x,z,v)=S(x,z)+v^2
\]

and its full inverse image of \(D'\). Over
\(\mathcal M\times D'\), the map

\[
 \pi:
 \{(x,z,v,w):v^2=w-S(x,z),\ w\in D'\}
 \longrightarrow\mathcal M\times D',
 \qquad (x,z,v,w)\longmapsto(x,z,w)
 \tag{9}
\]

is a finite double cover, branched along the graph
\(\Gamma_S\). Let \(j\) denote the complement of
that graph. There is a canonical short exact
sequence of ordinary sheaves

\[
 0\longrightarrow k_{\mathcal M\times D'}
 \longrightarrow\pi_*k
 \longrightarrow j_!k_{(\mathcal M\times D')\setminus\Gamma_S}
 \longrightarrow0.
 \tag{10}
\]

Off the branch, the first map is the diagonal and
the last map is addition of the two sheet values.
In characteristic two the kernel of that addition
is exactly the diagonal. At the branch the first
map is an isomorphism and the quotient is zero.
Addition of sheet values is invariant under the
deck interchange, so no labeling of the sheets
is involved.

Let \(q:\mathcal M\times D'\to U\times D'\).
The open/closed triangle for \(\Gamma_S\) gives

\[
 Rq_*j_!k
   \simeq
 \operatorname{Cone}(p^{-1}T\to F_S|_{D'})[-1].
 \tag{11}
\]

Pushing (10) forward gives, therefore,

\[
 \operatorname{Cone}(p^{-1}T\to F_H)
   \simeq
 \operatorname{Cone}(p^{-1}T\to F_S|_{D'})[-1].
 \tag{12}
\]

Applying \(Rp_*\) and using (8) shows that the
natural map
\(T\to Rr_{H*}k_{M_H}\) is an isomorphism.
Thus the \(T\) on the left of (12) is exactly
the absolute-cohomology normalization belonging
to the stabilized tube, not an unrelated chosen
constant complex.

The stabilized phase has \(m+1\) variables.
Its normalizing shift is therefore \(m\).
Equation (12) proves the canonical isomorphism

\[
 \boxed{\qquad C_{S+v^2}\xrightarrow{\sim}C_S.
 \qquad}
 \tag{13}
\]

Every arrow used in (10)--(12) is an actual sheaf
map. The construction commutes with base
restriction, holomorphic phase-coordinate
comparisons, and compatible common-domain
restriction maps.

## 5. Proper tubes and two-variable coherence

For one variable, (9) has bounded roots when
\(S(x,z)\) ranges over the original compact value
disc and \(w\) ranges over \(D'\). It can therefore
be realized in an actual compact stabilized
phase domain. On the original value-boundary
face, \(w\ne S(x,z)\), hence \(v\ne0\); the
derivative in \(v\) makes the stabilized map
submersive there. The original phase-boundary
faces remain submersive as well.

For several quadratic variables it is useful
first to make the functorial trace calculation
with all variables in \(\mathbf C^d\), and then
restrict to a symmetric finite ball. This
restriction is an actual equivalence on all
the relevant fibers and value caps.

Indeed, for
\(q(v)=v_1^2+\cdots+v_d^2\), critical points of
the squared norm \(N(v)=\sum|v_i|^2\) on a
smooth fiber \(q(v)=c\) satisfy

\[
 N(v)=|c|.
 \tag{14}
\]

The Lagrange multiplier equation says that
\(\overline v\) is a complex multiple of \(v\);
all coordinates then have one common phase up
to real sign, giving (14). Choose
\(R^2>\sup|w-S(x,z)|\) over the source value
disc and the output disc \(D'\). The negative
gradient of \(N\) within each \(q\)-fiber is
nonzero outside \(B_R\). Normalizing it to
decrease \(N\) at unit speed gives a deformation
retraction to \(B_R\), preserving \(x,z,w\).
There is no escape issue: along each trajectory
\(N\) decreases and only a bounded annulus is
traversed before reaching the sphere.

Thus the infinite quadratic model and the
proper tube in the finite ball have identical
relative cohomology, naturally for all value
caps. The boundary sphere is submersive over
these values by the same calculation. This
also avoids using a polydisc whose sizes might
favor one order of stabilization.

For two successive stabilizations, use the two
standard finite squaring covers over value
coordinates \(u_1,u_2\). Their trace sequences

\[
 0\to k_{\mathbf C}\to
   (v_i\mapsto v_i^2)_*k_{\mathbf C}
   \to j_!k_{\mathbf C^*}\to0
\]

form an external-product cubical diagram.
Push this diagram along
\((x,z,u_1,u_2)\mapsto(x,S(x,z)+u_1+u_2)\).
The two iterated maps in (12) are the two
orders of the total connecting morphism of
that diagram. Interchanging the axes
interchanges two degree-one connecting maps,
so changes the comparison only by the
Koszul sign \(-1\). Over \(\mathbf F_2\) the
maps agree. The same cubical argument applies
to more variables and their permutations.

Restriction from the full quadratic model
to the symmetric finite ball commutes with
these maps and is an isomorphism by the
preceding deformation. Hence this coherence
holds for actual proper Milnor tubes.
Applying derived sections over any admissible
cap to (13) proves the corresponding coherent
whole-sublevel comparisons. No assertion
about isolated vanishing-cycle dimensions
is needed to obtain these maps.

## 6. Extension to the plane and the convolution unit

There is a simple extension of \(C_S\) from
the disc to the whole complex plane with no
new finite singular values. Choose a smaller
disc containing every critical value. On
the remaining outer annulus \(C_S\) is a
local system complex. Continue it along a
product collar to the infinite outer
annulus. Equivalently, use a radial
retraction of the plane to the original
closed value disc, chosen in its regular
collar.

This continuation introduces no singularity
at the old boundary, and

\[
 R\Gamma(\mathbf C,C_S^{\mathrm{ext}})
      \simeq R\Gamma(D,C_S)=0.
 \tag{15}
\]

The collar retracts through regions where
the sheaf is locally constant. Restriction
from the outer annulus to a finite annulus
is an equivalence on local-system
complexes, so different such continuations
are canonically identified once their
restriction to the original disc is
identified. This statement works over
\(U\) by using a product collar in the
value coordinate. Extending by zero at
the old value boundary would instead add
unwanted boundary singularities.

Let \(J=j_!k_{\mathbf C^*}\), with zero at
the origin, and write \(*\) for ordinary
direct-image convolution under addition:

\[
 F*G=Rm_*(F\boxtimes G).
\]

For a constructible complex \(F\) on
\(\mathbf C\) with \(R\Gamma(\mathbf C,F)=0\),
the triangle

\[
 J\longrightarrow k_{\mathbf C}
      \longrightarrow k_{\{0\}}
\]

gives

\[
 \boxed{\qquad (F*J)[1]\simeq F.
 \qquad}
 \tag{16}
\]

Indeed \(F*k_{\mathbf C}\) is the constant
complex with fiber \(R\Gamma(\mathbf C,F)\),
and \(F*k_{\{0\}}=F\).
Thus \(J\) is the unit for the shifted
convolution \((F*G)[1]\). This is ordinary
\(*\), not exceptional \(!\), convolution.

In particular, two graph value sheaves,
with reflection on the source value and
duality on its constant coefficient space,
give \(J\) translated to the complex
difference value. Its singularities occur
only at that point, unlike the closed
quadrant output in the preceding audit.
This graph calculation does not specify
the correct duality functor for arbitrary
multi-critical value sheaves or establish
global difference-value descent.

## 7. A real-height comparison need not lift

Take a fixed nonsingular Airy parameter,
with two simple critical values having
different original real parts. Its finite
height model is a flag

\[
 V\supset\ell\supset0,\qquad \dim V=2.
\]

Over \(\mathbf F_2\) there is a nontrivial
unipotent automorphism of this flag acting
as the identity on both one-dimensional
successive quotients. In a basis with
\(\ell=ke_1\), one such map is

\[
 U=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
 \tag{17}
\]

The value sheaf \(C_S\), however, has
regular stalk
\(k^3/k(1,1,1)\), and the monodromies
around the two critical values are the
two transpositions of the degree-three
cover. Their image is
\(\operatorname{GL}_2(\mathbf F_2)\).
For example, in the quotient basis
\([e_1],[e_2]\), transpositions
\((12),(23)\) act by

\[
 P=\begin{pmatrix}0&1\\1&0\end{pmatrix},
 \qquad
 Q=\begin{pmatrix}1&1\\0&1\end{pmatrix}.
 \tag{18}
\]

The common centralizer of \(P,Q\) in
\(\operatorname{GL}_2(\mathbf F_2)\)
is the identity. At a simple critical
value the value-sheaf stalk is a
one-dimensional subspace of the nearby
regular stalk, so an automorphism of
the entire value sheaf is determined
by its restriction to the regular locus.
Consequently \(C_S\) has no nonidentity
automorphism.

The flag automorphism (17) therefore
cannot come from a value-sheaf
automorphism. This remains an obstruction
even though it fixes the individual
rank-one jumps of the real-height model.

Thus the new comparisons must be
constructed at the level of actual
generating families and value pairs.
Sections 4--5 do construct them for
quadratic stabilization; they do not
justify lifting an arbitrary previously
chosen real-height overlap map.
