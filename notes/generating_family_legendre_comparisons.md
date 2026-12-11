# Explicit comparisons between mixed generating-function charts

Let \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\). The coordinate on
the real cover of the circle is \(s\). This note constructs comparisons
for changes of mixed coordinates by partial Legendre transform. They
identify the full local sublevel-cohomology filtration, including a
ramified cluster, rather than only its individual vanishing groups.

## 1. A Thom map for the entire real sublevel filtration

Let \(S_x(z)\) be a holomorphic generating family with \(m\) complex
phase variables, and put \(h_x(z)=\operatorname{Re}S_x(z)\). Choose a
compact phase domain \(D\) and a bounded interval of levels. Write

\[
 A_x(s)=\{z\in D:h_x(z)\le s\}.
\]

Consider the stabilization

\[
 S_x^{\mathrm{st}}(z,v)
   =S_x(z)+v_1^2+\cdots+v_d^2.
 \tag{1}
\]

There is an explicit isomorphism, natural in \(x\) and in all sublevel
restriction maps,

\[
 R\Gamma(D^{\mathrm{st}},A_x^{\mathrm{st}}(s);k)[d]
       \simeq R\Gamma(D,A_x(s);k).
 \tag{2}
\]

Here the stabilized compact domain can be chosen as a product in
quadratic coordinates. To prove (2), write \(v=a+ib\), so that

\[
 \operatorname{Re}\sum v_i^2=|a|^2-|b|^2.
\]

Choose a bounded box in \(a\) and a closed ball \(\overline B_R^d\) in
\(b\), with

\[
 R^2>\sup_{x,z,s}\bigl(h_x(z)-s\bigr).
 \tag{3}
\]

These choices are made on a sufficiently small parameter neighborhood.
For a local quadratic normal form, shrink the original phase domain
and height window so that (3) holds inside that normal-form
neighborhood.

The contraction \(a\mapsto(1-u)a\), \(0\le u\le1\), decreases the
function. It is therefore a homotopy of pairs and identifies the
stabilized pair with

\[
 \left(D\times\overline B_R^d,\
       \{(z,b):h_x(z)-|b|^2\le s\}\right).
 \tag{4}
\]

The complement of the closed subset in (4) is

\[
 E_x(s)=
 \{(z,b):h_x(z)>s,\ |b|^2<h_x(z)-s\}.
 \tag{5}
\]

Projection onto \(z\) makes it an open \(d\)-ball bundle over
\(U_x(s)=D\setminus A_x(s)\). An explicit trivialization is

\[
 (z,b)\longmapsto
 \left(z,\frac{b}{\sqrt{h_x(z)-s}}\right).
\]

For a closed subset \(A\) of a compact domain \(D\),
\(R\Gamma(D,A;k)=R\Gamma_c(D\setminus A;k)\).
Compactly supported fiber integration in (5) now gives

\[
 R\Gamma_c(E_x(s);k)[d]\simeq R\Gamma_c(U_x(s);k),
\]

proving (2). Its inverse is the Thom map: take the product with the
nonzero class in \(H_c^d(\mathbb R^d;k)\), and use the inverse of the
pair contraction above. Over \(k\) this class has no orientation
ambiguity.

The construction is natural in the level. Increasing \(s\) gives
inclusions of the open sets \(U_x(s)\) and of their ball bundles
\(E_x(s)\); integration commutes with extension by zero under these
inclusions. The contraction is also a homotopy over the entire
parameter-height space. Thus (2) is an isomorphism of relative
cohomology sheaves, not a collection of unrelated stalk isomorphisms.

In ordinary cohomology, let

\[
 T_s:H^m(D,A_x(s);k)
       \xrightarrow{\sim}
       H^{m+d}(D^{\mathrm{st}},A_x^{\mathrm{st}}(s);k)
 \tag{6}
\]

be the forward Thom map. Its inverse is contraction followed by fiber
integration. The maps \(T_s\) commute with all maps to a common lower
level. Product stabilizations compose by the product of their Thom
classes, which is the Thom class of the product negative space.

This argument does not rotate the height function. All sublevels are
for the original real part of \(S\).

## 2. One position variable replaced by its cotangent variable

Use base coordinates \((x,y)\), and suppose one mixed chart on the
Lagrangian has coordinates \((x,w)\), where \(w\) is the coefficient
of \(dy\). A mixed potential \(G(x,w)\) gives the old generating family

\[
 S_0(x,y;w)=G(x,w)+yw,
\]

with equations

\[
 y=-G_w(x,w),\qquad
 \xi_x=G_x(x,w),\qquad \xi_y=w.
 \tag{7}
\]

Assume \(G_{xx}\ne0\) at the point under consideration. Then \((p,w)\),
where \(p=G_x(x,w)\), is another mixed coordinate system. Let
\(q=q(p,w)\) be the holomorphic solution of
\(p=G_q(q,w)\), and define

\[
 H(p,w)=G(q(p,w),w)-p\,q(p,w).
\]

Since \(H_p=-q\) and \(H_w=G_w(q,w)\), the new generating family

\[
 S_1(x,y;p,w)=H(p,w)+xp+yw
 \tag{8}
\]

has exactly the same critical locus, spectral covectors, and critical
primitive as \(S_0\).

This is an actual quadratic stabilization after a change of phase
coordinates. Set \(p_0=G_x(x,w)\). Taylor expansion in \(p\) gives

\[
 S_1-S_0=(p-p_0)^2A(x,w,p),\qquad
 A(x,w,p_0)=-\frac{1}{2G_{xx}(x,w)}.
 \tag{9}
\]

The holomorphic function \(A\) is a unit. On a small neighborhood
choose a holomorphic square root and put

\[
 v=(p-p_0)\sqrt{A(x,w,p)}.
\]

The derivative in \(p\) is nonzero, so this is a phase-coordinate
change over \((x,y,w)\), and

\[
 \boxed{\ S_1=S_0+v^2.\ }
 \tag{10}
\]

Choose the new compact phase domains by transporting the product
domains of §1 through this coordinate change. Equation (6), with
\(d=1\), is the requested comparison of their full sublevel
cohomology; its inverse is the explicit fiber-integration map.
In particular it is defined before choosing a thimble basis.

### A common phase with a hyperbolic quadratic

There is also a convenient common stabilization which avoids a square
root on the old side:

\[
 C(x,y;q,p,w)=G(q,w)+p(x-q)+yw.
 \tag{11}
\]

Put

\[
 a=q-x,\qquad
 P(x,a,w)=
 \begin{cases}
 [G(x+a,w)-G(x,w)]/a,&a\ne0,\\
 G_x(x,w),&a=0,
 \end{cases}
 \qquad b=p-P(x,a,w).
\]

The divided difference \(P\) is holomorphic, and this triangular
coordinate change is invertible. Direct substitution gives

\[
 \boxed{\ C=S_0-ab.\ }
 \tag{12}
\]

The form \(-ab\) is a nondegenerate quadratic form in two complex
variables. For example, \(a=v_1+iv_2,\ b=-v_1+iv_2\) gives
\(-ab=v_1^2+v_2^2\).

On the other side, the critical equation for \(q\) in (11) is
\(G_q(q,w)=p\). Its Hessian \(G_{qq}\) is invertible. The
holomorphic Morse lemma with parameters therefore writes

\[
 C=S_1+\zeta^2
\]

after a phase-coordinate change fixing \((x,y,p,w)\). Thus \(C\)
is a two-variable stabilization of \(S_0\) and a one-variable
stabilization of \(S_1\). The Thom maps on the two sides identify
their degree-normalized relative cohomology. These are cohomological
Thom identifications; the unstabilized pairs need not be homotopy
equivalent without the degree shifts.

## 3. Two different corank-one mixed polarizations

The same common phase also treats a change from the mixed coordinates
\((x,\xi_y)\) to \((y,\xi_x)\), even when \(G_{xx}=0\).

Starting from (7), the new coordinates on the Lagrangian are

\[
 (y,p)=(-G_w(q,w),G_q(q,w)).
\]

Their Jacobian determinant is \(\det\operatorname{Hess}G\). If it is
nonzero, solve for \(q=q(y,p)\), \(w=w(y,p)\) and put

\[
 \widehat H(y,p)
   =G(q,w)-pq+yw,\qquad
 S_2(x,y;p)=\widehat H(y,p)+xp.
 \tag{13}
\]

Differentiation gives
\(d\widehat H=w\,dy-q\,dp\), so \(S_2\) is the second mixed chart
for precisely the same Lagrangian and primitive.

Now regard \(C\) in (11) as a function of \((q,w)\) with
\((x,y,p)\) as parameters. Its critical equations are the two equations
above, and its phase Hessian is \(\operatorname{Hess}G\). The
holomorphic Morse lemma with parameters gives

\[
 C=S_2+\zeta_1^2+\zeta_2^2.
 \tag{14}
\]

Together, (12) and (14) give a common stabilization of two genuinely
different one-variable phase germs. For a common admissible model of
\(C\), with comparisons to the two quadratic product domains, both
Thom maps land in its relative cohomology. If these maps are
\(T_0\) and \(T_2\), the comparison and its inverse are

\[
 J=T_2^{-1}T_0,\qquad J^{-1}=T_0^{-1}T_2.
 \tag{15}
\]

They respect every original real sublevel. No identification of
individual thimbles or matching of their bases enters (15).
The common phase formula alone does not identify independently
prescribed compact domains: their collar or refinement comparisons
must be retained. For (10), in contrast, the target domain was
explicitly transported from a single product, so the complete
comparison requires no second domain comparison.

## 4. The induced comparison of ordinary lattices

Suppose the local Milnor model for \(S_i\), with \(m_i\) phase
variables, has its relative cohomology concentrated in degree \(m_i\).
Choose a common lower level \(s_-\), and write

\[
 V_i=H^{m_i}(D_i,A_i(s_-);k),\qquad
 W_i(s)=H^{m_i}(D_i,A_i(s);k)\subset V_i.
\]

For any of the comparisons above, naturality with respect to the
lower level gives a commuting square

\[
 \begin{array}{ccc}
 W_0(s)&\xrightarrow{\ J_s\ }&W_i(s)\\
 \big\downarrow&&\big\downarrow\\
 V_0&\xrightarrow{\ J_-\ }&V_i .
 \end{array}
 \tag{16}
\]

In particular \(J_-(W_0(s))=W_i(s)\). Therefore the constant
\(B\)-linear extension of \(J_-\) gives an actual isomorphism

\[
 \boxed{\quad
 W_0(s)\otimes_kB+t(V_0\otimes_kB)
 \xrightarrow{\ J_-\otimes B\ }
 W_i(s)\otimes_kB+t(V_i\otimes_kB).
 \quad}
 \tag{17}
\]

Its inverse is the \(B\)-linear extension of \(J_-^{-1}\).
The map commutes with multiplication by \(t\), so extends to the
periodic lattices and their \(K\)-local systems. It is an isomorphism
of ordinary sheaves, including their generization maps.

The formulas above match the critical primitives exactly. More
generally, match their real lifts first. If the target primitive is
the source primitive plus an integer \(n\), the convention
\(F_{s+1}=tF_s\) gives

\[
 F'_s=F_{s-n}=t^{-n}F_s.
\]

Thus the comparison includes multiplication by \(t^{-n}\).
An imaginary additive constant does not affect the sublevels.

### An explicit ramified example

Take

\[
 G(x,w)=x^2/2-w^3/3.
\]

The two generating families are

\[
 S_0=x^2/2+yw-w^3/3,\qquad
 S_1=xp-p^2/2+yw-w^3/3.
\]

Both have the smooth spectral surface

\[
 y=w^2,\qquad (\xi_x,\xi_y)=(x,w),
\]

with degree-two ramification along \(y=0\). Their exact relation is

\[
 S_1=S_0-\frac{(p-x)^2}{2}.
 \tag{18}
\]

The quadratic Thom map identifies the rank-two spaces \(V_0,V_1\)
and the entire Airy filtration
\(V\supset\ell\supset0\). Consequently it identifies
\(BV\supset tV+\ell_B\supset tBV\) on every parameter fiber,
including the branch point. This compares different phase-variable
charts of a ramified family, not two bases of one preassigned
relative-cohomology group.

## 5. What happens when a Milnor cluster splits

The comparisons just constructed apply on a whole sufficiently small
Milnor domain, not only at its critical points. In (9) the coordinate
change fixes \(w\); the nonzero Hessian condition persists throughout
a small neighborhood of the central germ. Thus a single comparison
continues to identify the full filtrations when a ramified critical
point splits into several Morse critical points. The same statement
holds for (15) with the invertible mixed-coordinate Jacobian.

The Thom construction is also local on the original phase domain:
restriction and relative excision commute with the contraction and
fiber integration. It therefore identifies the corresponding local
vanishing subquotients when critical neighborhoods are separated.

One must distinguish this from canonically splitting the full
filtration into separate critical-neighborhood models. For regular
levels \(a<b\) and \(a\le s\le b\), the triple
\(A(a)\subset A(s)\subset A(b)\subset D\) gives the exact sequence

\[
 0\longrightarrow W(b)\longrightarrow W(s)
   \longrightarrow H^m(A(b),A(s);k)\longrightarrow0.
 \tag{19}
\]

This follows from the relative-cohomology sequence, the Milnor
inclusions \(W(b)\subset W(s)\), and the concentration in degree
\(m\). It is natural under (16). In
particular the subquotient \(W(s)/W(b)\) is canonical.
Isolating a single critical height gives its local vanishing
contribution; successive distinct critical heights give successive
graded pieces. This does not provide a preferred splitting of (19)
or a direct-sum decomposition over all distinct critical heights.

For an explicit comparison with graph charts, restrict (18) to a
small simply connected parameter neighborhood around a point with
\(y>0\). Choose the holomorphic square root of \(y\). The two
zero-phase-variable graph potentials are

\[
 g_-(x,y)=x^2/2-\frac23y^{3/2},\qquad
 g_+(x,y)=x^2/2+\frac23y^{3/2}.
\]

Shrink the neighborhood so their real heights satisfy \(f_-<f_+\).
Their direct-sum cohomology model has basis \(a_-,a_+\) and filtration

\[
 ka_-\oplus ka_+\ \supset\ ka_+\ \supset\ 0.
\]

The Airy model on the same neighborhood has filtration
\(V\supset ke_2\supset0\), where \(V=ke_1\oplus ke_2\).
There are two explicit comparisons with the graph charts:

\[
 \begin{array}{lll}
 J_1(a_-)=e_1,&\qquad&J_1(a_+)=e_2,\\
 J_2(a_-)=e_1+e_2,&&J_2(a_+)=e_2 .
 \end{array}
 \tag{20}
\]

Both preserve every sublevel and induce the same maps on the two
graded pieces. Their \(B\)-linear extensions are isomorphisms of the
entire periodic lattice models. Between the two critical heights,
the matrix of \(J_2\) relative to \(J_1\), in the lattice basis
\((te_1,e_2)\), is \(I+tE_{21}\).
The two choices are realized by the two Airy vanishing-path choices
computed in [the local thimble checks](local_thimble_descent_checks.md).

Thus the full-cluster comparison (17) remains defined when the cluster
splits, but matching independently chosen graph or small critical
neighborhood models only on their vanishing groups does not select
between the actual comparisons (20).

When the target domains are transported product domains, (10) or
the common phase (11) supplies the comparison explicitly.
For independently prescribed domains, an admissible collar
deformation or common refinement must additionally identify their
full pairs with those domains. Retaining the connecting regions is
essential; discarding them and then matching only the individual
vanishing groups does not implement (17).

The construction provides inverse comparisons, compatibility with
restriction, and compatibility with product stabilization. These are
the local maps supplied by an actual change of mixed generating
coordinates. A system of such chart maps must retain their full
filtered-pair data when assembling comparisons across the compact
spectral surface.
