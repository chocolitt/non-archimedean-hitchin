# Exact period covers: properness, realization, and a base-cover obstruction

September 2, 2026.

The exact period cover has a proper primitive, but it does not satisfy
the embeddedness and end hypotheses of the checked exact sheaf
quantization theorems. A stronger geometric observation makes the
base-cover alternative precise: for a smooth compact embedded
holomorphic spectral variety finite over a projective base, vanishing
of the real Liouville periods on base-nullhomotopic loops is equivalent
to the spectral projection being étale.

## 1. The real period cover has one proper map and one nonproper map

Let \(\lambda\) be the restricted holomorphic Liouville form and
\(\phi:Y\to\mathbf R/\mathbf Z\) the given primitive of
\(\operatorname{Re}\lambda\). Its full real lift is

\[
 \widetilde Y=\{(y,s)\in Y\times\mathbf R:\phi(y)=[s]\},
 \qquad f(y,s)=s.
\tag{1}
\]

Because \(Y\) is compact, \(f\) is proper: the inverse image of a
compact interval is a closed subset of \(Y\) times that interval.
The lifted contact front is also proper and finite over
\(X_{\mathbf R}\times\mathbf R\). Finiteness of \(Y\to X\) proves
the latter assertion, including at ramification.

In contrast, the exact Lagrangian immersion

\[
 \widetilde Y\longrightarrow T^*X_{\mathbf R},
 \qquad(y,s)\longmapsto\operatorname{Re}(y)
\tag{2}
\]

has infinitely many points over each point of its compact image. It
is neither injective nor proper. Its Legendrian lift is invariant
under translation of \(s\) by one. A connected component of (1) has
translation period equal to the positive generator of the real
period group, when that group is nonzero; on that component \(f\)
is unbounded in both directions. Using a connected period cover
therefore does not turn (2) into an embedded exact Lagrangian.

One can restrict to a phase interval shorter than the first return
to make (2) injective, but this introduces boundary and loses the
global period. Comparing such restrictions across a full return is
precisely additional gluing data.

## 2. What the checked primary theorems require

[Guillermou, Theorem 26.1 and the hypotheses of Lemma 16.3](https://arxiv.org/html/1212.5818v2)
quantizes the conification of a compact embedded exact Lagrangian.
The proof moves the second front of a doubled quantization arbitrarily
far away; the Lagrangian projection being an embedding is part of the
hypotheses. The compact quotient and embedded projection both fail
for (1)--(2). The theorem applies over \(\mathbf F_2\), so this is
a geometric failure of its hypotheses, not a coefficient issue.

[Jin--Treumann, Section 3.2, Assumption 3.7, and the realization
argument in Section 3.15](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/topo.12325)
treat noncompact Lagrangians with specified tame ends. Their
"lower exact" condition requires a proper primitive bounded above;
Assumption 3.7 imposes separation at the end and is explicitly needed
for the main results. For an embedded Lagrangian the doubled-front
comparison extends to arbitrary widths. In (1), properness alone
holds, while boundedness above and embeddedness fail. The compact
image of (2) supplies no escaping conical end in the cotangent fibers.

[Asano--Ike, Theorem 4.4 and Remarks 4.15--4.16](https://aif.centre-mersenne.org/item/10.5802/aif.3554.pdf)
do apply to the original compact strongly rational Lagrangian, but
their object has two fronts and a width below the first positive
return. Their stated category is a triangulated orbit category.
Remark 4.15 explicitly identifies intersecting translated fronts as
the obstacle to the larger-width construction; Remark 4.16 does not
establish boundedness at the first return. Thus this theorem supplies
no passage across that return with an ordinary finite-free lattice.

[Nadler--Shende, v4, Theorem 1.3 and Remark 1.4](https://arxiv.org/html/2007.10154v4)
give a purely sheaf-theoretic realization for compact exact
Lagrangians in the stated Weinstein setting and a relative version
for eventually conic ends. Neither form changes the nonproper,
repeated Lagrangian projection in (2). Their small-double machinery
alone does not give an undoubled periodic lattice.

These checks do not show nonexistence of the desired quantization.
They show that passing to (1) is not an application of these
realization theorems.

## 3. A base-cover exactification criterion

**Proposition.** Let \(X,Y\) be connected smooth projective varieties
of the same dimension, and let \(\iota:Y\hookrightarrow T^*X\) be a
holomorphic Lagrangian embedding whose projection \(\pi:Y\to X\)
is finite and surjective. Write

\[
 \chi(\gamma)=\int_\gamma\operatorname{Re}\lambda.
\]

Then

\[
 \chi\big|_{\ker(\pi_*:\pi_1Y\to\pi_1X)}=0
 \quad\Longleftrightarrow\quad \pi\text{ is étale}.
\tag{3}
\]

**Proof.** Put \(H=\operatorname{im}(\pi_*)\), and let
\(X_H\to X\) be the connected covering corresponding to \(H\).
The map \(\pi\) lifts to a holomorphic map
\(\pi_H:Y\to X_H\). This lift is proper, since its source is
compact, and has finite fibers. A finite holomorphic map between
smooth complex manifolds of the same dimension is open. Its image
is therefore both open and closed, so \(\pi_H\) is surjective.
Consequently \(X_H\) is compact and \(X_H\to X\) is a finite
étale cover. In particular \(X_H\) is projective.

Under the left-hand condition in (3), \(\chi\) factors through
\(H=\pi_1X_H\). It therefore defines a class
\(b\in H^1(X_H,\mathbf R)\) with
\(\pi_H^*b=[\operatorname{Re}\lambda]\). Compact Kähler Hodge
theory gives a holomorphic one-form \(\beta\) on \(X_H\) such
that \([\operatorname{Re}\beta]=b\).

The holomorphic form \(\lambda-\pi_H^*\beta\) has zero real
cohomology class, hence is zero. Indeed, its real part is an exact
harmonic one-form on the compact Kähler manifold \(Y\); it vanishes,
and a complex-linear covector is determined by its real part. Thus

\[
 \lambda=\pi_H^*\beta.
\tag{4}
\]

The lifted spectral embedding
\(\iota_H:Y\hookrightarrow T^*X_H\) is well-defined because
\(X_H\to X\) is étale. On the étale locus of \(\pi_H\), (4)
and the tautological property of \(\lambda\) say that every
spectral covector is \(\beta\) at the corresponding base point.
This extends by continuity. If \(\pi_H\) had degree greater than
one, distinct points over a generic base point would therefore have
the same image under \(\iota_H\), contradicting embeddedness.
Hence \(\pi_H\) is finite of degree one and is an isomorphism.
It follows that \(\pi\) is étale.

Conversely, if \(\pi\) is étale, its map on fundamental groups is
injective, so the kernel in (3) is zero. \(\square\)

**Consequence.** If a connected component of the pullback of \(Y\)
to any covering of \(X\) were exact for the lifted real Liouville
form, then its period character would vanish on the kernel in (3):
every base-nullhomotopic loop lifts to every base cover. Thus \(\pi\)
would be étale. A finite or infinite base cover cannot make a
ramified spectral component exact. This conclusion does not concern
the source-only cover (1), which is exact but has the immersion
problem (2).

Equivalently, weak exactness of this real Lagrangian is an explicitly
checkable extra hypothesis, but in the present finite holomorphic
setting it covers precisely the unramified case. In that case the
desired ordinary lattice is already constructed by finite étale
pushforward of the rank-one circle lattice; no exact-cover theorem
is needed.

## 4. Periodization still needs a lattice condition

The projection
\(q:X\times\mathbf R\to X\times S^1\) is not proper. This
alone does not prevent a useful pushforward: already a rank-one
half-line sheaf can periodize to a one-jump polynomial lattice, and
its appropriate completion gives \(k[[t]]\). The decisive additional
data are the half-line cutoff, a one-sided continuation operator,
and the finite number of generators per period.

The cover (1) supplies no such cutoff compatible with its full deck
symmetry. A sum over all translates of an equivariant constant
object instead gives the bilateral module \(k[z,z^{-1}]\), with
invertible shift. Completing at that shift gives zero, not a
\(k[[t]]\)-lattice. The corresponding product construction also
has invertible bilateral shift. This elementary test shows why deck
equivariance and formal completion cannot replace a one-sided
continuation structure.

For a proposed quantization on (1), one would therefore still need
to prove actual compatible deck comparisons, a specified lattice
with finite-free stalks and geometric period \(t\), and control of
the nonproper pushforward. Those are not conclusions of the exact
theorems above. In the original arithmetic situation, the
[first-truncation comparison](arithmetic_first_truncation_and_integer_obstruction.md)
now identifies their first integer obstruction with the actual class
\(\alpha=c_1(\omega_{Y/X})\bmod2\). The cover construction has
not supplied a vanishing argument for it.
