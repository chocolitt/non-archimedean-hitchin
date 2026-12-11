# Comparisons of generating families and their periodic lattices

September 1, 2026. Source audit and explicit comparison formulas.

The useful comparison acts on a diagram of relative cohomology groups,
including its bottom group. Coordinate changes and quadratic stabilization
provide such comparisons. Their composition can be checked before adjoining
the formal parameter. The characteristic-two vanishing-cycle theorems give
additional independence and coherence on the microlocal side; for a common
central cluster the separate Sato/zero-stalk comparison recovers the ambient
map after shrinking.

## 1. A map on the full lattice

Let a holomorphic generating family \(G_i(x,z)\), with \(m_i\) auxiliary
complex variables, be equipped with a Milnor domain \(D_i\) and a real
phase window. Put

\[
A_{i,x,s}=\{z\in D_i:\operatorname{Re}G_i(x,z)\leq s\},\qquad
V_i=H^{m_i}(D_i,A_{i,x,s_-};k),\qquad
W_i(s)=H^{m_i}(D_i,A_{i,x,s};k)\subset V_i.
\tag{1}
\]

Here \(k=\mathbb F_2\). The local Milnor calculation supplies the inclusion
in (1), concentration in the displayed degree, and local constancy of
\(V_i\). We use the prescribed closed-level convention. Set

\[
B=k[[t]],\quad K=k((t)),\qquad
\mathcal L_i(s)=W_i(s)\otimes_k B+t(V_i\otimes_kB)
                  \subset V_i\otimes_kK.
\tag{2}
\]

Suppose first that the auxiliary dimensions agree and there is a fibered
diffeomorphism \(h_{ij}:D_i\to D_j\), over the base overlap, satisfying

\[
G_j\circ h_{ij}=G_i+c_{ij},\qquad
h_{ij}(A_{i,x,s})=A_{j,x,s+\operatorname{Re}c_{ij}}.
\tag{3}
\]

The second identity includes the bottom and top of the chosen window.
After translating the phase coordinate, assume \(\operatorname{Re}c_{ij}=0\).
Pullback along the inverse gives a map of the entire diagram (1):

\[
a_{ij}=(h_{ij}^{-1})^*:V_i\xrightarrow{\sim}V_j,
\qquad a_{ij}(W_i(s))=W_j(s).
\tag{4}
\]

Consequently the required comparison is simply

\[
g_{ij}=a_{ij}\otimes 1:\mathcal L_i\xrightarrow{\sim}\mathcal L_j.
\tag{5}
\]

No complement to \(W_i(s)\) is chosen. Formula (5) is a map of ambient
\(B\)-sheaves, including the generization maps, and becomes a map of
\(K\)-local systems after inverting \(t\).

If \(h_{jk}h_{ij}=h_{ik}\), contravariant functoriality of cohomology gives
\(a_{jk}a_{ij}=a_{ik}\), hence \(g_{jk}g_{ij}=g_{ik}\). The same conclusion
holds if these two maps of pairs are homotopic through maps preserving
every member of the filtration. A homotopy is enough because the resulting
maps are taken in ordinary cohomology. At the chain level, parameterized
maps give the corresponding homotopies and higher coherences.

In sheaf-kernel language, (3) uses the constant sheaf on the graph of
\(h_{ij}\). Composition of these graph kernels is the kernel of the
composite map. This is a direct realization of (4), rather than a new
existence assertion.

## 2. Producing phase-preserving coordinate changes

One constructive method is a Moser argument. Let \(G_a(x,z)\),
\(0\leq a\leq1\), be a family generating a fixed parametrized Legendrian,
with relative critical locus first made independent of \(a\). Because the
critical values are fixed, \(\partial_aG_a\) vanishes on this locus. If
the equations \(\partial_{z_\ell}G_a=0\) cut it out transversely, division
by these equations gives

\[
\partial_aG_a+\sum_\ell b_\ell(x,z,a)\partial_{z_\ell}G_a=0.
\tag{6}
\]

Integrating the vertical vector field \(\sum b_\ell\partial_{z_\ell}\)
produces \(G_a\circ h_a=G_0\). Locally this is an analytic construction
when the data and parameter dependence are analytic. To use a prescribed
whole Morse window, either transport its domain by \(h_a\), or extend the
vector field through its regular collars with no boundary critical events.
This last instruction is part of constructing maps of the pairs in (1).

The real smooth argument, including its global extension under fiberwise
tameness, is [Courte–Shende, Proposition 2.23](https://arxiv.org/html/2606.00687#S2).
The classical stable equivalence theorem for Lagrangian-map germs is in
[Arnol'd–Givental, *Symplectic Geometry*, Chapter III, §1.4, printed
pp. 93–94](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/arnogive.pdf).
It identifies Lagrangian equivalence with stable fibered \(R^+\)-equivalence;
§1.5 explicitly includes the holomorphic case. For the present application
one retains the fixed base identification and the specified primitive,
so the actual comparison used must satisfy (3).

There is also a concrete elimination step. Suppose \(H(x,z,w)\) has
invertible \(w\)-Hessian along \(\partial_wH=0\). Solve
\(w=w(x,z)\) and set \(G(x,z)=H(x,z,w(x,z))\). The holomorphic Morse
lemma with parameters supplies new vertical coordinates in which

\[
H=G+w_1^2+\cdots+w_e^2.
\tag{7}
\]

Thus elimination of nondegenerate auxiliary variables reduces exactly to
the stabilization operation below. It leaves the original real phase on
the critical locus unchanged.

## 3. Quadratic stabilization gives an ambient comparison

For \(q(w)=\sum_{\ell=1}^e w_\ell^2\), its real part has real Morse
index \(e\). The relative Thom isomorphism, with the degree shift by
\(e\), compares the normalized relative-cohomology diagrams of \(G\)
and \(G+q\). Choose the stabilized Morse pairs compatibly; the Thom map
then commutes with the maps for all \(s\), including \(s_-\). It therefore
gives (4) and (5), with the different auxiliary dimensions accounted for.

This statement also has a full-sheaf formulation. For a fiberwise tame
real generating function \(u\), let \(\mathsf S(u)\) denote its sublevel
cohomology sheaf after the constant negative-end contribution and the
Morse degree have been normalized. [Courte–Shende, Definition 3.8,
Lemma 3.13 and Corollary 3.14](https://arxiv.org/html/2606.00687#S3.SS4)
construct it on the actual base times \(\mathbb R\) and prove

\[
\mathsf S(u\oplus v)\simeq\mathsf S(u)\star\mathsf S(v),\qquad
\mathsf S(u\oplus xy)\simeq\mathsf S(u).
\tag{8}
\]

The product \(\star\) convolves in the real phase coordinate. Their
half-dimension shift has zero change for a split quadratic form. Since
\(\operatorname{Re}q\) is a sum of such forms, (8) implements (7) on the
full normalized sheaf. Evaluation in the endpoint collars recovers the
endpoint comparison. Raw, unnormalized sublevel cohomology is not invariant
under stabilization; the relative normalization is essential.

Over \(k\), the Thom orientation line of a real vector bundle has its
canonical mod-two generator. Iterated stabilization is coherent because
the Thom class for a direct sum is the product of the Thom classes.
Equivalently, iterated use of (8) is compatible with the associativity of
convolution. Permuting stabilizing factors introduces no sign over \(k\).

## 4. A useful explicit overlap cocycle

Suppose a directed system of generating charts is arranged so that

\[
G_j=G_i\oplus q_{ij},\qquad
q_{ik}=q_{ij}\oplus q_{jk}
\tag{9}
\]

on the indicated overlaps. Then define \(a_{ij}\) by the Thom comparison
and use (5). The direct-sum identity of Thom classes proves the triple
overlap identity directly. With intervening coordinate changes, compose
(4) with these Thom maps. A common stabilized refinement of three charts
gives the same cancellation proof whenever the comparisons to the
refinement preserve the chosen filtered pairs.

Equation (9) is the concrete cocycle in [Abouzaid–Courte–Guillermou–Kragh,
Definition 2.9](https://arxiv.org/html/2011.13178#S2.SS1). Their Theorem 2.13
is a criterion for the existence of twisted generating functions in terms
of the stable Gauss map. These functions can be only semilocal. Theorem D
supplies additional control for closed exact cotangent Lagrangians. Neither
statement alone provides the full periodic Morse-window system in this
problem.

Changing a real lift by an integer is handled using the existing deck
identification \(\mathcal L(s+1)=t\mathcal L(s)\). Replacing the actual
cut, so that some critical values cross the endpoint, also changes the
bottom space in (1). In that situation one uses the separately constructed
recentring comparison; it is not just a new application of (5) with the
same \(V\).

## 5. What the vanishing-cycle coherence theorems supply

Let \(\Phi:U\hookrightarrow V\) be a closed embedding of smooth complex
spaces with \(f=g\Phi\), inducing an isomorphism
\(\operatorname{Crit}(f)\simeq\operatorname{Crit}(g)\) as critical schemes.
[Brav–Bussi–Dupont–Joyce–Szendrői, Theorem 5.4](https://arxiv.org/pdf/1211.3259)
gives

\[
\Theta_\Phi:\operatorname{PV}_{U,f}
 \xrightarrow{\sim}\Phi^*\operatorname{PV}_{V,g}\otimes_{\mathbb Z/2}P_\Phi,
\tag{10}
\]

where \(P_\Phi\) records square roots of the determinant of the normal
quadratic form. Their composition formula is

\[
(1\otimes\Xi_{\Psi,\Phi})\Theta_{\Psi\Phi}
  =(\Phi^*\Theta_\Psi\otimes1)\Theta_\Phi.
\tag{11}
\]

The twisting sign representation is trivial over \(k\). Example 2.14
explicitly states that the quadratic identification is canonical in
characteristic two. Theorem 3.1 identifies the ambiguity between
critical-locus-fixing symmetries with a sign, again trivial over \(k\).
Theorem 5.4 also includes the complex analytic setting.

These are theorems about vanishing cycles on the **absolute** critical
locus. In a generating family the equations are the **relative** critical
equations \(\partial_zG=0\). Applying (10) to a transverse Morse test, or
establishing its parameter version, connects it to the microlocal
comparison. The theorem as stated does not identify arbitrary diagrams
(1) merely from their individual vanishing-cycle groups.

For a single common central phase cluster, the Sato/zero-stalk argument
provides the additional ambient comparison after shrinking. Thus the
last observation is not an obstruction to that local comparison. The
extra bookkeeping concerns splitting into different clusters, changing
bottom cut, and compatibility of those changes.

[Bussi, *Categorification of Lagrangian intersections*, Proposition 2.2,
Proposition 2.3 and §2.3](https://arxiv.org/pdf/1404.1329) supplies a useful
model: two polarizations are compared through a third chart, using
\(\Theta_{\Phi_j}^{-1}\Theta_{\Phi_i}\); a fourth polarization proves
independence, and a common auxiliary polarization makes the triple
composition cancel. The resulting sheaf lives on the fixed Lagrangian
intersection. Its coefficient assumptions include \(\mathbb F_2\).

[Gunningham–Safronov, *Deformation quantization and perverse sheaves*,
Theorem E / 8.9](https://arxiv.org/html/2312.07595) identifies a microsheaf
Hom with the vanishing-cycle sheaf of a holomorphic Legendrian
intersection, assuming square-root orientation data. Its stated
coefficient field is \(\mathbb C\). The introduction distinguishes the
microsheaf category over general coefficient rings from the expected
integral extension of that comparison. Thus it does not supply an
additional characteristic-two full-window map beyond the operations above.

## 6. A constructive crossing operation

One further operation is useful when comparing presentations. For two
crossing front branches, an ambient sheaf is a bicartesian square of
stalk complexes. If three regions give \(U\to V\to X\), constructing the
fourth region means constructing \(W\) and a square with

\[
X\simeq V\mathop{\oplus}\limits_U W.
\tag{12}
\]

[Courte–Shende, §5.4, Lemmas 5.17–5.20](https://arxiv.org/html/2606.00687#S5.SS4)
describes this problem by splittings and their parameterized extensions.
This is an actual ambient operation. When a comparison is obtained by
moving fronts, one must transport the full square, not just its two Morse
quotients.

The concrete comparisons available for the present construction are
therefore maps of filtered Morse pairs, their Thom stabilizations, the
common-cluster ambient comparison, and the separately normalized changes
of cut. Formula (5) turns a compatible system of these ordinary
cohomological comparisons into the desired \(B\)-lattice comparisons.
