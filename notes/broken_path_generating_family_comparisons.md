# Broken paths and common generating-family stabilizations

September 1, 2026.

There is a local finite-dimensional broken-path construction that avoids
the excess critical points of the graph-and-multiplier phase. It has
exact quadratic subdivision maps and explicit common stabilizations with
arbitrary nondegenerate generating-family germs. This note proves these
statements and identifies the domain issue that remains for global
sublevel comparisons.

## 1. An endpoint polarization that works at ramification

Use cotangent coordinates \((q,\eta)\) on \(T^*U\), with
\(U\subset\mathbf C^n\), and parametrize a smooth Lagrangian germ by
\[
 y\longmapsto(q(y),\eta(y)).
\]
Choose a primitive \(h\) of its tautological form:
\(dh=\eta\,dq\). Choose a constant symmetric matrix \(A\) such that
\[
 r=\eta-Aq:Y\longrightarrow\mathbf C^n
 \tag{1}
\]
is a coordinate near the chosen point. Such \(A\) always exists:
the graph of \(A\) can be chosen transverse to both the vertical
Lagrangian and the tangent Lagrangian \(T_yY\). The determinant
\(\det(d\eta-A\,dq)\) is then nonzero and remains so after shrinking.
A single generic \(A\) works at any prescribed finite set of points.

Define
\[
 S_A(x,y)=h(y)+\eta(y)\cdot(x-q(y))
            +\frac12(x-q(y))^T A(x-q(y)).
 \tag{2}
\]
Closedness of the tautological form gives
\[
 d_yS_A=(d\eta-A\,dq)^T(x-q(y)).
 \tag{3}
\]
Thus the relative critical locus is exactly \(q(y)=x\), including
where \(q|_Y\) ramifies. Its equations cut out a smooth submanifold
regularly, because their derivative in \(x\) is invertible.
On it,
\[
 d_xS_A=\eta(y),\qquad S_A=h(y).
 \tag{4}
\]
The construction preserves both the original cotangent embedding and
the original real phase. It does not rotate the Liouville form.

In the coordinate \(r\), write
\[
 g_A(r)=h(y(r))-\frac12q(y(r))^TAq(y(r))-r\cdot q(y(r)).
 \tag{5}
\]
Then \(dg_A=-q(r)\,dr\), and (2) becomes
\[
 S_A(x,r)=g_A(r)+r\cdot x+\frac12x^TAx.
 \tag{6}
\]
This is a Legendre generating family in a polarization adapted to the
endpoint on \(Y\).

## 2. The broken-path action and exact subdivision

For \(N\ge1\), set \(q_N=x\) and define
\[
 S_{A,N}
 =g_A(r_0)+r_0q_1
    +\sum_{j=1}^{N-1}r_j(q_{j+1}-q_j)
    +\frac12x^TAx .
 \tag{7}
\]
The auxiliary variables are \(r_0,\ldots,r_{N-1}\) and
\(q_1,\ldots,q_{N-1}\); for \(N=1\) the formula is (6).
Its critical equations are
\[
 q(r_0)=q_1,\quad q_1=\cdots=q_N=x,\quad
 r_0=\cdots=r_{N-1}.
 \tag{8}
\]
Consequently every critical broken path is constant, and its initial
point lies in \(Y_x\). There are no additional critical points over a
branch point.

This really is the Liouville action on staircase paths. In the
symplectic coordinates \((q,r=\eta-Aq)\), begin at \(Y\), move
horizontally at fixed \(r_0\), then alternate vertical momentum jumps
and horizontal moves, ending over \(x\). Vertical segments contribute
zero to \(\int r\,dq\). Formula (7) equals
\(h(y)+\int\eta\,dq\), since
\(\eta\,dq=r\,dq+d(q^TAq/2)\).

Subdivide one term \(r(q'-q)\) by inserting \(q_*,r_*\). The new term
is
\[
 r(q_*-q)+r_*(q'-q_*),
\]
and the difference from the old term is
\[
 (r_*-r)\cdot(q'-q_*)=a\cdot b.
 \tag{9}
\]
The change of auxiliary variables
\(a=r_*-r,\ b=q'-q_*\) is invertible and fixes the old variables.
Thus subdivision is exactly stabilization by the nondegenerate
hyperbolic quadratic form \(a\cdot b\), without a Morse-lemma
approximation. Partitions have common refinements by taking their
union. These refinements compare all discretizations with the same
endpoint polarization.

## 3. An explicit common ancestor for an arbitrary generating family

Let \(F(q,z)\), with \(m\) auxiliary coordinates \(z\), be any
nondegenerate holomorphic generating-family germ for the same
parametrized Lagrangian and primitive. Thus \(F_z=0\) cuts out a smooth
\(n\)-fold regularly and identifies it with \(Y\), and \(F|_Y=h\).
Choose \(A\) as in (1). Consider
\[
 K_A(x;r,q,z)
 =F(q,z)-\frac12q^TAq-r\cdot q+r\cdot x
             +\frac12x^TAx.
 \tag{10}
\]
It is a common stabilization of \(F(x,z)\) and \(S_A(x,r)\).

First eliminate \((r,q)\), retaining \((x,z)\). The equations give
\(q=x,\ r=F_q(x,z)-Ax\), and the critical value is \(F(x,z)\).
This stabilization is explicitly hyperbolic. Put \(u=q-x\) and
\[
 B(x,z,u)=\int_0^1 F_q(x+s u,z)\,ds-Ax-\frac12Au,\qquad
 v=r-B(x,z,u).
\]
The fundamental theorem of calculus gives the exact identity
\[
 K_A(x;r,q,z)=F(x,z)-u\cdot v.
 \tag{11}
\]
The coordinate change is holomorphic on a sufficiently small convex
coordinate neighborhood and invertible because \(r\) occurs linearly.

Alternatively eliminate \((q,z)\), retaining \((x,r)\). Their equations
are
\[
 F_z(q,z)=0,\qquad F_q(q,z)-Aq=r.
 \tag{12}
\]
The first defines \(Y\), and the second is the coordinate \(r\) on
\(Y\). Their full Jacobian in \((q,z)\) is therefore invertible.
Equivalently, the Hessian in \((q,z)\) of
\(F(q,z)-q^TAq/2-rq\) is nondegenerate. Its unique critical value is
\(g_A(r)\). The holomorphic Morse lemma with parameters consequently
gives
\[
 K_A\simeq S_A(x,r)+Q,
 \tag{13}
\]
where \(Q\) is a nondegenerate quadratic form in \(n+m\) complex
variables. This equivalence is defined near the critical graph.

For two arbitrary generating-family germs, choose the same admissible
\(A\), apply (10) to each, and add the other quadratic factor to obtain
a common stabilization. This is a direct construction, not an appeal
to equality of microsupports.

## 4. Fold and cusp checks

For the fold \(q=z^2,\eta=z,h=2z^3/3\), take \(A=0\). Formula (2)
gives
\[
 S_0(x,z)=xz-z^3/3.
\]
Its critical equation is \(x=z^2\). In contrast, freeing the endpoint
momentum in \(h(z)+p(x-z^2)\) creates the unwanted entire cotangent
fiber at \(x=z=0\). The adapted broken-path construction pins the
initial momentum to the point of \(Y\).

For the ordinary cusp, start with
\[
 F(x_1,x_2,t)=t^4/4+x_1t^2/2+x_2t.
\]
On its critical locus,
\[
 q=(x_1,-t^3-x_1t),\qquad \eta=(t^2/2,t).
\]
Take \(A=\operatorname{diag}(1,0)\). Then
\[
 r_1=t^2/2-x_1,\qquad r_2=t
\]
are coordinates, and
\[
 g_A(r)=\frac12r_1^2-\frac12r_1r_2^2+\frac38r_2^4.
\]
Completing the square gives the exact polynomial identity
\[
 S_A(x,r)
 =F(x_1,x_2,r_2)+
   \frac12(r_1+x_1-r_2^2/2)^2.
 \tag{14}
\]
Thus the construction remains a regular generating family at the cusp,
with no extra critical component.

## 5. The precise global issue left by these formulas

Equations (7)--(13) construct comparison germs and common ancestors
near any finite central critical cluster. They also give honest
sublevel comparisons on domains where the indicated fiber coordinate
changes and quadratic eliminations are defined. In characteristic two,
the Thom orientation of each real quadratic stabilization introduces
no sign choice.

They do not produce a single global off-critical domain for all these
comparisons. Formula (13) is obtained near the critical graph of (12);
its Morse coordinates need not extend over a full sublevel set.
Likewise, if the vertices in (7) must remain in a cotangent coordinate
chart, the change in (9) only identifies neighborhoods, not an
unrestricted quadratic vector-space factor. Extending the new
quadratic variables over all of \(\mathbf C^{2n}\) is a valid
stabilization of a generating family, but those extra configurations
need no longer describe paths in that chart.

Hence the path method supplies the previously missing *explicit local*
common ancestors. To obtain global comparisons of the periodic
lattices, one still needs domains and boundary conditions preserved by
these common-ancestor maps, together with their descent as cotangent
charts and endpoint polarizations change. Shrinking around one common
central cluster is compatible with the existing local Sato comparison;
the formulas do not assert that this alone compares every global
bottom-phase choice.

This distinction is consistent with the primary sources. Chaperon's
[1990 account, Proposition 1, Theorem 2, and the proof of Lemma 3](https://www.numdam.org/item/RCP25_1990__41__191_0.pdf)
provides local mixed-polarization phases and the composition formula
for adding discrete path variables. Its global existence theorem
starts with a Hamiltonian isotopy of the zero section. A modern
canonical broken-trajectory construction has the analogous initial
condition in [Oh--Yu, Theorem 1.17](https://arxiv.org/html/2311.18510v3).
Neither theorem supplies that initial condition for a general
holomorphic spectral surface. The distinction between global
generating families and their germs is also explicit in
[Courte--Shende, Theorem A and §3.2](https://arxiv.org/html/2606.00687v1):
their classification retains the full sublevel sheaf as separate
global data.
