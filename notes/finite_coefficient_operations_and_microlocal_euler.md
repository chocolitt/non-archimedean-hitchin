# Finite coefficient operations and the microlocal Euler obstruction

September 2, 2026.

The arithmetic tower supplies genuine global objects, but its finite
characteristic-two constructions cannot directly give a sheaf with
microstalk \(k_Y\). There is a simple circle-Euler obstruction,
independent of the square-root class. The arithmetic Bockstein does
not evade it, because its relevant morphism is not a morphism in the
characteristic-two derived category.

## 1. A finite-stalk obstruction on the time circle

Let \(N=X_{\mathbf R}\times S^1\), and let the allowed nonzero
microsupport be the positive front of a smooth finite embedded
spectral variety \(Y\), with the given phase. Assume the microlocal
grading is normalized as in the arithmetic note.

**Lemma.** Suppose \(H\) is a bounded constructible complex of
\(k\)-sheaves on \(N\), with finite-dimensional ordinary stalk
cohomology and nonzero microsupport contained in that positive
front. If \(Y\) is connected, then
\[
                 \chi(\mu H)=0 .
 \tag{1}
\]
Here the Euler characteristic is the integer alternating sum of
the dimensions of one microstalk. In particular \(\mu H\) cannot
be \(k_Y\), or any perfect locally constant complex of odd Euler
characteristic.

**Proof.** Choose a generic base point \(x\) over which the
cover is unramified and its \(r\) phase values are distinct.
Such a point exists: an equality of two phases on a base open
would make their differentials, hence their embedded spectral
covectors, identical. The restriction to
\(\{x\}\times S^1\) is noncharacteristic, since every allowed
nonzero covector has strictly positive time component.

Order the front points cyclically. Write \(D_i\) for the
derived stalk at the \(i\)-th point, and \(C_i\) for the complex
on the arc immediately to its right. Absence of negative
microsupport says that
\[
                         D_i\longrightarrow C_i
\]
is an equivalence. In the stated normalization, the positive
microstalk at that point is
\[
              \operatorname{Cone}(D_i\longrightarrow C_{i-1}).
\]
Consequently
\[
 \chi(\mu_iH)=\chi(C_{i-1})-\chi(C_i).
 \tag{2}
\]
The right side sums to zero around the circle. The microlocal
cohomology of \(H\) is locally constant on the connected smooth
\(Y\), so all \(r\) terms on the left have the same Euler
characteristic \(e\). Thus \(re=0\) in \(\mathbf Z\), and
\(e=0\). \(\square\)

For disconnected \(Y=\coprod Y_j\), the same argument gives
\[
              \sum_j \deg(Y_j/X)\,\chi(\mu H|_{Y_j})=0.
 \tag{3}
\]
One should not replace (3) by componentwise vanishing without
an additional argument.

This obstruction already applies to a single unramified graph.
It does not depend on whether
\(\alpha=c_1(\omega_{Y/X})\bmod2\) vanishes.
For example, the desired \(k[[t]]\)-lattice sheaf in rank one
has infinite-dimensional ordinary \(k\)-stalks; the finite
Euler characteristics of the arcs in (2) are then undefined.
Its finite-dimensional microstalk \(k\) causes no contradiction.

Thus a finite construction from \(P/2^nP\) which stays within
bounded finite-stalk constructible \(k\)-sheaves cannot supply
the proposed odd-Euler witness. If an operation does produce
such a witness, it must leave that class of objects, or else
acquire additional singular directions. Taking a cohomological
truncation does not automatically preserve the prescribed
microsupport.

## 2. A coefficient-linear calculation

There is also a direct local obstruction for bounded
coefficient-linear operations. Put \(A=\mathbf Z_2\).
Let \(C\) be a bounded complex of finite-dimensional
\((k,A)\)-bimodules, and consider the actual global \(k\)-sheaf
\[
                         H=C\otimes_A^L P .
\]
Its coefficient action is specified on the left factor \(C\).
At a normalized regular microstalk, \(\mu_A P=k\), so
\[
 \mu_kH=C\otimes_A^L k
        \simeq [C\xrightarrow{\,2\,}C]
        \simeq C[1]\oplus C .
 \tag{4}
\]
The first equality uses perfect coefficient base change;
the last uses \(2C=0\). Thus its microlocal Euler
characteristic is zero before any global gluing issue arises.

This includes ordinary derived reduction, and finite
coefficient complexes built from such reductions. It does
not purport to classify nonlinear or unbounded operations.
The obstruction in Section 1 is broader whenever their output
is still a bounded finite-stalk sheaf with the required
microsupport.

## 3. What the arithmetic Bockstein actually supplies

The coefficient extension
\[
 0\longrightarrow k\longrightarrow A/(4)
                   \longrightarrow k\longrightarrow0
\]
gives the canonical arithmetic map
\[
 b_P:Q\longrightarrow Q[1]\quad\text{in }D(A_N),
 \qquad Q=P/2P.
 \tag{5}
\]
It satisfies \(b_P^2=0\), since the coefficient generator lies
in \(\operatorname{Ext}_A^1(k,k)\) and
\(\operatorname{Ext}_A^2(k,k)=0\).
But (5) is not a \(k\)-linear derived morphism.
At a nonzero ordinary free stalk of \(P\), it is the nonzero
coefficient-extension class on \(k^r\), whereas
\(\operatorname{Ext}_k^1(k^r,k^r)=0\).

The same distinction persists after microlocalization.
The explicit two-resolution calculation is in
[integral_microlocal_bockstein_obstruction.tex](integral_microlocal_bockstein_obstruction.tex).
It distinguishes the actual coefficient Bockstein from the
\(k\)-linear map \(k[1]\oplus k\to(k[1]\oplus k)[1]\) inducing
the identity between the two adjacent cohomology groups.
The two maps have the same visible local cohomology map but
differ by nonzero coefficient-Ext terms.

Globally write
\[
 k_Y[1]\xrightarrow{i}\mu Q\xrightarrow{p}k_Y
                       \xrightarrow{\alpha}k_Y[2].
 \tag{6}
\]
A \(k\)-linear map
\[
 v:\mu Q\longrightarrow\mu Q[1],
 \qquad
 p[1]vi=\operatorname{id}_{k_Y[1]},
 \tag{7}
\]
would split (6), so its existence is equivalent to
\(\alpha=0\). The arithmetic map (5) does not provide (7).
Subtracting local coefficient-Ext corrections to obtain (7)
is precisely a global lifting problem; its solution cannot
be assumed from the existence of the arithmetic tower.

In the actual ambient \(k\)-category, the universal property
of \(Q\) gives
\[
 0\longrightarrow H^1(Y,k)
 \longrightarrow\operatorname{Ext}^1_N(Q,Q)
 \xrightarrow{e} H^0(Y,k)
 \xrightarrow{\alpha\cdot}H^2(Y,k).
 \tag{8}
\]
Thus producing a \(k\)-linear self-extension with \(e=1\) is
another exact formulation of the missing first step.
It is not the same as the arithmetic extension \(P/4P\).

The supplied cyclotomic towers and tame cubic third layers
do not alter this coefficient distinction.
Their microlocal modules through the ramification index are
still killed by two, so the sign \(-1\) has not yet become
visible in those module coefficients. The first module
length which sees the sign is the additional layer not
provided by those constructions; see
[the cyclotomic tower](cyclotomic_microlocal_lift_tower.tex)
and [the tame cubic tower](tame_cubic_coefficient_tower.tex).
Their asserted square-zero identities are identities in
the indicated ramified coefficient categories, not the
existence of the class \(e=1\) in (8).

## 4. Elementary cohomology operations do not remove the missing class

Because \(\alpha\) is the reduction of an integral Chern
class, it lifts to coefficients \(\mathbf Z/4\); hence its
mod-two Bockstein, equivalently \(Sq^1(\alpha)\), is zero.
This imposes no new restriction here. A square-zero
arithmetic Bockstein cannot be substituted for a
degree-one class in \(H^1(Y,k)\) or for a \(k\)-linear
extension in (8).

Even the additional identity \(\alpha^2=0\), if independently
established, would not force \(\alpha=0\). On a product of
elliptic curves \(E\times E'\), the reduction of
\[
             c_1\bigl(\operatorname{pr}_1^*
                            \mathcal O_E(p)\bigr)
\]
is nonzero, lifts integrally, and has square zero.
This example concerns cohomology operations only; it is
not offered as an arithmetic spectral counterexample.

One useful trace identity is available without the
arithmetic tower. For a finite flat map of smooth varieties,
put \(V=\pi_*\mathcal O_Y\). Finite duality gives
\[
 \pi_*\omega_{Y/X}\simeq V^\vee,\qquad
 \operatorname{Nm}_{Y/X}(\omega_{Y/X})
                       \simeq(\det V)^{-2}.
 \tag{9}
\]
The definition
\(\operatorname{Nm}(L)=\det(\pi_*L)\otimes(\det V)^{-1}\)
proves the second equality from the first. On Chern classes,
\[
                          \pi_*\alpha=0 .
 \tag{10}
\]
Thus a determinant or trace calculation which only recovers
the pushed-forward diagonal obstruction sees a class that
already vanishes for every such finite map. It does not
recover the potentially nonzero class on \(Y\).

## 5. Consequence for the proposed shortcut

The finite arithmetic tower gives neither a \(k\)-linear
unit map (7) nor the ambient extension with \(e=1\) in (8).
A direct finite-stalk odd-Euler witness is ruled out by
Section 1, even in cases where the square-root class
already vanishes. Bounded coefficient-linear constructions
have the stronger local cancellation (4).

These statements leave open an argument using additional
global geometry, or an infinite-dimensional \(k\)-sheaf
construction. They do not prove nonexistence of the desired
periodic lattice sheaf and do not prove nonvanishing of
\(\alpha\).

