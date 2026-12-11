# Comparison with classical local Riemann–Roch

Checked against primary sources on 2026-09-06. This comparison concerns normal
surface singularities. It does not prove the proposed microlocal vanishing theorem.

## Setup and conventions

Let \(i:Y\hookrightarrow T^*X\) be a normal Lagrangian surface with an isolated
singularity \(y\), and let \(M\) be a rank-one reflexive sheaf on \(Y\).
Choose a resolution \(\mu:Z\to Y\), an isomorphism away from the singularities,
and a line bundle \(\mathcal L\) restricting to \(M\) on the regular locus.

Write \(E_1,\dots,E_s\) for the exceptional curves over \(y\).
The negative definite intersection matrix determines rational exceptional
divisors \(q_y\) and \(K_y^{\mathrm{exc}}\) uniquely by
\[
 q_yE_j=\deg(\mathcal L|_{E_j}),\qquad
 K_y^{\mathrm{exc}}E_j=K_ZE_j.
\]
This numerical definition requires no \(\mathbb Q\)-Gorenstein hypothesis.
Set
\[
 \epsilon_y(\mathcal L)
 =\operatorname{length}_y(M/\mu_*\mathcal L)
  +\operatorname{length}_y R^1\mu_*\mathcal L,\qquad
 p_g(Y,y)=\operatorname{length}_y R^1\mu_*\mathcal O_Z.
\]

The derivative complex, in degrees \(0,1,2\), is
\[
 T_Z\longrightarrow(i\mu)^*T(T^*X)\longrightarrow\Omega_Z^1.
\]
Its cohomology in degrees 1 and 2 is supported on the exceptional locus.
Denote its parts over \(y\) by \(\mathcal H^1_y,\mathcal H^2_y\), and put
\[
 C_y(i;\mu)=\chi(\mathcal H^2_y)-\chi(\mathcal H^1_y).
\]
The individual quantity \(C_y(i;\mu)\) can change with the resolution.
The resolution-independent defect from our notes is
\[
 A_y=q_y-\tfrac12K_y^{\mathrm{exc}},\qquad
 d_y(M;i)=-\tfrac12A_y^2+\tfrac1{24}C_y(i;\mu)-\epsilon_y(\mathcal L).
\]

## The classical correction and the exact identity

For \(M=\mathcal O_Y(D)\), use the sign convention
\[
 \chi(Y,\mathcal O_Y(D))
 =\chi(Y,\mathcal O_Y)+\tfrac12D(D-K_Y)+\sum_y a_y(M).
\]
Intersections of Weil divisors use Mumford's numerical intersection theory.

Langer's Definitions 3.5–3.6, Proposition 3.7, and Theorem 4.4 give, in rank one,
\[
 a_y(M)=\epsilon_y(\mathcal L)-p_g(Y,y)
 +\tfrac12q_y(q_y-K_y^{\mathrm{exc}}).
\]
His relative second Chern class of a line bundle vanishes (Proposition 3.2(1)).
The exceptional divisor \(q_y\) is his relative first Chern class. Since it is
exceptional, \(q_yK_Z=q_yK_y^{\mathrm{exc}}\).

Expanding the square in our definition therefore gives
\[
 \boxed{
 d_y(M;i)=
 \left(\frac{C_y(i;\mu)}{24}
       -\frac{(K_y^{\mathrm{exc}})^2}{8}-p_g(Y,y)\right)-a_y(M)
 =d_y(\mathcal O_Y;i)-a_y(M).
 }
\]
Here \(d_y(\mathcal O_Y;i)\) means evaluation of the same local formula with
\(\mathcal L=\mathcal O_Z\). No claim that \(\mathcal O_Y\) satisfies the global
spectral half-canonical condition is needed for this reference value.

Consequently, the proposed vanishing condition is precisely
\[
 a_y(M)=d_y(\mathcal O_Y;i).
\]
It is not in general the assertion that the classical correction vanishes.

## Sources and terminology

- Adrian Langer, *Intersection theory and Chern classes on normal varieties*,
  [arXiv:2210.08766](https://arxiv.org/pdf/2210.08766), version 4:
  Definitions 3.5–3.6 and Proposition 3.7 (PDF pp. 14–15), Theorem 4.4
  (PDF p. 20). Its bibliography and introduction trace the theory to Wahl
  and to Langer's earlier paper.
- Raimund Blache, *Riemann–Roch theorem for normal surfaces and applications*,
  Abh. Math. Sem. Univ. Hamburg **65** (1995), 307–340,
  [DOI](https://doi.org/10.1007/BF02953338).
- Blache's formula and sign convention are explicitly restated in
  Cogolludo-Agustín, László, Martín-Morales, and Némethi,
  *Delta invariant of curves on rational surfaces I. The analytic approach*,
  [Theorem 1.4, PDF p. 4](https://arxiv.org/pdf/1911.07539#page=4).
  Their scalar correction \(A_{Y,y}(-D)\) equals \(-a_y(M)\).
  It is distinct from our exceptional divisor \(A_y\).
- Jonathan Wahl, *Second Chern class and Riemann–Roch for vector bundles on
  resolutions of surface singularities*, Math. Ann. **295** (1993), 81–110.
- Adrian Langer, *Chern classes of reflexive sheaves on normal surfaces*,
  Math. Z. **235** (2000), 591–614,
  [DOI](https://doi.org/10.1007/s002090000149).

A descriptive name for our quantity is "local Riemann–Roch defect normalized
by the Lagrangian embedding." We have not found this exact normalized
combination under an established separate name; this is not a claim of novelty.

It is not simply Langer's second Chern class of \(M\): that class is zero
for every rank-one reflexive sheaf (Proposition 4.2(1)).

## Cubic check and limitations

For the twisted-cubic cone,
\[
 (K_y^{\mathrm{exc}})^2=-\tfrac13,\qquad C_y=-1,\qquad p_g=0.
\]
Thus \(d_y(\mathcal O_Y;i)=0\). For the three character modules \(M_j\),
\(j=0,1,2\), our values \(d_y(M_j;i)=(0,0,1/3)\) correspond to the classical
corrections \(a_y(M_j)=(0,0,-1/3)\).

The formula above uses normality. Applying it to a nonnormal surface requires
passing to the normalization and accounting for the relevant conductor or
finite-length terms; the same reference-sheaf formula should not be copied
without checking those terms.

The literature identification does not establish that an arithmetic clean
extension lifts to a clean complex microlocal object, or that a clean complex
object forces \(a_y(M)=d_y(\mathcal O_Y;i)\).

## Flat connections and logarithmic extensions

The following additional literature was checked on 2026-09-06.

### Finite monodromy and equivariant geometric genus

Let \(U=Y\setminus\{y\}\), and let \(\rho:\pi_1(U)\to\mu_m\) be a finite-order
character. Let \(L_\rho\) be its associated flat holomorphic line and
\(M_\rho=j_*L_\rho\) its rank-one reflexive extension. Fix a good resolution,
and denote its Deligne extension with residues in \([0,1)\) by
\(\overline L_\rho\). Put
\[
 R_\rho=\sum_j\alpha_jE_j,\qquad
 \rho(\gamma_j)=\exp(-2\pi i\alpha_j),\quad 0\leq\alpha_j<1.
\]
Then \(q_y=-R_\rho\). Normalize the finite cyclic cover trivializing the
character over \(Y\), and denote the relevant character component of its
geometric genus by \(p_{g,\rho}\). The character is indexed so that its
eigensheaf restricts to \(L_\rho\), avoiding inversion of the deck character.

The cover construction gives
\[
 \mu_*\overline L_\rho=M_\rho,\qquad
 \operatorname{length}_yR^1\mu_*\overline L_\rho=p_{g,\rho}.
\]
The normalized pullback cover of the resolution has quotient singularities,
so resolving it contributes no higher direct image of its structure sheaf.
The eigensheaf is the Deligne lattice: in a local cyclic coordinate
\(z=w^m\), the eigenframe \(w^k\) has connection
\(\nabla(w^k)=(k/m)w^k\,dz/z\).
Thus
\[
 \boxed{
 a_y(M_\rho)=p_{g,\rho}-p_g(Y,y)
 +\frac12R_\rho(R_\rho+K_y^{\mathrm{exc}}).
 }
\]
Equivalently,
\[
 d_y(M_\rho;i)=\frac{C_y(i;\mu)}{24}
 -\frac12(R_\rho+K_y^{\mathrm{exc}}/2)^2-p_{g,\rho}.
\]

The cover/eigensheaf and character-genus constructions are explicitly studied
in Némethi, *Lattice cohomology of normal surface singularities*,
[Theorem 7.1.3 and Section 7.2.4](https://arxiv.org/pdf/0709.0841#page=18).
The stated universal abelian-cover setup assumes a rational homology sphere
link. The construction for an individual finite cyclic cover above does not
require that hypothesis. The identification with the Deligne lattice and the
formula for \(a_y\) are our comparison with that literature, not a verbatim
theorem of Némethi.

See also Ágoston–Némethi, *Analytic lattice cohomology of surface singularities,
II (the equivariant case)*,
[Theorem 5.1.5 and Definition 5.1.9](https://arxiv.org/pdf/2108.12429#page=8).
Its invariants \(p_{g,h}\) are precisely equivariant geometric genera.

Do not use the general Seiberg–Witten conjectures in Némethi's 2003 precursor
as theorems: the introduction to the 2008 paper explicitly discusses their
counterexamples. The eigensheaf/genus results cited here are proved statements.

### Flat reflexive modules and APS invariants

Gustavsen–Ile, *Reflexive modules on normal surface singularities and
representations of the local fundamental group*, J. Pure Appl. Algebra
**212** (2008), 851–862,
[DOI](https://doi.org/10.1016/j.jpaa.2007.07.002),
studies the Riemann–Hilbert correspondence for reflexive modules with
integrable connections, including finite-image representations.

Némethi–Romano-Velázquez, *The classification of reflexive modules of rank one
over rational and minimally elliptic singularities*,
[primary paper](https://arxiv.org/pdf/2302.08768),
studies which reflexive modules carry flat connections and the corresponding
full line bundles on resolutions. A full bundle is the reflexive pullback of
the reflexive module; it need not be the Deligne lattice.

For a rational homology sphere link, Arciniega-Nevárez–Cisneros-Molina–
Romano-Velázquez, *Cheeger–Chern–Simons classes of representations of finite
subgroups of SL(2,C) and the spectrum of rational double point singularities*,
[Theorem 6.19](https://arxiv.org/pdf/2302.02000#page=38),
computes the APS invariant of a representation from its full bundle:
\[
 \widetilde\xi_\rho(\mathscr D)
 =\int_Z(\operatorname{ch}\mathcal L-1)\operatorname{Td}(Z)
 \quad\text{in }\mathbb C/\mathbb Z
\]
in rank one. Here \(\mathscr D\) is the Dirac operator for the boundary
spin-c structure induced by the complex resolution. Their Section 3.2
explicitly defines the invariant modulo integers; for unitary representations
it lies in \(\mathbb R/\mathbb Z\).

Expanding in rank one and using the integral nature of \(\epsilon_y-p_g\)
gives our comparison
\[
 \boxed{a_y(M_\rho)\bmod\mathbb Z=\widetilde\xi_\rho(\mathscr D).}
\]
This gives the fractional part of \(a_y\), not its exact rational value.

For the logarithmic viewpoint in higher dimension, Iyer–Simpson,
*The Chern character of a parabolic bundle, and a parabolic Reznikov theorem
in the case of finite order at infinity*,
[primary paper](https://arxiv.org/pdf/math/0612144),
computes parabolic Chern characters of logarithmic extensions. Those classes
should not be identified with our local defect after contraction: our formula
also contains the higher direct image and the Lagrangian embedding correction.

These references establish neither the proposed clean microlocal vanishing
nor an implication from mere existence of a flat reflexive or logarithmic
extension to \(a_y=0\) or \(d_y=0\).
