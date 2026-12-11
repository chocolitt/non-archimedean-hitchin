# A torus-weight obstruction for the isolated quintic cone

Date: 2026-09-06.

This note proves an elementary obstruction for a completed quantization
lattice with the torus weights of the quintic cone. The algebraic theorem
does **not** require the central symbol to be Cohen--Macaulay: a
finite-colength submodule of any rank-one reflexive normalization module
is enough.

The application to a regular holonomic microlocal object requires an
equivariant completed lattice with the properties stated in Section 5.
That categorical construction is separate from the algebra proved here.
No identification with a rank-one exponential \(D\)-module is used.

## 1. Operators and weight spaces

Let
\[
 R=\mathbb C[[Z,h]].
\]
Consider operators \(a,b,c,d\) satisfying
\[
 [d,a]=h,\qquad [c,b]=-\frac35h,
\]
with all other pairs among \(a,b,c,d\) commuting. Define
\[
 Z=ad,\qquad F=ad-bc,\qquad H=\frac{5F}{h}.              \tag{1}
\]
The expression \(H\) is an operator on a lattice only when \(F\) sends
that lattice into \(h\) times itself. We include this in the hypotheses.

The commutator identities are
\[
 [H,a]=5a,\quad [H,b]=3b,\quad [H,c]=-3c,\quad[H,d]=-5d,
 \qquad [Z,a]=ha,\quad[Z,d]=-hd,\quad[Z,b]=[Z,c]=0.
                                                               \tag{2}
\]
In particular, for formal \(f\in R\),
\[
 a f(Z,h)=f(Z-h,h)a,\qquad
 d f(Z,h)=f(Z+h,h)d,                                    \tag{3}
\]
whereas \(b,c\) commute with \(R\). Substitution in (3) is well-defined
in the \((Z,h)\)-adic topology.

We work with weight submodules \(Q_k\), indexed by every \(k\in\mathbb Z\),
such that
\[
 Q_k\simeq R,\qquad
 H|_{Q_k}=(\lambda(h)+k)\operatorname{id},\qquad
 \lambda(h)\in\mathbb C[[h]],                            \tag{4}
\]
and \(a,b,c,d\) shift \(k\) by \(5,3,-3,-5\), respectively.
It is immaterial whether \(Q\) is a direct sum or an appropriate
completed product of its weights: the argument takes place one weight
at a time.

Put
\[
 \beta_k(h)=\frac{\lambda(h)+k}{5}.
\]
On \(Q_k\), equations (1) imply
\[
 ad=Z,\quad da=Z+h,\qquad
 bc=Z-\beta_k(h)h,\quad
 cb=Z-\beta_{k+3}(h)h.                                  \tag{5}
\]

## 2. Factorization forces almost-periodicity

Choose generators \(e_k\) of the free \(R\)-modules \(Q_k\), and write
\[
 ae_k=A_k(Z,h)e_{k+5},\qquad
 be_k=B_k(Z,h)e_{k+3}.                                  \tag{6}
\]
The first two relations of (5), together with (3), show that \(A_k\)
divides \(Z\) in \(R\). More explicitly, if
\(de_{k+5}=D_{k+5}(Z,h)e_k\), the relation \(ad=Z\) on \(Q_{k+5}\)
reads
\[
 D_{k+5}(Z-h,h) A_k(Z,h)=Z.                             \tag{7}
\]
Since \(R\) is a regular local unique factorization domain, there exist
a unit \(u_k\in R^\times\) and an exponent \(\epsilon_k\in\{0,1\}\)
such that
\[
 A_k=u_k Z^{\epsilon_k}.                               \tag{8}
\]
There are no zero multipliers in (7).

Likewise, if \(ce_{k+3}=C_{k+3}(Z,h)e_k\), the last relation of (5) gives
\[
 B_k(Z,h)C_{k+3}(Z,h)=Z-\beta_{k+3}(h)h.
\]
The right side is a prime element, since its quotient ring is
\(\mathbb C[[h]]\). Thus
\[
 B_k=v_k\bigl(Z-\beta_{k+3}(h)h\bigr)^{\delta_k},
 \qquad v_k\in R^\times,\quad\delta_k\in\{0,1\}.         \tag{9}
\]

Now use \(ab=ba\) on \(e_k\). Equations (3) and (6) give
\[
 B_k(Z-h,h)A_{k+3}(Z,h)=A_k(Z,h)B_{k+5}(Z,h).
\]
Since \(\beta_{k+3}+1=\beta_{k+8}\), this becomes, up to units,
\[
 \bigl(Z-\beta_{k+8}(h)h\bigr)^{\delta_k}
 Z^{\epsilon_{k+3}}
 =
 Z^{\epsilon_k}
 \bigl(Z-\beta_{k+8}(h)h\bigr)^{\delta_{k+5}}.           \tag{10}
\]
Whenever \(\beta_{k+8}(h)\ne0\) as a formal series, the two displayed
prime elements are nonassociate. Taking their valuations gives
\[
 \epsilon_{k+3}=\epsilon_k,\qquad
 \delta_{k+5}=\delta_k.                                 \tag{11}
\]

There is at most one exceptional integer \(k\):
\[
 \beta_{k+8}(h)=0
 \iff \lambda(h)=-(k+8)
\]
as an identity of formal power series. If \(\lambda(h)\) is nonconstant,
there is no exception at all. No assumption that \(\lambda(h)\) is
constant is necessary.

**Algebraic obstruction.** There is no system satisfying (1)--(6) for
which
\[
 \epsilon_k=0\quad(k\gg0),\qquad
 \epsilon_k=1\quad(k\ll0).                              \tag{12}
\]

**Proof.** Each congruence class modulo \(3\) is an infinite chain under
\(k\mapsto k+3\). Equation (11) makes \(\epsilon_k\) constant on such
a chain unless the unique possible exceptional edge lies in it.
At least two of the three chains have no exceptional edge.
Their two tails must therefore have the same value, contradicting
(12). \(\square\)

This argument already uses fewer relations than the full quantized
coordinate ring. Additional defining relations cannot remove the
contradiction.

## 3. The central symbol has precisely these tails

The quintic cone is the image
\[
 Y_5=\{(a,b,c,d)=(u^5,u^4v,uv^4,v^5)\}.
\]
Its normalization is
\[
 \widetilde Y_5=\operatorname{Spec}
 \mathbb C[[u,v]]^{\mu_5},
\]
where \(\mu_5\) acts by scalar multiplication on \(u,v\). The map to
\(Y_5\) is an isomorphism away from the vertex. The classical torus acts
on \(u,v\) with weights \(1,-1\); thus its weights on \(a,b,c,d\) are
\(5,3,-3,-5\), as above, and
\[
 Z=ad=bc=u^5v^5.
\]

For \(j\in\mathbb Z/5\), let \(M_j\) be the rank-one reflexive module
consisting of series all of whose monomials \(u^Av^B\) satisfy
\(A+B\equiv j\pmod5\).
Every integer weight \(k=A-B\) occurs, and its weight submodule is
\[
 (M_j)_k=e_k^0\,\mathbb C[[Z]].                          \tag{13}
\]
Indeed, \(A-B=k\) and \(A+B\equiv j\pmod5\) specify a unique minimal
nonnegative pair \((A,B)\); all other pairs add \((5,5)\).

For \(k\gg0\), choose the unique \(B_0\in\{0,\ldots,4\}\) such that
\(k+2B_0\equiv j\pmod5\). Then
\[
 e_k^0=u^{k+B_0}v^{B_0}.
\]
The same \(B_0\) works for \(k+5\), and hence
\[
 a e_k^0=e_{k+5}^0 \qquad(k\gg0).                       \tag{14}
\]
For \(k\ll0\), choose the unique \(A_0\in\{0,\ldots,4\}\) such that
\(2A_0-k\equiv j\pmod5\). Then
\[
 e_k^0=u^{A_0}v^{A_0-k},
 \qquad
 a e_k^0=Z e_{k+5}^0 \qquad(k\ll0).                    \tag{15}
\]

Suppose now that \(G\subset M_j\) is a torus-equivariant coherent
submodule with finite-length quotient. The quotient is a
finite-dimensional torus representation, so it involves only finitely
many integer weights. Consequently
\[
 G_k=(M_j)_k
 \quad\text{for all sufficiently large }|k|.             \tag{16}
\]
Every \(G_k\) is nonzero and is a submodule of the rank-one
\(\mathbb C[[Z]]\)-module (13) with finite colength, hence is itself
free of rank one. At the exceptional finitely many weights it is of
the form \(Z^{s_k}e_k^0\mathbb C[[Z]]\).

Thus any flat quantization of this symbol, satisfying the free
weight-space hypotheses of Section 1, has (12). Reduction of a unit
in \(R\) remains a unit in \(\mathbb C[[Z]]\), so (14)--(15) detect
the exponents in (8) exactly.

An overall integer change of the torus linearization merely shifts
the indices \(k\); it can be absorbed in \(\lambda(h)\).
No character \(j\) avoids the obstruction.

## 4. Why free weight spaces are the natural completed hypothesis

Here is a useful lifting lemma independent of microlocal categories.

**Lemma.** Let \(V\) be \(h\)-adically complete and separated,
with \(h\) injective, and let \(Z\) act continuously. If
\[
 V/hV\simeq\mathbb C[[Z]]
\]
and the action is complete in the required \(Z\)-adic sense, then
\[
 V\simeq\mathbb C[[Z,h]].
\]

To prove the lemma, lift a generator of \(V/hV\). Successively correcting
modulo \(h,h^2,\ldots\) shows that it generates \(V\) over
\(\mathbb C[[Z,h]]\). If a coefficient series annihilates the lift,
its reduction is zero; divide by \(h\), use \(h\)-injectivity, and
repeat. Separation forces the coefficient series to vanish.

Therefore an equivariant, \(h\)-flat completed lattice \(Q\) with
\[
 (Q/hQ)_k=G_k
\]
has the free weight spaces used in Section 1, provided taking weights
commutes with this reduction and completion. For a compatible rational
torus action on the finite quotients, exactness of torus weight
projections gives precisely this compatibility.

## 5. The exact application package

The contradiction applies to a putative quantization object once all
the following properties have been established.

1. It has an \(h\)-flat completed lattice \(Q\), preserved by the four
   Weyl operators and by a compatible torus action with the weights
   \(5,3,-3,-5\).
2. Its coherent central symbol is torsion-free of rank one on \(Y_5\).
   Equivariantly, after taking the reflexive hull on the normalization,
   the central symbol embeds with finite-length quotient in some \(M_j\).
3. The operator \(F=ad-bc\) sends \(Q\) into \(hQ\).
4. If \(T\) is the infinitesimal torus action, the difference
   \(T-5F/h\) acts as one scalar formal series on the object.
   After an overall indexing shift and a change of sign of that series,
   this is the \(\lambda(h)\) in (4).
5. Completion and the torus action give the compatible weight
   projections used in Section 4.

Under these hypotheses no such \(Q\) exists, by Sections 2--4.

The scalar-series allowance in item 4 matters. A proof that a
\(W\)-linear endomorphism is scalar on the smooth rank-one restriction
need not prove that the scalar is independent of \(h\). The algebra
above allows arbitrary \(\lambda(h)\in\mathbb C[[h]]\).
Preservation of an \(h\)-flat lattice forces such a scalar to have no
negative \(h\)-powers.

The coherence and torsion-free hypotheses in item 2 are weaker than
Cohen--Macaulayness. Pulling a coherent rank-one torsion-free module to
the finite normalization and taking its reflexive hull gives a rank-one
reflexive normalization module; the difference is supported at the
isolated vertex and has finite length. Equivariant formal rank-one
reflexive modules on the scalar quotient are the \(M_j\), up to a
torus-character shift. This may be seen on the cover
\(\mathbb C[[u,v]]\): the reflexive pullback is free of rank one;
a torus and \(\mu_5\) weight generator identifies its linearization.

The categorical task is to verify this package for the actual regular
microlocal object, rather than infer it from its support alone.
This note proves the resulting algebraic contradiction and does not
silently supply that task. In particular, it does not by itself
transfer a finite-field microsheaf to complex coefficients.

## 6. Comparison with degree three

For the twisted cubic the analogous positive torus weights are
\(3,1\). The commutation argument compares \(\epsilon_{k+1}\) and
\(\epsilon_k\); there is only one residue class modulo \(1\).
A single exceptional edge can connect the different tails.
Thus the obstruction above has no cubic analogue of the same form,
as required by the known surviving cubic characters.

The contradiction for the quintic uses the existence of at least
two unaffected residue-class chains. It is not a restatement of the
first-order obstruction for the five Cohen--Macaulay normalization
symbols: it also rules out all finite-colength modifications, under
the equivariant lattice hypotheses.

