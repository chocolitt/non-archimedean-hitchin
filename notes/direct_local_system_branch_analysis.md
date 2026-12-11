# Direct construction of the local system: the branch calculation

September 1, 2026.

Let \(k=\mathbf F_2\), \(B=k[[t]]\), and \(K=k((t))\). Let
\(\pi:Y\to X\) be the smooth spectral cover, with tautological
one-form \(\lambda\) and circle primitive
\(f:Y\to\mathbf R/\mathbf Z\) satisfying
\(df=\operatorname{Re}\lambda\).
This note distinguishes three constructions: an induced local system
on the unramified locus, its correction in the actual Airy model,
and arbitrary gluing after forgetting all lattices.

## 1. A direct construction on the unramified locus

There is an explicit character

\[
 \chi:\pi_1(Y)\longrightarrow K^\times,\qquad
 \chi(\gamma)=t^{-\int_\gamma\operatorname{Re}\lambda}.
 \tag{1}
\]

The exponent is integral because \(f\) is circle-valued. The sign
is fixed by the ambient convention
\(a(y,s)=s-f(y)\): pulling the circle system of monodromy \(t\)
back along \(a:Y\times S^1\to S^1\) gives (1) on a spatial
slice and monodromy \(t\) on the circle factor. Let
\(\mathcal M_\chi\) be the corresponding rank-one local system.
If \(X^\circ\) is the complement of the discriminant and
\(Y^\circ=\pi^{-1}(X^\circ)\), then

\[
 E^\circ=\pi^\circ_*
            (\mathcal M_\chi|_{Y^\circ})
 \tag{2}
\]

is an ordinary rank-\(r\) \(K\)-local system. Here the stalk is
the direct sum of the \(r\) line stalks upstairs. Its transport
permutes the sheets and multiplies their generators by powers
of \(t\).

When \(\pi\) is everywhere étale, (2) is already a global
construction. It also has the expected spectral interpretation:
on the universal cover of \(X\), the sheets give closed holomorphic
forms \(\lambda_i\) and real primitives \(a_i\) with
\(da_i=\operatorname{Re}\lambda_i\). The map
\((a_1,\ldots,a_r)\) takes values in the Euclidean apartment of
the extended building of \(\mathrm{GL}_r(K)\). Its equivariance
is exactly the permutation and integral-translation rule in (2),
with norm coordinates in which \(t^m\) translates by \(-m\).
Its coordinates are pluriharmonic and satisfy
\(2\partial a_i=\lambda_i\). Thus the étale case gives a direct
construction with the prescribed spectral forms. Reversing
the chosen time convention reverses the character in (1).

To pass to \(X\times S^1\), tensor the pullback of a spatial
local system \(E_X\) with the rank-one circle system \(L_t\)
whose monodromy is \(t\). The resulting circle monodromy is
\(tI_r\). The branch issue below is entirely spatial.

## 2. The induced system does not extend through a simple branch

Take the transverse local model \(x=u^2\). The character (1)
is trivial on this small \(u\)-disk. A meridian around \(x=0\)
exchanges the two sheets, so in a suitable basis its monodromy is

\[
 P=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
 \tag{3}
\]

In characteristic two,

\[
 P=I+N,\qquad
 N=\begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
 N^2=0,\quad N\ne0.
 \tag{4}
\]

Consequently the monodromy remains nontrivial after extending
coefficients to \(K\). A rank-two local system on the full
\(x\)-disk has identity meridian monodromy, so it cannot restrict
to (2). No change of basis over \(K\) repairs this: conjugation
does not change the rank of \(P-I\).

The double meridian lifts to a small loop upstairs, which is
contractible in the full \(u\)-disk. Thus (3) has square one;
there is no additional scalar monodromy supplied by \(f\).
With differently calibrated line generators, the same matrix is

\[
 P_a=\begin{pmatrix}0&a\\a^{-1}&0\end{pmatrix},
 \qquad a\in K^\times.
 \tag{5}
\]

Its conjugacy class is still that of \(P\).
The direct image on the full branched disk has a one-dimensional
stalk at the branch point, whereas its generic stalk has
dimension two. This is the same failure seen from stalks.
For higher rank, the remaining sheets add an identity block.

## 3. The Airy cohomology gives an actual local repair

Write \(U_{ij}(a)=I+aE_{ij}\). Direct multiplication over \(K\)
gives

\[
 P_a=U_{12}(a)U_{21}(a^{-1})U_{12}(a).
 \tag{6}
\]

Thus three allowed unfiltered wall transformations can cancel
the sheet permutation. This changes the transport of (2);
it is not a change of basis of that local system.
Characteristic two makes \(\det P=1\), permitting (6), while
not making \(P\) itself the identity.

In this example the correction is supplied by actual relative
cohomology. For

\[
 S_x(u)=xu-u^3/3
\]

choose a fixed large disk \(D\) and a fixed sublevel height
\(s_-\) below both critical values throughout a small \(x\)-disk.
The sublevel \(A_x^-=\{\operatorname{Re}S_x\le s_-\}\) has
three components, each containing one of the fixed negative
ends \(p_0,p_1,p_2\). Therefore

\[
 V_x=H^1(D,A_x^-;k)
      =k^{\{p_0,p_1,p_2\}}/k(1,1,1)
 \tag{7}
\]

is a constant two-dimensional system on the entire disk,
including \(x=0\). Set \(E_x=V_x\otimes_k K\).
This constructs the desired local ambient system through the
branch without using a lattice or Floer theory.

The three shear transformations can be checked inside (7).
Use the basis

\[
 e_1=[(1,1,0)],\qquad e_2=[(1,0,0)].
\]

The actual intermediate sublevel lines in the three sectors
centered at \(\arg x=0,2\pi/3,4\pi/3\) are
\(ke_2,ke_1,k(e_1+e_2)\), respectively, as computed in
[the thimble note](local_thimble_descent_checks.md).
Track the two critical-point labels continuously through a
full circuit. Compatible cohomology bases, with columns ordered
by these labels, are

\[
 \begin{aligned}
 B_0&=(e_1,e_2),&
 B_1&=(e_1,e_1+e_2),\\
 B_2&=(e_2,e_1+e_2),&
 B_3&=(e_2,e_1).
 \end{aligned}
 \tag{8}
\]

These are precisely the ordered cohomology bases dual to the
end-cycle bases in the thimble note, with their columns permuted
when the order of the critical values reverses. Hence

\[
 B_1=B_0U_{12}(1),\quad
 B_2=B_1U_{21}(1),\quad
 B_3=B_2U_{12}(1)=B_0P.
 \tag{9}
\]

At the end of the circuit the critical-point labels themselves
have exchanged. The apparent final \(P\) in the moving labelled
frame is cancelled by that exchange; the actual space (7) has
identity monodromy. This is a geometric realization of the
three-shear repair, rather than merely a proposed matrix identity.
The spectator coordinates of a simple branch in a surface do
not change the calculation.

## 4. What changes when one discards the lattices globally

In the ordinary free-stalk lattice models, localization is
injective on morphisms:

\[
 \operatorname{Hom}_B(L_i,L_j)
      \hookrightarrow
 \operatorname{Hom}_K(L_i[1/t],L_j[1/t]).
 \tag{10}
\]

This follows stalkwise from torsion-freeness. In particular a
nonidentity triple defect does not become the identity merely
by inverting \(t\). What becomes available is a larger set of
possible corrections.

If no compatibility with the spectral data is required, those
larger corrections solve gluing immediately. On contractible
charts choose arbitrary trivializations
\(h_i:E_i\to K^r\) of the spatial systems. The transitions

\[
 \widetilde g_{ij}=h_i^{-1}h_j
 \tag{11}
\]

are an exact cocycle. Given previous comparisons \(g_{ij}\),
the explicit unfiltered correction is
\(\widetilde g_{ij}g_{ij}^{-1}\in\mathrm{GL}_r(K)\).
For the product with the circle these comparisons commute with
the scalar \(tI_r\). They construct, for example,
\(K_X^r\boxtimes L_t\).

These local unfiltered objects by themselves impose no spatial
monodromy condition: every rank-\(r\) spatial local system has
the same local form on sufficiently small charts.
The critical heights and sublevel subspaces that distinguish
different spectral covers have been forgotten. Concretely,
in the local model
\(L_x(s)=W_x(s)\otimes B+tV_B\), inversion of \(t\) makes every
stalk equal to \(V_K\). All critical-height jumps disappear.

Thus two separate positive results are available: the induced
construction works globally for an étale cover, and the actual
Airy cohomology supplies the necessary correction locally at a
simple branch. For a ramified global cover, constructing a
representation whose harmonic spectral data are the prescribed
\(Y\) still requires compatible choices of these nonabelian
transports. Arbitrary corrections as in (11) produce a local
system, but do not establish that spectral property.
