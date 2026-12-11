# A stable spectral gluing for the quartic \((2,2,2,3)\) pencil

5 September 2026.

The general version is now proved in
[Stable gluing of two even-degree spectral factors](even_degree_pencil_spectral_gluing.md).
It allows arbitrary even degree and arbitrary zero divisor and closes
the remaining even/even composed-pencil case. The concrete quartic
calculation below remains an illustration.

This gives an explicit complex spectral module in the smallest
even-degree/even-block-count pencil left by
[the genus-zero analysis](genus_zero_near_balanced_spectral_realization.md).
It joins the two quadratic components rather than presuming separate
linear lifts of their projective local systems.

## 1. The orbicurve and its quadratic differential

Let \(\mathcal C\) be the effective orbicurve with coarse curve
\(\mathbb P^1\), three cone points of order two, and one cone point
of order three. Write \(K=K_{\mathcal C}\), and let \(Z\) be the
reduced stacky divisor over the order-three point. Thus
\(\deg Z=1/3\) and \(\deg K=1/6\).

The space \(H^0(\mathcal C,K^2)\) is one-dimensional. A nonzero
section \(q\) has exactly the divisor \(Z\), so
\[
 K^2\simeq\mathcal O_{\mathcal C}(Z).
 \tag{1}
\]
For example, its coarse expression is a quadratic differential with
a simple pole at each of the four marked points. On an order-\(m\)
uniformizing disk the pullback of a simple-pole quadratic has order
\(m-2\): this is zero at the order-two points and one at the
order-three point. This proves the claimed divisor and (1).

Choose \(a,b\in\mathbb C^*\) with \(a\ne b\). We will construct a
stable degree-zero \(\mathrm{SL}_4\)-Higgs bundle with polynomial
\[
 P(\lambda)=(\lambda^2-aq)(\lambda^2-bq).
 \tag{2}
\]

## 2. Gluing only the values on the two components

For \(c=a,b\), let
\[
 \Sigma_c=\{\lambda^2=cq\}\subset\operatorname{Tot}(K),
 \qquad
 H_c=\pi_{c*}\mathcal O_{\Sigma_c}
       =\mathcal O_{\mathcal C}\oplus K^{-1}.
 \tag{3}
\]
Multiplication by the tautological spectral coordinate gives the
Higgs field on \(H_c\), with characteristic polynomial
\(\lambda^2-cq\). The curve \(\Sigma_c\) is smooth as an orbicurve:
at the sole zero of \(q\), its uniformizing equation is
\(\xi^2=cz\), with \(z\) a base coordinate. It is integral, since
this simple uniformizing zero prevents \(q\) from being a square
meromorphic differential.

Evaluation at the point of \(\Sigma_c\) over \(Z\) gives a quotient
\(H_c\to\mathcal O_Z\). In the decomposition (3), it evaluates the
\(\mathcal O\)-summand and kills the \(K^{-1}\)-summand. This is a
Higgs quotient with zero Higgs field: the first component of
multiplication by \(\lambda\) is divisible by \(q\).

Define the rank-four bundle \(E\) by the exact sequence
\[
 0\longrightarrow E\longrightarrow H_a\oplus H_b
   \xrightarrow{\;\mathrm{ev}_a-\mathrm{ev}_b\;}
       \mathcal O_Z\longrightarrow0.
 \tag{4}
\]
It is a vector bundle on the orbicurve: locally (4) is an elementary
transformation along a smooth Cartier divisor. Since the quotient
map is a Higgs morphism, \(E\) inherits a Higgs field. At the generic
point it is the direct sum of the two modules (3), so its polynomial
is (2).

Geometrically, the two components of the original spectral curve
meet at an orbifold tacnode. On its uniformizing chart their union
has equation
\[
 (\xi^2-az)(\xi^2-bz)=0.
 \tag{5}
\]
The intersection has length two. Construction (4) imposes agreement
of the values on the two branches, but no agreement of their first
derivatives. It is therefore the pushforward of the structure
sheaf of the intermediate nodal partial normalization. The group
\(\mu_3\) acts on this chart by
\((z,\xi)\mapsto(\zeta z,\zeta^{-1}\xi)\), and the value-gluing
condition is equivariant.

The two constant summands in (3) show directly that
\[
 E\simeq
 \mathcal O\oplus\mathcal O(-Z)\oplus K^{-1}\oplus K^{-1}.
 \tag{6}
\]
Set \(F=E\otimes K\). Using (1),
\[
 F\simeq K\oplus K^{-1}\oplus\mathcal O\oplus\mathcal O,
 \qquad \det F\simeq\mathcal O.
 \tag{7}
\]
Tensoring with a line carrying zero Higgs field changes neither
the polynomial nor trace. Thus \(F\) has trace zero and polynomial
(2).

## 3. Exact stability calculation

We compute with orbifold degrees. They are additive in (4), and
\(\deg\mathcal O_Z=1/3\). From (3),
\[
 \deg H_a=\deg H_b=-1/6,\qquad
 \deg E=-2/3,\qquad \deg F=0.
 \tag{8}
\]

Over the function field of the coarse curve, the two distinct
irreducible quadratic factors in (2) give a product of two
quadratic fields. Each factor in the generic module has rank one
over its field. Hence the only nonzero proper invariant generic
subspaces are the two quadratic components, each of rank two.

The saturated invariant subbundle corresponding to \(\Sigma_a\)
is obtained by setting the second component in (4) equal to zero:
\[
 E_a=\ker(H_a\to\mathcal O_Z).
 \tag{9}
\]
It is saturated because \(E/E_a\simeq H_b\), by surjectivity of the
evaluation map from \(H_a\). Similarly one obtains \(E_b\).
Consequently
\[
 \deg E_a=\deg E_b=-1/6-1/3=-1/2.
 \tag{10}
\]
After tensoring with \(K\), both invariant rank-two subbundles have
degree
\[
 -1/2+2\deg K=-1/6<0.
 \tag{11}
\]
Any invariant subsheaf with one of these generic subspaces lies in
its saturation and has no greater degree. There are no invariant
generic subspaces of rank one or three. Equations (7) and (11)
therefore prove that \(F\) is stable of degree zero.

Orbifold nonabelian Hodge theory supplies an actual
\(\mathrm{SL}_4(\mathbb C)\)-local system with the prescribed
polynomial. The determinant-normalized equivariant formulation
can be obtained on a finite smooth Galois orbifold cover:
the degree-zero polystable Higgs bundle has a harmonic metric,
and its equivariant structure descends the determinant-normalized
flat connection. The relevant general equivariant correspondence
is explained in
[Alessandrini--Lee--Schaffhauser, Section 3](https://arxiv.org/pdf/1811.05366);
the vector-bundle determinant argument is the one used in
[the odd-rank note](odd_rank_orbicurve_hitchin_section.md).

For any holomorphic \(f:X\to\mathcal C\) from smooth projective \(X\),
pullback therefore realizes (2) on \(X\). Generic pairs \(a,b\)
parametrize a dense subset of the entire quartic pencil. Properness
of the ordinary zero-Chern Hitchin map on \(X\) includes its
degenerate limits. This last step uses properness on the ordinary
projective variety \(X\); it does not require an additional
assertion of orbifold stable-moduli properness.

## 4. What the gluing changed

The full normalization, with no gluing, gives a direct sum of two
rank-two projective factors. An invertible module on the original
tacnode imposes two local compatibility conditions. Construction
(4) imposes one. That single condition lowers the total degree by
\(1/3\), but lowers either component-supported submodule by the
same amount. This is exactly the strict stability margin in (11).

The resulting determinant is a fourth power before the final
twist:
\(\det E=\mathcal O(-Z)\otimes K^{-2}=K^{-4}\).
Thus this construction gives central class zero already on
\(\mathcal C\). It does not divide a reference obstruction by two.
It realizes the pencil without retaining the topology of any
given arithmetic projective bundle, which is sufficient for the
spectral existence problem.

This is an explicit alternative to the tensor-product construction
for pairs of quadratic factors. It does not yet provide a general
stable-gluing theorem for pairs of higher-degree spectral
components.
