# A front IC test for the odd-degree monomial cones

Date: 2026-09-05.

**Scope.** For odd \(n\geq5\), the intersection-cohomology character
sheaves on the normalization of a particular front all have an unwanted
cotangent-fiber component at the origin. This obstructs that construction
of a microlocal extension. It is **not** an exclusion theorem for every
rank-one microlocal object on the full cone \(Y_n\). We explain the
categorical distinction, including an explicit countertest to the general
assumption that one can use only IC sheaves supported on the front.

## 1. The front and its normalization

Let

\[
 Y_n=\{(a,b,c,d)=(u^n,u^{n-1}v,uv^{n-1},v^n)\},\qquad n\geq3,
\]

with symplectic form
\(\Omega=da\wedge dd-\frac{n}{n-2}db\wedge dc\).
Use the polarization \((a,b)\), with momenta \(d,-\frac{n}{n-2}c\).
This projection is not finite. On \(a\ne0\), its spectral one-form is
the differential of

\[
 \varphi(a,b)=-\frac{b^n}{(n-2)a^{n-2}}.
\]

The closure of its graph in \(\mathbf C^3_{a,b,z}\) is the front

\[
 \Sigma_n=\{(n-2)a^{n-2}z+b^n=0\}.
 \tag{1}
\]

The normalization of \(\Sigma_n\) is

\[
 Q_n=\mathbf C^2_{s,t}/\mu_n,
 \qquad \zeta\cdot(s,t)=(\zeta s,\zeta^2t),
 \tag{2}
\]

and the normalization map \(h:Q_n\to\Sigma_n\) is induced by

\[
 (s,t)\longmapsto
       (s^n,s^{n-2}t,-t^n/(n-2)).
 \tag{3}
\]

The three functions in (3) are invariant and satisfy (1). The map from
\(\mathbf C^2\) is finite, because the target subring contains
\(s^n,t^n\), and generically has degree \(n\). Its generic fibers are
the orbits in (2), so the induced finite map from the normal quotient
is birational and is the normalization.

For odd \(n\), the action (2) is free off the origin. In particular
\(Q_n\) is smooth off the origin. Its cyclic quotient type is
\(\frac1n(1,2)\); this differs from the scalar quotient
\(\frac1n(1,1)\) which normalizes \(Y_n\). The map on the two covering
planes is

\[
 (u,v)\longmapsto(s,t)=(u,uv).
\]

It contracts \(u=0\) and is not a finite normalization map between
the two cones. The distinction is relevant to the categorical argument.

## 2. The Milnor number of a generic linear function

A generic linear function \(\ell=Aa+Bb+Cz\) pulls back to

\[
 f(s,t)=A s^n+B s^{n-2}t-\frac{C}{n-2}t^n.
\]

The following calculation holds whenever the three coefficients are
nonzero. Rescaling coefficients does not change the result, so write
\(f=s^n+s^{n-2}t+t^n\) for the computation. Its derivatives are

\[
 f_s=s^{n-3}\bigl(ns^2+(n-2)t\bigr),\qquad
 f_t=s^{n-2}+nt^{n-1}.
\]

The critical point at the origin is isolated, and its Milnor number is
the local intersection multiplicity

\[
 \begin{aligned}
 \mu(f)
  &=I_0(f_s,f_t)\\
  &=(n-3)I_0(s,f_t)
       +I_0\bigl(ns^2+(n-2)t,f_t\bigr)\\
  &=(n-3)(n-1)+(n-2)\\
  &=n^2-3n+1.
 \end{aligned}
 \tag{4}
\]

For the second intersection, substitute
\(t=-n s^2/(n-2)\): the other equation becomes
\(s^{n-2}\) times a holomorphic unit. This proves (4) directly from
the Jacobian algebra; no Newton nondegeneracy theorem is needed.

As a cross-check, the compact Newton boundary has vertices
\((n,0),(n-2,1),(0,n)\), both face polynomials are nondegenerate on
the torus, and twice the area under the boundary is \(n(n-1)\).
The Newton formula therefore gives \(n(n-1)-2n+1\), in agreement
with (4). The primary source for that formula is
[Kouchnirenko, *Polyèdres de Newton et nombres de Milnor*](https://www.math.ucdavis.edu/~deloera/MISC/LA-BIBLIO/trunk/Kouchnirenko.pdf).

## 3. The character representation on the Milnor fiber

Let \(F\) be a small Milnor fiber of \(f\). The usual Milnor fiber
theorem identifies its homotopy type with a bouquet of \(\mu(f)\)
circles; see [Milnor, *Singular Points of Complex Hypersurfaces*,
§§6–7](https://www.jstor.org/stable/j.ctt1bd6kvv). In particular,
\(F\) is connected and \(H^1(F;\mathbf Z)\) is free of rank (4).

The polynomial \(f\) is invariant under (2). For odd \(n\), the group
\(G=\mu_n\) acts freely on \(F\), because \(F\) does not contain
the origin. One can choose the defining ball invariant under this
unitary action. The quotient \(F/G\) is a compact surface with boundary,
and the covering is an ordinary free covering of degree \(n\).

Let \(k\) be a field of characteristic prime to \(n\). Lifting a finite
CW decomposition of \(F/G\) to \(F\) makes its cellular chain groups
finite free \(k[G]\)-modules. Since

\[
 \chi(F/G)=\frac{1-\mu(f)}n=3-n,
\]

the Euler identity in the representation group gives

\[
 [k]-[H^1(F;k)]=(3-n)[k[G]].
\]

The group algebra is semisimple, so this is an actual representation
isomorphism

\[
 \boxed{H^1(F;k)\cong k\oplus k[G]^{\oplus(n-3)}.}
 \tag{5}
\]

If necessary, extend scalars to a field containing the \(n\)-th roots
of unity to discuss individual characters. Their multiplicities are

\[
 \dim H^1(F;k)_\chi=n-3+\delta_{\chi,1}.
 \tag{6}
\]

The restriction on the characteristic concerns the coefficient field
of sheaves on the complex analytic spaces; the geometric Milnor fiber
itself is always taken over \(\mathbf C\).

## 4. Consequence for the supported IC construction

Let \(\rho:\mathbf C^2\to Q_n\) be the quotient. The perverse sheaf
\(\rho_*k_{\mathbf C^2}[2]\) decomposes into the IC extensions of the
character local systems on \(Q_n\setminus\{0\}\). Finite pushforward
is perverse, and the absence of subobjects and quotients supported at
the origin can be checked before taking character summands; equivalently,
a finite map is small and carries the indicated IC extension to the IC
extension of its generic local system. Denote the character summands
by \(\operatorname{IC}_{Q_n}(\chi)\), and put

\[
 P_\chi=h_*\operatorname{IC}_{Q_n}(\chi),
\]

viewed as a perverse sheaf on \(\mathbf C^3\) supported on \(\Sigma_n\).
Character conventions can invert \(\chi\); the multiplicity (6) is
unchanged by inversion.

Vanishing cycles commute with this finite proper pushforward. For the
trivial character, the degree-zero cohomology of the Milnor fiber is
cancelled by the stalk at the origin in the vanishing-cycle triangle.
For a nontrivial character both these degree-zero terms are zero.
Consequently the generic linear vanishing cycles of \(P_\chi\) at
the origin have dimension exactly (6). This is the coefficient of the
cotangent fiber \(T^*_0\mathbf C^3\) in its characteristic cycle.

Thus every \(P_\chi\) has an unwanted cotangent-fiber component when
\(n\geq5\) is odd. For \(n=3\), the nontrivial characters have zero
such coefficient, whereas the trivial character has coefficient one.
The extra component is visible in the contact chart whose \(dz\)
coefficient is nonzero: generic linear covectors with a nonzero \(dz\)
coefficient occur arbitrarily near \([dz]\).

This proves failure of the displayed IC construction for odd \(n\geq5\).
It would also obstruct any perverse representative having one of these
\(P_\chi\) as a Jordan–Hölder constituent, since characteristic-cycle
multiplicities of perverse sheaves are nonnegative and additive. It does
not prove that every microlocal representative has such a constituent.

## 5. Why a full microlocal object need not be an IC sheaf on its front

There is a concrete countertest to this general inference. Consider the
finite map

\[
 f:\mathbf C^2_{x,t}\longrightarrow\mathbf C^2_{x,y},\qquad
       f(x,t)=(x,t^3+xt),
\]

and its direct-image perverse sheaf
\(P=f_*k_{\mathbf C^2}[2]\). Its branch curve is the cusp

\[
 C:\quad (x,y)=(-3t^2,-2t^3).
\]

For a covector \(\xi\,dx+\tau\,dy\), the transpose differential is

\[
 df^t(\xi\,dx+\tau\,dy)
      =(\xi+\tau t)dx+\tau(3t^2+x)dt.
\]

The proper direct-image microsupport estimate therefore gives

\[
 SS(P)\subset 0_{\mathbf C^2}\ \cup\
 \{(-3t^2,-2t^3;-\tau t,\tau):t\in\mathbf C,\ \tau\ne0\}.
 \tag{7}
\]

The second term is precisely the nonzero conormal closure of the cusp.
The relevant estimate is [Schapira, *A short review on microlocal sheaf
theory*, Theorem 2.9](https://webusers.imj-prg.fr/~pierre.schapira/LectNotes/MuShv.pdf).
At a smooth branch point the local double-cover model gives microrank
one, so the nonzero component in (7) actually occurs. At the origin it
contains only covectors proportional to \(dy\), and does not acquire
the whole cotangent fiber.

In contrast, the IC sheaf supported on \(C\), obtained by pushing
forward \(k_{\mathbf C}[1]\) from its normalization, has a nonzero
cotangent-fiber component at the origin: a generic linear function on
\(C\) pulls back to a function of order two, whose reduced Milnor
fiber has dimension-one cohomology. Hence this IC sheaf does not give
the clean extension which (7) supplies.

The example works over every field. Its point is that \(P\) has full
ordinary support in the base, but has the desired single nonzero
microsupport component and microrank one. It disproves the general
reduction from a clean rank-one microlocal object to an IC sheaf
supported on its front. It is not a counterexample for the particular
singular cones \(Y_n\), and does not settle their microlocal categories.

## 6. A further issue with this particular polarization

The front (1) is not in generic position at the contact vertex. Indeed,
the curve \((a,b,c,d)=(0,0,0,d)\) lies in \(Y_n\), and its front
image is the single point \((a,b,z)=0\). The corresponding contact
covectors are

\[
 [dz-d\,da],\qquad d\text{ near }0.
\]

Thus the Legendrian meets the fiber over the front origin in a curve,
not just the single contact point \([dz]\).

Waschkies’s generic-position condition requires the local conic
intersection with the cotangent fiber to be a single \(\mathbf C^*\)
orbit. His cutoff construction realizes microlocal objects by ordinary
constructible or perverse germs modulo local systems in that setting;
a preliminary contact transformation supplies generic position in
general. See [Waschkies, *The stack of microlocal perverse sheaves*,
Definition 5.1.1, Proposition 5.1.3, Theorem 5.1.5, and §5.2](https://smf.emath.fr/system/files/2017-08/smf_bull_132_397-462.pdf).
Applying this result here requires changing the front, so it does not
identify arbitrary objects with the particular \(P_\chi\) above.

For odd \(n\), the weight-one symplectic action in
[the geometry note](monomial_cone_local_defects.md) remains useful input
to a real-to-complex comparison. The comparison or microlocal
Riemann–Hilbert equivalence does not assert that its image is supported
on the front as an ordinary sheaf. For the precise latter equivalence,
see [Côté–Kuo–Nadler–Shende, Theorem 7.15](https://arxiv.org/html/2406.16222v2).

Accordingly, (6) is a genuine obstruction to a natural supported-IC
construction, but an exclusion of **all** clean rank-one microlocal
objects on \(Y_n\) still requires an argument controlling other
perverse representatives and the relevant angular descent data.
