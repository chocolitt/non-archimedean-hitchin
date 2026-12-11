# Two quartic mixed-character normalization quantizations

5 September 2026.

Both concrete quartic families considered here admit an actual
holomorphic \(\hbar\)-linear quantization of their prescribed
normalization Higgs module. The proof uses explicit solutions of
the first curvature equation and a Cauchy problem to make the
auxiliary connection flat. The divided normal multiplication
matrix need not be cyclic.

These are local complex-coefficient statements. They do not
prescribe microlocal monodromy or give descent along a divisor.

## 1. Matrices and the two families

Let \(z=u^4\), and use \(1,u,u^2,u^3\) as the basis of the
normalization algebra over the \((z,s)\)-bidisk. Multiplication
by \(u\) is
\[
 T=\begin{pmatrix}
 0&0&0&z\\
 1&0&0&0\\
 0&1&0&0\\
 0&0&1&0
 \end{pmatrix},\qquad T^4=zI.
\tag{1}
\]
Write \(E_{ij}\) for the matrix units, using indices
\(0,1,2,3\). Let \(m\ge0\).

The first family is
\[
 \begin{split}
 H&=\frac4{4m+6}u^{4m+6}
                      +\frac4{4m+7}s u^{4m+7},\\
 p&=u^{4m+2}+s u^{4m+3},\qquad
 q=\frac4{4m+7}u^{4m+7}.
 \end{split}
\tag{2}
\]
It will be treated near any \((z,s)=(0,s_0)\) with
\(s_0\ne0\).

The second is
\[
 \begin{split}
 H&=\frac4{4m+7}u^{4m+7}
                      +\frac4{4m+9}s u^{4m+9},\\
 p&=u^{4m+3}+s u^{4m+5},\qquad
 q=\frac4{4m+9}u^{4m+9}.
 \end{split}
\tag{3}
\]
It will be treated near \((0,s_0)\) for arbitrary \(s_0\).
In both cases
\[
                              dH=p\,dz+q\,ds
\tag{4}
\]
after pullback to the normalization.

Let \(A,B\) be the multiplication matrices of \(p,q\).
We will construct holomorphic matrices \(P,Q\) such that
\[
               \nabla_\hbar
                    =\hbar(d+P\,dz+Q\,ds)+A\,dz+B\,ds
\tag{5}
\]
is integrable. Thus its connection matrices are exactly
\(A+\hbar P\) and \(B+\hbar Q\), with the original
normalization module at \(\hbar=0\).

## 2. The affine commutator method

The following observation is the part of
[cyclic_residue_normalization_quantization.md](cyclic_residue_normalization_quantization.md)
that does not require cyclicity.

Suppose
\[
 A=z^mC,\qquad B=z^mJ,\qquad
 F=(B_z-A_s)/z^m
\tag{6}
\]
are holomorphic, and \([A,B]=0\).
Suppose one has a holomorphic affine function \(Q=Q(z,s,P)\)
of an arbitrary unknown matrix \(P\), satisfying identically
\[
                          F+[P,J]+[C,Q]=0.
\tag{7}
\]
Solve
\[
                         P_s=Q_z+[P,Q],
                              \qquad P(z,s_0)=0.
\tag{8}
\]
The derivative \(Q_z\) is the total derivative, including
the dependence on \(P\). Since \(Q\) is affine in
\(P\), this is a holomorphic first-order system solved
for \(P_s\), with right side linear in \(P_z\).
Cauchy–Kovalevskaya supplies a local holomorphic solution;
the precise complex-variable version is
[Gantumur, Theorem 18](https://www.math.mcgill.ca/gantumur/math580f11/downloads/notes2.pdf).

Equation (7) kills the coefficient of \(\hbar\) in
the curvature of (5). Equation (8) kills its coefficient
of \(\hbar^2\). Commutativity of \(A,B\) kills the
constant coefficient. Therefore (5) is integrable for
every \(\hbar\), on one fixed base neighborhood.

No constant-rank assertion for \(\operatorname{ad}_C\)
is required once the explicit affine solution of (7)
has been supplied.

## 3. The residue-two family: an exact first-order solution

For (2), put \(d=4m+7\). Then
\[
          C=T^2+sT^3,\qquad J=\frac4d zT^3,
 \qquad
          F=-\frac3d T^3+\frac4d z\,\partial_z(T^3).
\tag{9}
\]
On \(s\ne0\), define
\[
 \begin{split}
 P_*&=-\frac12(s^3E_{01}+s^2E_{02}+sE_{03}),\\
 Q_*&=\frac1d
      \left(s^{-1}(E_{00}+E_{22})+
                       2E_{10}+2sE_{31}-2zs^2E_{01}\right).
 \end{split}
\tag{10}
\]
Direct multiplication, using (1), gives
\[
                           F+[P_*,J]+[C,Q_*]=0.
\tag{11}
\]
These are holomorphic near every \((0,s_0)\) with
\(s_0\ne0\). The formula is valid for every \(m\);
its only dependence on \(m\) is the denominator \(d\).

Equation (11) alone would give flatness only modulo
\(\hbar^2\). It remains to replace this one solution
by a solution affine in an arbitrary \(P\), so that
the second curvature equation can be imposed.

## 4. Polynomial tangential action completes the residue-two case

The relevant algebra element is \(J=q/z^m\),
not \(q/z^{m+1}\). It is a polynomial in \(C\)
with holomorphic base coefficients on \(s\ne0\).
Explicitly,
\[
 zT^3=f_0(C),\qquad
 f_0(x)=
 \frac{2x^3-s^2zx^2+(s^4z^2-2z)x-5s^2z^2}
                         {s(4+s^4z)}.
\tag{12}
\]
To check this, substitute \(x=u^2+su^3\), \(z=u^4\)
in the numerator: it becomes
\(4su^7+s^5u^{11}=s(4+s^4z)u^7\).
The denominator is a unit near \((0,s_0)\) for
\(s_0\ne0\).

Write
\[
                     J=f(C),\qquad f=(4/d)f_0,
                          \qquad f(x)=\sum_j a_jx^j.
\tag{13}
\]
For an arbitrary matrix \(P\), put
\[
       \mathcal L_f(P)
          =\sum_{j\ge1}a_j
                    \sum_{\ell=0}^{j-1}C^\ell P C^{j-1-\ell}.
\tag{14}
\]
Telescoping yields
\[
                    [C,\mathcal L_f(P)]
                                  =[f(C),P]=-[P,J].
\tag{15}
\]
Set
\[
                  N_0=Q_*-\mathcal L_f(P_*),\qquad
                  Q=N_0+\mathcal L_f(P).
\tag{16}
\]
Equations (11) and (15) give \([C,N_0]=-F\), and
then (16) satisfies (7) for every \(P\).
Section 2 now gives the following conclusion.

**Residue-two proposition.** For every \(m\ge0\), the
normalization module of (2) has an actual holomorphic
\(\hbar\)-linear quantization near every \((0,s_0)\)
with \(s_0\ne0\).

This proof does not settle its behavior at \(s=0\):
the explicit coefficients used here have poles there.
That limitation of this construction is not a claimed
nonexistence theorem.

## 5. Why the stronger cyclic-lattice test fails in that example

It is useful to distinguish the successful argument above
from a stronger condition that is unnecessary.
For (2), no choice of a free rank-four central lattice
can make \(C\) cyclic while also admitting multiplication
by \(q/z^{m+1}=(4/d)u^3\).

Indeed, a cyclic \(C\)-action on a free rank-four
module has centralizer exactly \(R[C]\), where
\(R=\mathcal O_{z,s}\). A commuting action of \(u^3\)
would therefore force
\[
                              u^3\in R[u^2+su^3].
\tag{17}
\]
This is false. In a convergent expression in \(z=u^4\)
and \(c=u^2+su^3\), the only term that can contribute
to orders two and three in \(u\) is the linear
term in \(c\). Its coefficient of \(u^2\) must
vanish to represent \(u^3\), which also removes its
coefficient of \(u^3\). All other nonconstant terms
have order at least four. This proves the failure of (17).

The argument uses \(s\ne0\) to ensure that the generic
field generated by \(z,c\) has degree four, as does
the normalization. It applies to any such cyclic
rank-four lattice, not just to a chosen monomial basis.

Thus the cyclic divided-matrix criterion fails here,
even though the actual normalization module is quantizable.
Formula (12) explains why: \(J=(4/d)u^7\) belongs to
the plane branch ring, which is enough for (15), while
the stronger divisibility requirement in (17) does not.

## 6. The residue-three family

For (3), set \(d=4m+9\). Then
\[
           C=T^3+szT,\qquad J=\frac4d z^2T,\qquad
           F=-\frac1d zT+\frac4d z^2\partial_zT.
\tag{18}
\]
Let \(\mathcal L(V)=TVT\) and
\[
                     N=\frac1d(E_{31}+2zE_{02}-zE_{13}).
\tag{19}
\]
The two identities needed are
\[
 \begin{split}
 [T^3,N]&=-F,\\
 [T^3,-TVT]&=z[T,V]\quad\hbox{for every }V.
 \end{split}
\tag{20}
\]
For the second, expand and use \(T^4=zI\);
the first follows directly from (1).
Consequently
\[
                [C,Q]=[T^3,(I-s\mathcal L)Q],
                  \qquad [P,J]=\frac4d z[T^3,TPT].
\tag{21}
\]
Define
\[
                Q=(I-s\mathcal L)^{-1}
                               \left(N-\frac4d zTPT\right).
\tag{22}
\]
The inverse is holomorphic near \((0,s_0)\) for every
\(s_0\): at \(z=0\), the operator
\(V\mapsto TVT\) is nilpotent. Equations (20)--(22)
give (7) for every \(P\).

**Residue-three proposition.** For every \(m\ge0\), the
normalization module of (3) has an actual holomorphic
\(\hbar\)-linear quantization near every \((0,s_0)\).

Its matrices are obtained by (22), (8), and (5).
No inversion of a singular commutator matrix is used.
Exact rational matrix arithmetic checked (11) and
(20) for \(m=0,1,2\); the displayed identities prove
them for general \(m\).

## 7. What is proved

The two propositions quantize the original normalization
Higgs modules of the stated quartic families, including
their shifted nonimmersed versions. They supply all
orders at once: their connection matrices are linear
in \(\hbar\), rather than a sequence of partial
deformation lifts.

They are not a theorem for arbitrary higher terms in
an arbitrary degree-four primitive. The Cauchy method
needs a holomorphic affine solution of (7), and the
explicit identities providing that solution here have
been checked only for these families.

The construction also leaves global gluing and matching
with a specified smooth microlocal object unresolved.
