# Geometric endomorphism sheaves and the limits of common normalization

September 1, 2026.

This note audits the local comparison argument and supplies a connected
compact spectral example in which the actual first obstruction sheaf
has nonzero second cohomology. The example has an explicit global
quantization. Its purpose is therefore to distinguish vanishing of
the particular gluing obstruction from acyclicity of its coefficient
sheaf. It also rules out a global choice of a time cut avoiding all
phases, even in this étale example.

Write \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\).

## 1. The local comparison and intrinsic ideal pass the audit

Assume the finite ordinary Milnor sheaves and their normalized
simple microstalks established in
[the local models](general_local_milnor_lattice_models.tex).
Recenter a periodic model at \(x_0\), choose a safe time cut, and
write the gap lattices as

\[
 \Lambda^0\supset\Lambda^1\supset\cdots
 \supset\Lambda^q=t\Lambda^0.
 \tag{1}
\]

On the window about the \(a\)-th distinct central phase the
active residue is

\[
 W_a=L/\Lambda^a\ \subset\
 \Delta_a=\Lambda^{a-1}/\Lambda^a.
 \tag{2}
\]

This is a finite \(k\)-sheaf with zero stalk at the central
phase point. Closed sublevels are essential for that assertion.
The zero-stalk Sato argument applies to (2), even when the
original model had a different center. It gives the unique
comparison of the active residue germs inducing identity on
their simple microstalks.

There is no missing full-period assertion in the subsequent
adapted-basis construction. The lattice in each window is
exactly the inverse image of \(W_a\) in \(\Lambda^{a-1}\).
Consequently a constant \(K\)-matrix matching the chains and
their active residue maps matches all lattice stalks and all
sheaf maps on that window. It matches the gap lattices as well,
and compatibility with \(t\) extends it to every period.
This proves actual local comparisons after shrinking; it does
not prove that comparisons exist on arbitrarily prescribed
large overlaps.

Define, on a chart,

\[
 \mathscr J=
 \ker\!\left(\operatorname{End}_{B}(L)
       \longrightarrow\pi_*\operatorname{End}_k(\mu L)\right).
 \tag{3}
\]

Here endomorphisms are taken over the whole circle cylinder.
The zero-stalk argument applied to (2) identifies its stalk with

\[
 J=\{u\in\operatorname{End}_B(\Lambda^0):
        u\Lambda^{a-1}\subset\Lambda^a\text{ for every }a\}.
 \tag{4}
\]

Indeed a microlocally zero map has zero active residue germ,
hence zero bottom map on \(\Delta_a\). Conversely (4) makes the
map zero on each active residue and preserves every lattice
between its endpoints. Thus the two definitions agree.

This proves the local bounds and recentering invariance used in
[the correction argument](global_angle_scattering_attempt.md).
In particular \(\mathscr J\) is an intrinsic sheaf, and its
associated quotients descend under the actual comparisons.
No canonical choice of adapted lifts is supplied by this proof.

## 2. The rank-two quotient at a collision of two phases

Consider the direct sum of two graph models with distinct
spectral covectors. Near a point where their circle phases
agree, choose lifts \(h_1,h_2\) near the same real number and
a bottom frame \(e_1,e_2\).
When \(h_1<h_2\), the chain has middle lattice
\(tBe_1\oplus Be_2\). Formula (4) gives

\[
 J_+=
 \begin{pmatrix}
 tB&tB\\ B&tB
 \end{pmatrix},
 \qquad
 J_+^2=
 \begin{pmatrix}
 tB&t^2B\\ tB&tB
 \end{pmatrix}.
 \tag{5}
\]

For the other order the formulas are transposed. At the
phase-collision point there is only one central step, so

\[
 J_0=tM_2(B),\qquad J_0^2=t^2M_2(B).
 \tag{6}
\]

These are stalk statements about endomorphisms of the full
nearby model, rather than endomorphisms of the time fiber alone.
In particular the equality of phases does not allow arbitrary
constant \(k\)-mixing: the two distinct spectral directions
determine the two simple residue summands.

Let \(Z\) be the spatial phase-collision hypersurface and put
\(\mathcal A_1=\mathscr J/\mathscr J^2\).
Let \(\mathcal D\) be the rank-two sheaf whose fibers are the
diagonal endomorphisms on the two spectral lines; sheet
permutations act by permuting its two coordinates.
Equations (5)--(6) show that the diagonal part of
\(\mathcal A_1\) is

\[
 i_*(\mathcal D|_Z),\qquad i:Z\hookrightarrow X.
 \tag{7}
\]

It is a direct summand. Here are explicit maps proving this.
Multiplication by \(t\) embeds the spectral diagonal algebra
in \(\mathscr J\). Modulo \(\mathscr J^2\), its first
coefficient vanishes off \(Z\), while on \(Z\) it is the
diagonal of \(J_0/t^2M_2(B)\).
This gives the inclusion in (7). Conversely, for a section
of \(\mathscr J\) near \(Z\), take the diagonal entries of
its matrix divided by \(t\), reduce modulo \(t\), and
restrict to \(Z\). Equations (5)--(6) make this well-defined
modulo \(\mathscr J^2\). It is a left inverse.
These maps commute with permutations and with rescaling
the individual spectral generators by powers of \(t\).
They therefore descend for a monomial global local system.

Thus actual geometric collision loci can support positive-degree
cohomology of the obstruction sheaves. They do not have to be
acyclic despite being built from local sublevel comparisons.

## 3. A connected compact projective spectral example

Let \(E=\mathbf C/(\mathbf Z+i\mathbf Z)\). Choose a smooth
projective curve \(C\) with a fixed-point-free involution
\(\iota\); for example take a connected étale double cover of
a curve of genus two. The involution

\[
 \sigma(z,c)=(-z,\iota(c))
\]

acts freely on \(E\times C\). Put

\[
 X=(E\times C)/\langle\sigma\rangle.
 \tag{8}
\]

On the étale cover \(E\times C\to X\), take the two disjoint
Lagrangian graphs \(\operatorname{graph}(dz)\) and
\(\operatorname{graph}(-dz)\). Their disjointness follows from
the fact that \(dz\) never vanishes. The cotangent action of
\(\sigma\) exchanges the graphs. Their quotient is a connected
smooth Lagrangian \(Y\hookrightarrow T^*X\), and

\[
 Y\simeq E\times C,\qquad
 \pi:Y\to X
\]

is finite étale of degree two. Under this identification
\(\lambda|_Y=dz\), and the integral circle phase is

\[
 f(z,c)=\operatorname{Re}z\bmod\mathbf Z.
 \tag{9}
\]

The construction of
[the direct local-system note](direct_local_system_branch_analysis.md)
gives an actual global system from the character
\(t^{-\int\operatorname{Re}dz}\). The direct sum of its two
graph lattices on the étale cover descends as well. Hence this
example already has the required global periodic lattice sheaf.

Nevertheless its \(\mathcal A_1\) has nonzero \(H^2\).
Upstairs the phases over a base point are
\(\operatorname{Re}z\) and \(-\operatorname{Re}z\).
They agree precisely when

\[
 \operatorname{Re}z=0\quad\text{or}\quad
 \operatorname{Re}z=\tfrac12
 \pmod{\mathbf Z}.
 \tag{10}
\]

The collision set \(Z\subset X\) is the image of these two
smooth hypersurfaces. Its inverse image in \(Y\) is the
disjoint union of two copies of \(S^1\times C\).
The diagonal sheaf in (7) is
\(\mathcal D|_Z=\pi_*k_{\pi^{-1}Z}\). Therefore the split
summand (7) gives

\[
 H^2(\pi^{-1}Z,k)
 \ \hookrightarrow\ H^2(X,\mathcal A_1).
 \tag{11}
\]

This injection uses the explicit sheaf splitting, not
averaging over the double cover. In particular it remains
valid in characteristic two. The group on the left is
nonzero: each component \(S^1\times C\) has

\[
 H^2(S^1\times C,k)
   \simeq H^2(C,k)\oplus
          \bigl(H^1(S^1,k)\otimes H^1(C,k)\bigr).
 \tag{12}
\]

Thus the geometric hypotheses, even with connected \(Y\), do
not force the actual coefficient sheaves in the gluing
problem to have vanishing \(H^2\). The gluing class in this
example is zero because the global lattice has already
been constructed.

Even determinant normalization does not make every such
first-order coefficient acyclic. At a collision, its
trace-zero diagonal part in characteristic two is the
scalar line \(kI_2\). A representative lifts to a
determinant-one automorphism, for example
\(\operatorname{diag}((1+t)^{-1},1+t)\), whose leading term
is \(I_2+tI_2\). This scalar collision part is a split
summand \(i_*k_Z\) of the determinant-one first associated
quotient: take the common diagonal coefficient on \(Z\)
as projection. Each component of \(Z\) fibers over
\(C/\iota\) and has a section at \(\operatorname{Im}z=0\).
Consequently \(H^2(Z,k)\ne0\) as well.

## 4. There is no global blank time section in this example

Suppose a continuous cut \(b:X\to\mathbf R/\mathbf Z\)
avoided every spectral phase. Pull it back to \(E\times C\)
and restrict to the real circle in \(E\), with a point of
\(C\) fixed. Writing its coordinate as \(x\in\mathbf R/\mathbf Z\),
one obtains a map \(b_0:S^1\to S^1\) with

\[
 b_0(x)\ne x,\qquad b_0(x)\ne -x
 \quad\text{for every }x.
 \tag{13}
\]

The first inequality makes \(b_0(x)-x\) a map to the
punctured circle, hence of degree zero. It forces
\(\deg b_0=1\). The second similarly forces
\(\deg b_0=-1\), a contradiction.

Thus even a connected étale spectrum with an explicit
quantization can have no global time cut avoiding its
front. Choosing a global lower or upper collar to turn
all comparisons into one zero-stalk normalization cannot
be the general gluing construction.

The associated quotient is unchanged by replacing an actual
comparison by another one: their ratio lies in \(1+\mathscr J\),
which acts trivially on \(\mathscr J/\mathscr J^2\).
Thus changing the angle used to select comparisons cannot
turn this particular coefficient sheaf into an acyclic one.

The local zero-stalk theorem remains useful and valid.
The extra geometry required globally must trivialize the
particular obstruction classes, rather than contract all
the geometric endomorphism coefficient sheaves or select
a nonexistent global gap in the circle phases. These
examples do not rule out an angle-dependent construction
of the required specific corrections.
