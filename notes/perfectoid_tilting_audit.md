# Perfectoid tilting and the missing ambient sheaf

August 29, 2026. This investigates the proposal to extend coefficients very ramifiedly and then tilt. It establishes a local inverse-limit mechanism and refutes a particular naive global refinement. It does not rule out a geometric perfectoid approach and does not prove the general dyadic parity theorem.

## 1. The exact comparison that tilting provides

Write `A=Z_2`, `k=F_2`, `N=X_R×S^1`, and `Q=P/2P`. Choose a perfectoid extension `K/Q_2` containing compatible roots of two. Put `O=O_K`, `O^flat=O_{K^flat}`, and choose `t∈O^flat` with `t^sharp=2`. Then

\[
O^\flat/(t)\simeq O/(2),\qquad
O^\flat=\varprojlim_{\mathrm{Frob}} O/(2).
\]

These are the standard tilting identities; the sharp map is multiplicative, not additive. Tilting also identifies perfectoid spaces and their étale sites. Such a site equivalence transports local systems with the **same coefficient ring**; it is not an additive conversion from `K`-vector spaces to `K^flat`-vector spaces. See [Scholze, Lemma 3.4 and Theorems 1.9–1.11](https://www.math.uni-bonn.de/people/scholze/PerfectoidSpaces.pdf).

The transferred reduction of the existing sheaf is exactly

\[
(P\otimes_A O)/2
\quad\rightsquigarrow\quad
Q\otimes_k O^\flat/(t).
\]

All maps and compositions transfer, but the full-period operator becomes zero. Its obvious lift `Q⊗_k O^flat` still has zero period. Its microlocalization is

\[
O^\flat_S[1]\longrightarrow\mu(Q\otimes_k O^\flat)
\longrightarrow O^\flat_S
\xrightarrow{\alpha\otimes1}O^\flat_S[2],
\qquad \alpha=[R]\bmod2.
\]

For a finite CW complex `S`, a nonzero `α` remains nonzero under this coefficient extension. Thus this canonical coefficient-level construction retains the obstruction and the two microlocal degrees.

The distinction is particularly simple for the period: an additive functor into a characteristic-two category sends `2 id` to zero. What is needed is a new period operator that becomes a **nonzero formal parameter**, not an additive image of `2 id`.

## 2. A genuine field-of-norms local construction

Let

\[
e_n=2^n,\quad O_n=\mathbf Z_2[\zeta_{2^{n+1}}],\quad
R_n=O_n/(2)\simeq k[x_n]/(x_n^{e_n}),\quad x_n=\zeta_{2^{n+1}}-1.
\]

The inclusion `R_n→R_{n+1}` sends `x_n` to `x_{n+1}^2`. Frobenius on `R_{n+1}` lands in that subring, so it induces the surjection

\[
f_n:R_{n+1}\longrightarrow R_n,\qquad x_{n+1}\longmapsto x_n.
\]

Consequently

\[
\varprojlim_n(R_n,f_n)\simeq k[[T]].
\]

One must not dismiss this limit merely because each `O_n/(2)` has bounded thickness in the absolute normalization `v(2)=1`. Frobenius changes that normalization between levels, and the inverse limit really recovers a power-series parameter.

On a line with one fixed front, let the sheaf have stalk `R_n`, future restriction identity, and past restriction multiplication by `x_n`. The maps `f_n` give compatible sheaf maps. The limit has local restriction

\[
k[[T]]\xrightarrow{T}k[[T]],
\]

whose normalized microstalk is `k` in degree zero. At finite level the extra kernel is `k x_n^{e_n-1}`; its transition to the preceding level is zero, whereas the cokernel maps are identities. This explicitly explains how the unwanted microlocal degree disappears in a compatible local limit.

## 3. The natural full-circle refinement is pro-zero

The preceding one-wall model does not describe the whole refined harmonic sheaf on a fixed circle. Already for a rank-one constant norm, refinement produces fronts at every `j/e_n`.

Let `E_n` be this rank-one circle model. It has stalk `R_n` on each chamber and front, the front stalk is identified with the future chamber, and its past restriction at the `j`th front is `u_{n,j}x_n`, with `u_{n,j}∈R_n^×`. Allowing these units includes the cyclotomic period-seam identification.

Consider any `f_n`-semilinear sheaf map

\[
\psi_n:E_{n+1}\longrightarrow E_n.
\]

On each chamber of the finer stratification it is `v↦a_j f_n(v)` for some `a_j∈R_n`.

At an old front, commutation with restriction gives

\[
x_n\bigl(f_n(u_{n+1,j})a_{\mathrm{past}}
-u_{n,j/2}a_{\mathrm{future}}\bigr)=0.
\]

Since `ann(x_n)=(x_n^{e_n-1})⊂(x_n)` and all units have residue one,

\[
a_{\mathrm{past}}\equiv a_{\mathrm{future}}\pmod{x_n}.
\]

At a newly inserted front, the target is locally constant; compatibility instead gives

\[
a_{\mathrm{future}}
=x_n f_n(u_{n+1,j})a_{\mathrm{past}}.
\]

Thus the coefficient immediately after each new front is zero modulo `x_n`. Old and new fronts alternate, so the first congruence propagates this vanishing to every chamber. Front-stalk maps have the same coefficient as their future chamber. Every stalk map of `ψ_n` is therefore divisible by `x_n`.

An `ℓ`-fold composite has every stalk coefficient divisible by `x_n^ℓ`, because all coefficient transition maps send the next uniformizer variable to the preceding one. Hence the transition morphism

\[
E_{n+e_n}\longrightarrow E_n
\]

is zero. Any such inverse system is pro-zero, so its ordinary inverse limit and derived homotopy limit both vanish.

This is a counterexample to the **particular global Frobenius-semilinear refinement construction**, even in an étale rank-one case where an ambient simple sheaf exists by the polynomial-circle formula. It is not a counterexample to the desired theorem or to every perfectoid strategy.

## 4. Tilting arbitrary lattice representations is not automatic either

Matrix multiplication involves addition. For example, with

\[
U(a)=\begin{pmatrix}1&a\\0&1\end{pmatrix},
\qquad U(a)U(b)=U(a+b),
\]

entrywise sharp cannot preserve the group law. In particular `U(1)^2=U(2)` in characteristic zero, while `U(1)^2=I` in characteristic two.

There is a stronger finite-group example. Take the semisimple `Q_2`-representation of `C_4` whose generator acts by

\[
\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

Over a perfectoid `K` containing `i`, use the invariant eigenlattice, on which the generator is `diag(i,-i)`. Modulo two it is the scalar matrix `i I`. Transfer this matrix to `O^flat/(t)`. If `b∈O^flat` lifts the image of `i-1`, then `v(b)=v(t)/2`.

A lift of this lattice representation to `O^flat` would have generator

\[
G-I=bI+tH=b\bigl(I+(t/b)H\bigr).
\]

The right side is invertible over `K^flat`, since `v(t/b)>0`. But `G^4=I` in characteristic two requires `(G-I)^4=0`, a contradiction. The argument persists after further perfectoid extension.

The standard original `Z_2`-lattice has a different reduction, which does admit a constant `F_2` lift. Thus this example excludes functorial preservation of arbitrary lattice data, not the possibility of choosing different data adapted to the spectral geometry.

There is a positive exception: for monomial matrices in a fixed basis, retain the permutation and send each nonzero entry `a` to `T^{v_2(a)}`. No sum occurs in multiplication, so this gives a representation over `F_2((T))` with the same affine apartment action. This elementary special case needs no perfectoid theory.

## 5. Ramification and almost mathematics do not automatically prove parity

Normalize `v(2)=1`. The layers through length `e_n` in `O_n` have valuation thickness at most one. The first sign-sensitive layer has length `e_n+1`, and lies just beyond that threshold. Enlarging `e_n` does not itself construct this layer. Section 2 explains why a compatible Frobenius limit would be a genuine additional mechanism; Section 3 shows that the natural global sheaves do not provide it.

For a mixed-characteristic perfectoid field containing all two-power roots of unity, consider the map of constant coefficient groups

\[
\mathbf F_2\longrightarrow O_K^\times,\qquad 1\longmapsto-1.
\]

For `c=[R]∈H^2(S;Z)`, its reduced class maps to zero in `H^2(S;O_K^×)` if and only if `c` is even modulo integral torsion. Indeed, evaluation on an integral two-cycle `Z` is `(-1)^{<c,Z>}`. This detects the free part. Conversely, if all pairings are even, the universal-coefficient theorem puts the reduced class in `Ext^1(H_1(S;Z),F_2)`. The image of this Ext group vanishes because every required two-power root of `-1` exists in `O_K^×`.

Thus infinite ramification removes the torsion ambiguity in the sign test, but an odd integral pairing still evaluates to the nontrivial element `-1`.

For the canonical tilted residual sheaf, `α⊗1` generates a free `O^flat` summand in `H^2(S;O^flat)` when `α≠0`. It is not almost zero. Conversely, one can lose the boundary sign by using too weak an almost quotient: in `O_K/I_{>1}`, where `I_{>1}={a:v(a)>1}`, the element `2` is nonzero but annihilated by the maximal ideal. An almost trivialization of this boundary layer therefore cannot imply parity. Finite generation alone does not repair the loss: `O_K/𝔪` is a nonzero cyclic almost-zero module.

## 6. A precise sufficient lift suggested by the perfectoid idea

Here is a concrete sufficient condition, stronger than mere coefficient extension. Let `B=Z_2[[u]]`. Construct a `B`-linear sheaf `P~` on the **same** `N`, with the prescribed single-phase singular support, such that:

1. Its specialization along `u↦2` is `P`.
2. Its full-period continuation is multiplication by `u`.
3. Its normalized local microlocal model on the smooth spectral surface is `B --u→ B`, with the given grading and uniform local models.

Then

\[
F=\widetilde P\otimes_B^L\mathbf F_2[[u]]
\]

is an actual ambient `F_2`-sheaf complex with microstalk

\[
\operatorname{Cone}(u:\mathbf F_2[[u]]\to\mathbf F_2[[u]])
\simeq\mathbf F_2.
\]

The rank-one microlocal local system is constant because `F_2^×={1}`. Thus this lift supplies the desired `F`. Equivalently, a compatible system of such sheaves over `F_2[u]/u^n`, on fixed charts with the prescribed support, would suffice for the equal-characteristic limit construction.

Perfectoid theory suggests a ring in which to seek this deformation:

\[
A_{\inf}=W(O^\flat),\qquad
\theta:A_{\inf}\to O_K,\qquad
A_{\inf}/2=O^\flat.
\]

The Teichmüller element `[t]` specializes to `2` under `θ` and to the nonzero `t` modulo two. These standard constructions are discussed in [Bhatt–Morrow–Scholze, §§1 and 3](https://people.mpim-bonn.mpg.de/scholze/integralpadicHodge.pdf).

Ordinary base change of `P` to `A_inf` keeps period `2`, so is insufficient. One would need a deformation with period `[t]`, preserving the microlocal geometry. Even that would have mod-two microstalk `O^flat/(t)`, not `F_2`; a suitable discrete-parameter descent or another finite-rank extraction must also be proved.

No theorem checked here constructs this period-compatible lift from an arbitrary topological `Q_2`-representation. In particular, the prismatic comparison in [Bhatt–Scholze, Corollary 3.8 and Remark 3.9](https://www.math.uni-bonn.de/people/scholze/PrismaticCrystals.pdf) concerns additional arithmetic/geometric settings and distinguishes integral local systems up to isogeny from general unbounded pro-étale local systems.

## 7. A genuine equivariant perfectoid geometry to investigate

There is a concrete geometric construction that avoids trying to tilt vector-space coefficients. Let `H=μ_{2^∞}` over `F_2`, and let `H~` be its universal cover under multiplication by two. This is a sheaf of `Q_2`-vector spaces, represented formally in characteristic two by

\[
\operatorname{Spf}\mathbf F_2[[T^{1/2^\infty}]].
\]

Its canonical mixed-characteristic lift has preperfectoid generic fiber; after base change to a perfectoid field and strong completion, one obtains a perfectoid space. These facts are [Scholze–Weinstein, Proposition 3.1.3, Corollary 3.1.5, Example 2.3.12 and Proposition 2.3.6](https://people.mpim-bonn.mpg.de/scholze/Moduli.pdf).

For `V=Q_2^r`, form the `Q_2`-vector sheaf

\[
\mathcal E(V)=V\otimes_{\mathbf Q_2}\widetilde H_K.
\]

Choosing a basis identifies this with an `r`-fold product; the tensor description is basis-independent and gives a genuine `GL(V)` action. Thus `ρ` gives an action on a perfectoid space, and geometric tilting transports that action.

The point is that the group structure on the tilted space is not addition in a characteristic-two vector space. In the coordinate `T`, with `|T|<1`, it is

\[
T\oplus U=T+U+TU,\qquad
[2](T)=T^2,\qquad [-1](T)=\frac{T}{1+T}.
\]

The square map is invertible on the perfected open unit disc. In particular, neither the operator `[2]` nor `[-1]` has disappeared. More generally, a matrix `(a_{ij})∈GL_r(Q_2)` acts by

\[
1+T_i'=\prod_j(1+T_j)^{a_{ij}},
\]

using two-adic binomial powers and the available two-power roots.

This also realizes building norms pointwise. For a complete algebraically closed valued extension of `K^flat`, define

\[
\nu_H(h)=\log_2 v(T(h))+c,\qquad \nu_H(0)=+\infty,
\]

where `c` is any fixed normalization. If `a=2^m u∈Q_2^×`, with `u∈Z_2^×`, then `[u](T)` has leading coefficient one and all its other terms have strictly higher valuation. Therefore

\[
\nu_H([a]h)=v_2(a)+\nu_H(h),\qquad
\nu_H(h\oplus h')\geq\min(\nu_H(h),\nu_H(h')).
\]

If a building norm `ν` on `V` is split by `e_i` with weights `a_i`, extend it to the points of `E(V)` by

\[
\nu_{\mathcal E}\Bigl(\sum_i e_i\otimes h_i\Bigr)
=\min_i\{a_i+\nu_H(h_i)\}.
\]

This is independent of the splitting basis. Indeed, for another splitting basis `f_j=Σ_i m_{ij}e_i` of weights `b_j`, one has `b_j=min_i(a_i+v_2(m_{ij}))`. The ultrametric inequality gives one comparison between the two displayed minima; applying it to the inverse change of basis gives the reverse comparison.

Consequently the harmonic norms define `ρ`-equivariant families of valuation balls, and `[2]` takes the ball at threshold `t` to the ball at threshold `t+1`. In split coordinates these are polydisc inequalities

\[
v(T_i)\geq 2^{t-c-a_i}.
\]

When the radii lie in the relevant value group, these are the usual perfectoid affinoid polydisc domains. Arbitrary real closed radii should instead be treated as valuation subsets or by systems of admissible-radius neighborhoods; no blanket claim of rational representability for arbitrary real radii is intended.

There is also an important Tate marking. Take `K=C_2`, and let `ε=(1,ζ_2,ζ_4,...)` represent a generator of the Tate module inside the universal cover. The canonical inclusion of the rational Tate module is part of [Scholze–Weinstein, Proposition 3.4.2(v)](https://people.mpim-bonn.mpg.de/scholze/Moduli.pdf). In the tilted coordinate,

\[
v(\epsilon-1)=\lim_n 2^n v(\zeta_{2^n}-1)=2.
\]

Taking `c=-1` above makes `ν_H` restrict to the usual two-adic valuation on `Q_2(1)`. Therefore the marked subgroup

\[
V\otimes_{\mathbf Q_2}\mathbf Q_2(1)\hookrightarrow\mathcal E(V)
\]

recovers the original harmonic norm on `V`, independently of the choice of a Tate generator (changing it multiplies by a two-adic unit). Intersecting the norm balls with this subgroup recovers the lattice filtration, with the same choice of strict or weak inequalities as in its definition. In particular the discrete lattice phases need not be guessed: they are supplied by the Tate marking. Using strict inequalities throughout gives open perfectoid domains, as unions of admissible-radius polydiscs.

What is **not** constructed is a suitable `F_2`-cohomology sheaf of these domains that has exactly the prescribed single-phase singular support and rank-one microstalks. Ordinary cohomology or an arbitrary choice of compactly supported cohomology cannot be assumed to have these properties. In particular, a continuous family of balls does not by itself supply the integer-phase lattice jumps. This provides actual equivariant geometry to investigate, not yet the desired `F`.

**Conclusion.** The local inverse-limit mechanism is real, and there is a genuine equivariant perfectoid geometric object carrying the norm data. Passing to a perfectoid coefficient field alone does not supply the global compatible sheaves or the required nonzero period. Extracting the prescribed ambient simple sheaf from this geometry remains unproved.
