# What the direct prequantization quilt does and does not supply

September 2, 2026. This is a Floer-theoretic backup to the constructible
construction. It does not use KPS Proposition 5.12.

The conclusion is that evaluating the existing quilt bimodule on the
disk-free object is not, by itself, an ordinary CE module with the
required coefficient line. There is a precise algebraic distinction,
even if all the quilt moduli spaces with independently chosen almost
complex structures are granted. A naive extension to ordinary wrapped
test objects also loses the desired linking-disc value.

## 1. The two almost complex structures and the seam

Put \(B=T^*M\), \(\ell=\operatorname{Re}\lambda\), and
\[
 V=B\times S^1,\qquad \alpha^\circ=ds+\ell,\qquad
 SV=(\mathbb R_r\times V,d(e^r\alpha^\circ)).
\]
Write \(\omega=d\ell\). The Legendrian is
\(\Lambda=\{(y,-f(y)):y\in Y\}\), where \(df=\ell|_Y\).
Let \(J_\theta\) be the calibrated structure for which \(Y\) has no
nonconstant disks. It is \(\omega\)-tame, with the radial barrier in
[calibrated_rotation_with_radial_barrier.md](calibrated_rotation_with_radial_barrier.md).

The reduction correspondence is
\[
 \Gamma=\{((0,z),\pi z):z\in V\}
       \subset SV^{-}\times B.                                    \tag{1}
\]
There is no linear-algebra requirement that an almost complex structure
on the contact factor induce the chosen one on \(B\): one can use a
compatible cylindrical contact structure and the tame \(J_\theta\) on
the other quilt component.

There is also a useful bubble calculation specific to this product
prequantization. The primitive of the product symplectic form restricts
to
\[
 (-e^r\alpha^\circ+\ell)|_\Gamma=-ds.                               \tag{2}
\]
If a disk in \(SV^{-}\times B\) has boundary on \(\Gamma\), its
\(S^1\)-coordinate extends over the disk. Consequently its boundary has
degree zero, and (2) shows that its symplectic area is zero. Thus
\(\Gamma\) is weakly exact; for a tame folded product structure it has
no nonconstant disk bubbles. Exactness rules out sphere bubbles, and
the chosen \(J_\theta\) rules out ordinary \(Y\)-disk bubbles.

This calculation removes one potential seam obstruction. It does not
remove punctured contact disks or prove all noncompact quilt
compactness and transversality statements. The conclusions below hold
even if those analytic foundations are supplied.

## 2. Evaluation gives a curved-category module

[KPS, Definition 7.2](https://arxiv.org/html/2406.08852v3#S7.SS1)
constructs \(\mathcal B\) over the curved directed category
\(\mathcal O_G\) and the base category \(\mathcal D_G\).
Definition 7.7 subsequently localizes at the minimum morphisms.
The contact pieces have negative-end Reeb asymptotics
(Remark 7.3).

Grant this construction with the independently chosen structures, and
evaluate the base entry on \((Y,k,b=0)\). Denote the result by
\(\mathcal M\). For a contact object \(C\), let \(d_C\) be its
zero-input module operation and let \(\rho_C^1\) denote the operation
with one contact input. The zero-input bimodule equation is, over
\(k=\mathbb F_2\),
\[
 d_C^2
   =\rho_C^1\bigl(\mu_{\mathcal O_G}^{0}(C)\bigr)
     +\text{the action of }\mu_{\mathcal D_G}^{0}(Y).
\]
The second term is zero, so
\[
       d_C^2=\rho_C^1\bigl(\mu_{\mathcal O_G}^{0}(C)\bigr).           \tag{3}
\]
It is not legitimate to delete the remaining term.

There are two distinct assertions:

* \(\mathcal M\) satisfies the curved-module equations;
* a positive element \(b_C\) solves the Maurer--Cartan equation in the
  original contact endomorphism algebra.

The former does not imply the latter. In particular, the word
“non-curved” for a module does not say that its values are ordinary
complexes: KPS Definitions 3.2 and 3.7 use functors into the category of
curved complexes, with (3) as their compatibility equation.

Even when the right side of (3) happens to vanish, the distinction
remains. The following example proves this without any analytic issue.

## 3. A finite module does not provide a CE representation

Consider the complete filtered curved algebra
\[
 A=k[w]/(w^2),\qquad |w|=2,\qquad d_A=0,\qquad
 \mu_A^0=w,\qquad F^1A=kw,\quad F^2A=0.                             \tag{4}
\]
The one-dimensional complex \(M=k\), with \(d_M=0\) and \(w\) acting by
zero, is a strictly unital curved \(A\)-module. Its differential
actually squares to zero and \(H^*(M)=k\).

The reduced bar-dual algebra associated to (4) is the ordinary DGA
\[
                 \mathcal E=k\langle a\rangle,\qquad
                 |a|=-1,\qquad \partial a=1.                     \tag{5}
\]
The degree convention in (5) is cohomological. Any unital DG module
\(N\) over \(\mathcal E\) is contractible: its action of \(a\) satisfies
\[
                d_N\,a+a\,d_N=\operatorname{id}_N.                \tag{6}
\]
It therefore cannot have underlying cohomology \(k\). There is no
augmentation \(\mathcal E\to k\).

This is exactly the distinction relevant to the chord algebra:
an \(A_\infty\) module over the curved, dual chord algebra is not the
same datum as a module over the ordinary CE algebra. A bar or Koszul
dual construction cannot preserve the required nonzero value in this
example.

The example also survives the generic directed-copy structure. Take
objects \(n\geq0\) with self-algebras (4), one forward generator
\(\gamma_{mn}\) for \(m<n\), and
\[
 \gamma_{np}\gamma_{mn}=\gamma_{mp},\qquad
 w_n\gamma_{mn}=\gamma_{mn}w_m=0.
\]
Then
\[
 M(n)=k,\qquad M(\gamma_{mn})=\operatorname{id},\qquad M(w_n)=0
\]
is a nonzero module, finite at every object and invertible on every
minimum morphism. Nevertheless each original object retains curvature
\(w_n\) and has no degree-one bounding cochain.
See [kps_localization_audit.md](kps_localization_audit.md) for the
additional localization calculation. Thus finite values and minimum
invariance do not supply the missing implication either.

For the geometric chord category, the relevant CE identification is
[KPS, Proposition 5.9](https://arxiv.org/html/2406.08852v3#S5.SS2):
it starts with bounding-cochain objects in the unlocalized contact
category. It is not an identification of all modules over the curved
category with ordinary CE modules.

## 4. The displayed quilt values are not linking-disc values

For one embedded component, trivial local coefficients and the initial
\(G=\mathbb Z\) copy, the underlying coefficient module in
Definition 7.2 is
\[
 k[[t]]\otimes
 R\operatorname{Hom}_{C_{-*}(\Omega Y)}(k,k)
       \simeq k[[t]]\otimes C^*(Y;k),                              \tag{7}
\]
before including possible positive-area corrections to its operations.
For other copies there is a phase shift.

Equation (7) is a value on a symplectized Legendrian test object.
It is not a computation on an exact linking disc. Even a finite Morse
model has infinite dimension over \(k\) after the \(k[[t]]\) factor.
Reducing that factor modulo \(t\) does not change the kind of algebra
on which the resulting module is defined.

One should not infer failure merely from the cochain factor in (7):
a further geometric representability or duality theorem might recover
the intended coefficient line. The point is that such a theorem is
additional, and §3 shows it cannot follow from the curved-module
axioms alone.

## 5. Why the naive ordinary wrapped extension also misses the line

There is a geometric check on replacing the cylinders by ordinary
wrapped test objects. In the present cotangent setting, identify
\[
 SV\cong\{p_s>0\}\subset W=T^*(M\times S^1)
\]
by
\[
 (r,q,p,s)\longmapsto(q,e^rp,s,e^r).
\]
The ordinary geometric composition of the transposed correspondence
with \(Y\) is
\[
             K=\Gamma^T\circ Y
               =Y\times S^1\times\{p_s=1\}\subset W.               \tag{8}
\]
It is compact. In product coordinates a tame structure projecting to
\(J_\theta\) makes its disks constant: the base disk is constant and
the \(T^*S^1\) disk bounded by \(p_s=1\) has zero area.

If one defines the usual wrapped module of this compact composition
with its area coefficients, it extends to the category with the stop
removed. Consequently it kills the linking discs in the kernel of
stop removal. Concretely, those discs can be placed in an arbitrarily
distant collar of the relevant stop, away from the compact \(K\);
their wrapped Floer values against \(K\) vanish. Thus this construction
has zero, rather than \(k\), at the required linking discs.

Already for \(B\) a point, (8) is the circle section \(p_s=1\) of
\(T^*S^1\). Its area-weighted wrapped module describes a local system
on the circle. It has no jump at the chosen Legendrian point.
This is the simplest instance of the lost microlocal datum.

Accordingly a successful quilt-to-CE construction must retain and
use the relative end conditions and circle grading. Ordinary
geometric composition with \(\Gamma^T\) is not that construction.

## 6. The exact further input

With contact and base structures chosen independently, the projected
contact component need not be \(J_\theta\)-holomorphic. Gluing its
projection to the other component therefore gives a piecewise
holomorphic quilt, not a disk counted by the disk-free hypothesis.
This is precisely where the projection comparison used by
[KPS, Lemma 7.9](https://arxiv.org/html/2406.08852v3#S7.SS2)
cannot be invoked with the new choices.

Either of the following would be a genuine further theorem:

1. Direct, coherent counts defining a unital representation of the
   ordinary CE DGA, with trivial based-loop coefficient line, and an
   explicit proof that all compactification terms give exactly the CE
   module equation.
2. A geometric representability statement showing that this particular
   evaluated quilt module comes from a bounding cochain on an original
   unlocalized contact object, with the prescribed coefficient line.

The existing evaluation alone proves neither. The seam calculation
in §1 makes the first option analytically more plausible, but does not
supply its counts, its ordinary coefficient descent, or its linking
value. The empty-building argument in
[disc_free_prequantization_zero_augmentation.md](disc_free_prequantization_zero_augmentation.md)
remains a separate route: if its tame-to-ordinary compactness bridge is
proved, its zero augmentation already has the correct coefficient
line, without this representability step.
