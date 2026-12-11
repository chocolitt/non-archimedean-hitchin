# Double spectral clusters, residue lifts, and a nonplanar harmonic countertest

5 September 2026.

This note gives two positive local reductions and one limitation.
First, a generic divisorial collision of only two distinct spectral
sheets has an exact one-variable normal form after a change of base
coordinates and translation by a closed one-form. Second, the actual
ordinary norm residue in a two-dimensional coefficient space lifts to
Witt vectors, with its full sheaf diagram and clean microsupport.
Finally, an explicit diagonal harmonic family shows that a building
differential of complex rank two can have a nonplanar reducible
spectral singularity all along a divisor.

None of these statements constructs compatible complex quantizations
on all overlaps of a projective surface. In particular, the complex
smooth microline produced by the residue lift need not be the one
obtained by applying a prescribed multiplicative character to the
finite-field microline.

**Subsequent divisor descent.** The
[whole-divisor construction](double_collision_schur_divisor_descent.md)
now retains the actual equivariance in the Schur two-packet case,
with arbitrary packet dimensions, and gives replacements of arbitrary
two-packet galleries after semisimplification. It requires preservation
of the selected actual block and phase. Its line-packet refinements
also give finite smooth monodromy in the cases stated there.

The [direct holomorphic construction](generic_divisor_direct_holomorphic_quantization.md)
uses the normal form of Section 1 to build an actual integrable
\(\hbar\)-connection around the entire generic divisor. Labeling
individual normalization components and pushing forward removes the
preserved norm-block and phase hypotheses for this unprescribed
existence result; arbitrary multiplicities are retained.

## 1. Generic double clusters have a one-variable normal form

Let \(B\) be a complex surface, let \(D\subset B\) be a smooth
divisor, and consider two distinct local spectral branches which
coincide along \(D\). Work at a general point of \(D\), away from
intersections of discriminant components and changes of transverse
vanishing order. Assume these are the only two distinct sheets in
the chosen cotangent cluster; cycle multiplicities are not needed
for the geometric assertion.

After an étale localization along \(D\), the two possibilities are:
two holomorphic sheets over \(B\), or one double cover with local
normalization
\[
 (t,s)\longmapsto(x=t^2,s),\qquad D=\{x=0\}.
 \tag{1}
\]
This follows from the classification of covers of a punctured
transverse disk with degree two, followed by normalization. The
normalization is smooth at a general point of the divisor.
The spectral covectors pull back as holomorphic sections of the
pullback of \(\Omega_B^1\), and the associated tautological
one-forms are closed.

### Ramified case

Subtract the invariant mean of the two covectors. This is a
holomorphic closed one-form \(\alpha\) on the base. The remaining
covector \(\beta=p(t,s)\,dx+q(t,s)\,ds\) is odd under
\(t\mapsto-t\). Closedness says
\[
 \partial_t q=2t\,\partial_s p.
 \tag{2}
\]
Choose the least odd \(k\ge1\) for which the coefficient of \(t^k\)
in \(p\) is not identically zero on \(D\). At a general point it
is a unit, so
\[
 p=t^k P(x,s),\qquad q=t^{k+2}Q(x,s),\qquad P(0,s)\ne0.
 \tag{3}
\]
Equation (2) proves the asserted order of \(q\); its integration
constant vanishes by oddness. The case \(p=0\) would give \(q=0\)
and hence would not be a two-sheet cluster.

Integrating (3) gives an odd primitive
\[
 H=t^{k+2}A(x,s),\qquad dH=\beta,\qquad
                   A(0,s)=\frac{2P(0,s)}{k+2}\ne0.
 \tag{4}
\]
Here \(\beta\) in \(dH=\beta\) means its pulled-back one-form
\(2tp\,dt+q\,ds\). Take a holomorphic unit root and set
\[
 w=x\,A(x,s)^{\,2/(k+2)}.
 \tag{5}
\]
Then \((w,s)\) are coordinates on the base, and, after choosing
the corresponding square root on the double cover,
\[
 H=w^{(k+2)/2},\qquad
 \beta=\frac{k+2}{2}w^{k/2}\,dw.
 \tag{6}
\]
Thus, after translation by \(\alpha\), the spectral support is
\[
 \eta=0,\qquad
 \xi^2=\left(\frac{k+2}{2}\right)^2w^k.
 \tag{7}
\]
This is a plane \(A_{k-1}\) curve times the \(s\)-disk; it is
smooth for \(k=1\) and nonnormal along that disk for odd \(k\ge3\).

### Unramified two-graph case

Subtract one of the closed holomorphic eigenforms. Write their
difference as \(\beta=p(x,s)\,dx+q(x,s)\,ds\). Since \(\beta\)
vanishes along \(D\) and is closed, at a general point
\[
 p=x^kP(x,s),\quad q=x^{k+1}Q(x,s),\quad
 k\ge1,\quad P(0,s)\ne0.
 \tag{8}
\]
Its primitive, normalized to vanish on \(D\), is
\(H=x^{k+1}A(x,s)\), with \(A\) a unit. Taking
\(w=xA^{1/(k+1)}\) gives \(H=w^{k+1}\).
After additionally subtracting half the difference, the two sheets
are
\[
 \pm\frac{k+1}{2}w^k\,dw.
 \tag{9}
\]
Their union is again a plane \(A\)-type curve times a disk.

These are changes of base coordinates, followed by translation
by a closed base one-form, so their cotangent lifts preserve the
original finite-polarization setting. They are stronger than a
symplectic coordinate change mixing base and fiber.

The calculation extends the generic double-cover calculation in
[rank_two_nonintersecting_wall_construction.md](rank_two_nonintersecting_wall_construction.md)
to arbitrary transverse vanishing order. Unlike that older smooth
spectral case, (7) is allowed to be nonnormal.

## 2. The actual norm block also loses the smooth parameter

Suppose the cluster in Section 1 comes from an actual pluriharmonic
norm map. The derivative-flat splitting of Gromov--Schoen groups
distinct central spectral values into fixed vector-space blocks.
The precise local statements are Lemma 6.2 and Theorem 6.3(ii):
<https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/785.pdf>.
The translation from these products to fixed norm blocks is
spelled out in
[clean_harmonic_norm_microsupport_arbitrary_spectra.md, Section 3](clean_harmonic_norm_microsupport_arbitrary_spectra.md).

In the chosen block remove its common scalar height, which is
the real part of a primitive of the common closed eigenform.
In the coordinates of Section 1, every remaining eigenform is
a function of \(w\) times \(dw\). This remains true if the two
sheets have cycle multiplicities: subtract the weighted mean,
which is also a form in \(w\) alone after removing the common
base form.

It follows that the residual metric differential vanishes on
the two real directions tangent to the \(s\)-disk. The norm map
is locally Lipschitz. Absolute continuity on coordinate lines,
applied to distances from a countable dense set of building
points, therefore makes the map independent of \(s\). This
argument uses the full metric differential on the dense
apartment locus and then its almost-everywhere extension;
continuity gives the assertion everywhere.

Consequently the actual norm sheaf of this block is pulled
back from a one-variable norm sheaf, after the common scalar
translation of its real height coordinate. This is a statement
about the full norm object, not merely its spectral support.
It is local on the smooth parameter disk; it does not suppress
possible monodromy when moving around the singular divisor
globally.

Having two distinct eigenforms is not the same as having a
two-dimensional coefficient block. The residue lift below
applies to a block of total coefficient dimension at most two,
or separately to a central phase graded piece of that dimension.

## 3. A finite two-dimensional residue diagram always lifts

Let \(k\) be a finite field and let \(\mathcal F\) be the actual
ordinary residue sheaf in a sufficiently small central norm
phase window. Assume its constant ambient residue space is
\(V=k^2\). Thus
\[
 \mathcal F\subset V_M
 \tag{10}
\]
is a subsheaf of the constant sheaf on a small real analytic
space-time neighborhood \(M\). Its stalks are \(0\), lines
\(L_i\subset V\), or \(V\). For a subspace \(D\subset V\), put
\[
 U_D=\{z\in M:D\subset\mathcal F_z\}.
 \tag{11}
\]
For an actual norm residue these are open strict subgraph
domains. Only finitely many lines occur, because \(k\) is
finite. Include all lines if convenient and write
\(U_i=U_{L_i}\), \(U_*=U_V\). Then
\[
 U_*\subset U_i,\qquad U_i\cap U_j=U_*
                         \quad(i\ne j).
 \tag{12}
\]
These are equalities of the actual domains, not an assumed
general-position description of the front.

Let \(\mathcal O=W(k)\). Choose direct-summand lifts
\[
 \widetilde L_i\subset\mathcal O^2
                  \quad\text{with reduction }L_i.
 \tag{13}
\]
Every pair of distinct such lifts is complementary: its
determinant is a unit because its reduction is nonzero.
Define \(\widetilde{\mathcal F}\subset(\mathcal O^2)_M\) as
the sum of the images of
\[
 \bigoplus_i(\widetilde L_i)_{U_i,!}
       \ \oplus\ (\mathcal O^2)_{U_*,!}
       \longrightarrow(\mathcal O^2)_M.
 \tag{14}
\]
Here extension by zero is followed by the inclusion of the
constant coefficient module. By (12), the stalks of (14) are
exactly \(0,\widetilde L_i,\mathcal O^2\), in the same regions
as those of \(\mathcal F\). Thus they are finite free over
\(\mathcal O\).

There is an explicit resolution
\[
 0\longrightarrow
   \bigoplus_i(\widetilde L_i)_{U_*,!}
 \longrightarrow
   \bigoplus_i(\widetilde L_i)_{U_i,!}
          \oplus(\mathcal O^2)_{U_*,!}
 \longrightarrow\widetilde{\mathcal F}\longrightarrow0.
 \tag{15}
\]
The first map sends \(v_i\) to \(v_i\) in its own line summand
and to \(-v_i\) in the ambient summand. Exactness is immediate
at each stalk: on \(U_*\) it is the presentation of the sum
of the line inclusions and the identity of \(\mathcal O^2\);
off \(U_*\) there is at most one nonzero line summand.
Reducing (15) gives the identical presentation of
\(\mathcal F\). Consequently
\[
 \widetilde{\mathcal F}\otimes_{\mathcal O}^{L}k
                         \simeq\mathcal F.
 \tag{16}
\]

This constructs the whole sheaf and all generization maps,
not only a lift of its stalk dimensions. No compatibility
among three independent subspaces is being assumed: in
dimension two every two distinct lines already span \(V\).

### Clean microsupport and generic microrank

The actual residue is real-constructible on a finite local
subanalytic stratification. The same is true of (14).
Subanalytic local Morse tests suffice to detect the
microsupport of these constructible sheaves. For such a
test, choose a sufficiently small subanalytic ball and
half-ball. Its sheaf-cohomology complex
with coefficients \(\widetilde{\mathcal F}\) is a bounded
perfect \(\mathcal O\)-complex: a finite triangulation gives a
finite complex of finite free coefficient modules. Derived
base change reduces this complex to the corresponding test
for \(\mathcal F\).

If that reduction is zero, derived Nakayama says that the
perfect \(\mathcal O\)-complex is zero. Thus
\[
 \operatorname{SS}(\widetilde{\mathcal F})
                     \subset\operatorname{SS}(\mathcal F).
 \tag{17}
\]
This argument is applied to the local tests defining
microsupport; it is not an Euler-characteristic comparison.
If a generic microstalk of \(\mathcal F\) is \(k\) in one
degree, the corresponding perfect \(\mathcal O\)-complex is
\(\mathcal O\) in that same degree. For example, this follows
by using a minimal bounded free complex over the local ring
\(\mathcal O\); its reduction has exactly one generator.

One can alternatively check the no-extra-support conclusion
directly from (15). All the domains \(U_i,U_*\) are the same
strict Lipschitz subgraphs as for the actual norm sheaf.
Their cone estimates are independent of coefficients. At a
collision, after removing the common derivative-flat height,
the residual Lipschitz constant tends to zero. This gives
the same allowed central ray. On apartment neighborhoods,
two complementary lifted lines give the usual two threshold
models.

Tensoring with \(\operatorname{Frac}W(k)\), and then with
\(\mathbf C\) via a field embedding, gives a complex
constructible sheaf with no additional microsupport and
the same generic microranks. For total block rank two with
two simple spectral sheets, those microranks are one.

### What this lift does not match

The resulting complex smooth microline reduces to the actual
finite-field microline through (16). Its characteristic-zero
monodromy need not equal the Teichmüller lift, or the result
of a previously fixed character \(k^\times\to\mathbf C^\times\).
For example, reduction in characteristic two cannot distinguish
a possible sign from \(+1\). Lifting the sheaf diagram
retains its additive extension data; it does not prescribe the
characteristic-zero monodromy independently of those data.

Therefore (14) is a positive local coefficient-transfer theorem,
but it does not by itself glue to a fixed global complement
object. Nor does it provide the angular/holomorphic comparison
with a regular microdifferential module, an untwisted formal
DQ lattice, or a pointwise assertion about a prescribed
reflexive symbol's Riemann--Roch defect.

## 4. Complex rank two does not force planar singularities

There is an elementary actual harmonic countertest. On a bidisk
with coordinates \((x,s)\), centered at \((0,2)\), put
\[
 H_1=\frac{x^3}{3},\qquad
 H_2=\frac{s x^3}{3},\qquad
 H_3=-\frac{(1+s)x^3}{3}.
 \tag{18}
\]
For every nonarchimedean local field \(K\), fix a basis of
\(K^3\) and define
\[
 \nu_{x,s}\left(\sum a_j e_j\right)
       =\min_j\{v_K(a_j)+\operatorname{Re}H_j(x,s)\}.
 \tag{19}
\]
This map takes values in one fixed apartment of the reduced
\(\mathrm{SL}_3\) building, since \(\sum H_j=0\).
It is locally energy-minimizing and pluriharmonic: its
coordinates are real parts of holomorphic functions, and
nearest-point projection onto the convex apartment cannot
increase a competitor's energy.

Use the normalization of the norm-sheaf note,
\(\lambda_j=2\partial(\operatorname{Re}H_j)=dH_j\).
Its three spectral branches are the graphs of
\[
 \lambda_j=dH_j,\qquad
 \lambda_1\wedge\lambda_2
                  =\frac{x^5}{3}\,dx\wedge ds.
 \tag{20}
\]
Thus its complex differential has rank two away from \(x=0\).
The branches coincide along \(D=\{x=0\}\) and are distinct
off \(D\), after shrinking at \(s=2\).

Their reduced union \(Y\subset T^*B\) has embedding dimension
four all along a smaller open subset of \(D\). Here is a
direct ring calculation. Write \(y=s-2\), and identify the
normalization with three copies of \(\mathbf C\{x,y\}\).
The ring of \(Y\) is generated inside their product by
\[
 x\mathbf1,\quad y\mathbf1,\quad
 P=x^2 c(y),\quad Q=\frac{x^3}{3}c',
 \tag{21}
\]
where
\[
 \mathbf1=(1,1,1),\quad
 c(y)=(1,2+y,-3-y),\quad c'=(0,1,-1).
 \tag{22}
\]
These four generators are independent modulo the square
of the maximal ideal. First \(x\mathbf1,y\mathbf1\) have
independent linear terms. After setting \(y=0\), the
degree-two terms of the square ideal are multiples of
\(x^2\mathbf1\), so \(P\) cannot lie in that ideal.
The degree-three terms are in
\[
 x^3\operatorname{span}\{\mathbf1,c(0)\}.
 \tag{23}
\]
Since \(\mathbf1,c(0),c'\) are independent, \(Q\) cannot
lie in the square ideal even after adding the other
generators. This proves the asserted embedding dimension.

In particular no local equation of \(Y\) has a nonzero
linear term at such a point. A plane curve times a smooth
factor has embedding dimension at most three. Therefore
this is not a planar product germ, even up to an arbitrary
holomorphic symplectic coordinate change.

Nevertheless its actual norm sheaf is entirely elementary,
and it has a diagonal complex quantization:
\[
 \nabla_h=h\,d+\operatorname{diag}(dH_1,dH_2,dH_3).
 \tag{24}
\]
The operators commute because the one-forms are closed
and diagonal. The central spectral module is the direct
sum of the three graph modules, namely the normalization
module, not necessarily \(\mathcal O_Y\).

Thus nonplanarity along a divisor cannot be excluded using
only local pluriharmonicity, clean norm microsupport, or
complex differential rank two. The example is a local
building norm family, not a global unbounded representation
on a compact projective surface.

## 5. The remaining divisorial problem is more precise

For a generic two-sheet collision with a simple rank-two
residue block, the geometry and the local coefficient
transfer have been reduced as above. Remaining tasks are
matching the resulting complex microline and extension
with the chosen complement object, and supplying the
holomorphic regular/untwisted quantization comparison.

For larger collision blocks, the two-dimensional subspace
argument in Section 3 does not apply. Complex rank two of
the differential does not bound the coefficient-block
dimension: (18) already gives a three-dimensional collision
block. Its special diagonal diagram happens to lift, but
one cannot infer the same for arbitrary higher-dimensional
norm diagrams from the rank of the differential.
