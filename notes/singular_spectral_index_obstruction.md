# The singular spectral problem has an additional index obstruction

## Scope

These are algebraic calculations for a reduced integral normal spectral
surface \(i:Y\hookrightarrow T^*X\), finite of degree \(r\) over a smooth
projective complex surface \(X\). They do not prove that an arbitrary
\(p\)-adic representation supplies the required spectral sheaf. In
particular, the proposed Floer construction, even granted provisionally,
still needs a comparison with coherent spectral extension data.

The main new local calculation concerns the twisted-cubic cone. It is a
genuine normal Lagrangian singularity admitting a finite cotangent
projection, but no global projective realization or arithmetic occurrence
is asserted here.

## 1. Local freeness and stability are not the remaining issues

Let \(M\) be a rank-one reflexive coherent sheaf on \(Y\). Normal surfaces
are Cohen--Macaulay, and a reflexive module on a normal surface has depth
two at its closed points. The finite pushforward \(\pi_*M\) has depth two
over the regular local rings of \(X\). Auslander--Buchsbaum therefore
shows that
\[
E=\pi_*M
\]
is a vector bundle of rank \(r\).

Multiplication by the tautological covector defines its Higgs field.
At the generic point, its spectral module is one-dimensional over the
field \(K(Y)\). Thus it has no proper nonzero invariant subspace over
\(K(X)\), so this Higgs bundle is stable for every polarization.

The corresponding general spectral correspondence is treated in
[Chen--Ngô, *Cohen-Macaulay spectral surfaces*, Theorem 7.4](https://math.uchicago.edu/~ngo/Chen-Ngo.pdf).
The normal case is particularly simple because rank-one reflexive
sheaves are Cohen--Macaulay.

If \(c_1(E)=0\) in rational cohomology, surface Riemann--Roch gives
\[
\boxed{\quad c_2(E)=r\chi(\mathcal O_X)-\chi(Y,M).\quad}
\]
Here and below \(c_2(E)\) denotes its degree; this determines its rational
cohomology class on the connected surface.

Consequently the remaining numerical requirement is the exact index
identity \(\chi(Y,M)=r\chi(\mathcal O_X)\).

For example, reflexive self-duality
\[
M\simeq\mathcal Hom_Y(M,\omega_{Y/X})
\]
implies \(E\simeq E^\vee\) by finite duality, and therefore implies
\(c_1(E)=0\) rationally. It does not formally imply the index identity.

A less restrictive sufficient condition for \(c_1(E)=0\) is
\[
c_1(M|_{Y_{\rm reg}})
=\frac12c_1(\omega_{Y_{\rm reg}/X})
\quad\text{in }H^2(Y_{\rm reg},\mathbf Q).
\]
Indeed, remove the finite image of \(Y_{\rm sing}\) from \(X\). On the
remaining smooth finite cover, degree-one GRR gives \(c_1(E)=0\).
Restriction across finitely many points of a smooth complex surface
is an isomorphism on \(H^2(-,\mathbf Q)\), so the global class vanishes.
This condition allows flat twists on the smooth locus, which are
essential in the local calculation below.

## 2. A resolution formula for the obstruction

Choose a resolution \(\mu:\widetilde Y\to Y\), and put
\[
f=\pi\mu,\qquad L=(\mu^*M)^{**},\qquad
D=c_1(K_{\widetilde Y})-f^*c_1(K_X),
\qquad a=c_1(L)-\frac D2.
\]
The sheaf \(L\) is a line bundle. Moreover \(\mu_*L=M\): the natural map
from \(M\) is an isomorphism on the regular locus, while any section of
\(\mu_*L\) restricts to a section of \(M\) there and hence extends to
\(M\) by reflexivity. The higher direct image \(R^1\mu_*L\) is supported
at finitely many points; write
\[
\ell=\operatorname{length}(R^1\mu_*L).
\]
There are no higher direct images, since the fibers have dimension at
most one.

Let
\[
\Delta=p_1(T\widetilde Y)-f^*p_1(TX),
\qquad p_1(TZ)=c_1(TZ)^2-2c_2(TZ).
\]
In degrees at most four,
\[
\frac{\operatorname{td}(\widetilde Y)}
     {f^*\operatorname{td}(X)}
=e^{-D/2}\left(1-\frac{\Delta}{24}\right).
\]
Since \(Rf_*L=E-\pi_*R^1\mu_*L\) in \(K\)-theory, GRR yields
\[
c_1(E)=f_*a,
\]
and, when \(c_1(E)=0\),
\[
\boxed{\quad
c_2(E)
=-\frac12\int_{\widetilde Y}a^2
 +\frac1{24}\int_{\widetilde Y}\Delta-\ell.
\quad}
\]
Thus there are correction terms even after the rational half-Chern
condition has been imposed.

The Lagrangian geometry makes these corrections local at the
exceptional set. The symplectic derivative complex is
\[
T\widetilde Y\longrightarrow (i\mu)^*T(T^*X)
   \longrightarrow\Omega^1_{\widetilde Y}.
\]
It is exact away from the exceptional set. Its first map is injective
as a map of coherent sheaves because it is generically injective.
Writing its remaining cohomology sheaves as \(\mathcal H^1,\mathcal H^2\),
one has
\[
[T\widetilde Y]+[\Omega^1_{\widetilde Y}]
-[(i\mu)^*T(T^*X)]
=[\mathcal H^2]-[\mathcal H^1],
\]
and hence
\[
\Delta=\operatorname{ch}_2(\mathcal H^2-\mathcal H^1).
\]
This is the term omitted by applying the smooth Lagrangian tangent
identity to a resolution as though the resolved map were an immersion.

## 3. The twisted-cubic cone is an actual finite Lagrangian germ

Let
\[
Y_0=\operatorname{Spec}\mathbf C[u,v]^{\mu_3},
\]
where \(\mu_3\) acts by scalar multiplication. Its embedding is
\[
(u,v)\longmapsto(z_0,z_1,z_2,z_3)
=(u^3,u^2v,uv^2,v^3).
\]
It is Lagrangian for
\[
dz_0\wedge dz_3-3\,dz_1\wedge dz_2.
\]
To make the cotangent projection explicit, set
\[
x=z_0+z_3,\qquad y=z_1+2z_2,\qquad
p=z_3,\qquad q=-3z_2.
\]
Then the symplectic form is \(dx\wedge dp+dy\wedge dq\).
On the cone, \(x=y=0\) forces \(u=v=0\): if both are nonzero,
\(y=0\) gives \(u=-2v\), while \(x=0\) gives \(-7v^3=0\).
Thus this homogeneous projection is finite, of degree three.

The local divisor class group is \(\mathbf Z/3\). Its three rank-one
reflexive module types are
\[
M_j=\bigoplus_{n\geq0}H^0(\mathbf P^1,\mathcal O(3n+j)),
\qquad j=0,1,2.
\]
Here \(M_0=\mathcal O\), the canonical module is \(M_1\), and
\(M_2^{[2]}\simeq M_1\), where brackets denote reflexive tensor power.
Thus \(M_2\) is the unique reflexive half-canonical type.

The minimal resolution is the total space of \(\mathcal O_{\mathbf P^1}(-3)\).
Its exceptional curve \(E_0\) has \(E_0^2=-3\). For the full pullbacks
\(L_j=(\mu^*M_j)^{**}\),
\[
L_j|_{E_0}\simeq\mathcal O_{\mathbf P^1}(j),
\qquad R^1\mu_*L_j=0.
\]
The vanishing follows by pushing to \(\mathbf P^1\) and using
\(H^1(\mathbf P^1,\mathcal O(3n+j))=0\) for \(n\geq0\).

## 4. The local derivative and index calculations

In a resolution chart the map into the symplectic fourfold is
\[
(z,t)\longmapsto t\,v(z),\qquad v(z)=(1,z,z^2,z^3).
\]
The saturated derivative image is spanned by \(v,v'\), while the
actual image is spanned by \(v,tv'\). Their quotient is
\[
T_{E_0}\otimes\mathcal O_{E_0}(-3)
=\mathcal O_{E_0}(-1).
\]
The last map in the symplectic derivative complex has image locally
generated by \(dt,t\,dz\); its cokernel is
\(\Omega^1_{E_0}=\mathcal O_{E_0}(-2)\).
Therefore
\[
\mathcal H^1=\mathcal O_{E_0}(-1),\qquad
\mathcal H^2=\mathcal O_{E_0}(-2).
\]
For a line bundle \(A\) on a curve \(E_0\) in a smooth surface,
\(\int\operatorname{ch}_2(i_*A)=\deg A-E_0^2/2\).
It follows that the local contribution to \(\int\Delta\) is
\[
(-2-E_0^2/2)-(-1-E_0^2/2)=-1.
\]

Now suppose a compact normal spectral surface \(Y\) has only
twisted-cubic singularities, with exceptional curves \(E_i\), and that
\(M\) has local type \(M_{j_i}\).
Since \(K_{\widetilde Y}\cdot E_i=1\) and \(f^*K_X\cdot E_i=0\),
\[
a\cdot E_i=j_i-\frac12.
\]
Write
\[
a=a_\perp+\sum_i\frac{1/2-j_i}{3}E_i,\qquad
a_\perp\cdot E_i=0.
\]
The preceding resolution formula gives, if \(c_1(E)=0\),
\[
\boxed{\quad
c_2(E)=-\frac{a_\perp^2}{2}
       +\sum_i\frac{j_i(j_i-1)}6
       =-\frac{a_\perp^2}{2}
        +\frac{\#\{i:j_i=2\}}3.
\quad}
\]
In particular the local table is

| Local module type | Contribution to the displayed global \(c_2\) formula |
| --- | ---: |
| \(M_0=\mathcal O\) | \(0\) |
| \(M_1=\omega\) | \(0\) |
| \(M_2=\omega^{[1/2]}\) | \(1/3\) |

These are corrections in a global Riemann--Roch formula, not nonzero
Chern classes of bundles on small contractible neighborhoods.

If \(c_1(E)=0\), then \(a_\perp\cdot f^*H=0\) for an ample class \(H\)
on \(X\), while \((f^*H)^2=rH^2>0\). Hodge index gives
\(a_\perp^2\leq0\), with equality precisely when its rational cohomology
class vanishes. Consequently \(c_2(E)=0\) requires and is implied by
\[
a_\perp=0,\qquad j_i\in\{0,1\}\text{ for every }i.
\]
The rational half-Chern condition on \(Y_{\rm reg}\) implies
\(a_\perp=0\), because the kernel of restriction to the complement of the
exceptional curves is spanned by their classes.

The reflexive square root \(M_2\) is therefore the wrong local type for
a zero-Chern-class spectral sheaf at this singularity. Flat torsion
twists on the punctured neighborhood can change the three local types
without changing rational first Chern classes. The link monodromy
cannot be discarded.

## 5. What this says about the proposed Floer argument

Even granting an ambient singular quantization, rank-one microstalks
on \(Y_{\rm reg}\) do not specify the required singular extension.
The arithmetic microlocal object contains additional data at the
singularities, and a successful comparison must retain it.

Precisely, once an actual algebraic line bundle on \(Y_{\rm reg}\)
is fixed, its rank-one reflexive extension is unique. The ambiguity
discussed here concerns that line bundle itself, including its torsion
restrictions to punctured neighborhoods, not multiple reflexive
extensions of one fixed line bundle. The
[coherent-realization target](singular_coherent_realization_target.md)
gives the precise sufficient statement and local defects.

For a compact single-phase singular Legendrian with the full-period
gap, the formal quotient/adjunction argument can still be stated using
that entire microlocal object in place of \(k_Y\). A matching ambient
quantization splits its coefficient counit. This is not yet a
coherent spectral realization or an index theorem.

The remaining substantive problem is to show that the singular
arithmetic/Floer data yield a reflexive spectral sheaf satisfying the
index identity in Section 1, or equivalently the resolution formula
with zero defect in Section 2. At a twisted-cubic point, this has the
explicit content of excluding \(M_2\) and retaining the permissible
flat-link twists.

Neither this comparison nor its index compatibility has been proved
for arbitrary normal spectral singularities. No general affirmative
answer to the original \(p\)-adic question follows from these notes.
