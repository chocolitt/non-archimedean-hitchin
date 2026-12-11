# Comparing generating-family charts by their zero-stalk residues

September 1, 2026.

There is a canonical comparison between two Milnor cohomology models
centered at the same phase cluster. It identifies their whole filtered
cohomology spaces, including their bottom vector spaces, and it gives
an honest comparison of the associated periodic lattices. Comparisons
after changing centers also exist locally, by an explicit adapted-basis
construction. The distinction is that the latter construction has
unipotent choices that the zero-stalk argument does not determine.

We write \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\).
The real phase coordinate is \(\tau\); \(t\) is the formal parameter.
All comparisons below fix the base coordinates and the prescribed
critical-value phase. They are local statements and use no compact
global adjunction.

## 1. The objects being compared

Fix \(x_0\) and a phase \(\theta\). Consider the spectral germs over
\(x_0\) having phase \(\theta\), and choose a short interval \(I\)
containing that phase and no other central phase. A holomorphic
generating-family chart and a sufficiently small Milnor tube give
an ordinary cohomology subsheaf
\[
W_i\subset (V_i)_{U\times I}.
\tag{1}
\]
Here \(V_i\) is the reduced cohomology of a fixed lower comparison
space, in the degree determined by the number of phase variables.
The graph case has the usual rank-one decreasing sheaf.
The relevant properties, established for these models in
[general_local_milnor_lattice_models.tex](general_local_milnor_lattice_models.tex),
are:

1. \(V_i\) is a finite-dimensional \(k\)-vector space, and \(W_i\)
   is an ordinary constructible subsheaf.
2. \(W_i=V_i\) in a lower collar and \(W_i=0\) in an upper collar.
   Its subspaces decrease as \(\tau\) increases.
3. At \(m=(x_0,\theta)\), one has \((W_i)_m=0\).
4. Its nonzero microsupport is the prescribed smooth positive
   Lagrangian, and it is simple with the normalized one-dimensional
   microstalk. The cosphere fiber over \(m\) is finite.

Property 3 uses closed sublevels: the closed central sublevel has
already absorbed the entire vanishing block. Distinct source points
with the same central phase are handled by a direct sum.

The associated local lattice is
\[
\mathcal L_i=(W_i\otimes_k B)+t(V_i\otimes_k B)
             \subset V_i\otimes_k K.
\tag{2}
\]
It equals \(V_i\otimes B\) and \(t(V_i\otimes B)\) in the two collars.
These collars permit periodization by multiplication by \(t\).

## 2. A canonical comparison at a common center

**Proposition.** Suppose two models (1) describe the same phase
cluster at \(m\). After shrinking \(U\), there is a canonical
constant vector-space isomorphism
\[
a_{ij}:V_j\longrightarrow V_i,\qquad
a_{ij}(W_j)=W_i.
\tag{3}
\]
Consequently
\[
g_{ij}=a_{ij}\otimes_k B
\tag{4}
\]
is a comparison of their entire lattice sheaves, including the
periodic identification. For finitely many charts centered at the
same \(m\), the maps satisfy the strict cocycle identity after a
common shrinking.

Here is the construction. The zero-stalk Sato argument from
[actual_harmonic_milnor_local_comparison.tex](actual_harmonic_milnor_local_comparison.tex)
gives an isomorphism
\[
\rho_m:
\bigl(R\mathcal Hom(W_j,W_i)\bigr)_m
\ \xrightarrow{\ \sim\ }\
\bigoplus_{p\in\Lambda\cap S_m^*(U\times I)}
       \mu hom(W_j,W_i)_p.
\tag{5}
\]
Indeed, the first term of the Sato triangle is
\(D'W_j\otimes W_i\), whose stalk at \(m\) is zero. Proper base
change on the cosphere bundle identifies the other term with the
finite sum in (5). Each summand is \(k\) in degree zero, because
the two ordinary sheaves have the same normalized microlocal shift.

Define the morphism germ by
\[
u_{ij}:=\rho_m^{-1}\bigl((1)_p\bigr).
\tag{6}
\]
Every microlocal component of this morphism is invertible. Its cone
has no nonzero microsupport over \(m\), hence becomes locally
constant after shrinking. Its stalk at \(m\) is zero, so the cone
vanishes on a smaller neighborhood. Thus (6) is an ordinary sheaf
isomorphism there. Over \(\mathbf F_2\), it is the unique
isomorphism germ: every nonzero scalar on a simple microstalk is 1.

Represent (6) on a product neighborhood of \(m\). Shrink \(U\)
further so that every phase in this cluster lies between lower
and upper collars contained in that neighborhood. Restricting
\(u_{ij}\) to the connected lower collar gives a fixed linear map
\(a_{ij}:V_j\to V_i\).

This bottom map determines the whole isomorphism. A local constant
vector section of \(W_j\) at height \(\tau\) extends down a narrow
vertical tube to the lower collar, by downward monotonicity.
Its image in the constant ambient space \(V_i\) is constant along
that tube. It is therefore \(a_{ij}\) applied to the original
vector at every height. This proves (3), including compatibility
with every cohomology restriction in the filtration.

Finally \(u_{ij}u_{jk}\) and \(u_{ik}\) have the same microlocal
components, so their germs agree. Finitely many such equalities
hold on a common smaller neighborhood. The constant bottom maps
then satisfy
\[
a_{ij}a_{jk}=a_{ik},
\qquad
g_{ij}g_{jk}=g_{ik}.
\tag{7}
\]

The use of \(k\)-cohomology is helpful here: \(V_i\) is an actual
\(k\)-vector space with its coefficient extension \(V_i\otimes B\).
There is no choice of a lift of a residue matrix in (4).
This does not say that the lattice sheaf has no other
\(B\)-automorphisms. It singles out the coefficientwise comparison
provided by its Milnor \(k\)-form.

For a fixed base center with several distinct central phases,
apply the proposition to each phase block and take their direct
sum. This gives the same conclusion for the full periodic models
constructed with that common central decomposition.

## 3. Changes of phase variables and Milnor windows

The proposition applies even when the two charts have different
numbers of phase variables. Adding a nondegenerate holomorphic
quadratic form in \(d\) variables increases the real Morse index
and the relevant reduced cohomology degree by \(d\). Once the
ordinary \(W\)-sheaves have been normalized as in (1), their
simple microstalks have the same shift, so (5) applies. Any
comparison from a fiber-preserving analytic change of variables
and quadratic suspension must give (6), wherever it defines a
comparison of the normalized sheaf germs.

This avoids an unnecessary geometric demand: one need not first
extend a stable equivalence of critical-point germs to a chosen
homeomorphism of the two entire Milnor tubes. The sheaf argument
already recovers the full bottom cohomology map and the whole
filtered cohomology pair after shrinking.

Changing the endpoint collars without crossing a critical value
also causes no difficulty. Cohomology restriction through the
critical-value-free region is an isomorphism, and the above
comparison commutes with it. An integer translation of the whole
phase block gives the prescribed scalar \(t^n\).

Thus the warning in
[thimble_descent_obstruction_audit.md](thimble_descent_obstruction_audit.md)
about a critical-locus comparison not specifying a bottom map
needs this qualification: for a single shared central phase
cluster, the zero-stalk argument does specify that map.

The distinction becomes relevant when separate critical
neighborhoods must be connected after changing the center.
For the terminology, a full fiberwise equivalence and an
equivalence only near the critical locus are distinguished in
[Courte–Shende, Definitions 2.7 and 2.12](https://arxiv.org/html/2606.00687v1#S2.SS1).
No global extension of a generating family is being assumed here.

## 4. An explicit comparison after arbitrary recentering

Let \(\mathcal L_i,\mathcal L_j\) be two local periodic Milnor
lattice models on overlapping base neighborhoods. Fix any point
\(x\) in their overlap. Choose a common real lift of the phase
circle and a cut \(c\) avoiding the finitely many phases over \(x\).
List those distinct phases as
\[
c<\theta_1<\cdots<\theta_s<c+1.
\]
On the real-time cover, trivialize each ambient \(K\)-local
system. The lattice values in the successive gaps are then
constant on a sufficiently small neighborhood of \(x\), and
give chains
\[
\Lambda_{i,0}\supset\Lambda_{i,1}\supset\cdots
\supset\Lambda_{i,s}=t\Lambda_{i,0},
\tag{8}
\]
and the corresponding chain for \(j\). Put
\[
\Delta_{i,a}=\Lambda_{i,a-1}/\Lambda_{i,a}.
\tag{9}
\]
These are \(k\)-vector spaces. In a short window \(I_a\) about
\(\theta_a\), consider the ordinary residue
\[
R_{i,a}
 =\mathcal L_i/\Lambda_{i,a}
 \ \subset\
 (\Delta_{i,a})_{U\times I_a}.
\tag{10}
\]
It has full lower value, zero upper value, and zero stalk at
\((x,\theta_a)\). It has precisely the active simple
microsupport in that window. The same holds for \(j\).

Equations (5)–(6), applied to (10), therefore give a canonical
map of the entire active residue diagrams
\[
a_a:\Delta_{j,a}\xrightarrow{\sim}\Delta_{i,a}.
\tag{11}
\]

To turn these maps into one periodic lattice comparison, use
the following finite-dimensional recipe.

1. Choose a basis of each \(\Delta_{j,a}\), and use (11) to
   choose the corresponding basis of \(\Delta_{i,a}\).
2. Lift these graded bases to \(B\)-bases
   \(\{e_{j,a,b}\}_{a,b}\) of \(\Lambda_{j,0}\) and
   \(\{e_{i,a,b}\}_{a,b}\) of \(\Lambda_{i,0}\), adapted to
   their lattice chains.
3. Send \(e_{j,a,b}\) to \(e_{i,a,b}\), and extend \(B\)-linearly.

An adapted basis exists by choosing a basis of
\(\Lambda_{i,0}/t\Lambda_{i,0}\) adapted to its flag and then
lifting it. In this basis the chain has the explicit form
\[
\Lambda_{i,a}
 =
\bigoplus_{b\le a}tM_i^b
\ \oplus\
\bigoplus_{b>a}M_i^b,
\tag{12}
\]
where \(M_i^b\) is the free \(B\)-span of the basis block belonging
to \(\Delta_{i,b}\). Thus
\(\Delta_{i,a}=M_i^a/tM_i^a\). Equivalently, choose a lift
\(\widetilde a_a:M_j^a\to M_i^a\) of each (11), and put
\[
g=\bigoplus_a\widetilde a_a.
\tag{12a}
\]

The resulting map \(g:\Lambda_{j,0}\to\Lambda_{i,0}\) is an
actual comparison on the whole small cylinder, not just on
its graded pieces. To check this, in the \(a\)-th phase window
write
\[
\mathcal L_i
 =
\{v\in\Lambda_{i,a-1}:
      v\bmod\Lambda_{i,a}\in R_{i,a}\}.
\tag{13}
\]
The map \(g\) identifies the two endpoints in (13), and its
map on their quotient is (11). Hence it identifies every
lattice in that window. In the intervening gaps the lattices
are the fixed members of (8). Its extension to the ambient
\(K\)-spaces is constant, and it commutes with multiplication
by \(t\), so it is also a periodic comparison.

This constructs comparisons between different generating-family
charts locally on every base overlap. The remaining choice is
exactly the lift of the graded bases in step 2.

There is also a strict local cocycle for any finite family of
charts considered at this one common center, even if their original
generating-family centers were different. Choose one adapted
\(B\)-frame for each chart and reuse it for every comparison.
Let \(A_{ij,a}\) be the \(k\)-matrix of the canonical active map
\(\Delta_{j,a}\to\Delta_{i,a}\) in the resulting graded frames.
Use its coefficientwise lift in \(B\) for
\(\widetilde a_{ij,a}\). Uniqueness of the active residue maps gives
\[
A_{ij,a}A_{jk,a}=A_{ik,a}.
\]
The inclusion \(k\hookrightarrow B\) respects these products.
After taking the direct sums (12a), the fixed frames cancel in
compositions, so \(g_{ij}g_{jk}=g_{ik}\). Arbitrary independent
lifts need not satisfy this identity; the use of fixed frames
and coefficientwise lifts is what proves it.

## 5. What the zero-stalk comparison does not determine

For one chain (8), let
\[
P_x=\{g\in\mathrm{GL}_B(\Lambda_0):
                      g\Lambda_a=\Lambda_a\text{ for all }a\},
\qquad
K_x=\ker\!\left(P_x\longrightarrow
                    \prod_a\mathrm{GL}_k(\Delta_a)\right).
\tag{14}
\]
Two comparisons constructed above differ by an element of
\(K_x\). Conversely every element of \(K_x\) preserves all
nearby lattice values: it acts identically on the residue
diagrams in (13).

An automorphism of the periodic lattice germ induces
automorphisms of the active zero-stalk residues. Their germs
are identities over \(\mathbf F_2\). Thus (14) is precisely
the ambiguity in these normalized local comparisons.
For one central phase block it is \(1+tM_r(B)\).
With several blocks, it also contains nontrivial unipotent
maps already visible on \(\Lambda_0/t\Lambda_0\).

The smallest example explains why applying uniqueness
separately to the phase clusters does not remove this
ambiguity. Let \(h_1<h_2\), \(V=ke_1\oplus ke_2\), and
\[
W(\tau)=
\begin{cases}
V,&\tau<h_1,\\
ke_2,&h_1\le\tau<h_2,\\
0,&h_2\le\tau.
\end{cases}
\tag{15}
\]
The first active residue is \(V/ke_2\), and the second is
\(ke_2\). Both have their canonical rank-one zero-stalk
comparisons. Nevertheless
\[
T(e_1)=e_1+e_2,\qquad T(e_2)=e_2
\tag{16}
\]
is a nontrivial automorphism of the entire filtered sheaf
(15), acting identically on both active residues.
It changes the bottom map while preserving all its
microlocal normalizations.

At a common coalescence center, such an automorphism cannot
extend as a nontrivial \(k\)-automorphism of the entire
zero-stalk Milnor sheaf germ. Once the cluster separates into
different heights, the uniqueness argument applies only
to the separate quotients, and (16) becomes possible.

## 6. Changing the time cut makes higher coefficients relevant

For the lattice obtained from (15), the middle value is
\[
M=tBe_1\oplus Be_2.
\]
Its basis relative to the lower lattice \(B^2\) is
\(D=\operatorname{diag}(t,1)\).
The constant transvection (16) has matrices
\[
T=I+E_{21}\quad\text{on }B^2,\qquad
D^{-1}TD=I+tE_{21}\quad\text{on }M.
\tag{17}
\]
Thus a nontrivial comparison on one bottom residue becomes
invisible on the residue after moving the cut.

Conversely the lattice automorphism
\[
S=I+tE_{12}
\]
is the identity on \(B^2/tB^2\), whereas
\[
D^{-1}SD=I+E_{12}
\tag{18}
\]
is nontrivial on \(M/tM\). Both \(S\) and \(T\) preserve
the whole periodic lattice diagram.

Consequently the rule “compare the active residues and
extend their matrices coefficientwise” depends on the
chosen central decomposition. Choosing it afresh after
crossing a phase can discard coefficients needed by the
previous comparison. Moving collars within a phase-free
gap, or translating the whole period by an integer, does
not have this problem.

## 7. The actual descent equation left by these comparisons

Choose the comparisons of Section 4 on sufficiently small
pieces of base overlaps. On a triple overlap their defect is
\[
c_{ijk}=g_{ij}g_{jk}g_{ik}^{-1}.
\tag{19}
\]
At each common center this acts trivially on every active
residue, because the maps (11) are canonical. Equation (14)
therefore places its germ in \(K_x\); it does not force
\(c_{ijk}=1\).

For charts with one shared central decomposition, the
coefficientwise construction in Section 2 forces (19)
to be the identity. More generally, the fixed-frame
construction in Section 4 gives such a strict system
at any one common center. The issue in extending that
conclusion globally is to make these systems agree
under changes of centers and phase cuts. Example (15)
shows concretely why residue uniqueness alone cannot
supply those further identifications.

The construction here establishes the local comparisons
themselves, including maps of the full filtered pairs and
periodic lattices. It does not yet give a global choice
with every defect (19) equal to 1. The global first-order
extension equation discussed in
[periodic_lattice_completion_and_gluing.md](periodic_lattice_completion_and_gluing.md)
concerns that further step; its compact adjunction is
not being applied to any individual local Milnor chart.
