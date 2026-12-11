# A cohomological construction of local periodic lattices

September 1, 2026.

The local construction can be carried out, including at ramification. Its
changes of thimble basis satisfy explicit compatibility relations. What is
not constructed here is a compatible system of comparisons between all the
local generating families on the compact spectral surface. The distinction
matters: an explicit calculation below rules out one proposed way of obtaining
those comparisons from the original arithmetic lattice.

Let \(Y\subset T^*X\) be a smooth holomorphic Lagrangian, finite over the
smooth projective complex surface \(X\). Write

\[
\eta=\lambda|_Y,\qquad df=\operatorname{Re}\eta,
\qquad f:Y\longrightarrow\mathbb R/\mathbb Z,
\]

and put \(k=\mathbb F_2\), \(B=k[[t]]\), and \(K=k((t))\). The objective
is a lattice sheaf \(F\subset\mathcal E\) on

\[
N=X_{\mathbb R}\times\mathbb R/\mathbb Z,
\]

where \(\mathcal E\) is a rank-\(r\) \(K\)-local system and the lattice
has a one-dimensional \(k\)-jump along each spectral sheet. Here
\(r=\deg(Y/X)\), \(X_{\mathbb R}\) is the underlying real manifold, and a
lattice is a free \(B\)-submodule of rank \(r\) spanning its \(K\)-fiber.
More precisely,
its nonzero singular support should be the positive cone over

\[
\Lambda=\{(\pi(y),f(y);-\operatorname{Re}\xi_y,1):y\in Y\},
\]

with normalized microstalk \(k_Y\). Singular support records the covector
directions in which local cohomology detects a failure of local constancy;
the microstalk is that local cohomology group, with the degree convention
in the short note.

## 1. The relative-cohomology lattice

Choose a local holomorphic generating family \(S(x,z)\), with \(m\) complex
auxiliary variables \(z\), so that

\[
Y=\{\partial_z S=0\},\qquad
\xi=\partial_xS,\qquad
\operatorname{Re}S|_Y=f
\]

on the chosen real lift of a short circle interval. Around a cluster of
critical points choose a contractible Milnor domain \(D\): a sufficiently
small compact neighborhood on which the critical points are interior and
the boundary contributes no change of sublevel cohomology in this interval.
Let

\[
A_{x,s}=\{z\in D:\operatorname{Re}S(x,z)\le s\}.
\]

For a lower level \(s_-\), below the critical values in this cluster, set

\[
V_x=H^m(D,A_{x,s_-};k),\qquad
W_{x,s}=H^m(D,A_{x,s};k)\subset V_x.
\tag{1}
\]

The inclusion comes from the map of relative-cohomology groups. After
shrinking the parameter neighborhood, the \(V_x\) form a constant vector
space \(V\). The Milnor cohomology theorem and the handle decomposition
show that all the relevant relative cohomology is in degree \(m\), and
that the displayed maps are injective. A holomorphic critical point with
nondegenerate Hessian contributes one real handle of index \(m\).
Thus \(W\) is an ordinary constructible subsheaf of \(V\), equal to
\(V\) below the cluster and to zero above it. Define

\[
\boxed{\quad F_{x,s}=W_{x,s}\otimes_kB+t(V\otimes_kB)
       \ \subset V\otimes_kK.\quad}
\tag{2}
\]

At a regular critical value, one dimension disappears from \(W\). In
appropriate bases the inclusion from the upper lattice to the lower one
is \(\operatorname{diag}(t,1,\ldots,1)\), with cokernel \(k\).
The closed sublevel convention specifies the stalk on the jumping locus.
The endpoint lattices are \(BV\) and \(tBV\), so (2) extends around the
circle by the rule \(F_{s+1}=tF_s\). Distinct critical-value clusters are
combined by direct sums and their corresponding circle shifts.

The stationary equations for these local cohomology groups are exactly
\(\partial_zS=0\). The singular-support estimate therefore gives containment
in the required cone over \(\Lambda\). The rank-one Morse jumps on the
dense regular locus, together with microlocal propagation along the
smooth spectral cone, give equality and normalized microstalk \(k\),
including where the critical points merge. The degree normalization uses
the shift by \(m\) in relative cohomology.
Inverting \(t\) in (2) gives the constant local system \(V\otimes_kK\).

The full local construction, including higher ramification and two phase
variables, is proved in
[the Milnor-model note](general_local_milnor_lattice_models.tex).
It uses finite-dimensional relative cohomology.

## 2. The angle can remain auxiliary

Write \(S=u+iv\) and use a Hermitian metric on the phase variables. For
\(|\theta|<\pi/2\), put

\[
Z_\theta=-\nabla\operatorname{Re}(e^{-i\theta}S).
\]

The Cauchy--Riemann equations give

\[
dS(Z_\theta)=-e^{i\theta}|\nabla u|^2,
\qquad
du(Z_\theta)=-\cos\theta\,|\nabla u|^2<0
\tag{3}
\]

away from critical points. Consequently the descending cycles for this
vector field, usually called thimbles, can compute the cohomology of the
**original** sublevels \(\{u\le s\}\). The angle changes the chosen
cycles, while the jumps in (2) remain at the specified \(f\).

One must control the boundary of the phase domain when using (3). Locally
this can be done with a Milnor tube over a rectangle whose long sides are
parallel to \(e^{i\theta}\), with its end caps outside the real-level
window. The argument does not supply a common global phase domain.

## 3. An explicit ramification check

Consider

\[
S_x(z)=xz-z^3/3.
\]

Its critical equation is \(z^2=x\). A sufficiently low sublevel has three
components, or negative ends, so \(V\simeq k^2\). Passing the two critical
heights gives

\[
V\supset\ell\supset0.
\]

As \(x\) varies, the intermediate line \(\ell\) takes all three values

\[
ke_1,\qquad ke_2,\qquad k(e_1+e_2).
\tag{4}
\]

For two distinct such lines the associated lattices satisfy

\[
F_\ell+F_{\ell'}=B^2,\qquad
F_\ell\cap F_{\ell'}=tB^2.
\]

Hence the crossing of two critical-height fronts has the exact square

\[
0\longrightarrow tB^2
 \longrightarrow F_\ell\oplus F_{\ell'}
 \longrightarrow B^2\longrightarrow0.
\tag{5}
\]

These are actual cohomological lattices, so the compatibility at the
crossing is part of their construction. The local Morse calculation at
the branch point uses the map

\[
k^2\longrightarrow k^3,\qquad (a,b)\longmapsto(a,b,a+b),
\]

Its cokernel is \(k\), giving the rank-one Morse contribution at the
branch, with the chosen normalization.

There is also an explicit check of the auxiliary basis changes. Label the
negative ends \(p_0,p_1,p_2\), and write
\(\delta_{ij}=p_i+p_j\) for relative cycles over \(k\). The three ordered
bases

\[
(\delta_{12},\delta_{01}),\quad
(\delta_{01},\delta_{02}),\quad
(\delta_{02},\delta_{12})
\]

are related by \(H=\begin{pmatrix}0&1\\1&1\end{pmatrix}\), and \(H^3=I\).
Thus their changes of basis introduce no monodromy into the fixed ambient
cohomology space. This statement concerns the cohomology space; individual
critical-point labels are permuted around the branch point.

## 4. Interacting comparisons force another matrix

Let \(E_{ij}\) denote the matrix taking \(e_j\) to \(e_i\) and killing the
other basis vectors, and set \(U_{ij}(a)=I+aE_{ij}\). Then

\[
\boxed{\quad
U_{12}(a)U_{23}(b)
=U_{23}(b)U_{13}(ab)U_{12}(a).
\quad}
\tag{6}
\]

Thus reversing the order of two changes that share a sheet requires a
third comparison between the remaining sheets. Omitting it gives a
nontrivial cocycle defect. This identity occurs in relative cohomology:
successive changes of vanishing paths among four negative ends give a
five-step sequence whose induced cohomology-basis product is the identity.
A vanishing path runs in the \(S\)-plane from a fixed regular value to a
critical value. These are auxiliary basis changes of one fixed filtered
cohomology object. In a local lattice basis, the dual-cohomology matrices
are, for example, \(U_{21}(t),U_{32}(1),U_{31}(t)\), with the third
coefficient the product of the first two. The complete calculation is in
[the local thimble checks](local_thimble_descent_checks.md).

There is a useful filtration check that does not depend on the chosen
bases. For sheet heights \(f_i\), write the strict lattice at level \(s\)
as

\[
F_s=\bigoplus_i t^{n_i(s)}Be_i,\qquad
n_i(s)=\lfloor s-f_i\rfloor+1.
\]

Then \(U_{ij}(a)\) preserves every \(F_s\) exactly when

\[
v_t(a)\ge\lceil f_j-f_i\rceil.
\tag{7}
\]

Here \(v_t(a)\) is the smallest exponent of \(t\) in a nonzero Laurent
series \(a\), and \(v_t(0)=+\infty\).

If the two factors on the left of (6) satisfy (7), their forced correction
does too, because valuations add. Thus this first interaction can be
resolved without changing the original circle filtration. Equations
(5)--(7) establish local compatibility; they do not establish finiteness
or consistency of an entire global system of such comparisons.

## 5. Constructed local comparisons and the remaining descent problem

Actual local comparisons are now constructed in
[Comparing local generating-family lattices](generating_family_chart_comparisons.md).
For two models centered at the same phase cluster, both \(W_i\) have
zero stalk at the central phase. The Sato triangle then gives the unique
\(\mathbb F_2\)-sheaf isomorphism germ with the prescribed nonzero
microlocal maps. Restriction to a lower collar recovers a unique constant
map \(a_{ij}:V_j\to V_i\) carrying the entire \(W_j\) to \(W_i\).
Its coefficientwise extension \(g_{ij}=a_{ij}\otimes B\) compares the
full periodic lattices.

Charts with different centers can be compared after recentering on any
sufficiently small overlap. Each active quotient between adjacent
constant gap lattices has zero stalk at its central phase, so the same
argument canonically compares those finite-dimensional residue sheaves.
Lifting their bases to bases adapted to the full lattice chains gives
an actual \(K\)-linear comparison of every lattice in the period.

For any finite collection of charts near one common base point, choose
one adapted frame per chart and reuse it for every comparison. The
canonical residue maps and those fixed frames give the strict identity

\[
g_{ij}g_{jk}=g_{ik}.
\tag{8}
\]

The remaining issue is compatibility of these choices across different
base centers. Their ambiguity is the kernel of the lattice-chain
stabilizer acting on its successive graded pieces. It can be nontrivial:
the map \(e_1\mapsto e_1+e_2\) preserves
\(k^2\supset ke_2\supset0\) and is the identity on both graded pieces.
Thus the zero-stalk argument resolves local existence and local
coherence, while a global system satisfying (8) still has to be chosen.

There is a concrete obstruction to obtaining all comparisons by
transporting the original \(\mathbb Z_2\)-lattice maps. Write
\(\mathcal P\) for that arithmetic lattice sheaf and
\(Q=\mathcal P/2\mathcal P\) for its residue. In the cubic
model, the arithmetic involution

\[
\gamma=\operatorname{diag}(-1,1)
\]

preserves every lattice \(W_{\mathbb Z_2}+2\mathbb Z_2^2\), since it is
the identity modulo two. Its action on their periodic residues \(Q\)
has no involutive lift to the fixed model \(F/t^2F\). The elementary
matrix proof is in
[the descent obstruction audit, §§5--6](thimble_descent_obstruction_audit.md).
This rules out a functorial replacement of *all* arithmetic comparisons.
It does not rule out geometric comparisons: \(\gamma\) fails to preserve
the integral sublevel-cohomology line itself.

In the global comparison framework of the short note, the first
compatibility equation is already significant. A full \(F\) supplies

\[
0\longrightarrow Q\longrightarrow F/t^2F
 \longrightarrow Q\longrightarrow0,
\]

with the prescribed period map. Existence of such a normalized extension
requires the class \(c_1(\omega_{Y/X})\bmod2\) to vanish. The local
formula constructs its pieces, but does not itself solve their global
gluing equation; see
[the first-extension calculation](periodic_lattice_completion_and_gluing.md).

## 6. What the generic angle does and does not settle

If a finite directed configuration of comparison trajectories closes to
a cycle \(\gamma\) in \(Y\), and all its actions have direction
\(e^{i\theta}\), then cancellation at its vertices gives

\[
\int_\gamma\eta=e^{i\theta}\sum_e a_e,\qquad a_e>0.
\tag{9}
\]

Choosing \(\theta\) outside the countably many nonzero period directions
excludes every configuration with these properties. To turn this into a
construction one must show that the defects in (8) are represented by
exactly such configurations, and that the required sums and products
have only finitely many contributions at each order in the original
real-action filtration. Local thimbles in different phase spaces do
not supply this identification.

The analogous combination of correction matrices and a finiteness
argument is proved for a class of spectral **curves** in
[Kuwagaki, Theorems 1.3 and 1.7](https://arxiv.org/html/2408.05399v2#S1).
That theorem does not supply the required comparisons for spectral
surfaces.

The angle should therefore remain auxiliary in this attempt. Rotating
the coefficient completion and then forgetting imaginary periods is
not a substitute: a geometric series in a nonzero purely imaginary
period would send an invertible element to zero. The proof, and an
actual global cohomological construction when a proper generating
family is supplied, are recorded in
[the complex-action audit](complex_action_sector_descent.md).

The result of the attempt is an explicit local construction, successful
ramification and interaction checks, and a precise remaining global
descent problem. A Floer-free construction for the given compact
spectral surface is not proved here.
