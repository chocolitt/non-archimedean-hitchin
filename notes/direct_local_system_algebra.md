# Constructing the Laurent-series local system first

September 1, 2026.

Put \(k=\mathbf F_2\), \(B=k[[t]]\), \(K=k((t))\), and
\(N=X_{\mathbf R}\times S^1\). Here \(Q=\mathcal P/2\mathcal P\)
is the actual global special-fiber sheaf from the arithmetic construction.
In particular its geometric continuation through a full circle is zero:
\(z_Q=0\). This is a property of this \(Q\), not a claim about an
arbitrary sheaf with the same singular support.

## 1. What forgetting the lattices accomplishes

Suppose \(F\) is the desired ordinary \(B\)-lattice sheaf and
\(\mu_BF=k_Y\). Flat localization commutes with the finite local
Morse complexes, so

\[
\mu_K(F\otimes_BK)=(\mu_BF)\otimes_BK=0.
\]

Consequently \(E=F[1/t]\) is a rank-\(r\) local system. Its
microlocalization alone contains no nonzero section with which to split
the extension involving \(\mu Q\). Nevertheless constructing \(E\)
first is a legitimate approach: if a harmonic family of norms on \(E\)
has the prescribed spectral surface and phase, its strict norm balls
recover the lattice sheaf.

More explicitly, on a simply connected open set and a lift of the circle
coordinate, let \(\nu_x\) be split norms with
\(\nu_x(tv)=1+\nu_x(v)\). The formula is

\[
F_{(x,s)}=\{v:\nu_x(v)>s\},\qquad F_{(x,s+1)}=tF_{(x,s)}.
\]

Equivariance of the norms gives descent. The regularity and local
singular-support assertions still require the norm/Milnor analysis;
they are not consequences of a representation alone. The differential
of the spectral phase also does not fix its additive constants.

Fixing scalar circle monodromy \(t\) reduces the representation problem
on \(N\) to a representation

\[
\rho_K:\pi_1(X)\longrightarrow\operatorname{GL}_r(K).
\]

Indeed \(\pi_1(N)=\pi_1(X)\times\mathbf Z\), and the second factor
can act by the central scalar \(t\). Switching the convention between
deck actions and parallel transport replaces \(t\) by \(t^{-1}\).
This removes the circle bookkeeping, but the trivial spatial
representation has zero harmonic spectrum and does not realize a
general \(Y\).

An overlap map over \(K\) that identifies two chosen norm families
automatically identifies every strict norm ball. Thus discarding the
lattices does not enlarge the overlap group if the whole norm family
and its phase are still required to be preserved. This assertion concerns
the chosen norms; equal spectral differentials need not determine those
norms uniquely.

## 2. The direct twisted-circle transform of \(Q\) is zero

Write \(p:N\to X\) and \(q:N\to S^1\). For any \(u\in K^\times\),
let \(L_u\) be the rank-one \(K\)-local system on the circle with
monodromy \(u\). Then

\[
Rp_*(Q\otimes_k q^{-1}L_u)=0.
\tag{1}
\]

Here is a direct proof that also handles a fiber meeting ramification.
Restriction to \(\{x\}\times S^1\) is noncharacteristic: its nonzero
conormals have circle component zero, whereas the nonzero singular
support of \(Q\) has strictly positive circle component. Subdivide the
circle at its finitely many front phases. At each vertex the
generization to the following interval is an isomorphism. Use these
isomorphisms to identify vertex spaces with the following chamber
spaces \(C_1,\ldots,C_m\). The remaining generization maps form a
cyclic diagram. Every full cyclic product is the geometric continuation
\(z_Q\) on the corresponding chamber, hence is zero.

After tensoring with \(L_u\), cellular cohomology is the two-term
complex

\[
\bigoplus_{j=1}^m(C_j\otimes_kK)
\xrightarrow{\ I-T\ }
\bigoplus_{j=1}^m(C_j\otimes_kK).
\]

The operator \(T\) advances once around this cyclic diagram, with the
factor \(u\) or \(u^{-1}\) at the chosen seam. Its \(m\)-th power
is zero because all full cyclic products are zero. Therefore

\[
(I-T)^{-1}=I+T+\cdots+T^{m-1}.
\]

The fiber cohomology vanishes. Proper base change for the compact circle
proves (1). Coincident phases only change \(m\); the argument does not
require distinct critical values or an unramified spectral fiber.
The same proof applies to a finite-rank local-system twist with
invertible monodromy. In rank one it is simply the complex
\(K\xrightarrow{\,1-u\cdot0\,}K\).

Thus this natural attempt to manufacture the missing local system
directly from the known special fiber produces the zero object.

## 3. A coefficient transfer that does work

There is an explicit positive construction when the arithmetic
representation is monomial in a fixed basis. Write

\[
\rho(\gamma)e_j=a_{\gamma j}e_{\sigma_\gamma(j)},
\qquad a_{\gamma j}\in\mathbf Q_2^\times.
\]

Define

\[
\rho_K(\gamma)e_j=
t^{v_2(a_{\gamma j})}e_{\sigma_\gamma(j)}.
\tag{2}
\]

This is an actual representation: products of monomial matrices involve
only multiplication of their nonzero entries, and the valuation is
additive. It preserves the affine action on the common enlarged-building
apartment. Hence any prescribed equivariant harmonic map taking values
in that apartment transfers with its spectral differentials. Its phase
normalization can be retained as part of the same norm data.

For the rank-one circle formula \(a(y,s)=s-f(y)\), this convention
gives spatial character
\(\gamma\mapsto t^{-\int_\gamma\operatorname{Re}\lambda}\)
and positive circle character \(t\). The étale construction is the
corresponding permutation/monomial version. Formula (2) does not supply
comparisons for a general ramified, nonmonomial representation.

## 4. Why a general arithmetic representation does not transfer formally

Inverting the uniformizer removes integrality requirements but does not
make characteristic change additive. There is no unital ring map
\(\mathbf Q_2\to K\). For instance, with
\(U(a)=\left(\begin{smallmatrix}1&a\\0&1\end{smallmatrix}\right)\),

\[
U(1)^2=U(2)\quad\hbox{in characteristic zero},\qquad
U(1)^2=I\quad\hbox{in characteristic two}.
\]

Replacing \(2\) by \(t\) in the entries does not preserve this
matrix relation. The failure persists over the fields, before any
lattice is selected. Field-of-norms or perfectoid tilting is not an
additive conversion functor between these coefficient fields; see
the more detailed audit in `perfectoid_tilting_audit.md`.

There is also an elementary limitation on transferring an entire
rank-two building action. Both rank-two buildings are trivalent trees,
but an abstract tree conjugacy need not make the transferred action
\(\operatorname{PGL}_2(K)\)-linear. The matrix

\[
g=\begin{pmatrix}1&-1\\1&1\end{pmatrix}
\]

has exact order four in \(\operatorname{PGL}_2(\mathbf Q_2)\):
\(g^2=2\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\)
and \(g^4=-4I\). In characteristic two,
\(\operatorname{PGL}_2(K)\) has no element of exact order four.
Indeed, if \(h^4\) is scalar, over an algebraic closure both eigenvalues
of \(h\) coincide; a two-dimensional Jordan block then has scalar
square. This excludes a universal linear transfer preserving every
original tree action. It does not exclude a different representation
with the same harmonic spectral data: the finite cyclic example has
zero translation lengths.

For the general spectral surface, an equal-characteristic representation
with the prescribed harmonic spectrum is therefore a substantial new
construction. It would solve the problem without first organizing a
global lattice cocycle, but neither the vanishing transform (1) nor
entrywise characteristic change supplies it.
