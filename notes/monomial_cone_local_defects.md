# Local Riemann–Roch corrections for four-monomial Lagrangian cones

Date: 2026-09-05.

This note computes the geometry and local correction for an explicit family
of isolated, generally nonnormal Lagrangian surface singularities. It does
**not** construct a microlocal object, a holomorphic quantization, or an
arithmetic local system having these singularities. In particular, the
positive corrections below are not counterexamples to a proposed theorem
about clean microlocal extensions.

## 1. The cone, its normalization, and its smooth locus

Fix an integer \(n\geq3\), and put

\[
 A=\mathbf C[u^n,u^{n-1}v,uv^{n-1},v^n],\qquad
 Y_n=\operatorname{Spec}A\subset\mathbf A^4_{a,b,c,d}.
\]

Thus the parametrization is

\[
 (a,b,c,d)=(u^n,u^{n-1}v,uv^{n-1},v^n).
\]

Let

\[
 B=\mathbf C[u,v]^{\mu_n}
   =\bigoplus_{m\geq0}\mathbf C[u,v]_{nm},
 \qquad N=\operatorname{Spec}B,
\]

where \(\mu_n\) acts by simultaneous scalar multiplication on \(u,v\),
and the subscript denotes homogeneous polynomials of the indicated total
degree. Then \(\nu:N\to Y_n\) is the normalization. Indeed, \(B\) is
normal, finite over \(\mathbf C[u^n,v^n]\subset A\), and has the same
fraction field as \(A\): on the chart \(a\ne0\), both rings become

\[
 A[a^{-1}]=B[a^{-1}]
   =\mathbf C[a,a^{-1},t],\qquad t=v/u=b/a.
\]

The analogous assertion holds on \(d\ne0\). These two charts cover the
complement of the vertex, so \(\nu\) is an isomorphism there, and
\(U:=Y_n\setminus\{0\}\) is smooth. The vertex itself is singular:
the four generators are linearly independent in the cotangent space
\(\mathfrak m/\mathfrak m^2\), so its embedding dimension is four.
Equivalently, the projective curve

\[
 [u:v]\longmapsto[u^n:u^{n-1}v:uv^{n-1}:v^n]
\]

is an embedded \(\mathbf P^1\) of degree \(n\). The two displayed affine
charts give both its inverse and its immersion property.

For completeness, the finite-length normalization quotient has length

\[
 \delta_n=\dim_{\mathbf C}(B/A)=\binom{n-1}{3}.
 \tag{1}
\]

To count it, grade \(A,B\) so that the four displayed generators have
degree one. At degree \(m\), the exponents of \(v\) which occur in \(A\)
are precisely the integers in

\[
 \bigcup_{k=0}^{m}
   [k(n-1),\,k(n-1)+m].
\]

This follows by writing each of the allowed exponents
\(0,1,n-1,n\) as either \(0\) or \(n-1\), plus either \(0\) or \(1\).
For \(1\leq m\leq n-3\), the missing exponents number
\(m(n-m-2)\); for \(m\geq n-2\) there are none. Summing gives (1).
Consequently \(Y_3=N\) is normal, while \(Y_n\) is nonnormal for
\(n\geq4\). In the latter cases \(\mathcal O_{Y_n,0}\) has depth one:
the nonzero finite-length quotient in
\(0\to A\to B\to B/A\to0\), together with the depth-two property of
\(B\), gives \(H^1_{\{0\}}(A)\cong B/A\ne0\).

## 2. The symplectic form and a finite cotangent projection

Equip \(\mathbf A^4\) with

\[
 \Omega=da\wedge dd-\frac{n}{n-2}\,db\wedge dc.
\]

The form is nondegenerate. On the parametrization,

\[
 da\wedge dd=n^2u^{n-1}v^{n-1}du\wedge dv,\qquad
 db\wedge dc=n(n-2)u^{n-1}v^{n-1}du\wedge dv.
\]

Thus \(\Omega|_U=0\), and \(Y_n\) is Lagrangian. Its projectivization
is Legendrian for the contact structure obtained by projectivizing this
symplectic vector space.

Define linear coordinates

\[
 q_1=a+d,\quad q_2=b+2c,\qquad
 p_1=\frac{d-a}{2},\quad
 p_2=\frac{n(b-2c)}{4(n-2)}.
 \tag{2}
\]

They form an invertible change of coordinates, and direct expansion gives

\[
 \Omega=dq_1\wedge dp_1+dq_2\wedge dp_2.
\]

Accordingly the ambient space is a cotangent space, with the convention
\(\Omega=\sum dq_i\wedge dp_i\). The projection

\[
 \pi:Y_n\longrightarrow\mathbf A^2_{q_1,q_2}
\]

is finite of degree \(n\). To prove finiteness, the two degree-\(n\)
forms \(q_1,q_2\) have no common projective zero. At \(u=0\), the first
does not vanish. Otherwise put \(t=v/u\). A common zero would satisfy

\[
 1+t^n=0,\qquad t+2t^{n-1}=0.
\]

The first forces \(t\ne0\) and \(|t|=1\), whereas the second gives
\(t^{n-2}=-1/2\), an impossibility. Therefore
\(\mathbf C[u,v]\), and hence its submodule \(A\), is finite over
\(\mathbf C[q_1,q_2]\). The map from \(\mathbf A^2_{u,v}\) has degree
\(n^2\): the two forms are a homogeneous regular sequence of degrees
\(n,n\), and their zero fiber has length \(n^2\); the finite module
\(\mathbf C[u,v]\) over the regular base is Cohen–Macaulay, hence
locally free. Passing through the
generic degree-\(n\) scalar quotient gives \(\deg\pi=n\).

## 3. Resolution and the Cohen–Macaulay extensions of the character lines

Write \(q:Z=\operatorname{Tot}\mathcal O_{\mathbf P^1}(-n)
\to\mathbf P^1\), and let \(D\subset Z\) be the zero section.
The standard contraction resolves \(N\); composing with \(\nu\) gives
a resolution \(\mu:Z\to Y_n\), which is an isomorphism over \(U\).
The map to the symplectic vector space, denoted \(g\), is

\[
 g(s,t)=s(1,t,t^{n-1},t^n)
 \tag{3}
\]

on the chart \(t=v/u\). One has

\[
 D^2=-n,\qquad K_Z=q^*\mathcal O_{\mathbf P^1}(n-2),
 \qquad K_Z\cdot D=n-2.
 \tag{4}
\]

For \(0\leq j\leq n-1\), define the character module

\[
 M_j=\bigoplus_{m\geq0}\mathbf C[u,v]_{nm+j}
\]

over \(B\), and set \(\mathcal M_j=\nu_*\widetilde M_j\), a coherent
\(\mathcal O_{Y_n}\)-module. The sign convention for characters is fixed
by this eigenspace definition; translating to monodromy can invert the
character. Put \(\mathcal L_j=q^*\mathcal O_{\mathbf P^1}(j)\). Then

\[
 \mu_*\mathcal L_j=\mathcal M_j,
 \qquad R^1\mu_*\mathcal L_j=0,
 \qquad \deg(\mathcal L_j|_D)=j.
 \tag{5}
\]

Indeed, since \(q\) is affine,

\[
 H^i(Z,\mathcal L_j)=
 \bigoplus_{m\geq0}H^i(\mathbf P^1,\mathcal O(j+nm)).
\]

For \(i=0\) this is \(M_j\), and for \(i=1\) it vanishes. The target
\(Y_n\) is affine, so these calculations prove (5), including the
assertion about the higher direct image.

Each \(\mathcal M_j\) is a rank-one Cohen–Macaulay module over \(Y_n\).
For an explicit depth check, \(u^n,v^n\) is a regular sequence on
\(\mathbf C[u,v]\), and its eigenspace decomposition
\(\mathbf C[u,v]=\bigoplus_{j=0}^{n-1}M_j\) respects this sequence.
The same regular sequence therefore acts regularly on each \(M_j\).
Its restriction to \(U\) is a line bundle, obtained from a character
of the free \(\mu_n\)-cover \(\mathbf A^2\setminus\{0\}\to U\).
In particular that line has a finite-order flat structure.

Moreover, \(\mathcal M_j\) is the unique Cohen–Macaulay extension of
this particular line from \(U\): depth two gives
\(\mathcal M_j\cong\iota_*(\mathcal M_j|_U)\), where
\(\iota:U\hookrightarrow Y_n\). This is a Hartogs statement on the
nonnormal surface; it does not identify \(\mathcal O_{Y_n}\) with its
normalization. In particular,
\(\mathcal M_0=\nu_*\mathcal O_N\), which differs from
\(\mathcal O_{Y_n}\) when \(n\geq4\).

For the finite projection (2), \(\pi_*\mathcal M_j\) is locally free
of rank \(n\). Indeed it is a Cohen–Macaulay module over the regular
two-dimensional base. This provides an algebraic Higgs bundle locally
over the base, with cotangent coordinates acting by multiplication.
No connection or microlocal quantization is implied.

## 4. The derivative complex

Let \(i:D\hookrightarrow Z\). Consider the complex

\[
 T_Z\xrightarrow{dg}\mathcal O_Z^{\oplus4}
       \xrightarrow{(dg)^t\Omega}\Omega_Z^1.
 \tag{6}
\]

Its first map is injective as a sheaf map, and its composite is zero.
The middle and final cohomology sheaves are

\[
 \mathcal H^1=i_*\mathcal O_D(2-n),\qquad
 \mathcal H^2=i_*\mathcal O_D(-2).
 \tag{7}
\]

Here is a coordinate calculation which also determines their gluing.
Put \(v(t)=(1,t,t^{n-1},t^n)\). The two columns of \(dg\) in (3)
are \(v\) and \(s v'\). The vectors \(v,v'\) are independent on each
projective chart and span a rank-two Lagrangian subbundle \(P\) of
\(\mathcal O_Z^{\oplus4}\). This is the saturated image of \(dg\).
The kernel of the second map in (6) is \(P\), since a vector in the
kernel is symplectically orthogonal to both \(v\) and \(v'\).
Consequently the middle cohomology is killed by \(s\), and is the
quotient, along \(D\), of the affine tangent plane by its radial line.
The radial line is \(\mathcal O_D(-n)\); differentiating the embedded
projective curve identifies the quotient with

\[
 T_D\otimes\mathcal O_D(-n)=\mathcal O_D(2-n).
\]

For the final cohomology, the symplectic pairings with \(v,v'\) are
independent linear forms. Thus the image of the second map in (6)
is locally generated by \(ds\) and \(s\,dt\). Its quotient is
intrinsically \(i_*\Omega_D^1=i_*\mathcal O_D(-2)\). This proves (7).

It follows that the derivative-complex contribution is

\[
 C_0:=\chi(Z,\mathcal H^2)-\chi(Z,\mathcal H^1)
     =(-1)-(3-n)=n-4.
 \tag{8}
\]

The Euler characteristics are well-defined because these sheaves are
supported on the proper curve \(D\). They are not dimensions of their
spaces of global sections alone.

## 5. The local correction

We use the localized Riemann–Roch normalization in
[the numerical exposition](exposition_numerical_section.tex).
For an isolated singularity, a resolution line bundle \(\mathcal L\)
whose pushforward lies in a specified Cohen–Macaulay extension
\(\mathcal M\), and an embedding in a symplectic fourfold finite over
a smooth surface, define the exceptional rational cycle \(A_0\) by

\[
 A_0\cdot E=\deg(\mathcal L|_E)-\frac12K_Z\cdot E
\]

for every exceptional component. The pullback of the base canonical
class has zero intersection with those components. The correction is

\[
 d_0(\mathcal M;Y\hookrightarrow T^*X)
  =-\frac12A_0^2+\frac{C_0}{24}
     -\operatorname{length}(\mathcal M/\mu_*\mathcal L)
     -\operatorname{length}(R^1\mu_*\mathcal L).
 \tag{9}
\]

For isolated nonnormal singularities, the same formula applies to this
specified Cohen–Macaulay extension: the proof uses the resolution,
the derivative complex, and the displayed pushforward discrepancy.
Normality is not needed once the Cohen–Macaulay property is supplied
directly. Replacing \(\mathcal L\) by an exceptional twist changes the
quadratic term and the pushforward discrepancy by opposite amounts;
a point blowup changes \(A_0^2\) by \(-1/4\) and \(C_0\) by \(-3\).
Thus (9) is independent of those resolution choices, just as in the
normal case.

In our example, (4) and (5) give

\[
 A_0\cdot D=j-\frac{n-2}{2},\qquad
 A_0=\frac{(n-2)/2-j}{n}\,D,
 \qquad
 A_0^2=-\frac{(j-(n-2)/2)^2}{n}.
\]

Both length terms in (9) vanish. Combining with (8), we obtain

\[
 \boxed{
 d_j:=d_0(\mathcal M_j;Y_n\hookrightarrow\mathbf A^4)
   =\frac{(j-(n-2)/2)^2}{2n}+\frac{n-4}{24},
 \qquad 0\leq j\leq n-1.}
 \tag{10}
\]

In particular,

- for \(n=3\), the list is \((0,0,1/3)\);
- for \(n=4\), the list is \((1/8,0,1/8,1/2)\);
- for \(n\geq5\), every \(d_j\) is strictly positive.

There is no extra conductor term in (10): we have explicitly chosen
\(\mathcal M_j=\mu_*\mathcal L_j\). A different extension of the same
punctured line can change its Euler characteristic and its correction.
For example, \(\mathcal O_{Y_n}\subsetneq\mathcal M_0\) has quotient
of length \(\delta_n\) for \(n\geq4\), and is not Cohen–Macaulay.
Replacing \(\mathcal M_0\) by \(\mathcal O_{Y_n}\) is therefore a
change of module, not a conductor contribution missing from (10).

The global interpretation requires additional global data. Suppose an
integral projective spectral surface, finite over a smooth projective
surface \(X\), is smooth away from finitely many points,
its spectral module is Cohen–Macaulay, and on the smooth locus its
rational first Chern class is half the relative canonical class. Then
the same resolution Riemann–Roch argument gives

\[
 \int_Xc_2(\pi_*\mathcal M)=\sum_y d_y(\mathcal M).
\]

This statement does not assert that the particular affine cones above
occur in such a projective spectral surface, nor that a prescribed local
module admits a compatible global extension.

## 6. A weight-one action for odd degree

When \(n\) is odd, the integer weights

\[
 \left(\frac{n+1}{2},\frac{n-1}{2},
             \frac{3-n}{2},\frac{1-n}{2}\right)
\]

on \((a,b,c,d)\) define an algebraic \(\mathbf C^*\)-action preserving
\(Y_n\) and satisfying \(\lambda^*\Omega=\lambda\Omega\).
For example, on the chart (3) it acts by
\((s,t)\mapsto(\lambda^{(n+1)/2}s,\lambda^{-1}t)\); the formula is
compatible with the other projective chart. Equivalently, the induced
weight on a degree-\(n\) monomial \(u^{n-k}v^k\) is
\((n+1)/2-k\), which is integral and extends the action to the
normalization.

Let \(E\) be the radial vector field on \(\mathbf A^4\), and \(W\)
the vector field with these weights. The two Liouville forms

\[
 \lambda_{\mathrm{rad}}=\tfrac12\iota_E\Omega,
 \qquad \lambda_1=\iota_W\Omega
\]

both have differential \(\Omega\), and satisfy

\[
 \lambda_1-\lambda_{\mathrm{rad}}
   =d\left[\frac n2(ad-bc)\right].
 \tag{11}
\]

The function in brackets vanishes on \(Y_n\), because \(ad=bc\).
The radial and weight-one primitives therefore agree on the smooth
locus of this cone, where both vanish.

The action supplies geometric input for a possible real-to-complex
microlocal comparison. Its existence alone does not construct a
microlocal object, verify the hypotheses of a categorical comparison,
produce a full angular extension, or supply an untwisted coherent
quantization lattice. Those are separate assertions. In particular,
neither (11) nor the positive numbers (10) settle whether a clean
rank-one microlocal object can extend across the vertex for
\(n\geq5\).
