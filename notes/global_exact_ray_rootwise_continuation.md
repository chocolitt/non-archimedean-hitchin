# Global finite-time continuation of exact-ray root paths

September 2, 2026.

The local finite action coordinate supplies rootwise paths through
arbitrary ramification. The weighted-length compactness theorem
then makes these paths complete for every prescribed finite
increase of action, from a compact collection of genuinely
labelled positive initial points.

This is a path-existence theorem. It does not choose a continuous
family of paths or construct continuation of a coefficient sheaf.

## 1. The action cover and the statement

Let \(X\) and \(Y\) be compact smooth complex surfaces, with
\(Y\) connected, and let
\[
 \pi:Y\longrightarrow X,\qquad Y\subset T^*X
\]
be finite and embedded. Assume its complex Liouville form
\(\lambda_Y\) is closed. Set
\[
 P=(Y\times_XY)_{\mathrm{red}},\qquad q:P\to X,
 \qquad
 \ell(y_t,y_s)=\xi(y_t)-\xi(y_s),\qquad
 a=\|\operatorname{Re}\ell\|.
 \tag{1}
\]
Choose a Hermitian metric on \(X\). Embeddedness gives
\[
                         a^{-1}(0)=\Delta_Y.
 \tag{2}
\]

Use the genuine connector cover \(\widehat P\to P\): over
\((y_t,y_s)\), retain the homology class of a connector in \(Y\)
from \(y_s\) to \(y_t\), together with its integral circle shift.
Its local transition functions take values in
\(H_1(Y;\mathbf Z)\oplus\mathbf Z\). Equivalently this is the
cover pulled back from the endpoint-connector cover of
\(Y\times Y\), with the extra discrete integer factor.
There is a holomorphic action function
\[
 Z:\widehat P\longrightarrow\mathbf C,\qquad
 Z=\int_{\text{connector}}\lambda_Y+m,\quad m\in\mathbf Z,
 \qquad dZ=\ell\,dq.
 \tag{3}
\]
The action is locally the difference of two holomorphic primitives
plus a constant. The covering labels have the discrete topology,
even if their complex periods are dense.

Write
\[
 \Gamma=
 \left\{\int_\gamma\lambda_Y:\gamma\in H_1(Y;\mathbf Z)\right\}
       +\mathbf Z.
 \tag{4}
\]
At every point of \(\widehat P\) above \(\Delta_Y\), the value of
\(Z\) belongs to \(\Gamma\).
Choose \(\theta\) with
\[
 \cos\theta>0,\qquad
          \Gamma\cap e^{i\theta}\mathbf R_{>0}=\varnothing.
 \tag{5}
\]
Such angles exist because \(\Gamma\) is countable.

**Theorem.** Let \(K\subset\widehat P\) be compact and carried
by finitely many lifted endpoint-chart frames. Assume
\[
  \operatorname{Im}(e^{-i\theta}Z)=0,\qquad
  r_0\le \operatorname{Re}(e^{-i\theta}Z)\le r_1
          \quad\text{on }K,\qquad 0<r_0\le r_1<\infty.
 \tag{6}
\]
For every \(T<\infty\) and every initial point in \(K\), there is
a continuous path \(\widehat p:[0,T]\to\widehat P\) such that
\[
 Z(\widehat p(u))=Z(\widehat p(0))+e^{i\theta}u.
 \tag{7}
\]
It is a finite concatenation of the proper local action-coordinate
lifts below. Its base projection is piecewise \(C^1\), and, for
a constant \(C\) depending only on the finite base atlas and the
metric,
\[
 a(p(u))\,\|x'(u)\|\le C,\qquad
 \int_0^T a(p(u))\|x'(u)\|\,du\le CT,
 \quad p=\operatorname{pr}(\widehat p),\quad x=qp.
 \tag{8}
\]
The path can start on any prescribed normalization branch of
\(P\); an existing finite admissible prefix can also be continued.
Inside each coordinate segment the lift is real analytic except
at finitely many Puiseux branch times.

For fixed \(K,T\), all finite prefixes used in this construction
have relatively compact endpoint set in \(\widehat P\).
Its closure is separated from the diagonal. In particular there
is \(a_*(K,T)>0\) on that closure, and the projected paths can all
be taken Lipschitz with constant \(C/a_*(K,T)\).

## 2. A uniform cost constant before diagonal separation

Take finitely many holomorphic coordinate charts of \(X\), with
inner charts covering \(X\) and outer charts extending past their
compact closures. Coordinate norms and the Hermitian metric are
uniformly comparable on the outer charts. Write
\[
                       \ell=b_1dx_1+b_2dx_2.
\]
There is a constant \(c>0\), depending only on these charts, such
that at every point off the diagonal one coordinate component
satisfies
\[
                         |b_j|\ge c\,a.
 \tag{9}
\]
Relabel the coordinates so it is \(b_1\). Around the chosen point,
shrink the source neighborhood until
\[
                         |b_1|\ge (c/2)a>0.
 \tag{10}
\]
All proper representatives below are chosen inside this
neighborhood and over the fixed outer base chart.

The [local action-coordinate lemma](finite_action_coordinate_lifts.md)
gives a finite flat proper representative for
\[
             \Phi=(Z-Z(p_0),x_2-x_2(p_0)).
 \tag{11}
\]
A straight lift with \(dZ/du=e^{i\theta}\) and fixed \(x_2\)
satisfies, through its branch times,
\[
             \frac{dx_1}{du}=\frac{e^{i\theta}}{b_1(p(u))},
                    \qquad\frac{dx_2}{du}=0.
 \tag{12}
\]
If \(\kappa\) bounds the relevant real coordinate-vector norms
on the fixed outer charts, (10) gives
\[
                    a(p(u))\|x'(u)\|\le 2\kappa/c=:C.
 \tag{13}
\]
This constant is uniform even when the initial pair approaches
the diagonal. The radius of a permissible proper representative
need not be uniform there.

Fix the family of all such sufficiently small proper
representatives, with (10), once and for all. Call a finite
concatenation of their lifted straight action segments
*admissible*. Every initial point off the diagonal has such
segments, through any prescribed normalization branch. Every
subsegment and concatenation retains the same cost bound (13).
The coordinate allowed to vary may change between consecutive
segments; the projected path is permitted a corner there.

## 3. Compactness of all prefixes, without assuming completeness

For fixed \(K,T\), let \(R_T\) be the set of endpoints of all
admissible finite prefixes starting in \(K\) and having total
action time \(u\le T\). Include prefixes of length zero.
This definition does not assume that any prefix reaches \(T\).

Each such prefix has weighted projected length at most \(CT\).
It also has finite ordinary projected length: it uses finitely
many compact local segments on which the denominator in (12)
is a unit. Its finitely many Puiseux branch times cause no
problem for the weighted path integral.

The [weighted-length finiteness theorem](finite_source_weighted_period_compactness.md)
therefore applies to the entire set of these prefixes. It gives
only finitely many endpoint connector labels in a fixed finite
system of local frames. Consequently
\[
                         K_T:=\overline{R_T}
 \tag{14}
\]
is compact in \(\widehat P\).

This use of compactness requires no lower bound for \(a\).
The weighted theorem already absorbs arbitrarily shallow
excursions near the diagonal into a single exact connector
neighborhood. Thus (14) has been obtained before any appeal to
the generic angle.

On \(R_T\), and hence on \(K_T\), continuity of \(Z\) gives
\[
 \operatorname{Im}(e^{-i\theta}Z)=0,\qquad
 r_0\le\operatorname{Re}(e^{-i\theta}Z)\le r_1+T.
 \tag{15}
\]
If \(K_T\) contained a point over \(\Delta_Y\), its action would
belong to \(\Gamma\) by (3)--(4), and (15) would place it on the
forbidden positive ray in (5). Thus \(K_T\) is disjoint from
the lifted diagonal. Equations (2) and (14) now imply
\[
                         a_*(K,T):=\min_{K_T}a>0.
 \tag{16}
\]

Notice the order: the uniform cost constant gives compactness;
the exact action and generic angle then exclude the diagonal;
only then is a positive lower covector bound obtained.

## 4. A common next-step size on the compact reachable closure

At each point of \(K_T\), choose a proper representative from
the family fixed in Section 2,
\[
                     \Phi_j:V_j\longrightarrow D_j^w\times D_j^v.
 \tag{17}
\]
Choose a smaller target polydisc
\[
                     D_j^{\prime w}\times D_j^{\prime v}
                         \Subset D_j^w\times D_j^v
 \tag{18}
\]
whose inverse image contains the given point. The inner inverse
images form an open cover of \(K_T\); take a finite subcover.
Let
\[
  \delta_j=\operatorname{dist}
       (\overline{D_j^{\prime w}},\partial D_j^w)>0,
             \qquad \delta=\tfrac12\min_j\delta_j>0.
 \tag{19}
\]
For any point in an inner inverse image, the action segment of
length at most \(\delta\), in direction \(e^{i\theta}\) with the
second coordinate fixed, stays compactly inside the corresponding
outer target.

The local lemma lifts this segment through any prescribed source
branch. Properness prevents escape along the segment. This
remains true when the line with fixed second coordinate lies
inside the discriminant: normalize its reduced inverse-image
curve and lift there.

Starting from any admissible prefix of length \(u<T\), choose an
inner chart containing its endpoint and extend it by
\[
                          \min\{\delta,T-u\}.
 \tag{20}
\]
The extended prefix is still admissible, so every one of its
intermediate endpoints belongs to \(R_T\) by definition. Repeating
(20) reaches \(T\) after at most \(\lceil T/\delta\rceil+1\)
additional segments. In particular infinitely many decreasing
step lengths are unnecessary.

For each compact action segment, the normalized curve is proper
and finite over a disc. It encounters only finitely many branch
values there. Consequently the resulting path has finitely many
Puiseux branch times and finitely many chart-change corners.
Equations (13) and (16) give the claimed Lipschitz bound for its
base projection.

## 5. Prescribed incoming normalization branches

If one wants to retain a normalization branch throughout the
argument, run it on
\[
        \widehat{P^\nu}:=P^\nu\times_P\widehat P.
 \tag{21}
\]
The map \(\widehat{P^\nu}\to\widehat P\) is finite and proper.
Normal complex surfaces are Cohen--Macaulay, so the finite maps
\(q\nu\) and \(\Phi\nu\) have the same flatness and pure-curve-slice
properties used in the local lemma.

Take the compact inverse image of \(K\), and choose the desired
initial normalization point.
Every prefix projects to a prefix already covered by the
weighted-length theorem. Its endpoint closure in (21) lies in
the compact inverse image of \(K_T\). The same finite inner/outer
chart argument supplies continuation there.

Inside one fixed coordinate segment an incoming normalized
curve branch can be continued through each branch value.
At a chart change the path may turn and choose a new curve
through the same normalization point. Projecting to \(P\)
never jumps between unrelated endpoint pairs.

## 6. What the theorem supplies

The original real action increases by
\[
              \operatorname{Re}Z(T)-\operatorname{Re}Z(0)
                              =T\cos\theta.
 \tag{22}
\]
Thus the weighted cost is at most \(C/\cos\theta\) times this
increase. The initial labels are actual connector labels, and
every continuation preserves their analytic continuation; no
replacement of the complex period group by its real part is
used.

This proves finite-time existence and finite-label compactness
for individual exact-ray root paths through arbitrary
ramification. Different outgoing lifts need not agree.
There is no assertion of a continuous choice in the initial
point, a root-independent vector field, compatible packet maps,
or a cochain homotopy. Those coefficient-level constructions
must use the full Milnor data in addition to this geometric
continuation theorem.
