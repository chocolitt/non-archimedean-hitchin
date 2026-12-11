# Local cohomology and thimble descent: explicit checks

Throughout, \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\).
The real height coordinate is \(s\); the letter \(t\) denotes the formal
coefficient parameter. The calculations below establish local comparisons
and their coherence inside actual polynomial generating families. The last
section states a sufficient, finite criterion for comparisons between
different generating-family charts.

## 1. The finite cohomology model and its maps

Let \(S_x(u)\) be a one-variable polynomial family. Choose a large closed
disk \(D\), a short interval of heights, and fixed points \(p_0,\ldots,p_r\)
in the \(r+1\) negative ends on its boundary. All critical points lie inside
\(D\); no boundary critical level occurs in the interval. Put

\[
 A_x(s)=\{u\in D:\operatorname{Re}S_x(u)\le s\},\qquad
 V=k^{r+1}/k(1,\ldots,1).
\]

Every component of \(A_x(s)\) contains an end, and the maximum principle
excludes holes. Evaluation on the ends identifies

\[
 W_x(s)=H^1(D,A_x(s);k)
       =H^0(A_x(s);k)/k\ \subset V.
\]

Thus \(W_x(s)\) consists of functions on the ends which are constant on
each component of the sublevel, modulo constants. As \(s\) increases,
components merge and these subspaces decrease. The sheaf maps from a
higher-height stratum toward a lower-height stratum are these inclusions.
All these statements also hold at critical heights: the sublevel is
**closed**, so a merger has already taken place at its critical height.

Set \(V_B=V\otimes_k B\) and

\[
 L_x(s)=W_x(s)\otimes_k B+tV_B\ \subset V_K.
 \tag{1}
\]

This is a free rank-\(r\) lattice at every point. Below all critical
heights it is \(V_B\); above all of them it is \(tV_B\). At a simple
critical height one summand changes from \(B\) to \(tB\), with the
inclusion \(tB\hookrightarrow B\) as the generization map toward the
lower side. Its quotient is \(k\). Extending the constant collars and
imposing \(L_x(s+1)=tL_x(s)\) gives the periodic model. Here this equation
specifies the deck-identification convention explicitly.

We use the dual space

\[
 V^\vee=\{(a_0,\ldots,a_r):\textstyle\sum a_i=0\}
\]

and write \(\delta_{ij}=p_i+p_j\in V^\vee\). A merger of the components
containing \(p_i,p_j\) imposes the equation \(\delta_{ij}=0\) on \(W\).
These are the reduced degree-zero vanishing cycles: a small loop around
a simple critical value exchanges two points in a nearby regular fiber.
The resulting change of an end-cycle is the Picard--Lefschetz operation
used below. Over \(k\), all signs in this operation disappear.

## 2. The Airy family

Take

\[
 S_x(u)=xu-u^3/3,\qquad x=u^2,\qquad
 S_x(u)|_{x=u^2}=2u^3/3.
\]

Use the negative ends \(p_j=R\exp(2\pi ij/3)\), \(j=0,1,2\). For \(x>0\)
small, the lower critical point \(-\sqrt x\) merges ends \(1,2\), and the
upper critical point \(+\sqrt x\) joins the remaining end. Write

\[
 \delta_1=\delta_{12},\qquad \delta_2=\delta_{01},
 \qquad \delta_{02}=\delta_1+\delta_2.
\]

A dual cohomology basis is

\[
 e_1=[(1,1,0)],\qquad e_2=[(1,0,0)].
\]

Writing \(c_-=-2x^{3/2}/3<c_+=2x^{3/2}/3\), the full filtration is

\[
 W_x(s)=
 \begin{cases}
 V&s<c_-,\\
 ke_2&c_-\le s<c_+,\\
 0&c_+\le s.
 \end{cases}
 \qquad
 L_x(s)=
 \begin{cases}
 V_B&s<c_-,\\
 tBe_1\oplus Be_2&c_-\le s<c_+,\\
 tV_B&c_+\le s.
 \end{cases}
 \tag{2}
\]

### Changing a selected vanishing path

Keep the first vanishing path fixed. Changing the path to the second
critical value by a loop around the first exchanges ends \(1,2\).
Consequently

\[
 (\delta_1,\delta_2)\longmapsto
 (\delta_1,\delta_2+\delta_1).
\]

Matrices have the new basis vectors as columns in the old basis. Thus
the cycle-basis matrix is \(T=I+E_{12}\). The dual cohomology matrix is

\[
 C=T^{-\mathsf T}=I+E_{21},\qquad
 e'_1=e_1+e_2,\quad e'_2=e_2.
 \tag{3}
\]

This changes the basis of the **same** filtered space: the middle line
\(ke_2\) is fixed. In the middle lattice basis \((te_1,e_2)\), the matrix is

\[
 \begin{pmatrix}t&0\\0&1\end{pmatrix}^{-1}
 C
 \begin{pmatrix}t&0\\0&1\end{pmatrix}
 =I+tE_{21}.
 \tag{4}
\]

Below both critical heights and above both of them, the adapted lattice
matrix is instead \(I+E_{21}\). The appearance of \(t\) in (4) is forced
by the lattice basis; it is not a new coefficient in the unweighted
Picard--Lefschetz operation.

### A circuit around the ramification point

The two critical heights agree on the three rays

\[
 \arg x=\pi/3,\quad \pi,\quad 5\pi/3.
\]

Let \(\zeta=\exp(2\pi i/3)\). The identity

\[
 S_{\zeta^2x}(\zeta u)=S_x(u)
\]

determines the end partitions in the three sectors. In sectors centered
at arguments \(0,2\pi/3,4\pi/3\), the first mergers are respectively

\[
 12,\quad 01,\quad 02.
\]

Compatible ordered cycle bases are

\[
 D_0=(\delta_{12},\delta_{01}),\quad
 D_1=(\delta_{01},\delta_{02}),\quad
 D_2=(\delta_{02},\delta_{12}).
\]

They satisfy \(D_{j+1}=D_jH\), cyclically, where

\[
 H=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad H^3=I.
 \tag{5}
\]

The dual basis changes are \(H^{-\mathsf T}=H^2\). In the fixed basis
\((e_1,e_2)\), the three actual middle lines are

\[
 ke_2,\quad ke_1,\quad k(e_1+e_2).
 \tag{6}
\]

Unlike (3), moving between these sectors changes the actual filtration.
Equation (5) is an exact consistency check on its chosen coordinates.
The ambient space \(V\), defined using fixed ends, is constant over the
whole \(x\)-disk, so its spatial monodromy is the identity. Individual
critical-point labels \(\pm\sqrt x\) are exchanged on a circuit; their
label monodromy is a different assertion.

### The exact square at a crossing of critical heights

At a nonzero point of any of the three rays, the two critical points
are distinct, and their common height is zero. On the two sides, the
middle lines in (6) are distinct lines \(\ell,\ell'\subset V\). Set

\[
 L_\ell=\ell\otimes B+tV_B,\qquad
 L_{\ell'}=\ell'\otimes B+tV_B.
\]

Then

\[
 L_\ell+L_{\ell'}=V_B,\qquad
 L_\ell\cap L_{\ell'}=tV_B.
\]

The resulting square of actual sublevel restriction maps is the exact
sequence

\[
 0\longrightarrow tV_B
 \xrightarrow{v\mapsto(v,v)}L_\ell\oplus L_{\ell'}
 \xrightarrow{(v,w)\mapsto v+w}V_B
 \longrightarrow0.
 \tag{7}
\]

All maps are inclusions or their sums inside the same fixed \(V_K\).
This verifies the local crossing relation without choosing a new
ambient local system or adding a transition map by hand. Both
sublevels and these maps remain defined at \(x=0\).

## 3. A three-saddle model and a five-path calculation

An explicit quartic with a nested merger flag is

\[
 P(u)=\frac1{32}\left(-\frac{u^4}{4}
              +\frac{4u^3}{3}+\frac{u^2}{2}-4u\right).
\]

Its critical points, in increasing order of critical height, are

\[
 1,\ -1,\ 4,
 \qquad
 P(1)=-\frac{29}{384},\quad
 P(-1)=\frac{35}{384},\quad
 P(4)=\frac5{12}.
 \tag{8}
\]

The four negative ends are on the positive real, positive imaginary,
negative real, and negative imaginary axes. The first saddle, at the
real local minimum \(u=1\), joins the two imaginary ends. Indeed its
descending branches are exchanged by complex conjugation; before
the first merger only these two end-components are exchanged, and
joining a component to itself would create a hole. The saddle at
\(u=-1\) next joins the negative real end to that component, as is seen
from its two descending real branches. The last saddle joins the
positive real end.

Label the ends \(p_0,p_1,p_2,p_3\) as positive imaginary, negative
imaginary, negative real, positive real, respectively. The ordered
merger flag therefore has an adapted cycle basis

\[
 \delta_1=p_0+p_1,\qquad
 \delta_2=p_1+p_2,\qquad
 \delta_3=p_2+p_3.
 \tag{9}
\]

For each later merger, the endpoint in the already joined component
can be chosen by changing its vanishing path around the earlier
critical values. Those earlier transpositions act transitively on
that component's ends. Thus the choices in (9) are realized by
vanishing paths, not merely abstract vectors. No assertion that every
path system below is a distinguished nonintersecting system is needed.
Adding small quadratic and linear parameters gives a local
three-sheet generating family; translation of \(u\) removes the cubic
term and identifies it with a morsification of the quartic \(A_3\)
singularity.

### The actual changes of selected paths

Write \(ij\) for \(\delta_{ij}\). Changing one chosen path by a loop
around another critical value applies that latter path's endpoint
transposition to the selected cycle. Keeping the other paths fixed
gives the following five changes:

| Step | Ordered cycles | Change |
|---|---|---|
| 0 | \((01,12,23)\) | initial basis |
| 1 | \((01,02,23)\) | add cycle 1 to cycle 2 |
| 2 | \((01,02,03)\) | add cycle 2 to cycle 3 |
| 3 | \((01,12,03)\) | add cycle 1 to cycle 2 |
| 4 | \((01,12,13)\) | add cycle 1 to cycle 3 |
| 5 | \((01,12,23)\) | add cycle 2 to cycle 3 |

Every step is checked directly by its endpoint transposition; every
row is a tree on the four ends, hence gives a basis of \(V^\vee\).
Moreover every row has the same flag of subspaces spanned by its
first one, first two, and all three cycles. Its annihilator is the
same sublevel filtration \(W\). This verifies coherence of auxiliary
path choices for one filtered cohomology object.

### The forced third shear

For a commutative ring, put \(U_{ij}(a)=I+aE_{ij}\). Matrix multiplication
gives the exact identity

\[
 U_{12}(a)U_{23}(b)
 =U_{23}(b)U_{13}(ab)U_{12}(a).
 \tag{10}
\]

Both sides are \(I+aE_{12}+bE_{23}+abE_{13}\). The coefficient \(ab\)
is forced by the \((1,3)\)-entry: commuting the first two shears
without it fails whenever \(ab\ne0\). In characteristic two the
equivalent five-factor identity is

\[
 U_{12}(a)U_{23}(b)U_{12}(a)U_{13}(ab)U_{23}(b)=I.
 \tag{11}
\]

At \(a=b=1\), (11) is exactly the table of selected-path changes.
For general \(a,b\in B\), it is an exact algebraic consistency
equation. The equation itself does not specify which coefficients
a geometric construction produces.

### The coefficients supplied by the actual lattice

Let \(e_1,e_2,e_3\) be dual to (9). If \(s\) lies after exactly \(j\)
of the critical heights in (8), then

\[
 L(s)=\bigoplus_{i\le j}tBe_i\ \oplus
       \bigoplus_{i>j}Be_i.
 \tag{12}
\]

Passing to dual cohomology replaces the three unit shears in (10)
by \(U_{21}(1),U_{32}(1),U_{31}(1)\). Conjugating by the lattice basis
in (12) gives:

| Position of the cut | First shear | Second shear | Required third shear |
|---|---|---|---|
| before all or after all heights | \(U_{21}(1)\) | \(U_{32}(1)\) | \(U_{31}(1)\) |
| after the first height | \(U_{21}(t)\) | \(U_{32}(1)\) | \(U_{31}(t)\) |
| after the second height | \(U_{21}(1)\) | \(U_{32}(t)\) | \(U_{31}(t)\) |

In each row, inverse transpose and conjugation carry (10)--(11) to
exact identities over \(B\). In particular the third coefficient is
the product of the first two. These are the calibrated coefficients
of this cohomological calculation. Two successive coefficients \(t,t\)
do not arise just by changing the common lattice basis in this one
period; that would require additional deck shifts or other geometric
data.

### Selected-path changes versus full branch monodromy

Transporting **all** cycles around a branch point is a different
operation. For the transpositions \((01),(12),(23)\), its matrices in
the basis (9) are

\[
 M_1=I+E_{12},\qquad
 M_2=I+E_{21}+E_{23},\qquad
 M_3=I+E_{32}.
 \tag{13}
\]

For example, \((12)\) changes both \(\delta_1\) and \(\delta_3\).
These matrices satisfy \(M_i^2=I\),

\[
 M_1M_2M_1=M_2M_1M_2,\qquad
 M_2M_3M_2=M_3M_2M_3,\qquad M_1M_3=M_3M_1.
\]

Thus an isolated \(U_{23}\) must not be substituted for full middle
branch monodromy. Formula (11) concerns the specified changes of
individual chosen paths and their induced cohomology bases.

## 4. Compatibility with the original real phase

On a chart with labeled real phase lifts \(f_i\), a split periodic
filtration has the form

\[
 L(s)=\bigoplus_i t^{n_i(s)}Be_i,\qquad
 n_i(s)=\lfloor s-f_i\rfloor+1.
 \tag{14}
\]

This convention gives the upper lattice at \(s=f_i\bmod\mathbf Z\),
as required by closed sublevels. For an ambient shear \(U_{ij}(c)\),

\[
 U_{ij}(c)L(s)=L(s)
 \quad\Longleftrightarrow\quad
 v_t(c)+n_j(s)\ge n_i(s).
\]

It preserves the entire periodic filtration if and only if

\[
 v_t(c)\ge\sup_s(n_i(s)-n_j(s))=\lceil f_j-f_i\rceil.
 \tag{15}
\]

At a fixed cut its matrix in the lattice basis is

\[
 \operatorname{diag}(t^{n_i})^{-1}
 U_{ij}(c)\operatorname{diag}(t^{n_i})
 =U_{ij}\bigl(c\,t^{n_j-n_i}\bigr).
 \tag{16}
\]

If \(U_{12}(a)\) and \(U_{23}(b)\) obey (15), then \(U_{13}(ab)\)
does too: the pointwise inequalities add. In particular, if the first
coefficients have valuations \(p,q\), the required third coefficient
has valuation \(p+q\). It need not have the minimum possible valuation
\(\lceil f_3-f_1\rceil\). Replacing the actual sum by that minimum
would discard deck information.

All the phases in (14)--(16) are the **original** real parts of the
critical values. Tilting auxiliary vanishing paths does not rotate
these phases. A change of a phase lift by an integer must be accompanied
by the corresponding power-of-\(t\) change of its basis vector.

## 5. A finite common-refinement criterion for chart gluing

Here is a concrete sufficient condition for globalizing these local
models. It applies to comparisons of actual sublevel pairs, including
their restriction maps, rather than comparisons of their dimensions.

On each chart choose the compact triples

\[
 (D_i,A_i(s),A_i^-),\qquad A_i^-\subset A_i(s),
\]

where \(A_i^-\) is a lower collar below every local critical height.
Then

\[
 V_i=H^1(D_i,A_i^-;k),\qquad
 W_i(s)=\operatorname{image}\bigl[
 H^1(D_i,A_i(s);k)\longrightarrow V_i\bigr].
\]

Suppose the chart families have finite cellular models, natural in
base-cell generizations and in the sublevel inclusions, with these
properties:

1. On every finite overlap there is one common cellular family of
   triples and maps \(q_i\) from it to all chart triples. Their pullbacks
   induce isomorphisms on both displayed relative cohomology groups.
2. The common models admit compatible further refinements on larger
   overlaps. The comparison maps commute, or commute up to homotopies
   through maps of triples. Equivalently, the common models can be
   chosen in a directed refinement system whose induced cohomology
   maps agree.
3. These comparisons use the same height coordinate and respect the
   original phase and the period identification \(L(s+1)=tL(s)\).

Pullback then gives isomorphisms

\[
 q_i^*:V_i\xrightarrow{\sim}V_{\mathrm{common}},\qquad
 q_i^*W_i(s)=W_{\mathrm{common}}(s).
\]

Define \(g_{ij}:V_i\longrightarrow V_j\) by

\[
 g_{ij}=(q_j^*)^{-1}q_i^*.
 \tag{17}
\]

On a triple overlap all three comparisons can be evaluated in one
common refinement, so \(g_{jk}g_{ij}=g_{ik}\) follows by cancellation.
Maps homotopic through maps of triples induce the same maps on
ordinary cohomology, so no cochain-homotopy choice remains in (17).
Tensoring with \(B\) carries \(W_i\otimes B+tV_{i,B}\) to
\(W_j\otimes B+tV_{j,B}\) and preserves the cocycle. These maps therefore
glue the lattice sheaves and their \(K\)-localizations.

For different triangulations of the same filtered pair, common finite
subdivision supplies precisely this criterion. The Airy and quartic
calculations above have a common pair from the start: their different
path bases describe the same finite cohomology object. For arbitrary
generating-family charts of a spectral Lagrangian, the remaining work
is to construct the compatible pair comparisons in this criterion.
Pairwise cohomology isomorphisms, or matrices satisfying (10) in an
abstract basis, do not supply those comparisons.

The matrix identities (5), (10), (11), (13), the five end-cycle
changes, and the rational critical heights (8) were independently
checked by exact arithmetic; the two-parameter identity was checked
over the polynomial ring \(\mathbf F_2[a,b]\).
