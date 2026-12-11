# Tests of global holomorphic phase constructions

September 1, 2026.

Let \(X\) be a connected smooth projective complex variety and
\(Y\subset T^*X\) a smooth reduced Lagrangian, finite and surjective
over \(X\). Its Liouville form is \(\lambda_Y\), and
\(\operatorname{Re}\lambda_Y=df\) for a circle-valued function \(f\).
The observations below concern proposed finite-dimensional phase
constructions. They do not assert nonexistence of the desired sheaf.

## 1. A single-valued global holomorphic phase forces the zero section

Suppose \(q:Z\to X\) is a smooth holomorphic map and a globally
defined holomorphic function \(S:Z\to\mathbf C\) has relative critical
locus \(Y\), with the usual identification

\[
Y\longrightarrow T^*X,\qquad
y\longmapsto d_XS(y).
\]

This includes a function on any neighborhood of the whole critical
locus; \(Z\) itself need not be compact. On \(Y\),

\[
\lambda_Y=d(S|_Y).
\]

But \(Y\) is compact, so the holomorphic function \(S|_Y\) is constant
on each component. Hence \(\lambda_Y=0\). At an étale point of
\(Y\to X\), its value is \(\xi_y\circ d\pi_y\); therefore
\(\xi_y=0\). Density of the étale locus implies that the embedded
spectral variety is the zero section.

Adding auxiliary variables, or constructing the ambient space by a
deformation to the normal cone, does not change this argument whenever
the result is still a single global holomorphic function with compact
critical locus. A holomorphic map to \(\mathbf C/\mathbf Z\cong
\mathbf C^*\) is also constant on \(Y\).

Integral real periods do not supply a replacement by a fixed complex
torus. For an explicit example, take

\[
X=E_i\times E_{i\sqrt2},\qquad
E_\tau=\mathbf C/(\mathbf Z+\tau\mathbf Z),\qquad
Y=\operatorname{graph}(dz_1+dz_2).
\]

The primitive \(f=\operatorname{Re}(z_1+z_2)\bmod\mathbf Z\) is
well-defined. However, the complex period group of \(dz_1+dz_2\) is

\[
\mathbf Z+i(\mathbf Z+\sqrt2\,\mathbf Z),
\]

which is not discrete. It cannot be contained in the period lattice of
a one-dimensional complex Lie group. Thus even this elementary rank-one
example admits no global holomorphic phase into such a group whose
differential is the prescribed form. Its direct circle-lattice
construction does exist.

## 2. A closed one-form avoids compactness but retains a determinant constraint

Suppose instead that \(Z\to X\) has relative dimension \(m\) and
a closed holomorphic one-form \(\beta\) on \(Z\) has relative part
\(\beta_{Z/X}\) cutting out \(Y\) regularly. Then

\[
N_{Y/Z}\simeq\Omega^1_{Z/X}|_Y,
\qquad
\omega_{Y/X}\simeq
\bigl(\omega_{Z/X}|_Y\bigr)^{\otimes2}.
\tag{1}
\]

The first isomorphism follows from the regular zero-section
description; the second is adjunction. Thus a regular global
holomorphic critical presentation by a closed one-form already
constructs an actual holomorphic square root. This is the determinant
constraint noted in `global_constructible_existence_audit.md`, now
separated from the stronger obstruction to a single-valued function.

There is also a real necessary condition. If a smooth circle-valued
generating family on a smooth fibration \(Z\to X_{\mathbf R}\) cuts
out \(Y_{\mathbf R}\) regularly, put
\(V=T(Z/X_{\mathbf R})|_Y\). Its tangent sequence gives

\[
[TY_{\mathbf R}]-\pi^*[TX_{\mathbf R}]
=[V]-[V^*]=0\quad\text{in }KO^0(Y).
\tag{2}
\]

The last equality uses a metric on \(V\). Neither stabilization nor
replacement of the auxiliary vector bundle removes this necessary
condition. For generating families on trivial real bundles, the full
semilocal obstruction is expressed by the stable Gauss map; see
[Courte–Shende, §§1 and 2.2](https://arxiv.org/html/2606.00687v1#S2.SS2).
That classification concerns germs near the critical locus. Its global
classification additionally retains the sublevel sheaf, so it does not
construct the missing ambient sheaf from these germs alone.

## 3. The direct graph-and-multiplier phase has extra critical points

Work in coordinates \(x\) on \(X\), and choose a local primitive
\(h\) of \(\lambda_Y\). A natural phase obtained from the graph of
\(\pi\) is

\[
S(x,y,p)=h(y)+\langle p,x-\pi(y)\rangle,
\]

with auxiliary variables \((y,p)\). Its relative critical equations are

\[
x=\pi(y),\qquad
(d\pi_y)^*(p-\xi_y)=0.
\tag{3}
\]

At ramification, (3) includes the affine family
\(p\in\xi_y+\ker(d\pi_y)^*\). The intended point \(p=\xi_y\)
is only one member. Since \(d_xS=p\), these are unwanted spectral
directions, not redundant parametrizations of the intended direction.

For the simple branch

\[
x=z^2,\qquad \xi=z,\qquad h(z)=2z^3/3,
\]

the equations become

\[
x=z^2,\qquad z(z-p)=0.
\]

Besides the intended component \(p=z\), there is a component
\(x=z=0\) with arbitrary \(p\), mapping to the whole cotangent fiber
over zero. Quadratic modifications can remove this defect locally;
that is part of choosing a transverse generating-family polarization.
The graph/diagonal construction by itself does not make these choices
or their global comparisons.

## 4. Keeping only a sheaf on the critical locus loses the necessary transport

Let \(\pi:\Delta_z\to\Delta_x\) be \(x=z^2\), and let
\(H\in D^b_c(\Delta_z;K)\), where \(K\) is any field. Suppose
\(H|_{\Delta_z^*}\) is a rank-one local system in one fixed degree.
Then \(R\pi_*H\) cannot be a rank-two local system on \(\Delta_x\)
in that degree.

Indeed, on \(\Delta_x^*\) its fiber is the direct sum of the two
sheet fibers. A meridian exchanges those summands, acting in suitable
bases by

\[
\begin{pmatrix}0&a\\b&0\end{pmatrix},\qquad a,b\in K^\times.
\tag{4}
\]

It cannot be the identity, including in characteristic two. A local
system on the disk must have identity meridian monodromy. Changing the
stalk or derived extension at the branch point does not change (4).
The same argument works transversely to a simple branch divisor and
with other unramified sheets present.

Thus an ordinary constructible object supported on \(Y\), with only
the one-dimensional critical-point groups away from ramification,
cannot by this direct image produce the desired ambient local system.
The missing maps must mix the critical-point contributions before that
restriction to the critical locus is made.

Canonical vanishing-cycle constructions on Lagrangian intersections
provide genuine sheaves on those intersections; their assertion is
precisely of that scope. See
[Bussi's construction](https://arxiv.org/abs/1404.1329) and
[Brav–Bussi–Dupont–Joyce–Szendrői's stabilization theorem](https://arxiv.org/abs/1211.3259).
Applying such a theorem fiber by fiber does not supply the off-critical
sublevel spaces and their comparison maps as the fibers collide.
The obstruction (4) would apply to a proposed ordinary critical-locus
family whose direct image were claimed to do so.

These tests leave open constructions retaining full sublevel or
nearby-cycle data on a larger space with appropriately twisted phases.
They show why a single global holomorphic function, the unmodified
diagonal multiplier phase, and critical-locus-only descent do not
provide that construction.
