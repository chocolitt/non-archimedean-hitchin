# Global correction of generating-family comparisons

September 1, 2026.

This note carries the proposed scattering argument through its formal
algebraic part. The local comparison groups admit a complete filtration
equivalent to the original \(t\)-adic filtration. On a fixed finite
cover with finite cellular coefficient data, correcting their cocycle
is an explicit sequence of finite linear systems with liftable edge
entries. What is not supplied by a generic angle is the
solvability of those systems. Two examples below show exactly why the
suggested acyclicity argument does not supply that missing assertion.

Throughout \(k=\mathbf F_2\), \(B=k[[t]]\), \(K=k((t))\). The local lattice
models and their actual pairwise comparisons are those in
[the chart-comparison note](generating_family_chart_comparisons.md).

## 1. An intrinsic sheaf of positive endomorphisms

The ideal used below is defined before choosing a center or ordering
its phase values. On a chart carrying a full periodic lattice \(L_i\),
let

\[
 \mathscr A_i(U)
   =\operatorname{End}_{B\text{-sheaves on }U\times S^1}
                         (L_i|_{U\times S^1}).
 \tag{1a}
\]

Localization identifies such an endomorphism with a locally constant
\(K\)-matrix preserving all the lattices. Let
\(\pi_Y:Y\to X\), restricted over this chart, and define

\[
 \mathscr J_i
   =\ker\!\left(\mathscr A_i
        \longrightarrow \pi_{Y*}
               \mathcal End_k(\mu L_i)\right)
   =\ker\!\left(\mathscr A_i\longrightarrow\pi_{Y*}k_Y\right).
 \tag{1b}
\]

The arrow takes the induced action on the normalized microstalks.
Their endomorphism sheaf is canonically \(k_Y\); no choice of a
generator is needed to define their scalar endomorphisms.
Thus \(\mathscr J_i\) is an actual sheaf of two-sided ideals.
Any actual comparison \(g_{ij}\) satisfies

\[
 g_{ij}\mathscr J_jg_{ij}^{-1}=\mathscr J_i.
 \tag{1c}
\]

In particular this definition is compatible with a change of center.
The phase-chain description below is a computation of its stalks,
not a separate definition depending on a chosen partition.

Near a fixed base point, choose a cut outside the central phase values.
The constant lattices in the gaps form a periodic chain

\[
 \Lambda^0\supset\Lambda^1\supset\cdots
 \supset\Lambda^q=t\Lambda^0,\qquad q\le r.
 \tag{1}
\]

Write \(A=(\mathscr A_i)_x\) and \(J=(\mathscr J_i)_x\), viewed inside
\(M=\operatorname{End}_B(\Lambda^0)\).
Then \(J\) consists exactly of endomorphism germs acting as zero
on every quotient \(\Lambda^{a-1}/\Lambda^a\). Equivalently,

\[
 u\Lambda^{a-1}\subset\Lambda^a\quad(1\le a\le q).
 \tag{2}
\]

Here is the justification. On the window around a central phase,
the recentered residue \(W_a=L_i/\Lambda^a\) is an ordinary finite
\(k\)-sheaf with zero stalk at that phase. An endomorphism in (1b)
acts microlocally as zero on \(W_a\). The injective part of the
zero-stalk Sato comparison therefore says that its endomorphism
germ on \(W_a\) is zero. On the lower collar this is exactly the
zero action on \(\Lambda^{a-1}/\Lambda^a\). Conversely, zero action
on these quotients gives zero action on each \(W_a\), hence on all
microstalks. This proves (2).

Since \(k^\times=\{1\}\), every automorphism induces the identity
on the microstalks. The bounds below then show that the automorphism
sheaf is \(1+\mathscr J_i\).

There are two useful elementary bounds:

\[
 tM\subset J,\qquad J^q\subset tM.
 \tag{3}
\]

For the first, every lattice of the selected period is between
\(t\Lambda^0\) and \(\Lambda^0\). A matrix in \(tM\) sends all of them
into \(t\Lambda^0\), and kills all the quotients in (1).
For the second, each factor of \(J\) advances one step in (1), so a
product of \(q\) factors sends \(\Lambda^0\) into \(t\Lambda^0\).
Consequently

\[
 t^nM\subset J^n,\qquad J^{rn}\subset t^nM.
 \tag{4}
\]

These are also local **sheaf** bounds. Choose one cut avoiding all
phases throughout a small spatial neighborhood, so that \(\Lambda^0\)
and its matrix sheaf \(M\) are constant there. At every nearby point,
the central partition may change but its length remains at most
\(r\). The stalkwise bounds therefore imply
\(tM\subset\mathscr J_i\) and
\(\mathscr J_i^r\subset tM\) on that neighborhood. Taking sheaf
powers commutes with taking stalks, because multiplication and finite
sums do. This supplies uniform local bounds across ramification.

Thus the powers of \(\mathscr J_i\) and the original powers of \(t\)
define the same topology. In particular \(J\) is topologically nilpotent and

\[
 (1+u)^{-1}=\sum_{\nu\ge0}(-u)^\nu\qquad(u\in J)
\]

converges in the original coefficient ring. In characteristic two the
signs disappear. The algebraic group operations give

\[
 [1+J^a,1+J^b]\subset 1+J^{a+b},
 \qquad
 (1+J^n)/(1+J^{n+1})\simeq (J^n/J^{n+1},+).
 \tag{5}
\]

Each quotient is finite dimensional over \(k\): it is killed by \(t\),
and (4) bounds it by finite matrix quotients.
No logarithm, exponential series, or division by \(2\) is used.

### Constructibility of the ideal and its quotients

On the same safe-cut neighborhood put
\(V=\Lambda^0/t\Lambda^0\) and
\(W=L_i/t\Lambda^0\) over one period. This is a finite-dimensional
constructible sheaf \(W\subset V\), equal to \(V\) on its bottom
collar. Let \(\mathscr C\subset\operatorname{End}_k(V)\) be its
algebra of endomorphisms, identified with their constant bottom-collar
matrices, and let \(\mathscr D\subset\mathscr C\) be the kernel of
their microlocal action. Both are constructible sheaves on the spatial
base: they are obtained from finite constructible Hom sheaves over
the period by proper projection and kernels.

Reduction of matrices modulo \(t\) gives

\[
 \mathscr A_i=\operatorname{red}^{-1}(\mathscr C),\qquad
 \mathscr J_i=\operatorname{red}^{-1}(\mathscr D).
 \tag{5a}
\]

Indeed a matrix preserves \(L_i\) exactly when its reduction preserves
\(W\), and its action on the microstalks is the action induced on this
finite quotient. The preceding stalk computation gives
\(\mathscr D^r=0\).

Choose a finite stratification adapted to \(\mathscr C,\mathscr D\)
and the local models. Powers, images, and quotients are constructible
for that same stratification. It follows from (5a) and the finite
matrix quotients in (4) that every
\(\mathscr J_i^n/\mathscr J_i^{n+1}\) is a finite constructible
\(k\)-sheaf on this common stratification. Finitely many safe-cut
charts suffice on compact \(X\). Thus the change of phase partition
does not invalidate either the sheaf filtration or the finite
cellular calculation below.

### Relation to the original real action

In a split frame with sheet heights \(f_i\), write

\[
 L_s=\bigoplus_i t^{\lfloor s-f_i\rfloor+1}Be_i.
\]

The root operation \(e_j\mapsto e_j+t^n e_i\) has real filtration
gain

\[
 n+f_i-f_j.
 \tag{6}
\]

Preserving all lattices means this gain is nonnegative. Acting
trivially on the phase-graded pieces requires a strictly positive
gain, including when two central heights agree. On the regular
full-flag locus, this gives the usual strict triangular matrices
modulo \(t\). For example, if \(f_1<f_2\) within one period, both
\(I+E_{21}\) and \(I+tE_{12}\) are allowed.

Thus an allowed operation need not have a positive power of \(t\)
in every entry. The ideal \(J\) handles these order-zero triangular
operations: at most \(r-1\) can occur in a nonzero matrix word before
one full power of \(t\) is forced by (4). This remains a uniform
algebraic bound near ramification, where the real gains of individual
operations may tend to zero.

## 2. A finite correction algorithm

Fix a finite cover \(\mathfrak U=(U_i)\) carrying local models \(L_i\)
and genuine comparisons on the full overlaps,
\(g_{ij}:L_j|_{U_{ij}}\to L_i|_{U_{ij}}\), with
\(g_{ii}=1\) and \(g_{ji}=g_{ij}^{-1}\).
Choose a safe time cut and a frame of the constant matrix sheaf
\(\mathscr M_i=\operatorname{End}_B(\Lambda_i^0)\) on each \(U_i\).
Assume finite cellular presentations of the constructible coefficient
sheaves on this cover and its intersections; these presentations
compute their spaces of sections and restriction maps by finite
linear constraints. This is an assumption on the fixed presentation,
not an assertion that every contractible intersection is acyclic for
every constructible sheaf.

In this section \(J_i\) denotes the intrinsic sheaf \(\mathscr J_i\)
of (1b), rather than only one of its stalks.

Let

\[
 c_{ijk}=g_{ij}g_{jk}g_{ik}^{-1}\in 1+J_i.
 \tag{7}
\]

Although the \(g_{ij}\) need not satisfy a cocycle, they induce genuine
transition maps on

\[
 \mathcal A_n=J_i^n/J_i^{n+1}.
 \tag{8}
\]

Indeed two successive conjugations differ from the third by
conjugation by \(c_{ijk}\). Conjugation by \(1+J_i\) acts trivially on
(8), by (5). Thus these additive coefficient sheaves descend before
the full lattice cocycle has been solved. Write \(\phi_{ij}\) for
their transition maps. Further corrections by \(1+J_i\) leave these
transitions unchanged.

Suppose previous corrections have made (7) lie in \(1+J_i^n\). Put

\[
 a^{(n)}_{ijk}=(c_{ijk}-1)\bmod J_i^{n+1}.
\]

Associativity on a quadruple overlap says

\[
 c_{ijk}c_{ikl}
   =\operatorname{Ad}(g_{ij})(c_{jkl})\,c_{ijl}.
\]

Reducing gives

\[
 \delta a^{(n)}=0.
 \tag{9}
\]

Choose genuine sections \(b_{ij}\in\Gamma(U_{ij},J_i^n)\) only for
\(i<j\), and set

\[
 g'_{ij}=(1+b_{ij})g_{ij},\qquad
 g'_{ji}=(g'_{ij})^{-1},\qquad g'_{ii}=1.
\]

Thus reverse edges are defined by exact inverses, not chosen
independently. If expressed as a left correction, the reverse entry is

\[
 b_{ji}=g_{ji}\bigl((1+b_{ij})^{-1}-1\bigr)g_{ij}
       \in\Gamma(U_{ij},J_j^n).
\]

Its leading class is \(-\phi_{ji}\overline b_{ij}\).
For \(i<j<k\), modulo \(J_i^{n+1}\) the new defect is

\[
 a^{(n)}_{ijk}
   +\overline b_{ij}+\phi_{ij}\overline b_{jk}
   -\overline b_{ik}.
 \tag{10}
\]

Here \(\overline b\) denotes the class in \(\mathcal A_n\).
Since \(k=\mathbf F_2\), cancellation requires

\[
 \delta\overline b^{(n)}=a^{(n)}
 \quad\text{in }\check C^2(\mathfrak U,\mathcal A_n).
 \tag{11}
\]

The liftability requirement in this equation cannot be omitted:
a surjection of sheaves \(J_i^n\to\mathcal A_n\) need not be
surjective on sections over an overlap.

### Finite spaces of genuinely liftable corrections

The bounds (4) give
\(t^{n+1}\mathscr M_i\subset J_i^{n+1}\subset J_i^n\).
Consequently there is a finite constructible sheaf and a quotient map

\[
 \mathscr R_{i,n}:=J_i^n/t^{n+1}\mathscr M_i
       \subset\mathscr M_i/t^{n+1}\mathscr M_i,\qquad
 \rho_{i,n}:\mathscr R_{i,n}\longrightarrow\mathcal A_n.
 \tag{11a}
\]

Every section of \(\mathscr R_{i,n}\) on an overlap has an actual
lift to \(J_i^n\) on that same overlap. To see this, use the fixed
frame of \(\mathscr M_i\) and lift each truncated matrix entry to
its polynomial representative of degree at most \(n\). This gives
a \(k\)-linear section of the constant-sheaf quotient
\(\mathscr M_i\to\mathscr M_i/t^{n+1}\mathscr M_i\);
it need not be \(B\)-linear. At every stalk, the chosen polynomial
matrix differs from some lift in \(J_i^n\) by an element of
\(t^{n+1}\mathscr M_i\subset J_i^n\).
It therefore belongs to \(J_i^n\) at every stalk, hence is a
section of \(J_i^n\) on the full overlap.

Put

\[
 S_{ij,n}=\Gamma(U_{ij},\mathscr R_{i,n}),\qquad
 I_{ij,n}=\operatorname{im}\!\left(
 S_{ij,n}\xrightarrow{\rho_{i,n}}
          \Gamma(U_{ij},\mathcal A_n)\right),\quad i<j.
 \tag{11b}
\]

The image \(I_{ij,n}\) is exactly the image of genuine
\(J_i^n\)-sections in \(\Gamma(U_{ij},\mathcal A_n)\).
Thus the precise finite correction problem on this cover is

\[
 \boxed{\quad D_n(s)=a^{(n)},\qquad
 D_n=\delta\circ\rho:
 \bigoplus_{i<j}S_{ij,n}
 \longrightarrow
 \bigoplus_{i<j<k}\Gamma(U_{ijk},\mathcal A_n).\quad}
 \tag{11c}
\]

All these spaces are finite dimensional over \(k\), with section
spaces and restriction maps computed from the assumed finite
presentations. The polynomial lifts turn a solution of (11c) into
actual corrections on the original overlaps. No acyclicity or
section-surjectivity assumption is hidden in this step.

The exact obstruction for this fixed cover is membership of
\(a^{(n)}\) in \(\operatorname{im}D_n\). A failed system has a
finite certificate: a linear functional on the target of \(D_n\)
which kills its image but does not kill \(a^{(n)}\).

There is also the coarser sheaf-cohomological obstruction

\[
 [a^{(n)}]_{\mathrm{sh}}\in H^2(X,\mathcal A_n),
 \tag{12}
\]

the image of the ordinary Čech class under the comparison map.
For the fixed lower-order descent data, its vanishing is necessary
for lifting after allowing refinement. It is not asserted to be
sufficient for solving (11c) on this cover. In particular we do not
identify Čech cohomology with sheaf cohomology without a verified
acyclic resolution. Refining the cover separately at every order
would require an additional argument to obtain compatible full
comparison maps; that argument is not part of the construction here.

### Convergence if the equations are solved

**Fixed-cover gluing statement.** Suppose (11c) can be solved
successively for every \(n\ge1\), using the same finite cover and
the actual corrections just constructed. Then the corrected
comparisons converge to an exact cocycle and glue the \(L_i\) to
an ordinary global \(B\)-lattice sheaf. Its localization is the
global \(K\)-local system obtained by gluing the localizations.

Indeed the correction at step \(n\) lies in \(1+J^n\), hence in
\(1+t^{\lfloor n/r\rfloor}M\). There are finitely many overlaps,
with finite component data, and finitely many corrections at each
order. The cumulative matrices and their inverses therefore
converge in the local \(K\)-matrix spaces. The limits preserve
the closed \(B\)-lattices at every stalk. Inverse-edge identities
hold at every stage and pass to the limit, while the triple
defects tend to zero by the same bound. This gives the exact
cocycle and ordinary sheaf gluing.

To determine the result modulo a fixed power \(t^N\), only finitely
many correction stages can contribute. The convergence uses the
original real-period parameter throughout. This proves that a
successful fixed-cover tower constructs a global sheaf; it does
not prove that the restricted equations (11c) are solvable.

## 3. The branch data must be included before scattering

The Airy ordered cycle bases change by

\[
 H=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad H^3=I.
\]

This matrix is not a positive nilpotent correction: \(H-I\) is
invertible over \(k\). It is a change of coordinates for the
already constructed branch model. The exact Airy square and these
cyclic basis identifications must be incorporated into the initial
comparisons. Only their remaining automorphism defects lie in
\(1+J\).

The shared-index relation

\[
 U_{12}(a)U_{23}(b)
   =U_{23}(b)U_{13}(ab)U_{12}(a)
 \tag{13}
\]

is compatible with the filtration: the two gains (6) add to the
gain of the third operation. It is one local correction relation,
not a complete presentation of all global defects.

In particular, opposite root operations also generate diagonal
terms. Over \(B\), direct multiplication gives

\[
 [I+tE_{12},\,I+E_{21}]
 =\begin{pmatrix}
     1+t+t^2&t^2\\
     t&1+t
   \end{pmatrix}.
 \tag{14}
\]

This lies in \(1+J^2\), as required by (5). It shows why the full
filtered matrix group, or an explicitly closed collection of its
root and diagonal factors, is needed. Keeping only a list of
independent root shears does not specify all subsequent defects.

## 4. A generic angle does not give an acyclic finite cellulation

There is a direct example satisfying the geometric hypotheses.
Let

\[
 X=(\mathbb C/(\mathbb Z+i\mathbb Z))\times\mathbb P^1,\qquad
 Y=\operatorname{graph}(dz)\subset T^*X.
\]

The real part of \(dz\) has integral periods, and its circle primitive
is \(\operatorname{Re}z\bmod\mathbb Z\). Choose
\(\cos\theta>0\) with \(\tan\theta\) irrational. No nonzero element of
\(\mathbb Z+i\mathbb Z\) lies on \(e^{i\theta}\mathbb R\).
Nevertheless every orbit of the constant positive flow in this
direction is dense in the elliptic curve.

Take any finite cellulation which records crossings of this flow.
A generic forward orbit visits cells indefinitely. Since there are
only finitely many cells, its directed cell itinerary contains a
closed directed walk. Thus its finite cell-adjacency graph is not
acyclic.

There is no contradiction with the absence of an exact closed flow
orbit: the two visits to the repeated cell occur at different
points. The directed graph forgets that distinction.

Consequently, avoiding period directions does not justify propagating
comparison maps over a finite directed acyclic graph. Passing to a
period cover can restore a height direction, but then the cell
system is infinite and its descent relations must still be handled.
The graph example itself has an explicit quantization; it disproves
this proposed acyclicity argument, not existence of a quantization.

## 5. Even an acyclic orientation does not solve the face equation

Consider the boundary of a tetrahedron, a finite triangulation of
\(S^2\), and orient its edges by the vertex order \(0<1<2<3\).
This orientation has no directed cycle. With constant coefficients
\(k\), the coboundary of an edge cochain is

\[
 \delta b=
 \begin{pmatrix}
 b_{01}+b_{02}+b_{12}\\
 b_{01}+b_{03}+b_{13}\\
 b_{02}+b_{03}+b_{23}\\
 b_{12}+b_{13}+b_{23}
 \end{pmatrix}.
 \tag{15}
\]

The sum of its four entries is zero, since every edge occurs twice.
Hence the closed face cochain

\[
 a=(1,0,0,0)
\]

is not a coboundary. Multiplicatively this is the same obstruction
for the central positive-order group
\((1+t k)/(1+t^2 k)\simeq(k,+)\).

Thus neither positivity of the coefficient order nor an acyclic
orientation of edges forces (11) to be solvable. The phenomenon is
available on a compact complex surface: \(X=E\times\mathbb P^1\)
contains the corresponding two-cycle, and its constant-coefficient
\(H^2\) does not vanish when an auxiliary angle is changed.

This is a counterexample to an automatic correction principle.
It does not assert that the chosen tetrahedral cocycle is the
actual defect of a spectral generating-family atlas. Establishing
that the actual defects have zero class is precisely the geometric
assertion still needed.

## 6. What would make an angle-guided count rigorous

For an actual finite positive network closing to a cycle \(\gamma\)
in \(Y\), the familiar cancellation argument gives

\[
 \int_\gamma\lambda
       =e^{i\theta}\sum_e a_e,\qquad a_e>0.
 \tag{16}
\]

A generic angle excludes such closed networks. To deduce (11c) from
this observation, one needs a construction relating the face
defect to these networks and a boundary formula producing the
edge correction. It is not enough to orient the existing cover.

An enumeration by networks additionally needs finite contributions
to each coefficient. Integral real periods specify the allowed
powers of \(t\), but do not bound the number of geometric objects
with the same power. Even a product of elements individually in
\(1+tM\) need not converge if infinitely many factors contribute
at order one: in characteristic two,

\[
 \prod_{\nu=1}^{N}(I+tE_{12})
 =\begin{cases}I&N\text{ even},\\I+tE_{12}&N\text{ odd}.\end{cases}
\]

This is a formal finiteness warning, not a claim that this sequence
is realized by spectral trajectories. In contrast, the finite
fixed-cover construction of §2 has convergence built in once its
restricted linear equations have solutions at every order.

## 7. Relation with scattering results

The Kontsevich--Soibelman reconstruction reviewed in
[Bridgeland, §§2--3](https://arxiv.org/html/1603.00416v4#S2)
uses a graded Lie algebra, its nilpotent quotients, and walls in a
charge vector space. Its consistency and reconstruction statements
do not say that an arbitrary cocycle on a compact base is
trivializable. The exponential formulation in that reference also
uses characteristic-zero coefficients. The matrix construction
(3)--(11c) supplies the needed characteristic-two formal group
operations directly, but does not create the missing global wall
geometry or remove (12).

For spectral curves,
[Kuwagaki, Theorem 1.3 and §5](https://arxiv.org/html/2408.05399v2#S5)
constructs consistent wall data under the strongly GMN hypotheses.
The proof separately establishes discreteness and finiteness of
bounded-mass collisions and makes the increasing cutoffs tend to
infinity. These are substantive ingredients in addition to
excluding closed Stokes trees. The finite set of turning points,
the theory of trajectories of quadratic differentials, and the
control near poles are used there. A compact spectral surface has
not been reduced to that setting by the calculations in this note.

Finally, any global solution constructed by §2 would supply the
normalized first thickening \(F/t^2F\) of the original residue sheaf.
It would therefore solve the first-extension equation recorded in
[the completion and gluing note](periodic_lattice_completion_and_gluing.md),
including the class \(c_1(\omega_{Y/X})\bmod2\). No identification of
that class with a particular single \(J\)-graded obstruction is
assumed here.

The positive outcome is an explicit original-\(t\) correction
framework, including ramification, actual overlap lifts, and
convergence of every successful fixed-cover tower.
The examples show that angle genericity alone does not prove the
global solvability required to turn that framework into a
quantization of the given compact spectral surface.
