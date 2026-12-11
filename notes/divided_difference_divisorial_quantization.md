# Divided differences and local normalization-module quantization

6 September 2026.

This note gives a local sufficient condition for quantizing a
closed spectral one-form on a cyclic normalization of a complex
surface germ. It constructs an actual holomorphic family of
integrable \(\hbar\)-connections, linear in \(\hbar\), whose
central Higgs module is the prescribed normalization module.
The divided normal multiplication matrix need not be cyclic
at the ramification divisor.

The condition is membership in a specified intermediate
spectral algebra. A relative conductor calculation makes it
automatic for every coprime pair
\[
  1\le r<e,\qquad (e-2)(r-2)\le3.
\]
Besides leading residue one, this includes residue two in
every odd degree, and the pairs \((e,r)=(4,3),(5,3)\).
No restriction is imposed on the higher terms of the primitive.

This is a local complex-analytic result. It does not prescribe
a smooth microlocal local system or provide compatible
quantizations around an entire divisor.

## 1. The geometric criterion

Put
\[
 R=\mathbb C\{z,s\},\qquad
 \mathscr B=\mathbb C\{u,s\},\qquad z=u^e,\qquad e\ge2.
\tag{1}
\]
Here braces denote convergent power series at the origin.
The normalization algebra \(\mathscr B\) is free of rank
\(e\) over \(R\), with basis
\[
                           1,u,\ldots,u^{e-1}.
\tag{2}
\]
Suppose the spectral one-form on this normalization is
\[
                      p(u,s)\,dz+q(u,s)\,ds=dH,
                         \qquad H(0,s)=0.
\tag{3}
\]
Thus \(H_u=e u^{e-1}p\) and \(H_s=q\).
Assume
\[
 p=u^{em+r}a(u,s),\qquad
 m\ge0,\quad 1\le r<e,\quad \gcd(e,r)=1,\quad a(0,0)\ne0.
\tag{4}
\]
After shrinking, \(a\) is a unit. Define
\[
       c=\frac p{z^m}=u^r a,\qquad
       \mathscr A=R[c]\subset\mathscr B,\qquad
       j=\frac q{z^m}.
\tag{5}
\]
All these expressions are holomorphic. More precisely,
integration in \(u\), with the normalization in (3), gives
\[
 \begin{split}
 H,q&\in u^{em+e+r}\mathscr B,\\
 d_0:=q/z^{m+1}&\in u^r\mathscr B,\qquad
 j=zd_0\in u^{e+r}\mathscr B.
 \end{split}
\tag{6}
\]

Let \(A,B\) be the multiplication matrices of \(p,q\) on
(2), respectively.

**Theorem.** If
\[
                              j\in\mathscr A,
\tag{7}
\]
then there are holomorphic matrices \(P(z,s),Q(z,s)\) on
a sufficiently small base bidisk such that
\[
 \nabla_\hbar
       =\hbar\bigl(d+P\,dz+Q\,ds\bigr)+A\,dz+B\,ds
\tag{8}
\]
is integrable for every \(\hbar\). Its central Higgs module
is exactly the normalization module
\[
                         (\mathscr B,\ p\,dz+q\,ds).
\tag{9}
\]
The same bidisk works for all values of \(\hbar\), since
the four matrices in (8) are independent of \(\hbar\).
In particular the construction also defines a coherent
formal \(\hbar\)-connection, but does not require passage
from a merely formal series to a convergent one.

The condition involves \(j=q/z^m\), not the more strongly
divided element \(d_0=q/z^{m+1}\). The proof does not require
\(d_0\in\mathscr A\).

One may add a closed base one-form times the identity to
the central Higgs field. Thus an invariant closed mean can
be subtracted before applying the criterion and restored
afterward.

## 2. Closedness as a matrix identity

Write \(T\) for multiplication by \(u\), so \(T^e=zI\).
Write \(C,D,J\) for multiplication by \(c,d_0,j\),
respectively. Then
\[
             A=z^mC,\qquad B=z^{m+1}D=z^mJ,
                        \qquad J=zD.
\tag{10}
\]
All these multiplication matrices commute. Our commutator
convention is \([U,V]=UV-VU\).

On the locus \(z\ne0\), differentiation in \(z\) on the
normalization is represented in the basis (2) by
\[
 \partial_z+\frac{\Gamma}{z},
      \qquad
 \Gamma=\operatorname{diag}\left(0,\frac1e,\ldots,
                                         \frac{e-1}{e}\right).
\tag{11}
\]
Indeed \(\partial_z(u^i)=i u^i/(ez)\).
For any multiplication matrix, its commutator with (11)
is multiplication by the derivative of its defining
function. The equality \(q_z=p_s\), interpreted on the
normalization away from \(z=0\), therefore says
\[
                  A_s=B_z+[\Gamma/z,B].
\tag{12}
\]
Consequently
\[
             F:=\frac{B_z-A_s}{z^m}=-[\Gamma,D]
\tag{13}
\]
is holomorphic. Although (11) is meromorphic, both sides
of (13) are holomorphic and the identity extends over
\(z=0\).

## 3. The divided-difference operator

The conjugates \(c(\zeta u,s)\), for \(\zeta^e=1\),
are pairwise distinct, because their leading coefficients
are \(\zeta^r a(0,s)\) and \(\gcd(e,r)=1\).
Thus \(c\) generates the degree-\(e\) field extension
\(\operatorname{Frac}(\mathscr B)/\operatorname{Frac}(R)\).
Its characteristic polynomial is monic of degree \(e\),
with coefficients in \(R\), and
\(\mathscr A\) is free over \(R\) with basis
\(1,c,\ldots,c^{e-1}\).

Under (7), write uniquely
\[
                   j=f(c),\qquad
           f(x)=\sum_{j'=0}^{e-1} f_{j'}(z,s)x^{j'}.
\tag{14}
\]
We use \(j'\) here as a summation index to distinguish it
from the algebra element \(j\) in (5).
For an arbitrary matrix \(V\), define the holomorphic
linear operator
\[
 \mathcal L_f(V)
    =\sum_{j'=1}^{e-1}f_{j'}
            \sum_{\ell=0}^{j'-1}C^\ell V C^{j'-1-\ell}.
\tag{15}
\]
Telescoping gives
\[
               [C,\mathcal L_f(V)]
                      =[f(C),V]=[J,V].
\tag{16}
\]
No diagonalization or division by eigenvalue differences
is involved in this identity.

For \(V=\Gamma\), equations (13) and (16) give
\[
            [C,\mathcal L_f(\Gamma)]
                  =[J,\Gamma]=-z[\Gamma,D]=zF.
\tag{17}
\]
The point is that the apparent division by \(z\) in
(17) can be made before solving any differential equation.

**Divisibility lemma.**
\[
                        \mathcal L_f(\Gamma)\in
                                     z\,\operatorname{Mat}_e(R).
\tag{18}
\]

**Proof.** Work over the coefficient domain
\(\mathbb C\{s\}\). For a nonzero coefficient \(f_{j'}\),
the \(u\)-order of the summand
\(f_{j'}(u^e,s)c^{j'}\) is
\[
                  e\,\operatorname{ord}_z(f_{j'})+rj'.
\tag{19}
\]
For \(0\le j'<e\), these orders are distinct modulo
\(e\). Hence the least order among the nonzero summands
in (14) cannot cancel. Since \(j\in u^{e+r}\mathscr B\)
by (6), every nonzero summand in (14) has order at least
\(e+r\).

Put \(\delta=\lceil e/r\rceil\). Because
\(r\delta<e+r\), this implies
\[
            f_{j'}(0,s)=0
           \quad\text{whenever }0\le j'<e
                                  \text{ and }j'\le\delta.
\tag{20}
\]
This is an identity of germs in \(s\), rather than a
statement only at a generic parameter value.

Modulo \(z\), the normalization module is
\(\mathbb C\{s\}[u]/(u^e)\). The matrix \(C_0\)
raises its \(u\)-adic filtration by at least \(r\);
\(\Gamma\) preserves that filtration. A term in (15)
with \(j'\ge\delta+1\) contains \(j'-1\) copies of
\(C_0\), so raises filtration by at least
\(r\delta\ge e\). It is therefore zero.
The remaining terms have zero coefficients by (20).
This proves (18). \(\square\)

## 4. Solving both curvature equations

Define
\[
                    N_0=-\frac{\mathcal L_f(\Gamma)}z.
\tag{21}
\]
This is holomorphic by (18), and (17) says
\[
                             [C,N_0]=-F.
\tag{22}
\]
For an arbitrary unknown matrix \(P\), set
\[
                         Q=N_0+\mathcal L_f(P).
\tag{23}
\]
Then (16) gives identically
\[
                   F+[P,J]+[C,Q]=0.
\tag{24}
\]
Multiplication by \(z^m\) turns this into
\[
                     B_z-A_s+[P,B]+[A,Q]=0.
\tag{25}
\]

It remains to make the auxiliary connection
\(d+P\,dz+Q\,ds\) flat. Solve the initial-value problem
\[
                     P_s=Q_z+[P,Q],\qquad P(z,0)=0,
\tag{26}
\]
where \(Q\) is the affine expression (23). Here \(Q_z\)
is the total derivative, including its dependence on
\(P\). Explicitly its derivative-dependent part is
\(\mathcal L_f(P_z)\); all other terms are holomorphic
in \(z,s,P\).
Thus (26) is a holomorphic first-order system solved
for \(P_s\), with right side holomorphic in
\(z,s,P,P_z\). Cauchy–Kovalevskaya gives a local
holomorphic solution. A precise version over the
complex numbers is
[Gantumur, Theorem 18](https://www.math.mcgill.ca/gantumur/math580f11/downloads/notes2.pdf).

For completeness, the \(dz\wedge ds\) coefficient of
the curvature of (8) is
\[
 [A,B]
 +\hbar\bigl(B_z-A_s+[P,B]+[A,Q]\bigr)
 +\hbar^2\bigl(Q_z-P_s+[P,Q]\bigr).
\tag{27}
\]
Its three coefficients vanish by commutativity, (25),
and (26), respectively. This proves the theorem.

The use of a surface is explicit: after (25) has been
solved uniformly for arbitrary \(P\), there is one
remaining flatness equation, to which the noncharacteristic
Cauchy problem (26) applies.

## 5. A relative conductor calculation

The membership hypothesis (7) admits a useful uniform
sufficient condition. It is important to calculate the
conductor over \(R=\mathbb C\{z,s\}\), so the conclusion
also controls the dependence on \(s\).

**Conductor lemma.**
\[
              (\mathscr A:\mathscr B)
                 :=\{b\in\mathscr B:b\mathscr B\subset\mathscr A\}
                    =u^{(e-1)(r-1)}\mathscr B.
\tag{28}
\]

**Proof.** Let
\[
 F_c(x)=\prod_{\zeta^e=1}\bigl(x-c(\zeta u,s)\bigr)
                                      \in R[x].
\tag{29}
\]
This is the monic characteristic and minimal polynomial
of \(c\). Its derivative at \(c\) is
\[
       F_c'(c)
          =\prod_{\substack{\zeta^e=1\\\zeta\ne1}}
                            \bigl(c(u,s)-c(\zeta u,s)\bigr)
          =u^{r(e-1)}\cdot\text{a unit in }\mathscr B.
\tag{30}
\]
The last assertion uses
\((1-\zeta^r)a(0,s)\ne0\).

Use the field trace to define the \(R\)-dual lattices
\[
 \mathscr A^\vee
      =\{v:\operatorname{Tr}(v\mathscr A)\subset R\},
 \qquad
 \mathscr B^\vee
      =\{v:\operatorname{Tr}(v\mathscr B)\subset R\}.
\]
The monogenic trace-dual formulas are
\[
        \mathscr A^\vee=\frac1{F_c'(c)}\mathscr A,
        \qquad
        \mathscr B^\vee=\frac1{e u^{e-1}}\mathscr B.
\tag{31}
\]
These formulas hold over \(R\), without specializing \(s\).
One elementary verification uses Lagrange interpolation:
the trace of \(c^i/F_c'(c)\) is zero for
\(0\le i<e-1\), and is one for \(i=e-1\).
In the power bases, the pairing matrix between
\(\mathscr A\) and \(F_c'(c)^{-1}\mathscr A\)
therefore has zero entries before the antidiagonal,
ones on that antidiagonal, and determinant a unit.
Higher powers are reduced by the monic relation.
This proves the first formula; applying it to
\(u^e-z\) proves the second.

Since \(\mathscr A,\mathscr B\) are free over \(R\),
trace biduality gives
\[
 \begin{split}
 b\mathscr B\subset\mathscr A
 &\iff b\mathscr A^\vee\subset\mathscr B^\vee\\
 &\iff \frac b{F_c'(c)}\in\mathscr B^\vee.
 \end{split}
\tag{32}
\]
The second equivalence uses \(1\in\mathscr A\) and
the fact that \(\mathscr B^\vee\) is a
\(\mathscr B\)-module. Thus
\[
        (\mathscr A:\mathscr B)
            =\frac{F_c'(c)}{e u^{e-1}}\mathscr B.
\tag{33}
\]
Together with (30), this is (28). \(\square\)

By (6), \(j\) has \(u\)-order at least \(e+r\).
Consequently (28) implies (7) whenever
\[
            (e-1)(r-1)\le e+r
                  \quad\Longleftrightarrow\quad
                         (e-2)(r-2)\le3.
\tag{34}
\]

**Corollary.** Under (1)–(4), inequality (34) implies
the existence of the normalization-module quantization
(8), for arbitrary higher holomorphic terms in \(a\).

The coprime pairs satisfying this inequality are:

- \(r=1\), for every \(e\ge2\);
- \(r=2\), for every odd \(e\ge3\);
- \((e,r)=(4,3)\) and \((5,3)\).

The theorem is stronger than this list: outside (34),
it still applies whenever the specific element \(j\)
belongs to \(R[c]\).

## 6. Examples and comparison with earlier constructions

For \((e,r)=(5,3)\), take any \(m\ge0\) and
\[
 \begin{split}
 p&=u^{5m+3}+s u^{5m+4},\\
 H&=\frac5{5m+8}u^{5m+8}
                       +\frac5{5m+9}s u^{5m+9},\\
 q&=\frac5{5m+9}u^{5m+9}.
 \end{split}
\tag{35}
\]
Here \(c=u^3+s u^4\),
\(j=5u^9/(5m+9)\), and the relative conductor is
\(u^8\mathscr B\). Hence \(j\in R[c]\), and the
theorem quantizes the exact normalization module.
The same conclusion holds for arbitrary higher terms
with the same leading order \(5m+3\).

For \(e=3,r=2\), the new result also retains the
normalization module. This strengthens the intermediate
cusp-order construction in Section 7 of
[cyclic_residue_normalization_quantization.md](cyclic_residue_normalization_quantization.md),
which already produced the same spectral cycle but used
a different central lattice.

The quartic residue-two family
\[
                  e=4,\qquad c=u^2+s u^3
\]
has \(\gcd(e,r)\ne1\), so the valuation argument in
Section 3 does not apply. The explicit construction on
\(s\ne0\) in
[quartic_mixed_character_normalization_quantization.md](quartic_mixed_character_normalization_quantization.md)
nevertheless quantizes that normalization module. Its
separate proof is not subsumed by the present criterion.

## 7. Scope

The theorem gives a local holomorphic quantization on
one normalization component over a base surface bidisk.
Its symbol is fixed, rather than merely its generic
characteristic cycle. It uses closedness of the spectral
one-form, the specified leading order, and the algebra
membership condition (7).

It supplies no identification of this quantization's
microlocal local system with a prescribed arithmetic
one, and no descent or matching along a noncontractible
singular divisor. It also supplies no general local
Riemann–Roch statement asserting that every clean
microlocal extension has a prescribed vanishing defect.
Those are separate comparisons.
