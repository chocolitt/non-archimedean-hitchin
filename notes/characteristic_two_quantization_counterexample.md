# A characteristic-two quantization with odd relative canonical class

## Statement and scope

There are smooth projective complex surfaces \(X,Y\), a finite degree-two
Lagrangian embedding \(Y\hookrightarrow T^*X\), an integral circle phase
\(\phi:Y\to\mathbb R/\mathbb Z\), and an actual sheaf \(F\) of
\(k=\mathbb F_2\)-vector spaces on \(X_{\mathbb R}\times S^1\) such that

\[
SS(F)\setminus 0=\mathbb R_{>0}\Lambda_\phi,
\qquad \mu F\simeq k_Y,
\]

but \(\omega_{Y/X}\) has no square root. Its first Chern class is not
twice a class even modulo integral torsion.

Microstalks use the complex-Lagrangian grading. Ordinary stalks of \(F\)
are infinite-dimensional over \(k\), as allowed in the proposed
construction of \(F\). They are finite free over \(k[[\varpi]]\).
The example uses an equal-characteristic-two lattice representation,
not a mixed-characteristic representation or a general quantization
theorem.

## 1. A flat sphere

Let \(L\subset\mathbb R^2\) be the closed L-shaped polygon with vertices,
in cyclic order,

\[
(2,0),(2,1),(1,1),(1,2),(0,2),(0,0).
\]

Double it across its boundary. The resulting oriented flat surface \(B\)
is a sphere, and the local quadratic differential \(dz^2\) defines a
meromorphic quadratic differential \(q\) on the resulting Riemann
sphere. The five convex corners have total angle \(\pi\), hence are
simple poles. The reflex corner \((1,1)\) has total angle \(3\pi\),
hence is a simple zero. There are no other zeros or poles.
The half-translation coordinate changes are \(z\mapsto\pm z+c\) with
\(c\in\mathbb Z[i]\).

Label the five poles \(p_1,\ldots,p_5\) by the displayed cyclic order,
omitting the reflex corner. Thus \(p_1,p_2\) are the ends of the short
right-hand edge, \(p_3=(1,2)\), and \(p_4,p_5\) are the ends of the long
left-hand edge. Give each pole orbifold order two, and write

\[
\Gamma=\langle c_1,\ldots,c_5\mid c_i^2=1,\;
c_1c_2c_3c_4c_5=1\rangle
\]

for the orbifold fundamental group.

The foliation \(\operatorname{Re}z=\text{constant}\) has two cylinders:

- the short cylinder \(1<x<2\), of width \(1\) and circumference \(2\);
- the long cylinder \(0<x<1\), of width \(1\) and circumference \(4\).

Their outside boundaries fold onto intervals whose ends are the pairs
\((p_1,p_2)\) and \((p_4,p_5)\). Their common critical level \(x=1\) is a
lollipop: a loop of length \(2\) with an arm of length \(1\).
The arm ends at \(p_3\); its attachment point is the simple zero.
The short cylinder goes once around the loop, while the long one goes
around the loop and twice along the arm.

## 2. An explicit equal-characteristic representation

Set
\[
O=k[[\varpi]],\qquad K=k((\varpi)),
\]
and put
\[
a=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
b=\begin{pmatrix}1&\varpi^2\\0&1\end{pmatrix},\qquad
d=\begin{pmatrix}1&0\\\varpi^{-4}&1\end{pmatrix}.
\]
Define
\[
\rho_B(c_1)=a,\quad \rho_B(c_2)=ab,\quad
\rho_B(c_3)=b,\quad \rho_B(c_4)=\rho_B(c_5)=d.
\]

These are nonidentity involutions. Since \(a,b\) commute, their product
in this order is \(a(ab)b d^2=1\). Thus this is a genuine representation
of the compact orbifold group into \(SL_2(K)\).

No harmonic-map existence or genericity theorem is needed. Let
\[
v_n=[Oe_1\oplus\varpi^n Oe_2]
\]
be vertices of the Bruhat--Tits tree. At \(v_n\), the determinant-normalized
norm has weights \(n/2,-n/2\) on \(e_1,e_2\).

In the basis \(e_1,\varpi^n e_2\), an upper unipotent \(U(s)\) has upper
entry \(s\varpi^n\), and a lower unipotent \(L(c)\) has lower entry
\(c\varpi^{-n}\). Reduction proves:

1. At \(v_0\), both \(a\) and \(ab\) interchange the direction towards
   \(v_{-2}\) and a second direction. The element \(b\) fixes the segment
   \([v_0,v_{-2}]\) pointwise.
2. At \(v_{-2}\), \(b\) fixes the direction towards \(v_0\) and
   interchanges the other two directions.
3. At \(v_{-4}\), \(d\) interchanges the direction towards \(v_{-2}\)
   and a second direction; it fixes the direction towards \(v_{-5}\).

Each vertex has exactly three directions, because the residue field
is \(\mathbb F_2\).

Map the short cylinder transversely along \([v_0,v_{-2}]\), and the long
one along \([v_{-2},v_{-4}]\), at speed \(2\). Collapse the three critical
graphs to \(v_0,v_{-2},v_{-4}\). The short cylinder's core has monodromy
\(a(ab)=b\), which fixes its segment. The long cylinder's core has
monodromy \(d^2=1\). These give an equivariant map on the orbifold
universal cover.

A precise global description uses the graph of groups
\[
\langle a,b\rangle
\;\mathop{\text{---}}_{\langle b\rangle}\;
\langle b\rangle
\;\mathop{\text{---}}_1\;
\langle d\rangle .
\]
The first vertex group is \((\mathbb Z/2)^2\); the others have order two.
The two boundary holonomies of the middle annulus-with-one-cone are
\(b\) and \(1\), so all boundary maps agree. Give both graph edges
length \(2\). Its Bass--Serre tree maps equivariantly to the
Bruhat--Tits tree by the indicated segments. Its local valences are
\(2,3,2\); the direction calculations show local isometry, including
at the interior points of the segments. A local isometry between
trees is an isometric embedding.

Local harmonicity is equally explicit. Each ordinary seam unfolds to
a line because its two sides map into distinct directions. Each pole
unfolds to a linear map to a line in its order-two orbifold chart.
Along the lollipop loop, the two sides are the incoming and one outgoing
direction at \(v_{-2}\); along the arm, they are the two outgoing
directions. At the junction all three directions are distinct. This
is the harmonic three-prong germ given by the leaf space of
\(\operatorname{Re}(\zeta^{3/2})\). Thus the map is harmonic everywhere.

The norm weights on either cylinder vary with slopes \(1,-1\), because
the tree speed was \(2\). The eigenforms are \(dz,-dz\); the quadratic
spectral differential is exactly \(q\).

## 3. Smooth projective curves and surfaces

Let \(G=(\mathbb Z/2)^2=\langle h,j\rangle\), and define
\(\Gamma\twoheadrightarrow G\) by
\[
(c_1,c_2,c_3,c_4,c_5)\longmapsto(h,h+j,j,h,h).
\]
The images generate \(G\), and all five inertia images are nonzero.
The associated degree-four orbifold cover is an ordinary smooth compact
curve \(C\). The map to the coarse sphere is simply ramified at two
points over each of the five poles. Riemann--Hurwitz gives \(g(C)=2\).

The pullback \(q_C\) is holomorphic: a simple pole becomes regular and
nonzero under \(z=w^2\). It has four simple zeros over the unique zero
of \(q\). Therefore
\[
\Sigma=\{\xi^2=q_C\}\subset T^*C
\]
is a smooth connected projective spectral curve, of genus five.

The cotangent-lifted \(G\)-action on \(\Sigma\) is free. A fixed point
could occur only over a ramification point of \(C\to B\). There inertia
acts by \((w,\xi)\mapsto(-w,-\xi)\), and the two spectral cotangent values
are nonzero, so they are interchanged.

Set \(T=\Sigma/G\). Then \(\Sigma\to T\) is an étale \(G\)-cover, and
\(g(T)=2\). It is the orientation double cover of \(q\) on the sphere,
branched at the five poles and the one zero. The Liouville form descends
to a holomorphic form \(\lambda_T\) with
\[
\operatorname{div}(\lambda_T)=2P,
\]
where \(P\in T\) is the point over the zero of \(q\). Over a simple pole,
the square-root form is nonzero. The integral half-translation charts
give integral real periods for \(\lambda_T\).

Using a second copy of \(\Sigma\), set
\[
X=(C\times\Sigma)/G,\qquad
Y=(\Sigma\times\Sigma)/G
\]
with diagonal actions. Both product quotient maps are étale, because
\(G\) acts freely on \(\Sigma\). Hence \(X,Y\) are smooth projective
complex surfaces. The first-factor double cover induces a finite
degree-two map \(\pi:Y\to X\).

Upstairs, embed \(\Sigma\times\Sigma\) in
\(T^*C\times T^*\Sigma=T^*(C\times\Sigma)\), using the spectral embedding
on the first factor and the zero section on the second. This is
Lagrangian and descends to a closed embedding \(Y\subset T^*X\).
Thus \(Y\) is the full smooth embedded double spectrum.

## 4. The actual sheaf

The map \(X\to[C/G]\) induces \(\pi_1(X)\to\Gamma\). Pull back \(\rho_B\)
and its explicit harmonic norm map. The latter is pluriharmonic on
\(X\), since on the product cover it depends only on the first curve.
Its spectrum is the \(Y\) constructed above.

Let \(\nu_x\) be the resulting family of additive norms on \(K^2\)
over the universal cover of \(X\). On
\(\widetilde X\times\mathbb R\), take locally constant \(K^2\)-valued
sections satisfying \(\nu_x(v)>s\). The stalk is the strict lattice
\[
L_x(s)=\{v\in K^2:\nu_x(v)>s\}.
\]
Descend by the representation and by
\[
(x,s,v)\sim(x,s+1,\varpi v).
\]
This gives an ordinary sheaf \(\mathcal P_O\) of \(O\)-modules on
\(X_{\mathbb R}\times S^1\), with finite free \(O\)-stalks. Define \(F\)
to be the same sheaf regarded as an \(\mathbb F_2\)-sheaf.
This is restriction of scalars, not reduction modulo \(\varpi\).

At a regular spectral sheet, the active future-to-past lattice map is
\[
\varpi O\hookrightarrow O.
\]
Its normalized Morse cone is \(O/\varpi O=k\), not two copies of \(k\).

There is also a finite local check at a simple branch point. After
discarding a constant sublattice, the sheaf takes the values \(k^2\)
below both fronts, the three different lines
\(\ell_1,\ell_2,\ell_3\subset k^2\) in the three middle regions, and
\(0\) above both fronts. The branch-point Morse calculation reduces,
up to its test-function shift, to
\[
k^2\longrightarrow\bigoplus_{i=1}^3 k^2/\ell_i.
\]
In suitable coordinates its rows are \((1,0),(0,1),(1,1)\). It is
injective with one-dimensional cokernel. Thus the microstalk really
has rank one at ramification too. The raw vertical Morse test has
the usual caustic index shift; it is not asserted to have the same
unshifted degree as an ordinary front test.

There is no extra singular support at ramification. Near a simple branch
point the explicit three-prong map has local Lipschitz constant
\(O(\epsilon^{1/2})\) on a disk of radius \(\epsilon\). A family of norms
with Lipschitz constant \(C\) has the strict-lattice singular-support bound
\[
SS(\mathcal P_O)\subset
\{(\xi,\tau):\tau\geq0,\ |\xi|\leq C\tau\}.
\]

For completeness, work between two fixed lattices and pass to their
finite quotient. Resolve the resulting submodule-valued sheaf by the
finite chains of submodules. Each term is extension by zero of a
constant finite module on a subgraph
\(s<\min_j\nu_x(v_j)\). The subgraph functions are \(C\)-Lipschitz and
have the displayed cone bound. At every stalk the chain resolution is
contracted by its terminal submodule, so it is exact. This proves the
bound for the lattice sheaf. Finiteness follows from the finite residue
field.

Letting \(\epsilon\to0\) leaves only the positive \(ds\)-direction at the
branch point. This is exactly its spectral Legendrian direction.
Away from norm-jump phases the sheaf is locally constant. It is also
constant in the second surface variable. Away from ramification the
apartment decomposition gives the two single-sheet models. Thus
\[
SS(F)\setminus0=\mathbb R_{>0}\Lambda_\phi.
\]

The phase \(\phi\) is intrinsic: each labeled norm weight modulo
\(\mathbb Z\) is a local phase, whose differential is the real part of
its eigenform. These phases extend across ramification by local
primitives of the Liouville form. Consequently this is a single circle
lift, not a union of translated lifts.

The conic Lagrangian is smooth. Local constancy of microlocal data
along a smooth Lagrangian propagates the rank-one calculation across
ramification. With the natural complex-Lagrangian grading, \(\mu F\)
is a rank-one \(k\)-local system on \(Y\). Since \(k^\times=\{1\}\),
\[
\mu F\simeq k_Y.
\]

## 5. Odd relative canonical class

Let \(p:Y\to T\) be induced by the first projection. The ramification
divisor of \(\pi\) is the single reduced fiber
\[
R=p^{-1}(P).
\]
Upstairs it consists of the four ramification points of \(\Sigma\to C\),
each times the second \(\Sigma\). These four points form one free
\(G\)-orbit.

The diagonal gives an algebraic section
\[
\delta:T\longrightarrow Y,\qquad [s]\longmapsto[s,s].
\]
Therefore
\[
\delta^*\mathcal O_Y(R)=\mathcal O_T(P),
\qquad R\cdot\delta(T)=1.
\]
Since \(X,Y\) are smooth,
\[
\omega_{Y/X}\simeq\mathcal O_Y(R).
\]
A square root would restrict to a square root of the degree-one line
bundle \(\mathcal O_T(P)\), which is impossible. The intersection
number also rules out divisibility by two modulo integral torsion.

## Conclusion

An actual ambient, single-phase, \(\mathbb F_2\)-microlocally rank-one
quantization does not by itself force evenness of the relative
canonical class. Here full-period lattice continuation is multiplication
by \(\varpi\) in \(\mathbb F_2[[\varpi]]\), not multiplication by \(2\)
in \(\mathbb Z_2\). No mixed-characteristic lift has been supplied.
