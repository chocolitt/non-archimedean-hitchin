# Comparing local generating-family lattices

September 1, 2026.

There are actual comparisons between different generating-family charts.
After shrinking around a common base point, they can be constructed using
ordinary finite-dimensional sheaves and linear algebra. For one common
central phase cluster the comparison is canonical over \(\mathbf F_2\).
For several distinct phases it also requires choices of lifts of graded
bases. These choices can be made coherently for any finite collection of
charts near that one base point.

This resolves the local comparison problem left open in
[the preceding attempt](cohomological_thimble_gluing_attempt.md).
It does not produce a compatible system of such choices over all of \(X\).

Put \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\). All generating
families below describe the same smooth finite holomorphic Lagrangian
\(Y\subset T^*X\), with the same circle phase \(f\). Write \(s\) for the
real lift of the circle coordinate. A local Milnor construction gives
an ordinary finite-dimensional \(k\)-sheaf \(W\subset V\), where \(V\) is
constant, and the periodic lattice

\[
L=W\otimes_k B+t(V\otimes_kB)\subset V\otimes_kK.
\tag{1}
\]

The sheaf \(W\) is relative cohomology of closed sublevels. It is \(V\)
below the chosen cluster and zero above it. Its normalized local Morse
group, or microstalk, is \(k\) along the prescribed smooth spectral cone.
We use the deck convention \(L(s+1)=tL(s)\) and match the real lifts of
the critical phases before making a comparison.
The necessary local properties are proved in
[the Milnor-model note](general_local_milnor_lattice_models.tex).

## 1. A canonical comparison at one central phase

Fix \(x_0\in X\) and one value \(\theta\in\mathbb R\) of the phase above
\(x_0\). Choose a short interval containing only this central phase.
Let \(W_1\subset V_1\) and \(W_2\subset V_2\) be two Milnor constructions
for the entire corresponding cluster. Their phase functions, auxiliary
variables, and Milnor domains may be different.

**Proposition.** After shrinking around \(x_0\), there is a unique
constant \(k\)-linear isomorphism

\[
a_{12}:V_2\xrightarrow{\sim}V_1
\quad\text{such that}\quad
a_{12}(W_2)=W_1.
\tag{2}
\]

Here uniqueness is uniqueness of the germ over the common central
phase, with the same identification of the spectral support.

**Proof.** Write \(N=U_{\mathbb R}\times I\) for the small phase cylinder
and put \(m=(x_0,\theta)\). Because the sublevels are closed and
contain every critical point of the central cluster at its critical
height,

\[
(W_1)_m=(W_2)_m=0.
\tag{3}
\]

The following local uniqueness argument applies to finite-dimensional
constructible sheaves. The Sato triangle is

\[
D'W_2\otimes W_1
\longrightarrow R\mathcal Hom(W_2,W_1)
\longrightarrow R\dot\pi_*
 \bigl(\mu hom(W_2,W_1)|_{\dot T^*N}\bigr)
\xrightarrow{+1}.
\tag{4}
\]

Here \(D'W_2=R\mathcal Hom(W_2,k)\), \(\dot T^*N\) is the cotangent
bundle with its zero section removed, and \(\mu hom\) records morphisms
after restricting to a covector direction. At \(m\), the first term is
zero by (3). The common spectral support meets the unit cotangent
sphere at finitely many points \(p\). Proper base change on that sphere
and the rank-one local normal form therefore give

\[
H^0R\mathcal Hom(W_2,W_1)_m
\simeq\bigoplus_p k.
\tag{5}
\]

A collection of local isomorphisms corresponds to nonzero entries.
Since \(k=\mathbf F_2\), there is exactly one such collection. Let
\(u_{12}\) be the morphism germ corresponding to the vector of ones in
(5). Its cone has no nonzero singular-support direction over \(m\).
After shrinking, that cone is locally constant; its stalk at \(m\)
vanishes by (3). Hence \(u_{12}\) is an actual sheaf isomorphism near
\(m\), and its germ is unique.

Shrink the spatial neighborhood again so that all critical heights of
the cluster lie between lower and upper collars inside this neighborhood.
On the lower collar \(u_{12}\) is a constant vector-space map
\(a_{12}:V_2\to V_1\). Every local vector section of \(W_i\) extends down
a sufficiently narrow vertical tube to this collar as the same vector
in \(V_i\): increasing the sublevel height decreases \(W_i\).
Naturality forces \(u_{12}\) everywhere to be
the restriction of \(a_{12}\). This proves (2). \(\square\)

This is the zero-stalk comparison argument in
[the local comparison note, §§1--3](actual_harmonic_milnor_local_comparison.tex),
applied to two generating-family models.

Extend (2) coefficientwise:

\[
\boxed{\quad
g_{12}=a_{12}\otimes_kB:
W_2\otimes B+tV_{2,B}
\xrightarrow{\sim}
W_1\otimes B+tV_{1,B}.
\quad}
\tag{6}
\]

This is the requested map of full lattice sheaves. It respects the
original height \(s\), and extends around the circle because it commutes
with multiplication by \(t\).
If a target critical primitive is a source primitive plus an integer
\(n\), its lattice is \(L'(s)=L(s-n)=t^{-n}L(s)\); the comparison includes
that factor. Imaginary additive constants do not change the sublevels.

The Milnor \(k\)-forms select this particular coefficientwise comparison.
There can be other \(B\)-linear lattice comparisons; their ambiguity is
described in §3.

For three charts centered at this same phase cluster, both
\(a_{12}a_{23}\) and \(a_{13}\) induce the unique isomorphism in (5).
Consequently, after simultaneous shrinking,

\[
a_{12}a_{23}=a_{13},
\qquad g_{12}g_{23}=g_{13}.
\tag{7}
\]

No choice of angle or descending cycles is needed for this comparison.

## 2. Recentring arbitrary charts on an overlap

Now let \(L_i,L_j\) be complete periodic Milnor lattice models coming
from charts with possibly different original centers. Fix a point
\(x_0\) in their overlap. Choose a real cut \(c\) outside the finite set
of phase values over \(x_0\), and list those values in one period:

\[
c<\theta_1<\cdots<\theta_q<c+1.
\]

The lattices in the intervening gaps are constant after shrinking around
\(x_0\). For each chart \(i\), they form a chain

\[
\Lambda_i^0\supset\Lambda_i^1\supset\cdots
\supset\Lambda_i^q=t\Lambda_i^0.
\tag{8}
\]

On a short window \(I_a\) around \(\theta_a\), form the finite-dimensional
residue sheaf

\[
W_{i,a}
=L_i/\Lambda_i^a
\subset
\Delta_{i,a}:=\Lambda_i^{a-1}/\Lambda_i^a.
\tag{9}
\]

The quotient \(\Delta_{i,a}\) is a \(k\)-vector space. The sheaf in (9)
vanishes at \((x_0,\theta_a)\), has the same spectral microstalks for
every chart, and equals \(\Delta_{i,a}\) on its lower collar.
The proof above therefore supplies canonical maps

\[
a_{ij,a}:\Delta_{j,a}\xrightarrow{\sim}\Delta_{i,a},
\qquad a_{ij,a}(W_{j,a})=W_{i,a}.
\tag{10}
\]

Here is an explicit way to lift them. Choose decompositions adapted to
the chains (8):

\[
\Lambda_i^0=\bigoplus_{a=1}^q M_{i,a},
\qquad
\Lambda_i^b=
\bigoplus_{a\le b}tM_{i,a}\ \oplus\
\bigoplus_{a>b}M_{i,a}.
\tag{11}
\]

Thus \(\Delta_{i,a}=M_{i,a}/tM_{i,a}\). Choose bases and lift the matrix
of \(a_{ij,a}\) to an invertible \(B\)-matrix
\(\widetilde a_{ij,a}:M_{j,a}\to M_{i,a}\). Entrywise inclusion
\(k\hookrightarrow B\) gives one such lift. Set

\[
\boxed{\quad
g_{ij}=\bigoplus_a\widetilde a_{ij,a}:
\Lambda_j^0\otimes_BK\xrightarrow{\sim}
\Lambda_i^0\otimes_BK.
\quad}
\tag{12}
\]

This constant \(K\)-linear map carries \(L_j\) to \(L_i\) throughout the
whole period. To check this, on \(I_a\) the lattice is the inverse image
of (9) between its fixed endpoints \(\Lambda_i^{a-1}\) and
\(\Lambda_i^a\). Equations (10)--(12) carry those endpoints and that
residue to their partners. In every gap the assertion follows from
(11); all other periods follow by multiplication by \(t\).

Thus pairwise comparisons exist on sufficiently small overlaps even
when the original charts have different centers and use different
numbers of phase variables.

## 3. Coherent choices near a fixed base point

For a finite collection of charts near the same \(x_0\), the lifts in
(12) can be chosen to satisfy the cocycle exactly. Fix a reference chart
and a basis in each of its \(\Delta_a\). Transport those bases to every
\(\Delta_{i,a}\) by the canonical maps (10). In each chart choose one
adapted \(B\)-basis lifting them. Define every \(g_{ij}\) by matching
these chosen bases. Then

\[
g_{ij}g_{jk}=g_{ik}
\tag{13}
\]

by construction. The canonical maps (10) satisfy the same relation, so
each of these basis matches is a sheaf isomorphism by the preceding
argument.

The dependence on lifts is explicit. Two comparisons inducing the same
maps (10) differ by a matrix in

\[
\mathcal U_i=
\ker\!\left(
 \operatorname{Stab}(\Lambda_i^\bullet)
 \longrightarrow\prod_a\operatorname{GL}_k(\Delta_{i,a})
\right).
\tag{14}
\]

Here the stabilizer means invertible \(K\)-matrices preserving every
lattice in (8). Every element of (14) preserves all the nearby lattices,
because it fixes their images in (9). Conversely, an automorphism of
the full nearby lattice model induces an automorphism of each zero-stalk
sheaf (9); the uniqueness argument forces its action on
\(\Delta_{i,a}\) to be the identity. Thus (14) is precisely the local
ambiguity after shrinking.

Choices made near different base points need not agree. For independently
chosen pairwise maps, the triple defect

\[
c_{ijk}=g_{ij}g_{jk}g_{ik}^{-1}
\tag{15}
\]

lies in the corresponding group (14), after recentering the three models
at a common point. Equations (12)--(13) neutralize this defect near that
point; they do not establish that the neutralizations can be chosen
compatibly over the whole base.

## 4. A concrete comparison by quadratic stabilization

The maps also have a direct relative-cohomology description for changes
of phase coordinates. Consider two different generating functions

\[
S(x,y;w)=\frac{x^2}{2}+yw-\frac{w^3}{3},
\qquad
T(x,y;p,w)=xp-\frac{p^2}{2}+yw-\frac{w^3}{3}.
\tag{16}
\]

They generate the same Lagrangian:
\(p=x\), \(w^2=y\), with spectral covector \((x,w)\).
The critical values agree, and

\[
T-S=-\frac{(p-x)^2}{2}.
\]

The coordinate \(v=i(p-x)/\sqrt2\) gives \(T=S+v^2\).
Writing \(v=a+ib\), the added real function is \(a^2-b^2\).
Contracting \(a\) to zero decreases that function and gives a homotopy
of its closed-sublevel pairs. The complement of the remaining sublevel
is

\[
\{(z,b):\operatorname{Re}S(z)>s,\
       b^2<\operatorname{Re}S(z)-s\}.
\]

Here \(z\) denotes the original phase variable \(w\).
Projection to \(\{\operatorname{Re}S>s\}\) has open interval fibers.
Compactly supported integration along them gives the Thom isomorphism

\[
H^{m+1}(D_T,\{\operatorname{Re}T\le s\};k)
\xrightarrow{\sim}
H^m(D_S,\{\operatorname{Re}S\le s\};k).
\tag{17}
\]

In this example the original phase dimension is \(m=1\).

Choose the auxiliary interval sufficiently large relative to the
oscillation of the phase on the small Milnor domain, so that its boundary
does not truncate these interval fibers. The isomorphism is natural in
\(s\), including critical heights, and in the base variables. Over
\(\mathbf F_2\) there is no orientation sign to choose. It therefore
identifies the complete filtered cohomology spaces and induces (6).
The example includes the ramification \(y=0\).

More general changes of mixed coordinates are compared by an exact
common phase and compatible compact phase-domain comparisons, followed
by these Thom maps; formulas and proofs are in
[the Legendre-comparison note](generating_family_legendre_comparisons.md).
The full-sheaf stabilization operation is also treated in
[Courte--Shende, §3.4](https://arxiv.org/html/2606.00687v1#S3.SS4).

## 5. Why changing centers leaves a choice

On an unramified part of the cubic example \(yw-w^3/3\), the two graph
phases are \(S_\pm(y)=\pm2y^{3/2}/3\), after choosing a local square-root
branch. In a region where \(\operatorname{Re}S_-<\operatorname{Re}S_+\),
write the old cohomology filtration as

\[
k e_1\oplus k e_2\supset k e_2\supset0.
\]

The graph charts have one generator \(b_-\) and \(b_+\) each. Both

\[
b_-\longmapsto e_1,\quad b_+\longmapsto e_2,
\qquad\text{and}\qquad
b_-\longmapsto e_1+e_2,\quad b_+\longmapsto e_2
\tag{18}
\]

identify their full filtered cohomology with the old model and induce
the same maps on both individual jumps. They differ by a transvection.
In the intermediate lattice basis \((te_1,e_2)\), this transvection is
\(I+tE_{21}\).

This is an ambiguity between actual different generating-family charts,
not a failure of their local comparison. The common-center
normalization in §1 removes it when the whole cluster coalesces there.
After separating the phases, the graded comparisons in (10) alone do
not choose one of (18).

The comparisons requested here are therefore constructed by (6) and
(12), with strict composition for a common local choice as in (13).
What remains for a global Floer-free quantization is to make these local
choices compatible across changes of center, equivalently to remove the
global defects represented by (15).

The subsequent [global descent attempt](global_constructible_descent_attempt.md)
constructs an intrinsic complete filtration of the ambiguity groups and
gives finite correction equations whose successful solutions converge to
a global lattice sheaf. It does not establish that these equations are
solvable for every spectral atlas.
