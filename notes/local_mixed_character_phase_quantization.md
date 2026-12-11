# A local formal phase quantization with mixed deck characters

5 September 2026.

This note gives a complex-coefficient formal quantization near one
transverse normalization component whose map into the cotangent
bundle is immersed in the indicated direction. The primitive may
contain several characters of the cyclic deck group. “Mixed
characters” here does not mean mixed characteristic of the
coefficient ring.

The construction is local on the base. No descent around an entire
divisor, matching with an existing quantization, or convergence in
the formal parameter is asserted.

## 1. Geometry and statement

Work near the origin of a complex bidisk with coordinates
\((z,s)\). Let the selected normalization be
\[
                    (u,s)\longmapsto(z=u^e,s),
                         \qquad e\ge2.
\tag{1}
\]
Suppose a holomorphic primitive \(H(u,s)\) is given and
\[
                p(u,s)=\frac{H_u(u,s)}{e u^{e-1}}
\tag{2}
\]
extends holomorphically across \(u=0\). Put \(q=H_s\).
Its closed spectral covector is
\[
                              p\,dz+q\,ds,
\tag{3}
\]
whose pullback is \(dH\). Assume
\[
                              p_u(0,0)\ne0.
\tag{4}
\]
After subtracting a centered invariant term, this is the case
where the first nonzero primitive order is \(e+1\).
Arbitrary higher terms, in any deck characters, are permitted.
An additional closed base one-form can always be added as a
scalar to the resulting connection.

**Theorem.** After shrinking the bidisk, there is a free
\(\mathcal O[[\hbar]]\)-module of rank \(e\) with an
integrable formal \(\hbar\)-connection whose central Higgs
module is
\[
  \mathcal O_{z,s}[u]/(u^e-z),\qquad
                \theta=p(u,s)\,dz+q(u,s)\,ds
\tag{5}
\]
acting by multiplication. In particular its central spectral
cycle is exactly the selected degree-\(e\) component.

The module in (5) means the finite analytic algebra, equivalently
the direct image of the normalization's holomorphic structure
sheaf. Condition (4) makes the map
\[
            (u,s)\longmapsto
            \bigl(u^e,s,p(u,s),q(u,s)\bigr)\in T^*\mathbb C^2
\tag{6}
\]
an immersion near the origin. Thus the theorem does not treat an
arbitrary nonimmersed normalization germ.

## 2. The phase and its commuting operators

Introduce an auxiliary variable \(t\) and define
\[
             \Psi(t,z,s)
                 =H(t,s)+(z-t^e)p(t,s).
\tag{7}
\]
Equation (2) gives the exact cancellation
\[
              \Psi_t=(z-t^e)p_t,\qquad
              \Psi_z=p,\qquad
              \Psi_s=q+(z-t^e)p_s.
\tag{8}
\]
Shrink a product neighborhood so that \(p_t\) is nowhere
zero there. Then the critical equation in the auxiliary
variable is exactly \(t^e=z\). There are no further
critical points in this neighborhood.

Consider the operators
\[
 \begin{split}
 D&=\hbar\partial_t+\Psi_t,\\
 \mathcal D_z&=\hbar\partial_z+\Psi_z,\\
 \mathcal D_s&=\hbar\partial_s+\Psi_s.
 \end{split}
\tag{9}
\]
They commute pairwise, since they are the components of
\(\hbar d+d\Psi\). For example
\[
 [\mathcal D_z,D]
       =\hbar(\partial_z\Psi_t-\partial_t\Psi_z)=0.
\tag{10}
\]

The operator \(D\) is linear over functions of \(z,s,\hbar\),
but not over functions of \(t\). Its cokernel will therefore
be a module over the **base** formal-function sheaf. It is
not a module over the full ring of functions in \(z,s,t,\hbar\):
multiplication by \(t\) need not preserve the image of \(D\).

## 3. Holomorphic division on one fixed neighborhood

Choose a product \(B\times\Delta_r\), where \(B\) is a
small bidisk in \((z,s)\) and \(\Delta_r\) is the auxiliary
\(t\)-disk. Require
\[
          |z|<\epsilon<r^e\quad\hbox{on }B,\qquad
          p_t\ne0\quad\hbox{on }B\times\Delta_r.
\tag{11}
\]
All roots of \(t^e-z\) lie inside \(\Delta_r\). Write
\[
       A=\mathcal O(B),\qquad R=\mathcal O(B\times\Delta_r),
                   \qquad f=(z-t^e)p_t.
\tag{12}
\]
Holomorphic division gives an \(A\)-linear direct sum
\[
                    R=A[t]_{<e}\oplus fR.
\tag{13}
\]
Here \(A[t]_{<e}\) denotes polynomials of degree less than
\(e\) in \(t\), not an algebra under multiplication.

For clarity, (13) holds on this fixed product; successive
divisions need not shrink the domain. Choose
\(\epsilon^{1/e}<\rho<r\). The remainder on dividing
\(F\in R\) by \(t^e-z\) is
\[
 \operatorname{rem}(F)
   =\sum_{j=0}^{e-1} t^j\,\frac{1}{2\pi i}
        \int_{|\tau|=\rho}
          \frac{F(\tau,z,s)\tau^{e-1-j}}{\tau^e-z}\,d\tau.
\tag{14}
\]
Its coefficients are holomorphic on \(B\). The difference
\(F-\operatorname{rem}(F)\) is divisible by \(t^e-z\),
and the quotient extends holomorphically over its roots and
throughout \(B\times\Delta_r\). Dividing that quotient
by the nowhere-zero unit \(-p_t\) gives division by \(f\).
Both the division and the remainder commute with restriction
in the base.

This fixed-neighborhood observation avoids a formal-stalk
pitfall: a power series whose coefficients are arbitrary
holomorphic germs need not have all coefficients defined
on one common neighborhood. Here the constructions apply
coefficientwise to sections already defined on the same
product, and all resulting coefficients stay on that product.

## 4. The complete free cokernel

On formal series with coefficients in \(R\), set
\[
                   M=R[[\hbar]]/D R[[\hbar]].
\tag{15}
\]
There is a unique decomposition
\[
        F=DQ+\sum_{j=0}^{e-1} a_j(\hbar)t^j,
             \qquad Q\in R[[\hbar]],\quad
                    a_j(\hbar)\in A[[\hbar]].
\tag{16}
\]

Indeed, write \(F=\sum_{n\ge0}\hbar^nF_n\) and set
\(Q_{-1}=0\). At order \(n\), apply (13) to obtain
the unique \(Q_n\in R\) and \(b_n\in A[t]_{<e}\)
satisfying
\[
                      F_n-\partial_t Q_{n-1}
                                     =fQ_n+b_n.
\tag{17}
\]
Then \(Q=\sum\hbar^nQ_n\) and \(\sum\hbar^nb_n\)
give (16). Every derivative and quotient in (17) is
holomorphic on the same product. Uniqueness follows at
the first nonzero \(\hbar\)-coefficient from the direct
sum (13).

Consequently
\[
                         M\cong A[[\hbar]]^{\,e}
\tag{18}
\]
with basis represented by \(1,t,\ldots,t^{e-1}\).
This is an isomorphism for the \(\hbar\)-adic topologies.
In particular the image of \(D\) is closed, and the
ordinary cokernel in (15) is already complete and separated.
It is \(\hbar\)-torsion-free and flat over \(A[[\hbar]]\).
No completion of a nonclosed image or supplementary quotient
has been silently inserted.

To phrase this as a sheaf statement, on each sufficiently
small open \(B'\subset B\) use the ring
\(\mathcal O(B'\times\Delta_r)[[\hbar]]\).
The same division operators and normal forms commute with
restriction. Their cokernels therefore give a free
\(\mathcal O_B[[\hbar]]\)-module of rank \(e\).
Equivalently, take the cokernel of (9) on the relative
direct-image sheaf of formal functions in the auxiliary
disk, considered as a sheaf of base modules.

## 5. Descent of the connection and its central symbol

Equation (10) and its \(s\)-analogue imply that
\(\mathcal D_z,\mathcal D_s\) preserve \(D R[[\hbar]]\).
They descend to operators on \(M\), with
\[
              \nabla_z(a m)=\hbar(\partial_z a)m+a\nabla_zm,
 \qquad
              \nabla_s(a m)=\hbar(\partial_s a)m+a\nabla_sm.
\tag{19}
\]
Their commutator is zero, so they define an integrable
formal \(\hbar\)-connection.

Modulo \(\hbar\), (15) becomes
\[
                    M/\hbar M=R/(f)
                               \cong R/(t^e-z).
\tag{20}
\]
The two connection operators reduce to multiplication
by \(\Psi_z=p\) and \(\Psi_s\), respectively. On
the critical locus, (8) gives \(\Psi_s=q\). This
identifies the central Higgs module with (5), including
its coherent module, rather than only its characteristic
polynomial.

The matrices of (19) in the basis (18) are formal power
series in \(\hbar\) with holomorphic base coefficients.
Nothing here asserts that these series converge for
\(\hbar\ne0\). In particular one must not replace
(15) by a cokernel for a fixed nonzero numerical
\(\hbar\): solving the corresponding analytic ordinary
differential equation is a different operation.

## 6. A cubic example with two deck characters

Take \(e=3\) and
\[
             H(t,s)=\frac34t^4+\frac35s t^5.
\tag{21}
\]
The two summands have different characters under
\(t\mapsto\zeta_3t\). Here
\[
       p=t+s t^2,\qquad q=\frac35t^5,\qquad p_t=1+2st,
\tag{22}
\]
so the immersion and unit hypotheses hold near the origin.
The phase is the explicit polynomial
\[
              \Psi=zt+szt^2-\frac14t^4-\frac25s t^5,
\tag{23}
\]
and indeed
\[
                 \Psi_t=(z-t^3)(1+2st),\qquad
                 \Psi_z=t+st^2,\qquad
                 \Psi_s=zt^2-\frac25t^5.
\tag{24}
\]
The quotient (15) is a free formal rank-three module.
At \(\hbar=0\), let
\[
               T=\begin{pmatrix}
                      0&0&z\\
                      1&0&0\\
                      0&1&0
                  \end{pmatrix},
\tag{25}
\]
the multiplication-by-\(t\) matrix in the basis \(1,t,t^2\).
Then its central Higgs field is
\[
                 \theta=(T+sT^2)\,dz
                                +\frac35zT^2\,ds.
\tag{26}
\]
Its eigenforms are exactly the three branches of
\[
               (u+s u^2)\,dz+\frac35u^5\,ds,\qquad u^3=z.
\tag{27}
\]
The full formal connection supplied by (17)--(19) quantizes
this mixed-character spectral component.

## 7. Limits

This proves a local formal quantization theorem for the
immersed-normalization condition \(p_u\ne0\), with no
single-character restriction on the primitive. It does
not extend the constant-cocycle argument of the generic
divisor note: the auxiliary phase and the division choices
have not been glued around a divisor.

It also does not cover \(p_u(0)=0\). In that situation
the particular phase (7) has critical equation
\((z-t^e)p_t=0\), which can introduce an additional
critical component. Its cokernel therefore cannot be
declared to have the prescribed degree or support by
the argument above.
