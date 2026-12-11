# Local quadrant pairs and their complex-action limitation

September 2, 2026.

Quadrant pairs give an actual local constructible complex on a
two-dimensional action plane. Their lower collars recover the two
one-dimensional Milnor models, and source duality followed by
convolution has the expected graph normalization. However, even the
graph output has singular rays along the edges of a quadrant.
Avoiding the complex periods with a ray does not avoid those edges.
Thus this construction does not provide the point-singularity
complex-action object needed for the proposed global propagation.

## 1. An actual family of relative pairs

Write \(k=\mathbf F_2\), let \(n=\dim_{\mathbf R}U\), and fix
\(\cos\theta>0\). The real-linear coordinates

\[
 h(\zeta)=\operatorname{Re}\zeta,\qquad
 \eta(\zeta)=\operatorname{Im}(e^{-i\theta}\zeta)
\]

identify the complex value plane with \(\mathbf R^2\).

Take an admissible holomorphic Milnor family \(S_x\), with \(m\)
phase variables and isolated critical points, on a proper tube
\(M_x\to D\). Choose \(D\) to be a rectangle in the \((h,\eta)\)
coordinates, with every critical value in a smaller interior
rectangle. The phase-boundary strata are required to map
submersively to the value rectangle; the remaining boundary
faces come from the edges of \(D\). This is the boundary
condition used below, not a conclusion from finiteness of the
critical locus.

For parameters \((a,b)\) in the interior rectangle put

\[
 A_x(a)=\{h(S_x)\le a\},\qquad
 B_x(b)=\{\eta(S_x)\le b\},
\]

and define

\[
 \boxed{\quad
 G_S(x,a,b)=
 R\Gamma\bigl(M_x,A_x(a)\cup B_x(b);k\bigr)[m].
 \quad}
 \tag{1}
\]

This is a sheaf-theoretic definition, not just an assignment
of stalks. Let \(Q\) be the relatively open set

\[
 Q=\{(x,z,a,b):h(S_x(z))>a,\ \eta(S_x(z))>b\}
\]

in the product of the proper phase family with the action
plane. Extend \(k_Q\) by zero and take its proper direct image
to \(U\times\mathbf R^2\), shifted by \([m]\). The triangle for
the complementary closed subset identifies its stalk with
(1). Proper constructible direct image makes \(G_S\) a
constructible complex. No assertion that it is concentrated
in degree zero is needed for this definition.

## 2. Collars and elementary tests

Choose \(b_-\) below every critical eta height. The cap
\(B_x(b_-)\) contains no critical point. It and its
intersection with \(A_x(a)\) are trivial fibrations over
nonempty contractible value regions. Excision therefore gives

\[
 R\Gamma(M_x,A_x(a)\cup B_x(b_-);k)
       \xrightarrow{\sim}R\Gamma(M_x,A_x(a);k).
 \tag{2}
\]

Thus the lower \(b\)-collar is \(W_h\). The analogous lower
\(a\)-collar is \(W_\eta\). On their common corner the
identification is exactly the single-block cap-union
comparison in
[the one-dimensional convolution note, Section 7](local_difference_sheaf_convolution.md).

If \(a\) exceeds all critical \(h\)-values, the complementary
upper-right region in \(D\) has no critical value. Its inverse
image is a trivial fibration over a product of two half-open
intervals. The compactly supported cohomology of that base
is zero. Consequently \(G_S=0\) on this upper \(a\)-collar,
and likewise on the upper \(b\)-collar. These collar
identifications extend (1) to the full action plane, constantly
along the lower collars and by zero along the upper collars,
without adding artificial transitions at the chosen bounds.

For a graph phase \(H(x)\), with no phase variable, (1) is
exactly

\[
 G_H=k_{\{a<h(H),\ b<\eta(H)\}}.
 \tag{3}
\]

For a single nondegenerate holomorphic Morse critical point,
the same formula holds after the shift \([m]\), with its
rank-one Milnor coefficient. Here is the stalk calculation.
If the critical value is outside \(A(a)\cup B(b)\), that
union is a nonempty contractible critical-free cap. Its
inverse image has the homotopy type of the regular Milnor
fiber, and relative cohomology is \(k[-m]\). If the critical
value belongs to the union, contraction of the cap to a
neighborhood of that value gives zero relative cohomology.
Membership includes equality; hence both inequalities in
(3) are strict.

For the Airy cubic on a full small Milnor tube, the same
calculation can be checked using its degree-three branched
cover of the value disc. A cap containing respectively zero,
one, or two of its simple branch values has inverse image
with respectively three, two, or one contractible components.
Thus (1), shifted by \([1]\), has ranks two, one, or zero
according to the number of critical values strictly in the
complementary upper-right region. At the merged cubic
critical value the jump has rank two. This is a test of the
relative pairs; it does not identify their spatial extension
maps with a direct sum of graph sheaves.

For a general supplied finite family, the construction is
retained in the derived category. An assertion of ordinary
concentration would require the corresponding relative
handle or cohomological argument for those particular
quadrant pairs; the one-dimensional concentration assertion
alone is not substituted for it.

## 3. Singular support of the quadrant model

On the full phase/action space the two inequalities defining
\(Q\) have independent differentials, because they use
separate action coordinates. Their positive conormals are

\[
 \alpha(da-dh(S))+\beta(db-d\eta(S)),
 \qquad \alpha,\beta\ge0.
 \tag{4}
\]

For a nonzero such covector to descend through phase
projection, its phase component must vanish:

\[
 (\alpha h+\beta\eta)(d_zS)=0.
 \tag{5}
\]

The real functional \(\alpha h+\beta\eta\) is nonzero when
\((\alpha,\beta)\ne(0,0)\). Since \(d_zS\) is complex linear,
(5) implies \(d_zS=0\).

There is no additional contribution from a phase-boundary
stratum: restriction of (5) to that stratum still forces the
functional to vanish, since the value map is submersive
there. A value-domain boundary edge also gives no contribution
in the interior parameter window. The action inequality
normal to that edge cannot be active there, while the other
value coordinate is a submersion on the edge. At a corner of
the value rectangle neither inequality is active.

It follows by the proper direct-image estimate that
\(SS(G_S)\setminus0\) has action component
\((\alpha,\beta)\) in the closed positive quadrant, and

\[
 \xi=-(\alpha h+\beta\eta)(\lambda_y),\qquad
 d_zS(y)=0.
 \tag{6}
\]

If both \(\alpha,\beta\) are positive then
\((a,b)=(h(S(y)),\eta(S(y)))\). If only \(\alpha\) is
positive, only \(a=h(S(y))\) is forced, with
\(b\le\eta(S(y))\); the analogous statement holds on the
other face. In particular, the support condition is
facewise, not a statement that every nonzero covector is
based at a critical-value point.

The locally bounded spectral covectors and the independence
of \(h,\eta\) also imply that there is no nonzero
singular-support covector with zero action component.

The sheaf-calculus estimates used here are the
noncharacteristic tensor estimate and proper direct image;
see
[Schapira, Section 3.2](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/Newspaces.pdf#page=23).
The explicit boundary conditions above are what make this
application proper and remove the phase-domain boundary.

## 4. Source duality and two-dimensional convolution

Let \(\operatorname{rev}(x,u)=(x,-u)\), now for
\(u\in\mathbf R^2\), and let \(m\) add the two action
coordinates over \(U\). Define

\[
 \mathcal A_s=\operatorname{rev}^{-1}D(G_s)[-n],
 \qquad
 \mathcal K_0=Rm_!
      (\mathcal A_s\boxtimes_U G_t).
 \tag{7}
\]

Translate the result by
\(c_\gamma=(h(P_\gamma),\eta(P_\gamma))\):

\[
 \mathcal K_\gamma(x,z)=\mathcal K_0(x,z-c_\gamma).
 \tag{8}
\]

For graphs, source duality changes the open lower-left
quadrant into a closed upper-right quadrant shifted by
\([2]\). On each addition fiber the two real coordinates
independently give the one-dimensional calculation from the
preceding note. The fiber cohomology vanishes if either
coordinate produces a closed half-line. If both produce
open half-lines, it is \(k[-2]\), cancelling \([2]\).
Therefore

\[
 \boxed{\quad
 \mathcal K_\gamma=
 \operatorname{Hom}(V_s,V_t)\otimes
 k_{\{a\ge h(Z_\gamma),\
       b\ge\eta(Z_\gamma)\}},
 \qquad Z_\gamma=H_t-H_s+P_\gamma.
 \quad}
 \tag{9}
\]

Both endpoints are closed. In general (7) remains a
constructible complex; no graph-fiber argument is used to
discard possible higher cohomology of the input quadrant
models.

The infinite ends of (7) require a little more care than
the one-dimensional convolution. In coordinates \((x,z,u)\)
with \(v=z-u\), the integrand vanishes when either \(u\)
coordinate is sufficiently negative. When \(u_1\to+\infty\)
with \(u_2\) finite, both inputs reduce to their
one-dimensional eta models. This is not a constant tail
in all the remaining variables. Compactification of this
face can consequently contribute action covectors with
\(\alpha=0,\beta\ge0\). The analogous second face can
contribute \(\beta=0,\alpha\ge0\). At the corner where both
coordinates tend to \(+\infty\), the input is a constant
local system in the base/action variables and gives no
nonzero output covector.

Using these collar descriptions in the proper
compactification, together with the one-dimensional
calculation on the faces, gives

\[
 (\alpha,\beta)\in\mathbf R_{\ge0}^2\setminus\{0\},
 \qquad
 \xi=(\alpha h+\beta\eta)
                 (\lambda_{y_s}-\lambda_{y_t})
 \tag{10}
\]

for every nonzero output covector. In the interior
\(\alpha,\beta>0\), the complete action value is
\(Z_\gamma\). On the axes, (10) does not impose equality
of both action coordinates.

Since a nonzero real part of a complex multiple detects a
complex-linear covector, \(\xi=0\) in (10) implies
\(\lambda_{y_s}=\lambda_{y_t}\). As before, turning this
interior statement into one about pushforward along the base
requires properness or separately controlled spatial
boundary conditions.

## 5. The unavoidable edge counterexample

Take equal source and target graph phases. For a period
\(P_\gamma\), (9) reduces to a constant coefficient space
times the closed quadrant with corner
\((h(P_\gamma),\eta(P_\gamma))\). Its singular support has
the edge

\[
 a=h(P_\gamma),\qquad b>\eta(P_\gamma),\qquad
 (\alpha,\beta)=(\alpha,0),\quad \alpha>0.
 \tag{11}
\]

Suppose \(h(P_\gamma)>0\) and \(\eta(P_\gamma)<0\). Then the
positive ray \(\{(a,0):a>0\}\) crosses (11), although the
period point does not lie on that ray. Such signs are
compatible with choosing an angle that avoids all nonzero
period directions.

Thus even after base projection, the quadrant object can
have nonzero conormal directions along entire rays issuing
from period points. The conclusion that pure action
covectors require equal spectral covectors does not imply
that singularities occur only at period points. Generic
angle avoidance of the periods does not make propagation
along the positive ray noncharacteristic for this object.

This failure already occurs for graph phases and cannot be
repaired by an Airy calculation or by ordinary-degree
concentration. A constructible complex on the complex
action plane with singularities only at actual complex
critical values would be a different construction.

## 6. Naturality and scope

Phase-coordinate changes and admissible common-domain
comparisons that respect the complex value map induce maps
of the full quadrant pairs and hence canonical maps of
\(G_S\). Actual stable comparisons of these full pairs do
the same. Supplying only separate comparisons of the two
one-coordinate filtrations is insufficient to assert their
compatibility with every union pair in (1).

Given actual input isomorphisms, duality, reversal, tensor
product, and \(Rm_!\) make (7) functorial, with the source
comparison used contravariantly. The functors preserve all
supplied composition and cocycle identities. They do not
supply missing full-pair comparisons or global descent.

The construction therefore verifies a local
two-coordinate relative-cohomology model and its
stationary-covector bound. Its edge singularities prevent
it from serving, by itself, as the proposed complex-action
refinement based on avoiding isolated period points.
