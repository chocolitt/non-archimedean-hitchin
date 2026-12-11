# Geometric square-root shortcuts: exact identities and an odd example

September 2, 2026.

The smooth compact finite holomorphic Lagrangian hypotheses, even
with an integral real Liouville phase, do not force a numerical
square root of the relative canonical bundle. The geometric part
of the existing
[characteristic-two example](characteristic_two_quantization_counterexample.md)
already gives a counterexample. The verification below uses no
quantization or harmonic-map assertion from that example.

This does not answer the additional arithmetic question. The example
does not supply the global mixed-characteristic lattice sheaf
\(\mathcal P\), or its quotient \(Q\), appearing in
[the first-truncation comparison](arithmetic_first_truncation_and_integer_obstruction.md).

## 1. What the cotangent embedding really says about tangent bundles

Let \(i:Y\hookrightarrow T^*X\) be a smooth holomorphic Lagrangian,
with projection \(\pi:Y\to X\). The ambient tangent sequence and
the Lagrangian identification of the normal bundle give

\[
\begin{gathered}
0\to\pi^*\Omega_X^1\to i^*T(T^*X)\to\pi^*T_X\to0,\\
0\to T_Y\to i^*T(T^*X)\to\Omega_Y^1\to0.
\end{gathered}
\tag{1}
\]

Consequently the valid identity in complex topological \(K\)-theory is

\[
[T_Y]+[\Omega_Y^1]
 =\pi^*([T_X]+[\Omega_X^1]).
\tag{2}
\]

Write \(D=[T_Y]-\pi^*[T_X]\). Equation (2) says \(D+D^\vee=0\).
It does not say \(D=0\), and its first-Chern-class component is
the identity \(0=0\).

After forgetting complex structures, a real bundle and its dual
are isomorphic using a metric. Thus

\[
2\bigl([T_Y{}_{\mathbf R}]
        -\pi^*[T_X{}_{\mathbf R}]\bigr)=0
\quad\text{in }KO^0(Y).
\tag{3}
\]

Cancelling the factor two is invalid. Both bundles are oriented,
and the second Stiefel--Whitney class of their virtual difference is

\[
\begin{aligned}
w_2(T_Y{}_{\mathbf R}-\pi^*T_X{}_{\mathbf R})
 &=c_1(T_Y)-\pi^*c_1(T_X)\pmod2\\
 &=c_1(\omega_{Y/X})\pmod2.
\end{aligned}
\tag{4}
\]

A two-torsion class in \(KO\) can have nonzero \(w_2\). Already
\(\mathcal O_{\mathbf P^1}(-1)_{\mathbf R}-\mathbf R^2\)
has that property.

Equivalently, the holomorphic relative Gauss map takes values in
the complex Lagrangian Grassmannian \(\mathrm{Sp}/U\).
This removes its degree-one Maslov obstruction, since
\(\mathrm{Sp}/U\) is simply connected. The map
\(\mathrm{Sp}/U\to U/O\) is not nullhomotopic: on the
\(\mathbf P^1=\mathrm{Sp}(1)/U(1)\) test family its tautological
real plane has \(w_2=1\). Requiring the relative degree-two
Gauss obstruction to vanish would require (4) to vanish.
Ambient symplectic self-duality does not provide that requirement.

No exactness hypothesis was used in (1)--(4). A stronger stable
tangent identification obtained by an exact-Lagrangian theorem
cannot be inferred from these identities for a nonexact Lagrangian.

## 2. A compact surface with an odd ramification pairing

Start with the integer L-shaped polygon with vertices

\[
(2,0),(2,1),(1,1),(1,2),(0,2),(0,0),
\]

and double it across its boundary. This gives a flat sphere
\(B_0\), carrying a meromorphic quadratic differential \(q=dz^2\).
Its five convex corners have cone angle \(\pi\), giving five
simple poles \(p_1,\ldots,p_5\). Its reflex corner has cone angle
\(3\pi\), giving one simple zero \(p_0\). There are no other
zeros or poles.

Let \(G=(\mathbf Z/2)^2=\langle h,j\rangle\).
Take the connected \(G\)-cover \(C\to B_0\) with inertia elements

\[
(h,\ h+j,\ j,\ h,\ h)
\tag{5}
\]

at the five poles. They sum to zero and generate \(G\).
One can construct this cover without an orbifold argument:
after putting the five poles at \(0,1,a,b,\infty\), normalize
the fiber product of

\[
u^2=z(z-1)(z-b),\qquad v^2=(z-1)(z-a).
\tag{6}
\]

The inertia at \(z=1\) is the simultaneous sign change.
Riemann--Hurwitz gives \(2g(C)-2=-8+5\cdot2=2\), so \(g(C)=2\).

The differential \(q_C\) is holomorphic and nonzero over the
poles, because under \(z=w^2\) a simple pole becomes regular
and nonzero. It has four simple zeros over \(p_0\).
Its spectral double cover

\[
\Sigma=\{\xi^2=q_C\}\subset T^*C
\tag{7}
\]

is therefore smooth, connected, and projective, with genus five.

Let \(T\to B_0\) be the orientation double cover of \(q\), namely
the cover on which its square root is a one-form.
It is branched at \(p_0,p_1,\ldots,p_5\) and has genus two.
There is a holomorphic form \(\lambda_T\) with

\[
\lambda_T^2=q|_T,\qquad \operatorname{div}(\lambda_T)=2P,
\tag{8}
\]

where \(P\) lies over \(p_0\). It is nonzero over the five poles.

The curve \(\Sigma\) is the normalized fiber product \(C\times_{B_0}T\).
Thus \(\Sigma\to T\) is a degree-four étale \(G\)-cover:
over a pole both original covers have local parameter squared
equal to the base parameter, and normalization of their fiber
product removes that common ramification. Over \(p_0\), the cover
\(C\to B_0\) is étale. These are all possible branch points.

Equivalently, the cotangent \(G\)-action on (7) is free.
At a point fixed in \(C\), inertia acts in cotangent coordinates
by \((w,\xi)\mapsto(-w,-\xi)\), and \(\xi\ne0\) there.
It therefore interchanges the two spectral points.

Now set

\[
X=(C\times\Sigma)/G,\qquad
Y=(\Sigma\times\Sigma)/G
\tag{9}
\]

for the diagonal actions. They are free because the second
factor has a free \(G\)-action. Thus \(X,Y\) are smooth projective
surfaces, and the product quotient maps are étale.
The first-factor double cover induces a finite degree-two
map \(\pi:Y\to X\).

Upstairs, the product of the spectral embedding (7) with the
zero section of \(T^*\Sigma\) is a closed Lagrangian embedding

\[
\Sigma\times\Sigma
 \hookrightarrow T^*C\times T^*\Sigma
 =T^*(C\times\Sigma).
\tag{10}
\]

It is \(G\)-equivariant. Since \(C\times\Sigma\to X\) is étale,
(10) descends to a closed Lagrangian embedding \(Y\hookrightarrow T^*X\).
In particular the total degree-two spectral surface is smooth,
not merely the normalization of a singular image.

Let \(p:Y\to T=\Sigma/G\) come from the first projection.
The ramification divisor is

\[
R_\pi=p^{-1}(P),
\tag{11}
\]

a single reduced smooth fiber. Indeed upstairs its four
components correspond to the four simple zeros of \(q_C\);
they form one free \(G\)-orbit.

The diagonal defines a section

\[
\delta:T\longrightarrow Y,\qquad [s]\longmapsto[s,s].
\tag{12}
\]

Since \(p\delta=\mathrm{id}\),

\[
\delta^*\omega_{Y/X}
 =\delta^*\mathcal O_Y(R_\pi)
 =\mathcal O_T(P),\qquad
R_\pi\cdot\delta(T)=1.
\tag{13}
\]

This disproves divisibility by two even modulo numerical
equivalence. In particular it disproves a stable real tangent
identification: the class in (4) pairs nontrivially with
\(\delta(T)\).

## 3. The real phase descends before any rescaling

It is not enough to check periods only on the covering curve
\(\Sigma\). Here they are integral already on \(T\).

On the first polygon use \(z=x+iy\). On the oppositely oriented
second copy use \(w=x-iy\). Unfolding across an edge gives the
holomorphic transition

\[
w=z-2ib\quad\text{across }y=b,\qquad
w=-z+2a\quad\text{across }x=a.
\tag{14}
\]

All edge coordinates \(a,b\) are integers.
Consequently the half-translation holonomy belongs to
\(z\mapsto\pm z+2\mathbf Z[i]\).
On the orientation double cover \(T\), the derivative sign is
positive. Therefore

\[
\int_\gamma\lambda_T\in2\mathbf Z[i]
\quad\text{for every }\gamma\in H_1(T,\mathbf Z).
\tag{15}
\]

Thus \(f_T=\int\operatorname{Re}\lambda_T\bmod\mathbf Z\) is
a well-defined circle-valued primitive on \(T\) itself.
The Liouville form on \(Y\) is \(p^*\lambda_T\), so

\[
f_Y=p^*f_T
\tag{16}
\]

is the required phase. No multiplication by two is required
to make it descend through \(G\); the polygon normalization
already gives the stronger even-period assertion (15).

## 4. Finite duality produces a square after norm

There is a valid self-duality consequence, but it lives on \(X\).
Since a finite morphism between these smooth equidimensional
varieties is flat, finite duality gives

\[
\pi_*\omega_{Y/X}
 \simeq\mathcal Hom_X(\pi_*\mathcal O_Y,\mathcal O_X).
\tag{17}
\]

Writing \(A=\pi_*\mathcal O_Y\), the definition
\(\operatorname{Nm}(L)=\det(\pi_*L)\otimes(\det A)^{-1}\)
therefore gives

\[
\operatorname{Nm}_{Y/X}(\omega_{Y/X})
 \simeq(\det A)^{-2}.
\tag{18}
\]

So the norm of the ramification line is a square. This does not
make the ramification line itself a square, as (13) demonstrates.

More generally, for a line bundle \(M\) on \(Y\),

\[
(\pi_*M)^\vee
 \simeq\pi_*(M^{-1}\otimes\omega_{Y/X}).
\tag{19}
\]

A perfect self-duality of \(\pi_*M\) **as an \(A\)-module**, with
the natural \(A\)-action on its dual, is consequently equivalent
to \(M^{\otimes2}\simeq\omega_{Y/X}\).
That stronger self-duality would be the desired square root,
not an independent construction of it.
The trace pairing on \(A\) is generically perfect and degenerates
at ramification; it does not supply such an \(M\).

## 5. Arithmetic and quantization scope

The existing example constructs its representation over
\(\mathbf F_2((\varpi))\), with nontrivial unipotent involutions.
It does not give a representation over \(\mathbf Q_2\), or the
mixed-characteristic lattice sheaf \(\mathcal P\).
The same displayed unipotent matrices do not satisfy their
order-two relations in characteristic zero.

There is therefore no contradiction with a degree-two
construction of an \(\mathbf F_2[[t]]\)-sheaf \(F\).
Indeed the original example also supplies such an \(F\).
The implication from that sheaf to parity uses the additional
global universal property of the arithmetic \(Q\), absent here.
Nor does the odd geometry alone refute a generic-rotation or
KPS quantization existence assertion.

A false step would be to apply that arithmetic adjunction to
an arbitrary characteristic-two quotient \(F/tF\), or to
identify its microlocal two-extension with (4) solely from
local comparisons. The first-truncation note retains exactly
this arithmetic distinction.

Finally, vanishing of the full class in \(H^2(Y,\mathbf F_2)\)
is stronger than the requested numerical divisibility. On a
smooth projective complex variety, full vanishing gives an
actual holomorphic square root: an integral half Chern class
is of type \((1,1)\), hence a line-bundle class, and the remaining
element of \(\operatorname{Pic}^0\) is divisible by two.
Numerical divisibility can ignore an integral torsion obstruction.
The counterexample (13) avoids that distinction by its odd
pairing with an algebraic curve.

