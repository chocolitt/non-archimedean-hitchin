# Global deformation algebra for periodic lattice descent

September 1, 2026.

The local comparison maps do not yield a general formal gluing theorem.
There is a concrete compact countermodel in which the universal-object
identity, period triangle, a global mixed-characteristic lattice, and
the vanishing of the first obstruction all hold, but every normalized
first-order deformation is obstructed at the next order.

There is also a useful positive reduction: once a flat formal deformation
of the actual arithmetic quotient \(Q\) has a nonzero first derivative
of its period, the period can be normalized to the formal parameter
at every order. It does not impose a separate infinite list of scalar
normalization conditions.

## 1. The local ambiguity groups are not global endomorphism rings

Put \(k=\mathbf F_2\), \(B=k[[t]]\), and \(R_n=k[t]/(t^n)\).
Keep the notation for lattice chains from
[generating_family_chart_comparisons.md](generating_family_chart_comparisons.md).
At a fixed base point the comparison ambiguity is
\[
U_x=\ker\!\left(
 \operatorname{Stab}(\Lambda^\bullet)
 \longrightarrow\prod_a\operatorname{GL}_k(\Delta_a)\right).
\tag{1}
\]
This is a group of constant matrices preserving a local diagram.
It can contain both congruence matrices and nontrivial unipotent
maps of a central flag. It does not assert that the corresponding
global constructible sheaf has this automorphism group.

For the given global mixed-characteristic sheaf
\(\mathcal P\), write \(Q=\mathcal P/2\mathcal P\).
The universal-property package on the compact space
\(N=X_{\mathbf R}\times S^1\) states
\[
Q=G(k_Y),\qquad G=\mu^r,
\qquad
k_Y[1]\longrightarrow C:=\mu Q
\xrightarrow{p} k_Y
\xrightarrow{\alpha}k_Y[2],
\quad
\alpha=c_1(\omega_{Y/X})\bmod2.
\tag{2}
\]
For connected \(Y\), (2) gives the quite different statement
\[
\operatorname{End}_N(Q)=k.
\tag{3}
\]
Indeed, adjunction identifies this endomorphism group with
\(\operatorname{Hom}_Y(C,k_Y)\), and the truncation triangle
identifies the latter with \(H^0(Y,k)\).

Neither (2) nor (3) is being restricted to an open Milnor chart:
the global right adjoint need not commute with that restriction.
In particular (3) does not contradict the local matrices in (1).

## 2. The first obstruction, with its arithmetic scope retained

Applying \(\operatorname{Hom}(-,k_Y[1])\) to the triangle in (2)
gives
\[
0\longrightarrow H^1(Y,k)
\longrightarrow \operatorname{Ext}^1_N(Q,Q)
\xrightarrow{e} H^0(Y,k)
\xrightarrow{\alpha\cdot} H^2(Y,k).
\tag{4}
\]
Under adjunction,
\[
e(\beta)=p[1]\,\mu(\beta)\,i,
\qquad i:k_Y[1]\longrightarrow C.
\]
Thus (4) follows from the stated global identities, without an
independent claim about the local automorphism groups.

Let an extension class be represented by
\[
0\longrightarrow Q\xrightarrow{j}E_2
\xrightarrow{r}Q\longrightarrow0.
\tag{5}
\]
The geometric period is a natural endomorphism \(z\), and \(z_Q=0\).
Naturality implies
\[
z_{E_2}=j d r
\quad\text{for a unique }d\in\operatorname{End}(Q).
\tag{6}
\]
The regular-front calculation identifies \(d=e(\beta)\): the
first-order coefficient in the vanishing jump is the same
upper-right coefficient in the microlocal extension.
If \(e(\beta)=1\), defining multiplication by \(t\) as \(jr\)
makes every stalk of \(E_2\) free over \(R_2\), and its geometric
period is \(t\).

Consequently, under (2), a normalized first thickening of this
particular global \(Q\) exists if and only if \(\alpha=0\).
Its possible extension classes form an \(H^1(Y,k)\)-torsor.

This is not a universal obstruction statement about the geometric
data \((Y,f)\) alone. The actual lattice in
[characteristic_two_quantization_counterexample.md](characteristic_two_quantization_counterexample.md)
already has global quotients \(F/tF\) and \(F/t^2F\), although its
relative canonical class is odd. That example supplies no global
mixed-characteristic \(\mathcal P\).

Thus it does not contradict (2)--(6). It does disprove the
unqualified assertion that \(c_1(\omega_{Y/X})\bmod2\) obstructs
every characteristic-two Milnor-lattice gluing. Its special fiber
cannot simply be called the arithmetic \(Q\) in the absence of
that arithmetic sheaf and its comparison.

Locally, the Milnor \(B\)-model and the arithmetic model do have
isomorphic special fibers. The missing datum is compatibility of
those identifications with the global arithmetic \(Q\). Matrices
in (1) need not act trivially on the full quotient \(L/tL\), even
when they act trivially on every central active quotient
\(\Delta_a\). Changing the phase cut can expose their next
coefficient, as in the examples of the local comparison note.

## 3. Normalizing the entire period is automatic once a formal lift exists

**Lemma.** Let \(Q\) be an ordinary nonzero \(k\)-sheaf with
\(\operatorname{End}(Q)=k\). If \(E_n\) is an ordinary flat
\(R_n\)-sheaf deforming \(Q\), then
\[
\operatorname{End}_{R_n}(E_n)=R_n.
\tag{7}
\]

**Proof.** The assertion for \(n=1\) is the hypothesis.
An endomorphism \(h\) of \(E_n\) reduces to \(c\,\mathrm{id}\)
on \(Q\), for some \(c\in k\). Therefore \(h-c\,\mathrm{id}\)
has image in \(tE_n\), and \(R_n\)-linearity makes it vanish on
\(t^{n-1}E_n\). It factors through
\[
E_n/t^{n-1}E_n\longrightarrow tE_n.
\]
Multiplication by \(t\) identifies these two sheaves, which are
flat \(R_{n-1}\)-deformations of \(Q\). Induction makes this
map a scalar polynomial, and consequently \(h\) is a scalar
polynomial as well. Scalars act faithfully on the nonzero free
stalks. \(\square\)

Since geometric period is natural, it commutes with the chosen
\(R_n\)-action. Equation (7) therefore writes it uniquely as
\[
z_{E_n}=p_n(t)\,\mathrm{id},\qquad p_n(t)\in R_n.
\tag{8}
\]
For a compatible tower the polynomials are compatible. If its
first extension has \(e(\beta)=1\), their limit satisfies
\[
p(t)=t+O(t^2).
\tag{9}
\]
The substitution \(t_{\rm new}=p(t)\) is an automorphism of
\(k[[t]]\), so it normalizes geometric period to \(t_{\rm new}\).

In the spectral setting, a compatible tower of this kind gives
the desired lattice after completion. All \(E_n\) are successive
extensions of \(Q\), so one finite triangulation adapted to \(Q\)
works for every \(E_n\). The inverse limit is therefore an ordinary
sheaf with stalks \(B^r\); its nonzero microsupport is contained in
\(\Lambda\). At a regular front the special-fiber restriction
matrix has one zero elementary divisor. The condition \(e=1\)
makes its first-order coefficient nonzero, so the completed
restriction has Smith form
\(\operatorname{diag}(t,1,\ldots,1)\).
Its normalized microstalk is \(k\). Propagation on the smooth
spectral cone gives \(\mu F=k_Y\), and inverting \(t\) kills
the nonzero microsupport. Hence \(F[1/t]\) is a rank-\(r\)
\(K\)-local system.

Thus the genuine remaining deformation problem is integration
of a period-one tangent, rather than further normalization of a
period that has already been integrated.

## 4. The next obstruction is the actual Yoneda square

For an ordinary \(k\)-sheaf \(Q\), a flat \(R_2\)-deformation
with extension class \(\beta\) lifts to a flat \(R_3\)-deformation
if and only if
\[
\beta^2=0\quad\text{in }\operatorname{Ext}^2(Q,Q).
\tag{10}
\]
Here the product is the actual ambient Yoneda product.
An equivalence of underlying endomorphism complexes need
not preserve it.

For completeness, apply \(\operatorname{Ext}^1(-,Q)\) to (5).
The condition in (10) is precisely that there exists an
extension
\[
0\longrightarrow Q\xrightarrow{a}E_3
\xrightarrow{\pi}E_2\longrightarrow0
\]
whose pullback along \(j:Q\to E_2\) is again (5).
Choose the resulting inclusion
\(v:E_2\hookrightarrow E_3\), so that
\[
vj=a,\qquad \pi v=jr.
\]
Then \(t=v\pi\) satisfies
\[
\operatorname{im}t=vE_2,\qquad
\operatorname{im}t^2=aQ=\ker t,\qquad t^3=0.
\]
Each stalk is a sum of Jordan blocks of size three, giving
the required flat \(R_3\)-sheaf. Conversely any flat \(R_3\)
lift supplies these two overlapping extensions and forces
the Yoneda square to vanish.

In a differential graded endomorphism model, a full formal
deformation requires degree-one cochains \(b_n\) satisfying
\[
db_1=0,\qquad
db_n+\sum_{i+j=n}b_i b_j=0\quad(n\ge2).
\tag{11}
\]
This associative form of the equation is valid in characteristic
two and uses no division by two. The class of \(b_1^2\) is
(10); subsequent equations contain the further obstruction
classes. Neither the existence of the local lifts nor the
description (1) proves that these classes vanish.

## 5. A compact countermodel with an arithmetic lattice and a genuine higher obstruction

This model verifies the shifts, adjunctions, and period triangle
directly. It is a counterexample to automatic integration from
the formal package, not a counterexample in the cotangent
spectral setting.

Let \(T\) be an elliptic curve, and let
\[
p:E\longrightarrow T
\]
be the oriented circle bundle of Euler number \(2\).
For example take the unit circle bundle of a degree-two
holomorphic line bundle. Its fundamental group has presentation
\[
\Gamma=\langle a,b,z:
 [a,z]=[b,z]=1,\quad [a,b]=z^2\rangle,
\tag{12}
\]
where \(z\) is the positively oriented fiber loop.
The surface \(T\) is a \(K(\mathbf Z^2,1)\), and \(E\)
is a \(K(\Gamma,1)\).

Use derived local systems with coefficients \(D\), where
\(D=\mathbf Z_2\) or \(k\), and set
\[
\mu_D=Rp_*[1],\qquad G_D=p^*.
\tag{13}
\]
These are the required left and right adjoints:
for an oriented proper circle bundle,
\(p^!=p^*[1]\), and
\[
R\operatorname{Hom}(Rp_*F[1],H)
 =
R\operatorname{Hom}(F,p^!H[-1])
 =
R\operatorname{Hom}(F,p^*H).
\tag{14}
\]
Local systems are preserved by these functors.

There is an equally explicit algebraic check. Put
\[
A_D=D[\Gamma],\qquad
C_D=D[\mathbf Z^2]=A_D/(1-z).
\]
The group algebra \(A_D\) is free over \(D[z,z^{-1}]\);
in particular \(1-z\) is a central non-zero-divisor.
The exact sequence
\[
0\longrightarrow A_D\xrightarrow{1-z}A_D
\longrightarrow C_D\longrightarrow0
\tag{15}
\]
identifies the functor in (13) with
\(C_D\otimes_{A_D}^{L}-\), and its right adjoint with
restriction of scalars. Define the natural period by
\(\zeta_F=1-z\). Tensoring (15) gives the functorial triangle
\[
F\xrightarrow{\zeta_F}F\longrightarrow G_D\mu_DF
\xrightarrow{+1}.
\tag{16}
\]
The sign convention makes the period below exactly \(2\),
not \(-2\).

Take \(Q=k_E\). Then \(Q=G_k(k_T)\).
The circle-bundle Gysin triangle is
\[
k_T[1]\longrightarrow\mu_kQ\longrightarrow k_T
\xrightarrow{\,2[T]\bmod2\,}k_T[2].
\tag{17}
\]
It has zero connecting class. Thus it has exactly the
two-term shape of (2) with \(\alpha=0\), and
\(\operatorname{End}(Q)=k\).

There is also a global mixed-characteristic rank-one
local system \(P\), given by
\[
a\longmapsto1,\qquad b\longmapsto1,\qquad z\longmapsto-1.
\tag{18}
\]
The relation (12) is satisfied. Moreover
\[
\zeta_P=2,\qquad P/2P=Q,\qquad \mu_{\mathbf Z_2}P=k_T.
\tag{19}
\]
For the last assertion, the fiber complex is
\([\mathbf Z_2\xrightarrow{2}\mathbf Z_2]\), in degrees
\(-1,0\), and its only cohomology is the constant \(k_T\)
in degree zero. Thus the example really has an arithmetic
object as well as the universal quotient and period triangle.

Over \(R_2\), send
\[
a\longmapsto1,\qquad b\longmapsto1,\qquad
z\longmapsto1+t.
\tag{20}
\]
This gives a rank-one deformation \(Q_2\) with
\(\zeta_{Q_2}=t\), because \((1+t)^2=1\) in \(R_2\).
In particular its extension class has \(e=1\).

There is no flat \(R_3\)-lift with that first derivative.
Any such lift would still be a rank-one local system:
extensions of local systems are locally constant, and
the stalk rank is one by flatness. Its \(a\)- and
\(b\)-holonomies commute. Its \(z\)-holonomy has the form
\[
1+t+c t^2.
\]
But its square in \(R_3\) is \(1+t^2\ne1\), contradicting
\([a,b]=z^2\). Allowing arbitrary first derivatives for
the \(a\)- and \(b\)-holonomies does not change this argument.
Every tangent with \(e=1\) is obstructed.

One can see the complete deformation ring without any
obstruction formalism. Write the rank-one characters as
\[
a\mapsto1+x,\qquad b\mapsto1+y,\qquad z\mapsto1-u.
\]
Their ring at the residual trivial character is
\[
\mathbf Z_2[[x,y,u]]/(u^2-2u),
\qquad \zeta=u.
\tag{21}
\]
It is even flat over \(\mathbf Z_2\), being free with basis
\(1,u\) over \(\mathbf Z_2[[x,y]]\).
Its characteristic-two fiber is
\[
k[[x,y,u]]/(u^2).
\tag{22}
\]
Thus \(u=t\) is possible to first order but not modulo
\(t^3\), and every map from (22) to the reduced ring
\(k[[t]]\) sends \(u\) to zero.

Equivalently, the period-one classes have nonzero Yoneda
square. If \(\eta\) generates \(H^2(T,k)\) and \(\beta\)
restricts to the generator of the fiber \(H^1(S^1,k)\),
then
\[
\beta^2=p^*\eta\ne0.
\]
This also follows from the Bockstein: the fiber has order
two in the abelianization of (12), so its mod-two character
does not lift to a mod-four character. The mod-two Gysin
sequence makes \(p^*\eta\) nonzero.

Taking the product with another elliptic curve makes the
base in (13) a smooth projective complex surface; all these
calculations persist. The total space is a nontrivial
circle bundle, not \(X_{\mathbf R}\times S^1\), and \(\mu\)
is not cotangent microlocalization. These differences are
precisely why this is a countermodel to a purely formal
argument rather than a geometric counterexample to the
desired spectral construction.

## 6. What projectivity and holomorphicity do, and do not, settle here

Holomorphic generating families supply the local index
normalization and the ordinary free-stalk models. This has
already been used in constructing the local lattices.
It does not make the groups in (4) or (10) vanish.
For a connected smooth projective surface \(Y\), even
\(H^2(Y,k)\) itself is nonzero: projectivity gives
\(b_2(Y)>0\), and reduction of a primitive class in the
free part of integral \(H^2\) remains nonzero.
There is no degree reason for the required obstruction
groups to disappear.

Kähler formality is also insufficient as a vanishing
argument. Its classical representation-theoretic form
describes a germ by quadratic equations; it does not
assert those equations are zero. See
[Goldman–Millson, Theorem 1 and the description of the quadratic cone](https://www.math.umd.edu/~wmg/PMIHES_1988__67__43_0.pdf).
Those are characteristic-zero statements, whereas the
present residue problem is over \(k\).

There is a direct characteristic-two check on an elliptic
curve, requiring no formality theorem. Deform its trivial
rank-two local system to \(R_2\) by assigning its two
fundamental-group generators
\[
A_2=I+tE_{12},\qquad B_2=I+tE_{21}.
\]
They commute modulo \(t^2\). For any proposed lifts
\[
A_3=I+tE_{12}+t^2A',\qquad
B_3=I+tE_{21}+t^2B',
\]
one has
\[
A_3B_3-B_3A_3
=t^2(E_{12}E_{21}-E_{21}E_{12}).
\]
In characteristic two this says
\[
A_3B_3-B_3A_3=t^2I\ne0.
\tag{23}
\]
The arbitrary corrections \(A',B'\) cancel. Thus a smooth
projective base already permits nonzero quadratic
obstructions in a congruence-group problem.
Pulling this example back to a product of elliptic curves
gives the same test on a projective surface.

Perverse normalization does not change these Ext products:
simultaneously shifting both arguments of derived Hom
leaves their Ext algebra unchanged. In particular the
constant local systems in the last example can be placed
in the perverse heart on the elliptic curve without
removing (23). An ambient truncation of the ordinary
sheaf \(Q\) is simply \(Q\); it cannot select one of the
two cohomology sheaves of \(\mu Q\).

Finally, finiteness of \(Y\to X\) gives no general
mod-two averaging argument. When the degree is even,
trace composed with pullback is multiplication by
that even degree and is zero over \(k\).
More generally a finite cover does not force
the degree-two cohomology or the actual Yoneda products
to vanish. A geometric argument might constrain the
specific period-one class far more than these general
observations; no such constraint has been established
in this algebraic audit.

## 7. Consequence for the proposed global construction

The available global arithmetic \(Q\) supplies a definite
deformation problem. Its first period-one class exists
exactly when the class in (2) vanishes. To integrate it,
one must find a choice with vanishing actual Yoneda
square and compatible solutions of the further equations
(11). Once such a tower is constructed, Section 3 turns
it into the required lattice with the correct period.

The local chain groups (1), the existence of the arithmetic
\(P\), a splitting of the two-term \(\mu Q\), and ordinary
Kähler formality do not by themselves solve these equations.
The compact model (12)--(22) proves this for the formal
package, including a genuinely nonzero next obstruction.
No global cocycle for the general spectral surface has
been constructed in this audit.
