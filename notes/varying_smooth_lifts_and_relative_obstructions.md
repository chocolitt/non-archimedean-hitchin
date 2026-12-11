# Varying the smooth lift in the singular coefficient problem

Date: 5 September 2026.

This note distinguishes varying a smooth lift through one square-zero
extension from varying a smooth character that already exists over a
complete coefficient ring. The distinction matters even for rank one.
The deformation interpretation below assumes a specified integral dg
model for the actual microlocal category, including its restriction
functor. It does not supply that model or identify any obstruction with
the coherent local Riemann--Roch correction \(d_y\).

## 1. Forgetting the prescribed smooth lift

Let \(k\) be a field, let \(U\subset Y\) be open, and write
\(S=Y\setminus U\). For a microlocal object \(F\), let \(K\) be its
internal derived endomorphism complex. Put
\[
C=R\Gamma(Y,K),\qquad D=R\Gamma(U,K|_U),\qquad
J=\operatorname{fib}(C\longrightarrow D)=R\Gamma_S(Y,K).
\]
The resulting long exact sequence includes
\[
H^1C\longrightarrow H^1D\xrightarrow{\delta}H^2J
\longrightarrow H^2C\longrightarrow H^2D.
\tag{1}
\]

Suppose an object over an Artinian coefficient ring has been fixed,
and consider a square-zero extension with kernel \(I\), annihilated
by the maximal ideal. Suppose its restriction to \(U\) has a lift.
In the stipulated dg deformation theory, the obstruction to lifting
the object with this specified smooth lift belongs to
\(H^2J\otimes_k I\). Changing the smooth lift by
\(a\in H^1D\otimes_k I\) changes that obstruction by
\(\delta a\), up to the convention for the sign of the fiber.
Consequently
\[
\frac{H^2J}{\delta H^1D}
\simeq \ker(H^2C\longrightarrow H^2D).
\tag{2}
\]
The image of the actual relative obstruction is precisely the absolute
obstruction to lifting the original object, forgetting the prescribed
lift on \(U\).

In particular, if \(H^2C=0\), every relative obstruction can be
cancelled by some *one-step* change of the smooth lift. This statement
does not preserve a chosen Teichmüller lift, or assert that the new
smooth lift extends to all coefficient orders. At a germ, \(C\) must
be the derived endomorphism complex in the very category being lifted;
vanishing of Ext in a different sheaf or quotient category cannot be
substituted in (2).

## 2. Which rank-one variations lift to all orders?

Let \(\mathcal O\) be a complete mixed-characteristic discrete
valuation ring, with uniformizer \(\pi\), residue field \(k\) of
characteristic \(p\), and \(e=v_\pi(p)\). Let
\(A=H_1(U,\mathbf Z)\) be finitely generated. An ordinary rank-one
local system over \(\mathcal O\) is a character
\(A\to\mathcal O^\times\). Its endomorphism local system over
\(k\) is constant, so
\[
H^1(U,\operatorname{End}L)=H^1(U,k)=\operatorname{Hom}(A,k),
\]
under the usual locally contractible hypotheses.

**Lemma.** Fix an integer \(n>e/(p-1)\). Differences modulo
\(\pi^{n+1}\) of two actual \(\mathcal O\)-valued characters
that agree modulo \(\pi^n\) give precisely the subspace
\[
W=\operatorname{Hom}(A/\operatorname{tors}A,k)
\subseteq \operatorname{Hom}(A,k).
\tag{3}
\]
Here a ratio \(1+\pi^n b\) is identified with \(\bar b\in k\).

**Proof.** The convergent logarithm and exponential give inverse group
isomorphisms
\[
1+\pi^n\mathcal O\ \underset{\exp}{\overset{\log}{\rightleftarrows}}
\pi^n\mathcal O.
\]
Indeed, the estimates
\(v_p(m),v_p(m!)\le (m-1)/(p-1)\) show convergence of both
series on these ideals and show that their higher terms lie in
\(\pi^{n+1}\mathcal O\). The formal inverse identities then
hold by convergence. The ratio of the two characters becomes a
homomorphism \(A\to\pi^n\mathcal O\) under logarithm. Since
the target is torsion-free, it kills \(\operatorname{tors}A\).
Conversely, lift the values of any element of (3) on a basis of the
free group \(A/\operatorname{tors}A\), multiply by \(\pi^n\),
and exponentiate. This realizes every direction in (3). \(\square\)

For the unramified ring \(W(k)\), the lemma applies from \(n=1\)
when \(p\) is odd, and from \(n=2\) when \(p=2\). More generally
it applies at every prime after going sufficiently deep in a fixed
coefficient DVR. If \(A\) has no \(p\)-primary torsion, then
\(W=H^1(U,k)\). Otherwise there are one-step directions that do
not arise by changing an all-orders character.

For example, let \(p\) be odd and \(A=\mathbf Z/p\). Sending a
generator to \(1+p\) defines a character over \(W(k)/p^2\).
Every possible lift of that value to \(W(k)/p^3\) has the form
\(1+p+p^2b\), and the binomial formula gives
\[
(1+p+p^2b)^p\equiv 1+p^2\pmod{p^3}.
\]
Thus this character does not lift even one step further. This is an
ordinary character example, not a counterexample arising from a
harmonic spectral surface. The displayed example is not valid at
\(p=2\), where the deep logarithm statement remains applicable.

## 3. The quotient for allowed all-orders variations

Assume now that the smooth deformation problem is exactly the
rank-one local-system problem in Section 2. In a step
\(\mathcal O/\pi^{n+1}\to\mathcal O/\pi^n\) in the range of
the lemma, identify its kernel with \(k\). If changes of the smooth
lift must come from actual \(\mathcal O\)-valued characters, the
available quotient of the relative obstruction space is
\[
\operatorname{Obs}_{\mathrm{allowed}}=H^2J/\delta W.
\]
Exactness of (1) gives
\[
0\longrightarrow
\frac{H^1D}{W+\operatorname{im}(H^1C\to H^1D)}
\longrightarrow \operatorname{Obs}_{\mathrm{allowed}}
\longrightarrow \ker(H^2C\to H^2D)
\longrightarrow0.
\tag{4}
\]
Thus even vanishing of the absolute obstruction space need not remove
every relative direction using only changes of an all-orders smooth
character. Formula (4) describes obstruction *spaces*: it does not
assert that the obstruction of an arithmetic object is nonzero.

If the smooth character is required to remain the chosen finite-order
Teichmüller lift, its allowed variation space is smaller still (zero
when that lift is fixed). Conversely, constructing one-step lifts
with freely varying smooth restrictions requires a separate argument
for compatible higher lifts. The distinction explains why local
absolute Ext vanishing, fixed-boundary extension, and transfer of the
given finite-order microline are different assertions.

The underlying sheaf-theoretic calculation is developed in
[the stratified obstruction note](stratified_microlocal_deformation_obstructions.md).
An independent positive mechanism that kills actual scalar defects,
without making their obstruction space zero, is the determinant
identity in [the multiplicative preprojective lifting note](multiplicative_preprojective_witt_lifting.md).
