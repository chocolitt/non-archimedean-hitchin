# Holomorphic quantization when the divided normal coefficient is cyclic

5 September 2026.

This note constructs an actual holomorphic family of integrable
\(\hbar\)-connections for a class of nonimmersed spectral
normalization germs. The first construction retains the
normalization module as its exact central Higgs module. It is
not restricted to a primitive with one character of the cyclic
deck group.

Section 7 also treats the other possible leading residue in
degree three, using a specified intermediate spectral lattice.
Together these cases give local spectral-cycle quantization for
every individual transverse normalization component of degree three
at its generic divisorial points.

The result is local on a complex surface. Its remaining input is
the elementary analytic Cauchy–Kovalevskaya theorem for a
first-order system; all matrix and divisibility statements are
proved below.

## 1. Geometric theorem

Let the normalization of one transverse spectral component have
coordinates \((u,s)\) and map to the base by
\[
                       (u,s)\longmapsto(z=u^e,s),
                              \qquad e\ge2.
\tag{1}
\]
Suppose its spectral one-form is
\[
                              p(u,s)\,dz+q(u,s)\,ds
\tag{2}
\]
and has a holomorphic primitive \(H\), normalized by
\(H(0,s)=0\). Thus
\[
                         H_u=e u^{e-1}p,\qquad H_s=q.
\tag{3}
\]
Assume that
\[
                    p=u^{em+1}a(u,s),\qquad
                    m\ge0,\qquad a(0,0)\ne0.
\tag{4}
\]
After shrinking, the last coefficient is a unit. Higher terms
of \(a\) may involve arbitrary deck characters.

Let \(\mathscr E\) be the direct image of the normalization's
structure sheaf. It is free of rank \(e\) on the base, with
basis \(1,u,\ldots,u^{e-1}\), using \(u^e=z\). Let
\(A(z,s)\) and \(B(z,s)\) denote multiplication by \(p\)
and \(q\), respectively, on this basis.

**Theorem.** There are holomorphic matrices \(P(z,s),Q(z,s)\)
on a sufficiently small base bidisk such that
\[
 \nabla_\hbar
      =\hbar\bigl(d+P\,dz+Q\,ds\bigr)+A\,dz+B\,ds
\tag{5}
\]
is integrable for every \(\hbar\). Its central Higgs
module is exactly
\[
                         (\mathscr E,\ p\,dz+q\,ds).
\tag{6}
\]
In particular, (5) is linear in \(\hbar\), with holomorphic
coefficients; it is stronger than a merely formal construction.
The same base bidisk works for the whole parameter family,
since the coefficients \(A,B,P,Q\) do not depend on
\(\hbar\) and (5) is polynomial in that parameter.

One may add any closed base one-form times the identity to
the central field in (5). Thus subtracting an invariant mean
before imposing (4) causes no additional restriction.

When \(m=0\), condition (4) makes the normalization map into
the cotangent bundle immersed in the normal coefficient. For
\(m>0\), the map is not immersive along \(u=0\). The theorem therefore goes
beyond the unit-derivative phase construction in
[local_mixed_character_phase_quantization.md](local_mixed_character_phase_quantization.md).

## 2. A matrix criterion

We first give a criterion for arbitrary commuting holomorphic
\(e\)-by-\(e\) matrices \(A,B\) on a bidisk.
Assume that, for some \(m\ge0\),
\[
                A=z^m C,\qquad B=z^m J,\qquad
                F=\frac{\partial_zB-\partial_sA}{z^m}
\tag{7}
\]
are all holomorphic. Assume that \(C\) is cyclic at the
origin: some vector \(v\) has
\(v,Cv,\ldots,C^{e-1}v\) as a basis there. Shrink so
that the same vector is cyclic throughout the bidisk.
Finally assume
\[
                         \operatorname{tr}(C^jF)=0
                            \quad(0\le j<e).
\tag{8}
\]

**Matrix criterion.** Under these hypotheses there are
holomorphic \(P,Q\) for which (5) is integrable.
One may prescribe \(P(z,0)=0\).

We use the convention \([U,V]=UV-VU\). The two equations
required of \(P,Q\) are
\[
 \begin{split}
 \partial_zB-\partial_sA+[P,B]+[A,Q]&=0,\\
 \partial_zQ-\partial_sP+[P,Q]&=0.
 \end{split}
\tag{9}
\]
The first kills the coefficient of \(\hbar\) in the
curvature; the second kills its coefficient of \(\hbar^2\).
The constant coefficient is already zero because
\([A,B]=0\).

## 3. Solving the commutator equation holomorphically

Write \(\mathfrak g\) for the trivial bundle of all
\(e\)-by-\(e\) matrices. A cyclic matrix has centralizer
\[
                   \mathscr Z_C
                       =\mathcal O\,I+\mathcal O\,C+
                                    \cdots+\mathcal O\,C^{e-1}.
\tag{10}
\]
Indeed, a commuting matrix is determined by its value on the
cyclic vector. Expressing that value in the cyclic basis
expresses the matrix uniquely as a polynomial of degree less
than \(e\) in \(C\). Thus (10) is a rank-\(e\)
subbundle, and
\[
       \operatorname{ad}_C:\mathfrak g\longrightarrow\mathfrak g,
                             \qquad V\longmapsto[C,V]
\tag{11}
\]
has constant rank \(e^2-e\).

The ambient trace pairing \((U,V)\mapsto\operatorname{tr}(UV)\)
on all matrices is nondegenerate. Every commutator in (11)
annihilates (10) for this pairing, and the two bundles have
the complementary ranks. Fiberwise linear algebra therefore
gives
\[
          \operatorname{im}(\operatorname{ad}_C)
                               =\mathscr Z_C^\perp.
\tag{12}
\]
Because (11) has constant rank, it has a local holomorphic
right inverse on its image:
\[
          R:\mathscr Z_C^\perp\longrightarrow\mathfrak g,
                                \qquad [C,R(V)]=V.
\tag{13}
\]
For example choose a maximal minor nonzero at the origin and
use it to split the source and image bundles.

There is no inversion of the trace pairing restricted to
\(\mathscr Z_C\). That restricted pairing can be degenerate
when \(C\) is nilpotent. Only the ambient nondegenerate
pairing and the constant-rank statement are used.

Since \(A\) and \(B\) commute, (7) implies \([C,J]=0\).
For every matrix \(P\) and every \(j\),
\[
              \operatorname{tr}(C^j[P,J])
                             =\operatorname{tr}(P[J,C^j])=0.
\tag{14}
\]
Consequently (8) and (12) permit the definition
\[
                         Q=R\bigl(-F-[P,J]\bigr).
\tag{15}
\]
It is a holomorphic affine function of \(P\), with
coefficients depending on \(z,s\). Equations (13)--(15)
give
\[
                         [C,Q]=-F-[P,J].
\tag{16}
\]
After multiplication by \(z^m\), this is exactly the
first equation of (9). Thus that equation is solved
identically for every choice of the holomorphic unknown
matrix \(P\).

## 4. Making the auxiliary connection flat

It remains to choose \(P\) so that the second equation
of (9) holds. Substitute (15) and solve
\[
                   \partial_sP=\partial_zQ+[P,Q],
                              \qquad P(z,0)=0.
\tag{17}
\]
Here \(\partial_zQ\) means the total derivative of the
function (15), including its dependence on \(P(z,s)\).
Since (15) is affine in \(P\), the right side of (17)
has the form
\[
                 \mathcal A(z,s,P)(\partial_zP)
                                      +\mathcal B(z,s,P)
\tag{18}
\]
with holomorphic finite-dimensional matrix coefficients.
There are no derivatives of \(P\) of order greater than
one, and no \(\partial_sP\) on the right. In particular
the initial hypersurface \(s=0\) is noncharacteristic.

The analytic first-order Cauchy–Kovalevskaya theorem gives a
unique holomorphic solution near the origin. One precise
complex-variable statement, with proof, is
[Gantumur, Theorem 18, p. 9](https://www.math.mcgill.ca/gantumur/math580f11/downloads/notes2.pdf).
It applies to the \(e^2\) entries of \(P\), with
independent variables \(z,s\).

Set \(\Omega=P\,dz+Q\,ds\). Equations (9) now say
\[
                  d\Omega+\Omega\wedge\Omega=0,\qquad
                  d\theta+\Omega\wedge\theta+
                                     \theta\wedge\Omega=0,
                       \qquad\theta=A\,dz+B\,ds.
\tag{19}
\]
Together with \(\theta\wedge\theta=0\), these identities
prove
\[
                       \bigl(\hbar(d+\Omega)+\theta\bigr)^2=0.
\tag{20}
\]
This proves the matrix criterion. On a smaller simply
connected bidisk, the auxiliary flat connection
\(d+\Omega\) can itself be trivialized. No such
trivialization is needed to define (5).

The use of a surface is material here: there is one
remaining curvature equation, solved as a noncharacteristic
Cauchy problem. This proof is not an assertion that the
corresponding system in more base variables is automatically
compatible.

## 5. Verification for the normalization module

Return to (1)--(4). Integrating (3) in \(u\), with the
normalization \(H(0,s)=0\), gives
\[
             H=u^{e(m+1)+1}b(u,s),\qquad
             q=H_s=u^{e(m+1)+1}\partial_s b(u,s)
\tag{21}
\]
for a holomorphic \(b\). Therefore the multiplication
matrices have factorizations
\[
                 A=z^m C,\qquad B=z^{m+1}D,
\tag{22}
\]
where \(C\) is multiplication by \(ua(u,s)\) and
\(D\) is multiplication by \(u\,\partial_s b(u,s)\).
They are holomorphic base matrices in the normalization
basis. In particular
\[
          F=(m+1)D+z\,\partial_zD-\partial_sC
\tag{23}
\]
is holomorphic, so the divisibility required in (7) is
satisfied.

Modulo \(z\), the normalization algebra is
\(\mathcal O_s[u]/(u^e)\). The powers
\[
                      1,\ ua,\ (ua)^2,\ldots,(ua)^{e-1}
\tag{24}
\]
have triangular leading terms
\(1,a(0,s)u,\ldots,a(0,s)^{e-1}u^{e-1}\).
Their determinant is a unit. Thus the vector \(1\) is
cyclic for \(C\) at the origin and on a sufficiently
small neighborhood.

Finally verify (8). Away from \(z=0\), the roots
\(u_1,\ldots,u_e\) of \(u^e=z\) are distinct. The
functions \(u\mapsto ua(u,s)\) are locally biholomorphic
near \(u=0\), so, after shrinking, their values on those
roots are distinct as well. We may locally diagonalize
\(C,A,B\) together.

Let \(p_i,q_i\) denote the corresponding eigenvalues of
\(A,B\). The diagonal entries of
\(\partial_zB-\partial_sA\) in this frame are
\[
                           \partial_zq_i-\partial_sp_i=0,
\tag{25}
\]
by closedness of the spectral one-forms. Derivatives of the
diagonalizing frame contribute commutators with diagonal
matrices, which have zero diagonal. Thus
\(\operatorname{tr}(C^jF)=0\) for all \(0\le j<e\)
on \(z\ne0\). These traces are holomorphic by (23);
they vanish across \(z=0\) by the identity theorem.
The matrix criterion applies and proves the geometric
theorem.

## 6. An explicit nonimmersed cubic family

Consider the harder mixed-character model
\[
 H=\frac3{10}u^{10}+\frac3{11}s u^{11},\qquad
 p=u^7+s u^8,\qquad q=\frac3{11}u^{11},\qquad u^3=z.
\tag{26}
\]
It has \(e=3,m=2\); the normal derivative \(p_u\)
vanishes at the origin. Let
\[
 T=\begin{pmatrix}0&0&z\\1&0&0\\0&1&0\end{pmatrix},
 \quad C=T+sT^2,\quad
 A=z^2C,\quad B=\frac3{11}z^3T^2.
\tag{27}
\]
Then \(T^3=zI\), and these are precisely the prescribed
normalization multiplication matrices.

Let \(E_{ij}\) denote the matrix unit, with indices
\(i,j\in\{0,1,2\}\), and define
\[
               N=\frac1{11}(E_{10}-E_{21}),\qquad
               \mathcal S(V)=TV+VT,\qquad
               \mathcal K=I+s\mathcal S.
\tag{28}
\]
The identity \(I\) in \(\mathcal K\) acts on the
nine-dimensional matrix space. This operator is
holomorphically invertible near \(z=s=0\).
A direct calculation gives
\[
 \begin{split}
 F&=\frac{\partial_zB-\partial_sA}{z^2}
                =-\frac2{11}T^2+\frac3{11}z\,\partial_z(T^2),\\
 [T,N]&=-F.
 \end{split}
\tag{29}
\]
For any unknown matrix \(P\), set explicitly
\[
             Q=\mathcal K^{-1}
                       \left(N+\frac3{11}z\mathcal S(P)\right).
\tag{30}
\]
Since
\[
             [T+sT^2,Q]=[T,\mathcal KQ],\qquad
             [P,T^2]=-[T,\mathcal S(P)],
\tag{31}
\]
equation (30) solves the first curvature equation exactly.
Solve (17) with this \(Q\) and \(P(z,0)=0\).
The resulting matrices
\[
                      A+\hbar P,\qquad B+\hbar Q
\tag{32}
\]
are the required connection matrices.

These are specified by a convergent, explicit recurrence.
Writing \(P=\sum_{n\ge0}s^nP_n(z)\), \(P_0=0\), expand
(30) in \(s\), and set
\[
       P_{n+1}
        =\frac1{n+1}[s^n]\bigl(\partial_zQ+[P,Q]\bigr).
\tag{33}
\]
The right side uses only coefficients through \(P_n\).
Its first terms are
\[
       P=\frac{s^2}{22}(E_{01}-E_{12})
                   +\frac{3s^3}{121}(E_{22}-E_{00})
                   +O(s^4).
\tag{34}
\]
The corresponding \(Q\) starts with \(N-s\mathcal S(N)\).
Exact rational matrix arithmetic checked both curvature
coefficients through \(s^3\); equations (29)--(33) and
the Cauchy theorem prove the full identities, not merely
that finite-order check.

The same displayed construction works for
\[
     H=\frac3{3m+4}u^{3m+4}
                         +\frac3{3m+5}s u^{3m+5},
\tag{35}
\]
with \(A=z^m(T+sT^2)\), \(B=3z^{m+1}T^2/(3m+5)\),
and every denominator \(11\) in (28)--(30) replaced
by \(3m+5\).

## 7. The other leading residue in degree three

For degree three, a different free spectral lattice covers the
remaining leading order. Suppose
\[
             z=u^3,\qquad p=u^{3m+2}a(u,s),\qquad
                        a(0,0)\ne0.
\tag{36}
\]
Let \(R=\mathcal O_{z,s}\) and let
\(\mathscr B=\mathcal O_{u,s}\), viewed as a free
rank-three \(R\)-algebra. Put
\[
                      c=u^2a,\qquad \mathscr A=R[c]
                                      \subset\mathscr B.
\tag{37}
\]
Here the algebra notation is analytic: it is the finite
holomorphic \(R\)-subalgebra generated by \(c\).

**Algebra lemma.** One has
\[
          \mathscr A=R[u^2]
                 =R\oplus R u^2\oplus R z u
                 \cong R[U]/(U^3-z^2),
                             \qquad U=u^2.
\tag{38}
\]
In particular \(\mathscr A\) is free of rank three and
contains \(u^2\mathscr B\).

**Proof.** Decompose the unit \(a\) in the normalization
basis:
\[
                 a=\alpha(z,s)+u\beta(z,s)+u^2\gamma(z,s),
                                  \qquad \alpha\in R^\times.
\tag{39}
\]
Then \(c=\alpha u^2+\beta z+\gamma zu\). With
\(b=\gamma/\alpha\), the element
\[
                       v=(c-\beta z)/\alpha=u^2+bzu
\tag{40}
\]
generates the same algebra as \(c\), and
\[
                       v^2-2bz^2=zu+b^2z^2u^2.
\tag{41}
\]
The coefficient matrix of (40)--(41) in \((u^2,zu)\)
has determinant \(1-b^3z^2\), a unit. Hence both
\(u^2\) and \(zu\) belong to \(R[c]\). Conversely
the expression for \(c\) after (39) belongs to
\(R[u^2]\). This proves (38). Finally
\(u^2\mathscr B=Ru^2+Rz+Rzu\), proving the inclusion.
\(\square\)

This proves the needed relative conductor statement directly;
no specialization argument from the conductor of one curve
fiber is necessary.

Integrating \(H_u=3u^2p\) now gives
\[
                 H=u^{3m+5}b_0(u,s),\qquad
                 q=u^{3m+5}\partial_s b_0(u,s).
\tag{42}
\]
Thus
\[
                   p=z^m c,\qquad q=z^{m+1}d,
                   \qquad d=u^2\partial_s b_0
                                     \in u^2\mathscr B
                                     \subset\mathscr A.
\tag{43}
\]
Use the free lattice \(\mathscr A\) from (38) as the
central spectral module. Its multiplication matrices have
the form \(A=z^mC\), \(B=z^{m+1}D\).
Modulo \(z\), multiplication by \(c\) is multiplication
by \(\alpha U+\gamma U^2\) on
\(\mathcal O_s[U]/(U^3)\), with \(\alpha\) a unit.
It is cyclic.

The divided curvature \(F\) is holomorphic as in (23).
Off \(z=0\), this algebra equals its normalization
algebra: explicitly, \(u=U^2/z\). In particular it has
the same fraction field and the same three closed eigenforms.
The trace argument in Section 5 proves (8). The matrix
criterion therefore constructs an actual integrable
\(\hbar\)-linear connection with this prescribed
central lattice \(\mathscr A\).

Here is a concrete example:
\[
 \begin{split}
 H&=\frac3{11}u^{11}+\frac3{13}s u^{13},\\
 p&=u^8+s u^{10},\qquad q=\frac3{13}u^{13}.
 \end{split}
\tag{44}
\]
On \(\mathscr A=R[U]/(U^3-z^2)\), its matrices are
\[
                A=z^2(U+sU^2),\qquad
                B=\frac3{13}z^3U^2,
\tag{45}
\]
where \(U\) in (45) denotes its multiplication matrix.
The cyclic residue and the preceding criterion apply.
This realizes the original spectral cycle, but its
central module is \(\mathscr A\), not \(\mathscr B\).

**Degree-three corollary.** At a generic divisorial point,
every individual degree-three transverse normalization
component carrying a closed spectral one-form has a local
holomorphic \(\hbar\)-linear quantization of its spectral
cycle.

Indeed, subtract the invariant mean of the eigenforms and
normalize the primitive along the divisor. Then the expansion
of \(p\) has no exponents divisible by three. If it were zero,
closedness would give \(q_u=0\); the centered condition
\(q(0,s)=0\) would then give \(q=0\), contradicting
distinct generic sheets. After excluding zeros of its
leading coefficient along the divisor, its leading order
is either \(3m+1\) or \(3m+2\). The first case is the
normalization theorem; the second is (36)--(43). Add the
closed mean back as a scalar. No matching between these
independently constructed local quantizations is asserted.

## 8. Scope

Sections 1--6 give a local holomorphic quantization of a
specified normalization module; Section 7 uses the indicated
intermediate module instead. Neither construction uses
finite-field coefficient transfer or assumes that the tangential
coefficient belongs to the plane branch ring generated by \(z,p\).
In particular the argument does not depend on making
that plane projection an embedding.

For the normalization-module theorem, the leading-order
condition \(em+1\) is substantive:
after dividing by \(z^m\), the normal multiplication
matrix must remain cyclic on the central fiber. For
other residues of the leading order modulo \(e\),
that divided matrix generally has several Jordan blocks,
and the constant-rank commutator argument on the normalization
module does not apply automatically. Section 7 solves the
other degree-three residue by choosing an explicit intermediate
module. An analogous choice in arbitrary degree has not been
established here.

No compatibility between independently constructed
neighborhoods along a divisor is proved. Nor are
exceptional surface points, arbitrary nonnormal
singularities, or the global matching needed for a
projective spectral realization settled by this note.
