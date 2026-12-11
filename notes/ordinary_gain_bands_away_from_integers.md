# Ordinary matrix gain bands away from integer actions

September 2, 2026.

The full ordinary matrix coefficient sheaf has an acyclicity
statement which does not use alignment packets or complex connector
labels. On a compact base, every descended gain band lying strictly
between consecutive integers has zero derived global sections.
The coefficients are the actual matrix coefficients, not their
projection to a packet quotient.

The conclusion leaves bands containing an integer action untreated.
Such bands can have nonzero cohomology even in rank one.

## 1. The actual approximate atlas

Let \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\).
Let \(X\) be compact, and use a finite atlas of actual periodic
Milnor lattice sheaves
\[
 F_i\subset E_i,\qquad (F_i)_{s+1}=t(F_i)_s,
\]
quantizing the same smooth embedded spectral variety and its given
circle-valued phase. The localized \(E_i\)'s are finite-rank
\(K\)-local systems. On each chart fix actual flat \(B\)-linear
comparisons \(g_{ij}:F_j\to F_i\). Assume that, on whole overlaps,
\[
 g_{ij}g_{jk}g_{ik}^{-1}=1+R_{ijk},
 \qquad R_{ijk}\in I_\epsilon(F_i)
 \tag{1}
\]
for one \(\epsilon>0\). Here
\[
 I_c(F_i)=
 \{A:A((F_i)_s)\subset (F_i)_{s+c}
                       \text{ for every real }s\}
 \tag{2}
\]
is the sheaf of actual flat ambient matrix germs. Its defining
condition is imposed on a whole base neighborhood.

Actual comparisons preserve every \(I_c\), and
\[
 I_cI_e\subset I_{c+e}.
 \tag{3}
\]
These are the intrinsic identities in
[the real-gain note](intrinsic_real_gain_filtration.md).

Individual \(I_c\)'s need not descend through the approximate
cocycle. A notation such as \(\mathcal C_{a,b}\) below denotes
the sheaf descended from the local quotients
\(I_a(F_i)/I_b(F_i)\), when \(b-a\le\epsilon\). It does not
presuppose a global unquotiented lattice sheaf.

## 2. Universal gain and its finite bands

On \(U_i\times\mathbf R_d\), define \(\mathscr I_i\) as the
subsheaf of locally constant ambient \(K\)-matrices satisfying
\[
 A((F_i)_s(x))\subset(F_i)_{s+d}(x)
            \quad\text{for all }(x,d),s
 \tag{4}
\]
on the entire domain of a section. The coordinate \(d\) is open:
its germ requires the same matrix to work at slightly larger
gains too. Write \(T_h(x,d)=(x,d+h)\).
For \(h>0\), put
\[
 \mathscr C_{i,h}
       =\mathscr I_i/T_h^{-1}\mathscr I_i.
 \tag{5}
\]

The infinite series in an ambient matrix cause no infinite-label
issue in (5). Here is the precise finite reduction.
In a homogeneous local Milnor frame, write
\[
 (F_i)_s(x)
 =\left\{\sum_n t^nv_n:
                   v_n\in W_i(x,s-n)\right\},
 \qquad W_i\subset\underline V_i.
 \tag{6}
\]
A matrix coefficient \(t^mM\) belongs to (4) exactly when
\[
 MW_i(x,s)\subset W_i(x,s+d-m)\quad\text{for all }s.
 \tag{7}
\]
Testing homogeneous inputs separates different powers of \(t\).

On a relatively compact chart and a bounded \(d\)-window, all
critical heights lie between fixed numbers \(L,H\).
Choose integers \(m_0<m_1\) with
\[
 (m_0-1)+H-L<d_-,\qquad
 m_1+L-H>d_++h,
 \tag{8}
\]
where \(d_-\le d\le d_+\) contains that window.
Every coefficient with \(m<m_0\) in (4) is zero.
The whole constant formal tail
\[
 \mathscr T_{m_1}
  =t^{m_1}\underline{\operatorname{End}_B(V_i\otimes B)}
 \tag{9}
\]
belongs to both numerator and denominator in (5).

Let \(W_{i,m}^{\mathrm{diff}}\) be the actual finite difference
kernel for (7). The universal-gain comparison gives, after
quotienting the common tail,
\[
 \mathscr C_{i,h}\simeq
 \bigoplus_{m=m_0}^{m_1-1}t^m
 \left(W_{i,m}^{\mathrm{diff}}/
                   T_h^{-1}W_{i,m}^{\mathrm{diff}}\right).
 \tag{10}
\]
This is an equality of ordinary sheaf quotients. A finite list of
coefficient germs has a common neighborhood and a polynomial
matrix representative, so truncation is surjective as a sheaf
map. No infinite product of germ conditions is substituted for
a single flat matrix germ.

In particular (5) is a finite-dimensional constructible ordinary
\(k\)-sheaf on each compact \(d\)-window. The assertion is about
the band, not about constructibility of the unquotiented formal
sheaf \(\mathscr I_i\).

## 3. Its possible vertical microsupport lies at integers

The real difference-convolution calculation and the
[universal-gain identity](universal_gain_parameter_and_difference_caps.md)
give
\[
 \begin{split}
 SS(W_{i,m}^{\mathrm{diff}})\setminus0
 \subset\{&(x,d;-\tau\operatorname{Re}(\xi_t-\xi_s),\tau):\\
 &\tau>0,\quad
 d=m+h_t-h_s,\quad
 \pi(y_t)=\pi(y_s)=x\}.
 \end{split}
 \tag{11}
\]
The \(h\)'s are the critical real phases in the finite model, and
the \(\xi\)'s are the ambient complex spectral covectors. Formula
(11) holds at ramification; it does not differentiate a phase
after replacing its critical locus by a ramified parameter.
The finite tail removal in (10) permits the usual finite
microsupport estimates.

A pure vertical nonzero covector in (11) requires
\[
 \operatorname{Re}(\xi_t-\xi_s)=0.
 \tag{12}
\]
A complex-linear covector is determined by its real part, so
(12) implies \(\xi_t=\xi_s\). Embeddedness then implies
\(y_t=y_s\). Their phase lifts are identical in one local
finite model; an alternative periodic recutting changes their
difference only by an integer. Thus their total gain is integral.

The exact sequence in (5) and (10) now give
\[
 SS(\mathscr C_{i,h})\cap\{(x,d;0,\tau):\tau\ne0\}
 \ \subset\ \{d\in\mathbf Z\}\cup\{d+h\in\mathbf Z\}.
 \tag{13}
\]
This conclusion uses no choice of \(\theta\) and no imaginary
period label. There is no uncontrolled infinite sum over
imaginary periods.

## 4. Strict descent and the identity-to-zero family

For \(u=1+R\) with \(R\in I_\epsilon\), and a universal gain
matrix \(A\), the intrinsic multiplication rule gives
\[
 \operatorname{Ad}_u(A)-A=[R,A]u^{-1}
                 \in T_\epsilon^{-1}\mathscr I_i.
 \tag{14}
\]
This inclusion holds as a sheaf statement in the open parameter
\(d\). If \(0<h\le\epsilon\), its right side is contained in
\(T_h^{-1}\mathscr I_i\). Therefore
\(\operatorname{Ad}_{g_{ij}}\) gives a strict cocycle on (5).
Denote the descended sheaf by \(\mathscr C_h\).

The resulting sheaf is defined on the full compact base. No
extension by zero from a chart boundary, or truncation of a
labelled carrier, is made. Its local microsupport still satisfies
(13).

For \(0\le u\le h\), monotonicity gives a single sheaf morphism
on \(X\times\mathbf R_d\times[0,h]_u\):
\[
 \Phi:b^{-1}\mathscr C_h\longrightarrow q^{-1}\mathscr C_h,
 \qquad b(x,d,u)=(x,d+u),\quad q(x,d,u)=(x,d).
 \tag{15}
\]
Locally this is the inclusion of numerators at \(d+u\) into
those at \(d\); the source denominator maps into the target
denominator. The same actual comparisons commute with all these
maps, so (15) descends along with the band.
At the two endpoints,
\[
 \Phi|_{u=0}=1,\qquad \Phi|_{u=h}=0.
 \tag{16}
\]
The second equality holds because the entire source numerator
then lies in the target denominator. Both equalities are
ordinary restrictions at the endpoints of the closed interval.

## 5. Fixed slices away from the integers

For \(c\notin\mathbf Z\), ordinary restriction at \(d=c\) gives
\[
 i_c^{-1}\mathscr I_i=I_c(F_i).
 \tag{17}
\]
To check the only nontrivial inclusion, expand a fixed-gain
matrix into homogeneous coefficients. At a center, coefficients
with negative margin vanish. A zero-margin block between
distinct central source points also vanishes on a whole germ:
their spectral covectors differ, and moving in a real direction
where their real difference is negative forces every target
height below every shifted source height. This is the uniform
first-order argument of
[the positive-gain theorem](microlocal_kernel_positive_gain.md).

The remaining possible zero-margin block has identical spectral
endpoints. Its central gain is an integer, so it cannot occur
when \(c\notin\mathbf Z\). All surviving low-order coefficients
therefore have a positive minimum margin. There are only
finitely many to check; the common formal tail is harmless.
The fixed-gap estimates in the universal-gain note turn that
margin into a germ in the \(d\) variable. This proves (17),
including at ramification.

Consequently, if both \(a\) and \(a+h\) are nonintegral, then
\[
 i_a^{-1}\mathscr C_h
   =\mathcal C_{a,a+h},
 \tag{18}
\]
where the right side is the actual descended matrix quotient.
Exactness of ordinary inverse image justifies taking this
quotient of slices.

## 6. Vanishing for a sufficiently short buffered band

Suppose
\[
 0<h\le\epsilon,\qquad
 [a,a+2h]\subset(n,n+1)
 \tag{19}
\]
for one integer \(n\). Choose a small open interval
\[
 J=(a-\delta,a+h+\delta)
\]
whose points and their translates by \(h\) avoid all integers.
Let \(p:X\times J\to J\). Compactness of \(X\), the proper
direct-image estimate, and (13) show that
\[
 G=Rp_*(\mathscr C_h|_{X\times J})
 \tag{20}
\]
is a local system of bounded complexes on \(J\).
Proper base change identifies its fiber at \(d\) with the
derived global sections of the band slice.

Push (15) forward in the \(X\) variable, restricting \(d\) to
a sufficiently small interval about \(a\). It becomes a morphism
between two local systems of complexes on the connected
parameter strip
\[
 (a-\delta',a+\delta')\times[0,h].
\]
Its cone is a local system. That cone vanishes at \(u=0\) by
(16), hence vanishes throughout the strip. At \(u=h\), (16)
says that the same morphism is zero. It is therefore both zero
and an isomorphism, so its source and target vanish.
Using (18), this proves
\[
 \boxed{R\Gamma(X,\mathcal C_{a,a+h})=0.}
 \tag{21}
\]
The proof concerns the full matrix sheaf. There is no residual
packet-kernel cohomology in this assertion.

## 7. Every descended band inside one open unit interval

**Theorem.** Suppose
\[
 n<a<b<n+1,\qquad b-a\le\epsilon.
 \tag{22}
\]
Then the actual matrix band descends through (1) and satisfies
\[
 \boxed{R\Gamma(X,\mathcal C_{a,b})=0.}
 \tag{23}
\]

Choose a finite subdivision
\[
 a=a_0<a_1<\cdots<a_N=b
\]
with equal width \(h\), so small that
\(h\le\epsilon\) and \(b+h<n+1\).
Each interval \([a_j,a_j+2h]\) is contained in \((n,n+1)\),
so its band is acyclic by (21).

For \(a<c<b\), the local exact sequences
\[
 0\longrightarrow I_c/I_b
 \longrightarrow I_a/I_b
 \longrightarrow I_a/I_c
 \longrightarrow0
 \tag{24}
\]
commute with all actual comparisons and descend. All their widths
are at most \(b-a\le\epsilon\). They give a finite filtration of
\(\mathcal C_{a,b}\) whose quotients are the acyclic subdivision
bands. Applying derived global sections proves (23).

In particular, all obstruction classes in
\(H^2(X,\mathcal C_{a,b})\) vanish under (22).
This is stronger than vanishing of their projected alignment
classes, and requires no construction of a finite family of
complex-labelled carriers.

## 8. The integer layers really are different

The hypotheses on the endpoints cannot simply be discarded.
For one rank-one periodic lattice,
\[
 I_c=t^{\lceil c\rceil}B
\]
as a constant sheaf on \(X\). At an integer \(m\), the fixed-gain
ideal is \(t^mB\), whereas the universal-gain slice is
\(t^{m+1}B\). For \(0<h<1\),
\[
 I_m/I_{m+h}\simeq k_X.
 \tag{25}
\]
A band with nonintegral endpoints straddling \(m\) has the same
nonzero scalar quotient. Its global cohomology need not vanish.

Thus the coefficient-cohomology question is reduced to bands
meeting integer gains. The argument proves neither vanishing of
those remaining bands nor completion of the global lattice descent.
