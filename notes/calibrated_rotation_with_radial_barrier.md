# Calibrated almost-complex rotation with a radial barrier

September 2, 2026.

The cotangent bundle admits a global family of almost-complex
structures with the phase property needed to exclude disks, and
with a common radial maximum principle at infinity. A global
hyperkähler metric is not needed for this construction.

The structures are tame for the fixed real symplectic form in a
half-circle of angles. They are compatible with the corresponding
rotated symplectic forms; compatibility with the fixed form must
not be substituted for tameness below.

## 1. Conventions and the pointwise linear algebra

Let \(X\) be a compact complex manifold, let
\(M=T^*X\), and write \(I\) for its complex structure,
\(\lambda\) for the holomorphic Liouville form, and
\(\Omega=d\lambda\). Put
\[
 \ell=\operatorname{Re}\lambda,\qquad
 \omega=\operatorname{Re}\Omega.
 \tag{1}
\]
A compatible quaternionic structure here means an almost-complex
structure \(J_0\) satisfying
\[
 J_0I=-IJ_0,
 \qquad g(v,w)=\omega(v,J_0w)
       \text{ is a positive symmetric metric}.
 \tag{2}
\]
Such structures exist on any complex symplectic vector bundle.
The space of choices in a fiber is the contractible space of
compact symplectic reductions, so smooth choices can be made
relative to a prescribed choice outside a compact set.

The metric in (2) is \(I\)-invariant. Indeed \(I\) is
anti-symplectic for \(\omega\), and it anticommutes with
\(J_0\). Consequently
\[
 \Omega(v,J_0v)=g(v,v)\in\mathbf R_{>0}
 \quad(v\ne0).
 \tag{3}
\]
For example, the imaginary part is
\(-\omega(Iv,J_0v)=-g(Iv,v)=0\).

Set
\[
 J_\theta=\cos\theta\,J_0+\sin\theta\,IJ_0.
 \tag{4}
\]
Anticommutation shows that \(J_\theta^2=-1\), and (3) gives
\[
 \Omega(v,J_\theta v)=e^{i\theta}g(v,v),\qquad
 \omega(v,J_\theta v)=\cos\theta\,g(v,v).
 \tag{5}
\]
Thus \(J_\theta\) is \(\omega\)-tame for
\(\cos\theta>0\), and is compatible with
\(\omega_\theta=\operatorname{Re}(e^{-i\theta}\Omega)\).
The metric \(\omega_\theta(\cdot,J_\theta\cdot)\) is
the same \(g\).

## 2. Choosing the structure at infinity

Choose a Hermitian metric on \(X\), and let \(r\) be its
fiber norm on \(T^*X\setminus X\). Let \(Z\) be the real
fiber-dilation vector field and let \(R\) be determined by
\[
 \iota_R\omega=-dr.
 \tag{6}
\]
We have \(Zr=r\), \(\iota_Z\Omega=\lambda\), and
\(IZr=0\), since \(IZ\) generates multiplication of a
cotangent vector by a complex unit. It follows that
\[
 \Omega(Z,R)=r>0,\qquad dr(IR)=0.
 \tag{7}
\]
For the first identity, its real part is
\(\omega(Z,R)=dr(Z)=r\); its imaginary part is
\(-\omega(IZ,R)=-dr(IZ)=0\). The second follows from
\(\Omega(R,IR)=0\).

The real rank-four subbundle
\[
 H=\operatorname{span}_{\mathbf R}\{Z,IZ,R,IR\}
 \tag{8}
\]
is a complex symplectic subbundle. Define
\[
 J_0Z=R,\quad J_0R=-Z,\quad
 J_0IZ=-IR,\quad J_0IR=IZ.
 \tag{9}
\]
These formulas satisfy (2) on \(H\); in the displayed frame
the metric is diagonal with entries \(r\).
Choose a structure satisfying (2) on the complex symplectic
orthogonal complement of \(H\). Make this choice on \(r=1\)
and extend by real fiber dilations. The fields and subbundles
in (6)--(9) are preserved by these dilations, while
\(\Omega\) and \(r\) have the same weight one.

For the resulting structure on the complement of the zero
section,
\[
                         dr\circ J_0=-\ell.
 \tag{10}
\]
On \(H\) this follows directly from (7)--(9). On its
symplectic orthogonal complement both sides vanish. Choose a
global structure satisfying (2) that agrees with this one for
\(r\ge R_0>0\); the relative extension of the compact
symplectic reduction supplies it over the remaining disk bundle.

Use the convention \(d^c_Jr=-dr\circ J\). Since
\(\ell\circ I=-\operatorname{Im}\lambda\), equations
(4) and (10) yield, on \(r\ge R_0\),
\[
\begin{split}
 d^c_{J_\theta}r
  &=\cos\theta\,\operatorname{Re}\lambda
     +\sin\theta\,\operatorname{Im}\lambda
    =\operatorname{Re}(e^{-i\theta}\lambda),\\
 dd^c_{J_\theta}r
  &=\operatorname{Re}(e^{-i\theta}\Omega)
    =\omega_\theta.
\end{split}
 \tag{11}
\]
In particular \(r\) is strictly \(J_\theta\)-plurisubharmonic
there for every \(\theta\). This is an exact identity, not
only an openness argument for small angles.

For a \(J_\theta\)-holomorphic curve \(u\), (11) says that
\(r\circ u\) is subharmonic whenever its image lies in
\(r>R_0\). This is the radial maximum principle.

## 3. Excluding disks without an integrable rotated structure

Let \(Y\subset M\) be a compact embedded holomorphic
Lagrangian. The restriction \(\lambda|_Y\) is closed, and
its complex period group
\[
 \Gamma_Y=
 \left\{\int_\gamma\lambda:\gamma\in H_1(Y,\mathbf Z)\right\}
 \tag{12}
\]
is countable. Choose \(\theta\) with \(\cos\theta>0\)
such that
\[
                   \Gamma_Y\cap e^{i\theta}\mathbf R_{>0}
                         =\varnothing.
 \tag{13}
\]
There are only countably many excluded directions.

If \(u:(D,\partial D)\to(M,Y)\) is a nonconstant
\(J_\theta\)-holomorphic disk, (5) and Stokes' theorem give
\[
 0\ne\int_Du^*\Omega
   =e^{i\theta}\int_D g(u_s,u_s)\,ds\,dt
   =\int_{\partial D}u^*\lambda\in\Gamma_Y,
 \tag{14}
\]
contradicting (13). There are no nonconstant spheres either,
since \(\Omega\) is exact. Integrability of \(J_\theta\)
is not used.

The same phase calculation holds for a projected punctured
disk once its boundary punctures are removable. For a
prequantization Reeb chord returning to a single point of the
embedded \(Y\), both limiting boundary points in the base
are that point; the usual finite-energy removal of such a
boundary puncture is the relevant analytic input.

No rotation of the given circle-valued primitive occurs here.
If \(df=\ell|_Y\), that same \(f\) and the same integral
real periods are retained while the almost-complex structure
varies.

## 4. A common barrier for compactly supported contact perturbations

For definiteness use the contact convention
\[
 V=M\times S^1,\qquad \alpha^\circ=ds+\ell.
 \tag{15}
\]
The Legendrian lift of the phase \(f\) in the preceding
paragraph is \((y,-f(y))\). Reversing the circle coordinate
gives the alternative convention \(ds-\ell\).

The contact distribution of (15) projects isomorphically to
\(TM\). Lift \(J_\theta\) to that distribution and extend
to the symplectization by
\(\widetilde J_\theta\partial_a=R_{\alpha^\circ}=\partial_s\).
The projection
\[
 (\mathbf R_a\times V,\widetilde J_\theta)
                 \longrightarrow(M,J_\theta)
 \tag{16}
\]
is holomorphic. The lifted structure is translation-invariant
and tame for \(d(e^a\alpha^\circ)\) when \(\cos\theta>0\).

Now perturb the contact form and the cylindrical structure
inside a fixed set \(r<R_1\), keeping (15)--(16) outside it.
Every punctured holomorphic disk with boundary on the cylinder
over this compact Legendrian and with asymptotic chords lying
in \(r\le R_1\) satisfies
\[
       r\circ\pi\circ u\le
       \max\{R_0,R_1,\max_Yr\}.
 \tag{17}
\]
On a putative exterior component the projection is
holomorphic, and (11) gives the maximum principle; the
boundary and asymptotic values give the stated bound.
Thus the base direction stays in one fixed compact set for
all such perturbations. Translation and breaking in the
symplectization direction are handled separately by the
usual compactness theory for punctured curves.

Equation (17) supplies the missing base no-escape input in
the finite-action contact-perturbation approach. Applying
that approach still requires the compactness and continuation
theorems for the cylindrical **tame** structures used here.
The radial calculation itself is independent of any
identification between a Morse--Bott algebra and a generic
contact-form algebra.
