# First-order quantization of isolated nonnormal spectral cones

Date: 2026-09-05.

**Update, 6 September 2026.** For the quintic, the
[torus-weight argument](quintic_cone_exclusion.md) now excludes all
finite-colength canonical symbols as well, without assuming CM. Its
microlocal application rules out every clean complex rank-one extension
of the whole germ, and fixed-front transfer gives arithmetic exclusion
outside a finite set of residue primes. The calculations in this note
remain the earlier, independent obstruction for the CM modules.

This note gives exact local tests beyond the normal case. For the cones
of degrees 3 through 8 defined below, a character module admits an
integrable first-order quantization precisely in the three cases
\((n,j)=(3,0),(3,1),(4,1)\). These are exactly the zero-defect cases
in this range. Every positive case has an explicit all-orders lift.
The exclusions concern a specified Cohen–Macaulay classical module.
They do not, by themselves, exclude every possible singular microsheaf
or every non-Cohen–Macaulay lattice.

The geometric calculation is in
[monomial_cone_local_defects.md](monomial_cone_local_defects.md).
The exact, dependency-free calculation is
[../tmp/monomial_cone_quantization.py](../tmp/monomial_cone_quantization.py).
Its output, including an exact obstruction certificate for every
negative case, is recorded in
[monomial_cone_quantization_results.json](monomial_cone_quantization_results.json).

## 1. The modules and the finite polarization

For \(n\geq3\), let
\[
Y_n=\{(a,b,c,d)=(u^n,u^{n-1}v,uv^{n-1},v^n)\}\subset\mathbf C^4,
\qquad
\Omega=da\wedge dd-\frac{n}{n-2}db\wedge dc.
\]
The cone is Lagrangian and smooth away from its vertex. Its normalization
is the scalar quotient \(N_n=\mathbf C^2/\mu_n\). It is normal only for
\(n=3\). Write \(\nu:N_n\to Y_n\) for the normalization and put
\[
M_j=\bigoplus_{m\geq0}\mathbf C[u,v]_{nm+j},\qquad
\mathcal M_j=\nu_*\widetilde M_j,
\qquad 0\leq j<n.
\]
The module \(\mathcal M_j\) is Cohen–Macaulay of rank one. Define
\[
x=a+d,\qquad y=b+2c,\qquad
p=\frac{d-a}{2},\qquad q=\frac{n(b-2c)}{4(n-2)}.
\tag{1}
\]
Then \(\Omega=dx\wedge dp+dy\wedge dq\), and projection to \((x,y)\)
is finite of degree \(n\). In particular \(E_j=\pi_*\mathcal M_j\)
is a vector bundle of rank \(n\). Let \(P,Q\) denote multiplication
by \(p,q\) on this bundle. Its Higgs field is
\(P\,dx+Q\,dy\), and \([P,Q]=0\).

Grade \(x,y\) by 1 and grade \(M_j\) so that polynomials of ordinary
degree \(nm+j\) have degree \(m\). Its Hilbert series over
\(S=\mathbf C[x,y]\) is
\[
\sum_{m\geq0}(nm+j+1)t^m
=\frac{(j+1)+(n-j-1)t}{(1-t)^2}.
\tag{2}
\]
The low-degree basis vectors are the \(j+1\) monomials of ordinary
degree \(j\). Complete their multiples by \(x,y\) to a basis in
ordinary degree \(n+j\); the \(n-j-1\) complementary monomials are
the high-degree basis vectors. They have graded degrees 0 and 1,
respectively, and together form an \(S\)-basis. One justification is
that \(x,y\) are a regular sequence on \(M_j\); (2) then computes
\(M_j/(x,y)M_j\), and graded Nakayama gives the asserted basis.

## 2. An exhaustive finite first-order test

Let \(\varepsilon^2=0\). Any flat deformation of the locally free
module \(E_j\) to \(\mathbf C[\varepsilon]/(\varepsilon^2)\) is
locally free and has a frame lifting the chosen one. In that frame
every holomorphic \(\varepsilon\)-connection reducing to the given
Higgs field has operators
\[
D_x=P+\varepsilon(\partial_x+A),\qquad
D_y=Q+\varepsilon(\partial_y+B).
\]
Its integrability equation is
\[
C(A,B):=[A,Q]+[P,B]
=R:=-(\partial_xQ-\partial_yP).
\tag{3}
\]
Initially \(A,B\) may be arbitrary holomorphic matrices.

Give an entry from a basis vector of grade \(g_s\) to one of grade
\(g_t\), with polynomial coefficient of degree \(d\), operator weight
\(d+g_t-g_s\). Both \(P,Q\) have weight 1, while \(R\) has weight 0.
Taking weight 0 in (3) retains only the weight \(-1\) parts of
\(A,B\). Since \(g_s,g_t\in\{0,1\}\) and \(d\geq0\), these parts
are precisely the **constant maps from the high-degree subspace to
the low-degree subspace**. Taylor expansion gives the same conclusion
for holomorphic or formal power-series matrices. Thus no nongraded
first-order solution escapes this test.

Conversely, if constant matrices of this block form solve (3), then
\(AB=BA=0\), and their derivatives vanish. Consequently
\[
\nabla_x=P+\hbar(\partial_x+A),\qquad
\nabla_y=Q+\hbar(\partial_y+B)
\tag{4}
\]
commute exactly, over \(\mathbf C[[\hbar]]\). First-order solvability
for these modules is therefore equivalent to all-orders solvability.

Equation (3) is a finite rational linear system with
\(2(j+1)(n-j-1)\) unknowns. The multiplication matrices are computed
by expanding homogeneous polynomials in \(u,v\), so no numerical
approximation enters.

## 3. Results and independently checkable certificates

Exact elimination gives the following classification in the stated range:

| Degree \(n\) | Values of \(j\) admitting a connection |
| --- | --- |
| 3 | 0, 1 |
| 4 | 1 |
| 5, 6, 7, 8 | none |

The program checks the defining multiplication identities by substitution
in \(u,v\), verifies \([P,Q]=0\), and, in the positive cases, verifies
both coefficients of the full curvature of (4). In every negative case
the recorded certificate is a rational linear functional \(\Phi\) on
matrix coefficients such that
\[
\Phi(C(A,B))=0\quad\text{for all allowed }A,B,
\qquad \Phi(R)\ne0.
\tag{5}
\]
This checks inconsistency directly, independently of the elimination
routine's reported rank. Both the grading argument and all 33 cases
were independently audited.

Here are all five certificates for \(n=5\). Matrix indices begin at zero;
\([H_{ab}]_m\) denotes the coefficient of the monomial \(m\) in
the indicated entry. For \(j=0,1,2,3,4\), the ordered high-degree
bases used after the low-degree monomials are respectively
\[
(u^5,u^4v,u^3v^2,u^2v^3),\quad
(u^6,u^5v,u^3v^3),\quad
(u^7,u^6v),\quad (u^8),\quad ().
\]

| \(j\) | \(\Phi(H)\) | \(\Phi(R)\) |
| --- | --- | --- |
| 0 | \(-30[H_{00}]_1+31[H_{01}]_x+31[H_{02}]_y+4[H_{12}]_1+8[H_{21}]_1\) | \(512/93\) |
| 1 | \(-[H_{01}]_1+2[H_{02}]_y+4[H_{04}]_y\) | \(1/3\) |
| 2 | \(8[H_{00}]_1-[H_{01}]_1+2[H_{03}]_y+8[H_{04}]_y\) | \(1/3\) |
| 3 | \(-2[H_{10}]_1+[H_{12}]_1\) | \(2/3\) |
| 4 | \(-[H_{00}]_1\) | \(4/31\) |

For example, for \(j=1\), write
\[
a=A_{02},\quad b=A_{03},\quad c=A_{04},\qquad
u=B_{02},\quad v=B_{03},\quad w=B_{04}.
\]
Three entries of (3), after clearing denominators, require
\[
\begin{aligned}
5a+3v&=5,\\
-165a+40b+10c+48u-99v-48w&=-166,\\
160a-20b-5c-24u+96v+24w&=176.
\end{aligned}
\tag{6}
\]
The second equation plus twice the third gives
\(31(5a+3v)=186\), contradicting the first. The other six allowed
entries do not occur in these three equations.

For the positive nonnormal case \((n,j)=(4,1)\), take the ordered
basis \((u,v,u^5,u^4v)\). The solution is
\[
A=\begin{pmatrix}
0&0&9/10&0\\0&0&0&2/5\\0&0&0&0\\0&0&0&0
\end{pmatrix},\qquad
B=\begin{pmatrix}
0&0&0&1/5\\0&0&-2/5&0\\0&0&0&0\\0&0&0&0
\end{pmatrix}.
\tag{7}
\]
Here \(P,Q\) are, as above, multiplication by the explicitly specified
polynomials in (1). The command
`python3 tmp/monomial_cone_quantization.py --detail 4,1`
prints these multiplication matrices and verifies (3) and (4).

## 4. Relation with the numerical defect

The separately computed isolated correction is
\[
d_j=\frac{(j-(n-2)/2)^2}{2n}+\frac{n-4}{24}
=\frac{(n-1)(n-3)-3j(n-2-j)}{6n}.
\tag{8}
\]
It vanishes in exactly the three positive cases above and is strictly
positive for every \(j\) when \(n\geq5\).
Thus first-order quantizability is equivalent to \(d_j=0\) for these
33 explicitly checked modules. Equation (8) holds for every \(n\),
but we have not proved the quantization classification for every \(n\).
The computation is evidence for, not a proof of, that extrapolation.

## 5. Why excluding all characters is stronger than excluding a chosen line

Every coherent rank-one Cohen–Macaulay module on the germ of \(Y_n\)
is one of the \(\mathcal M_j\). To see this, pull it to the finite
normalization and take its reflexive hull. The resulting rank-one
reflexive module agrees with the original one off the vertex; both
pushforwards have depth two, so Hartogs extension identifies them.
Rank-one reflexive modules on the scalar quotient are the character
modules: their reflexive pullbacks to \(\mathbf C^2\) are free, and
a generator can be chosen equivariant by averaging over \(\mu_n\)
in the character of its fiber at the origin. Descent then gives \(M_j\).
This argument uses a coherent extension and does not assume that every
analytic line bundle on a punctured surface has such an extension.

Consequently, in the finite cotangent coordinates (1), none of the
cones \(Y_5,Y_6,Y_7,Y_8\), with their reduced multiplicity-one spectral
cycle, is the local central spectrum of an integrable first-order
connection on a vector bundle. Indeed, the central spectral sheaf is
Cohen–Macaulay because its finite pushforward is a vector bundle.
Generic multiplicity one makes it a rank-one module over the reduced
spectral ring: an element of the reduced defining ideal acts by zero
generically, hence by zero on a torsion-free base bundle. The preceding
classification and the obstruction certificates apply.

In particular such a **whole local spectral cycle**, in these cotangent
coordinates, cannot arise from the Higgs bundle of a semisimple complex
local system on a smooth projective surface. A harmonic metric supplies
the actual holomorphic family
\[
\bar\partial_\lambda=\bar\partial_E+\lambda\theta^{\dagger},
\qquad \nabla_\lambda=\lambda\partial_H+\theta,
\]
whose reduction modulo \(\lambda^2\) contradicts the local obstruction.
See [Simpson, Section 4](https://arxiv.org/pdf/alg-geom/9604005).
No gluing of independently chosen local deformations is needed for
this necessary condition.

The conclusion is unchanged by a linear symplectic change of the ambient
coordinates and does not require the original spectral projection to be
(1). Here the preservation of the classical module matters. Apply the
finite-projection equivalence to the actual formal connection to obtain
a coherent, \(\hbar\)-flat cotangent quantization lattice. In the
symmetric Moyal presentation a linear symplectic map acts on the algebra;
conversion to the normally ordered cotangent product is an equivalence
equal to the identity modulo \(\hbar\). Thus the transported lattice
has the transported classical module, without a character shift.
Its support is finite under (1), and finite-projection equivalence gives
a base-coherent formal connection again. Its central module is free
over the new base by the Cohen–Macaulay property, so the formal base
module is locally free by \(\hbar\)-flatness, \(\hbar\)-adic completeness,
and Nakayama. The obstruction applies.
The required lattice equivalences and their compatibility with reduction
modulo \(\hbar\) are
[Petit, Propositions 3.13, 3.15–3.16](https://orbilu.uni.lu/bitstream/10993/19310/1/codim3v36arxiv.pdf).
Remark 3.21 and Appendix Proposition 8.5 allow restriction to an isolated
phase-space germ and a sufficiently small finite projection. This also
permits other spectral points over the same base point, provided no
other component meets the chosen germ at its vertex.

This calculation alone does not exclude these germs from spectra of
\(p\)-adic local systems. For the quintic, the separate argument linked
in the update above now supplies a fixed-model large-prime exclusion.
The other exclusions in this note still require an arithmetic comparison.
Nor does the argument apply componentwise when several spectral
components meet at the same phase-space point: the restriction of the
total coherent spectral module to one component need not be
Cohen–Macaulay. The unrestricted realization goal remains open here.
