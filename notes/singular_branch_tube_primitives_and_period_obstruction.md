# Primitives near singular branch and the compact-cycle obstruction

September 2, 2026.

The new Fourier-primitive argument extends through cusps on a tube of
**one reflection curve**. It produces a canonical holomorphic action
difference there, including its additional zero curve. It does not
produce a primitive on a neighborhood of the whole compact ramification
locus. At an ordinary cusp the latter failure has a direct period
proof, independent of the negative self-intersection calculation.

The positive local replacement has two action coordinates: two
independent critical-value differences give a finite map of surface
germs. This retains the cusp, but cannot be extended to global
single-valued action coordinates around the compact reflection cycle.

## 1. A whole reflection tube still has a canonical primitive

Assume the compact degree-three spectral surface has ordinary folds
and cusps. Let \(Z\to X\) be its smooth Galois closure, with labelled
closed forms \(\omega_1,\omega_2,\omega_3\). These are the hypotheses
and objects of
[the cusp normal-bundle note](cusp_ramification_normal_bundles.tex).
Let \(F_{12}\) be a compact connected reflection curve fixed by
\(\sigma=(12)\), and put
\[
                         \beta_{12}=\omega_1-\omega_2.
 \tag{1}
\]
The restriction of (1) to \(TF_{12}\) is zero. Choose a
\(\sigma\)-invariant tubular neighborhood retracting onto
\(F_{12}\). Its first homology is that of \(F_{12}\), so all periods
of \(\beta_{12}\) on this neighborhood vanish.
Integration therefore gives a unique holomorphic function
\[
                dH_{12}=\beta_{12},\qquad H_{12}|_{F_{12}}=0.
 \tag{2}
\]
Uniqueness also gives \(\sigma^*H_{12}=-H_{12}\).
This construction includes the cusp points on \(F_{12}\); it does
not require their deletion or a finite cover.

At a cusp use the ordered-root coordinates
\[
 t_1=(-w+z)/2,\quad t_2=(-w-z)/2,\quad t_3=w,
 \qquad F_{12}=\{z=0\}.
 \tag{3}
\]
For the standard phase
\[
                    \Phi(t;x,y)=t^4/4+xt^2/2+yt
 \tag{4}
\]
the exact difference is
\[
                         H_{12}=z^3w/4.
 \tag{5}
\]
For an arbitrary embedded Lagrangian cusp, the same leading
calculation gives
\[
 H_{12}=a z^3w/4+O((z,w)^5),\qquad a\ne0.
 \tag{6}
\]
Indeed, writing the original covector as \(P\,dx+Q\,dy\),
closedness and embeddedness give
\(P_t=tQ_t-(3t^2+x)Q_x\) and \(a=Q_t(0,0)\ne0\).
Substitution of (3) gives the leading differential
\(a\,d(z^3w)/4\).

There is a more precise factorization
\[
                       H_{12}=z^3 A(z,w),
 \qquad A(0,w)=a w/4+O(w^2).
 \tag{7}
\]
The order-three factor follows from the ordinary folds along
\(F_{12}\); holomorphicity extends it across the cusp.
Thus \(A=0\) is a smooth curve transverse to \(F_{12}\).
In (5) it is \(w=0\).

## 2. The extra zero is a Maxwell curve, not a new branch component

Along \(w=0,z\ne0\) in (5), the roots \(t_1,t_2\) are distinct but
their critical values coincide. Such a locus is usually called a
Maxwell curve; here this term means exactly that equality of values
at distinct critical points. It is not a reflection curve.
Moreover \(dH_{12}\ne0\) there, so it is a regular zero of the
action function.

The smooth-branch coordinate construction required a unit after
dividing \(H\) by the third power of a defining equation for
\(F_{12}\). Equation (7) shows precisely why that step fails:
adjoining a cube root of \(H_{12}\) ramifies along \(A=0\).
It is not an étale root-frame cover of the neighborhood.

Nor does this extra zero complete a compact fiber inside a small
reflection tube. The known identity
\(3F_{12}^2=-\deg C_{F_{12}}\) makes \(F_{12}^2<0\) when it meets a
cusp. If another compact irreducible curve \(E\ne F_{12}\) were
contained in a sufficiently small tube retracting onto \(F_{12}\),
then
\([E]=n[F_{12}]\) in its second homology.
Integration of a Kähler form gives \(n>0\), while
\[
                    E\cdot F_{12}=nF_{12}^2<0,
 \tag{8}
\]
contradicting positivity of intersection of distinct curves.
Consequently the extra zero component in (7) leaves every such
tube. It does not supply a compact whole zero fiber on which the
proper-submersion argument could be repeated.

This does not preclude using \(H_{12}\) with auxiliary relative
boundary conditions. It says that its extra zero cannot be removed
by the finite étale coordinate construction or silently included
as a compact fiber.

## 3. A period obstruction on the full compact reflection cycle

Let \(F_{13}\) be the adjacent compact reflection curve through
the same cusp. In (3) it is
\[
                              F_{13}=\{z=3w\}.
 \tag{9}
\]
Restricting (6) and differentiating gives
\[
                   \beta_{12}|_{F_{13}}
                         =27a w^3\,dw+O(w^4)\,dw.
 \tag{10}
\]
In particular this is a nonzero holomorphic one-form on the
compact smooth curve \(F_{13}\).

**Period obstruction.** The form \(\beta_{12}\) has no
single-valued holomorphic primitive on any neighborhood containing
the whole \(F_{13}\). In particular the primitive (2) cannot extend
to a neighborhood of the full compact ramification cycle.

If such a primitive existed, its restriction to \(F_{13}\) would
be a holomorphic function on a compact curve and hence constant,
contradicting (10). Equivalently the nonzero holomorphic form in
(10) has a nonzero complex period. A finite covering does not
remove this obstruction: its pullback to any compact component
covering \(F_{13}\) remains a nonzero holomorphic form.
Resolution also preserves it on the strict transform.

This proof does not use a self-intersection inequality.
The obstruction is to exactness itself, before extracting roots
or proving properness.

It also excludes a proposed repair by simply increasing the number
of auxiliary variables. Suppose a single-valued holomorphic
generating function on a whole branch neighborhood had its
critical locus identified with the complete spectral cover, up
to one common closed base form. Its critical values pulled back
to \(Z\) would be global holomorphic functions \(H_i\), with
\[
                         d(H_i-H_j)=\omega_i-\omega_j.
 \tag{11}
\]
Equation (10) contradicts (11). The same argument works if a
finite cover of that critical locus is used. It concerns an
ordinary single-valued holomorphic phase, not a phase with
period translations on overlaps, and does not rule out the
desired ordinary sheaf quantization.

## 4. Two action coordinates do give a proper local cusp model

On a small cusp neighborhood all the forms have primitives, and
the pairwise primitives normalized at the cusp obey
\[
                     H_{12}+H_{23}=H_{13}.
 \tag{12}
\]
This is an actual equality of holomorphic functions: the
differentials agree and both sides have value zero at the cusp.
The whole reflection-tube primitives restrict to these same
normalized functions, so (12) is a compatibility of the
canonical tube action functions on the cusp overlaps.

In the standard model, besides (5), one has
\[
                   H_{13}=-(z-3w)^3(z+w)/64.
 \tag{13}
\]
The two homogeneous quartics (5) and (13) have no common zero
on \(\mathbf P^1\): their four linear factors are distinct.
Therefore
\[
                  (H_{12},H_{13}):(Z,p)\longrightarrow
                                      (\mathbf C^2,0)
 \tag{14}
\]
is a finite map germ, with local degree \(16\).
It has proper representatives on sufficiently small
neighborhoods. The same holds for an arbitrary embedded cusp:
its leading terms are the same two quartics times the common
nonzero scalar \(a\), and higher-order terms preserve this
isolated complete intersection and its intersection
multiplicity.

Thus the loss of a single transverse coordinate at the cusp does
have a finite, two-coordinate replacement. It records the actual
critical values and is equivariant under permutation of the three
labels. It is not an étale coordinate chart, and its finite
properness does not make the action coordinates single-valued
around the full compact reflection cycle.

On the universal cover of a neighborhood of that cycle,
integration always gives the vector of action primitives.
Its deck transformations are translations by the actual period
vectors. Equation (10) proves that some of these translations
are nonzero; finite covers cannot eliminate them. Retaining
such affine period transitions is an additional global
comparison problem, not a consequence of the finite map (14).

## 5. The same exactness distinction occurs at commuting crossings

The product example from
[the earlier branch audit](branch_fibration_extension_audit.md)
already shows this. For two ramified trace-free quadratic spectral
curve covers \(S_i\to C_i\), let \(S=S_1\times S_2\).
A difference \(2\lambda_1\) vanishes on a vertical ramification
curve \(\{r_1\}\times S_2\), so it has a normalized primitive in
its tube. On the horizontal compact ramification curve
\(S_1\times\{r_2\}\), its restriction is the nonzero form
\(2\lambda_1\). Hence it cannot have a primitive near the
whole connected union either.

Commuting crossings can nevertheless admit a construction by
separate curve factors, as the normal-crossing reduction
explains. The period obstruction rules out one global
single-valued phase on the entire union; it does not rule out
products or coherent sheaf gluing.

For cusps, the new positive input is (2), (7), (12), and the
proper finite local map (14). Extending the whole smooth-branch
Milnor model across the compact singular branch requires
handling the nonzero affine period transitions proved in
(10), as well as the full relative-cohomology comparisons.
