# The exact formal meridian of a quantized cyclic component

5 September 2026.

The local CK quantizations have trivial microlocal meridian in the
normalization-extending half-form convention. This assertion holds
to every order in the formal parameter, independently of the CK
initial datum and the chosen right inverse to the commutator map.
The raw sheet meridian is exactly \((-1)^{e-1}\).

The reason is stronger than a leading transport calculation: on a
single cyclic spectral component, the determinant connection fixes
the entire formal meridian. The argument below applies to any
holomorphic formal connection with this spectral property, not just
to the CK construction.

## 1. Hypotheses and the meaning of the meridian

Let \(B=\Delta_z\times\Delta_s\), and consider an integrable
formal \(\hbar\)-connection on a free rank-\(e\) module,
\[
 \nabla_\hbar
     =\hbar d+\theta+\sum_{n\ge1}\hbar^n\Omega_n,
 \qquad
 \theta=A\,dz+B\,ds.
\tag{1}
\]
All matrix coefficients are holomorphic on the base. In the CK
application only \(\Omega_1\) is present. Suppose the generic
spectral module has multiplicity one on a single component whose
normalization is
\[
                     \pi(u,s)=(u^e,s),\qquad e\ge2.
\tag{2}
\]
Assume its eigenform is \(dH\), with \(H(u,s)\) holomorphic,
and that the normal eigenvalues are distinct off \(u=0\).
After shrinking, these are the hypotheses of both constructions in
[the CK note](cyclic_residue_normalization_quantization.md).

The generic rank-one spectral module identifies its underlying
generic base vector space with the degree-\(e\) normalization
field. Choose such an identification and write its base basis as
meromorphic functions \(b_0(u,s),\ldots,b_{e-1}(u,s)\).
Assume the functions are holomorphic off \(u=0\), with at most
meromorphic poles there. The normalization lattice has
\(b_j=u^j\); the cubic cusp order has \((b_0,b_1,b_2)=(1,u^2,u^4)\).

On the punctured normalization, formal diagonalization of (1)
gives scalar connections
\[
                  \hbar d+dH_i+\hbar\gamma_i(\hbar),
 \qquad
                  \gamma_i(\hbar)=\sum_{n\ge0}
                                         \hbar^n\gamma_{i,n}.
\tag{3}
\]
The coefficients are closed meromorphic one-forms, holomorphic off
the divisor. They describe the transport after removing the
exponential phase \(\exp(-H_i/\hbar)\). The raw formal sheet
meridian is
\[
       \mu_i(\hbar)=\exp\left(-\oint_{|u|=\varepsilon}
                                                   \gamma_i(\hbar)\right).
\tag{4}
\]
Here the loop makes one full turn on the normalization, hence
\(e\) turns on the base. Formula (4) is an element of
\(\mathbf C[[\hbar]]^\times\): exponentiate its constant term
in the ordinary sense and its positive-order terms formally.

This is formal microlocal transport. It is not analytic continuation
of a Borel-summed WKB solution across Stokes rays at a fixed nonzero
value of \(\hbar\).

## 2. A deck-equivariant diagonalization

Fix \(\zeta=\exp(2\pi i/e)\), and write
\(\delta(u,s)=(\zeta u,s)\). Let \(M\) be the evaluation matrix
\[
                       M_{ij}(u,s)=b_j(\zeta^i u,s),
                                  \qquad 0\le i,j<e.
\tag{5}
\]
It is invertible meromorphically because the \(b_j\) are a basis
of the separable normalization field over the base field. Put
\(g_0=M^{-1}\). Its columns are the eigenvectors expressed in
the original base frame. They simultaneously diagonalize \(A,B\).
If \(\Pi\) denotes the permutation matrix shifting the rows in
(5), then
\[
                   \delta^*M=\Pi M,\qquad
                   \delta^*g_0=g_0\Pi^{-1}.
\tag{6}
\]

Starting with \(g_0\), diagonalize the \(z\)-operator formally
by transformations \(I+\hbar^nS_n\), with zero diagonal in
\(S_n\). At stage \(n\), the off-diagonal equation divides
each known matrix entry by a difference of normal eigenvalues.
The derivative of \(\hbar^nS_n\) contributes only at the next
order because the differential part is \(\hbar\partial_z\).
Thus the recursion is algebraic at each stage and all coefficients
are meromorphic along \(u=0\). The zero-diagonal rule is invariant
under permutation of the sheets. Consequently the resulting formal
gauge
\[
                   g=g_0G,\qquad G=I+O(\hbar),
                   \qquad\delta^*g=g\Pi^{-1}
\tag{7}
\]
is deck-equivariant.

Flatness makes the transformed \(s\)-operator diagonal as well.
Indeed, if its first off-diagonal term occurred at order
\(\hbar^n\), the curvature at that order would contain its
commutator with the distinct diagonal normal eigenvalues. All
derivative terms involving it have higher order. It must therefore
vanish. Induction proves the assertion. The diagonal scalar
curvatures now give \(d\gamma_{i,n}=0\).

This construction proves (3), including the equivariance
\[
                         \gamma_i=\delta^{i*}\gamma_0
\tag{8}
\]
after choosing a consistent indexing. In particular, every sheet
has the same coefficientwise residue at \(u=0\).

## 3. The determinant fixes all residues

Under the change of frame \(v=g\widetilde v\), the connection
matrix changes by conjugation and addition of
\(\hbar g^{-1}dg\). Taking its trace and subtracting the
leading eigenforms gives
\[
 \sum_{i=0}^{e-1}\gamma_i(\hbar)
     =\sum_{n\ge1}\hbar^{n-1}\pi^*\operatorname{tr}(\Omega_n)
                                                   +d\log\det g.
\tag{9}
\]
The first sum has zero transverse residue, because all the
\(\Omega_n\) are holomorphic on the base.

Write
\[
                       \nu=\operatorname{ord}_{u=0}\det g_0.
\]
Since \(g=g_0G\) with \(G=I+O(\hbar)\),
\[
                d\log\det g=d\log\det g_0+d\log\det G.
\tag{10}
\]
The first differential has residue \(\nu\). The formal logarithm
\(\log\det G\) is defined coefficientwise and each of its
coefficients is a meromorphic function. Its differential therefore
has residue zero at every positive power of \(\hbar\). Combining
(8)--(10) gives the exact identity
\[
          \operatorname{Res}_{u=0}\gamma_i(\hbar)=\frac{\nu}{e}.
\tag{11}
\]
In particular,
\[
           \operatorname{Res}\gamma_{i,n}=0\qquad(n\ge1).
\tag{12}
\]
Higher transport terms need not vanish as differentials. Equation
(12) says that none of them contributes to the meridian.

Taking determinants in (6) gives
\[
             \delta^*\det g_0=(-1)^{e-1}\det g_0.
\tag{13}
\]
Writing \(\det g_0=u^{\nu} a(u,s)\) with \(a(0,s)\ne0\),
and comparing leading terms in (13), proves
\(\zeta^{\nu}=(-1)^{e-1}\). Equations (4) and (11) now give
\[
                  \boxed{\ \mu_i(\hbar)
                            =\exp(-2\pi i\nu/e)=(-1)^{e-1}\ }.
\tag{14}
\]
This is an identity of formal units. In particular, there is no
additional factor in \(1+\hbar\mathbf C[[\hbar]]\).

## 4. The two CK lattices and the half-form convention

For the normalization basis \(1,u,\ldots,u^{e-1}\), the
evaluation determinant in (5) is a nonzero constant times
\(u^{e(e-1)/2}\). Thus
\[
                     \nu=-\frac{e(e-1)}2,\qquad
                     \operatorname{Res}\gamma_i=-\frac{e-1}2.
\tag{15}
\]
This applies to \(p=u^{em+1}a(u,s)\), including arbitrary
higher terms in the unit \(a\). Its eigenframe depends on the
normalization algebra, not on the leading exponent of \(p\).

For the cubic cusp order with basis \((1,u^2,u^4)\), the
evaluation determinant is a nonzero constant times \(u^6\).
Consequently
\[
                              \nu=-6,\qquad
                              \operatorname{Res}\gamma_i=-2.
\tag{16}
\]
Its raw meridian is \(1\). Passing between different meromorphic
generators of the generic rank-one spectral module, or different
base lattices, can change the numerical residue by an integer.
The exact meridian (14) is unchanged.

Let \(\rho_i\) be the coefficient in the relative half-form
convention extending over the smooth normalization. The explicit
Jacobian comparison in
[the half-form sign note](puiseux_normalization_half_form_monodromy_sign.md)
is
\[
                       \rho_i=(-1)^{e-1}\mu_i.
\tag{17}
\]
Therefore both CK constructions have
\[
                              \boxed{\ \rho_i(\hbar)=1\ }.
\tag{18}
\]
This convention still makes sense when the map from the
normalization into the cotangent bundle is not immersive: the
comparison is made on its punctured smooth component with the
half-form object extending on the abstract normalization disk.
It does not claim that the quantized module is simple at the
singular cotangent image.

For the pure examples \(p=u^k,q=0\), one may take \(P=Q=0\)
in the CK construction. Formula (15) applies when \(k=em+1\)
and (16) applies to the cubic residue-two lattice. Even in these
examples, derivative corrections in the formal diagonalization
can produce nonzero higher transport forms. Their residues are
zero by (12), so the full answer is (18).

## 5. Dependence on choices and the limit of the conclusion

Changing the CK right inverse or its holomorphic initial datum can
change the individual forms \(\gamma_{i,n}\), but none of the
arguments in Section 3 changes. The normalized formal meridian
remains exactly \(1\). Since the punctured normalization bidisk
has fundamental group \(\mathbf Z\), this determines the
isomorphism class of its rank-one formal microlocal coefficient.
Two such coefficients are isomorphic there; a choice of
identification at one point makes the local-system isomorphism
unique. This does not choose a canonical comparison of their
integral lattices across the divisor.

The single-cycle hypothesis is essential. With several spectral
components, the determinant controls the product of their
meridians, while individual meridians can have positive-order
formal corrections. For example the one-variable family
\[
 \hbar d+
 \begin{pmatrix}z&0\\0&-z\end{pmatrix}dz
     +\hbar\begin{pmatrix}0&a\\b&0\end{pmatrix}dz
\tag{19}
\]
is holomorphic and becomes a flat bidisk family by taking no
\(s\)-dependence. Its two spectral branches are unramified.
Formal diagonalization starts with scalar matrices
\[
          z+\hbar^2\frac{ab}{2z}+O(\hbar^3),\qquad
         -z-\hbar^2\frac{ab}{2z}+O(\hbar^3).
\tag{20}
\]
Thus their transport forms have residues
\(\pm\hbar ab/2+O(\hbar^2)\). If \(ab\ne0\), the
individual formal meridians are nonconstant formal units, although
their product is \(1\). Holomorphic central symbols and their
leading half-form signs alone do not rule out such corrections.

Finally, (18) is a local transverse statement. It neither fixes
monodromy along loops in an entire divisor, nor provides the
transition maps or higher compatibility needed to glue local
models globally. It also makes no assertion about Stokes matrices
or summation of the formal diagonalization at nonzero
\(\hbar\). These are distinct from the formal microlocal
meridian calculated here.
