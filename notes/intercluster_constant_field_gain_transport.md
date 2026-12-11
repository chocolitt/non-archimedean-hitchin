# Real-gain transport through an intercluster branch packet

September 2, 2026.

Inside one fixed Milnor packet, a constant base vector can transport
the full space of maps between two distinct source clusters while
preserving every intrinsic real-gain filtration. In fact, the gain
increases at a uniform linear rate. Both clusters may be ramified.
No lift of the base vector field to the ramified spectral cover is
required.

Write \(k=\mathbb F_2\), \(B=k[[t]]\), and \(K=k((t))\).
The filtration is the one in intrinsic_real_gain_filtration.md.

The argument uses the actual cohomology subsheaves in their fixed
bottom vector spaces. Merely assigning increasing weights to a
changing collection of arbitrary thimble bases would not be enough.

## 1. The constant vector and the separating speeds

Let \(y_a\ne y_b\) lie over \(x_0\). Choose small disjoint source
blocks over a base neighborhood \(U\), with fixed Milnor models
\[
 W_a\subset V_a,\qquad W_b\subset V_b,
\]
and their periodic lattices \(F^a,F^b\). The ambient spaces \(V_a,V_b\)
are the cohomology of fixed lower comparison domains and therefore
have their actual constant trivializations on \(U\).
Write \(\xi_a^0,\xi_b^0\) for the central cotangent vectors.
Embeddedness gives \(\xi_a^0-\xi_b^0\ne0\).

Fix \(\cos\theta>0\). In local holomorphic base coordinates choose
a constant real vector \(Q\) such that
\[
 (\xi_a^0-\xi_b^0)(Q)=e^{i\theta}c,\qquad c>0.                 \tag{1}
\]
A nonzero complex covector maps the real tangent space surjectively
onto \(\mathbb C\), so this choice is possible.

After shrinking \(U\), every difference between a covector in block
\(a\) and one in block \(b\) evaluates on \(Q\) in any prescribed
sufficiently small cone about \(e^{i\theta}c\).
In particular its real part is uniformly positive.
More precisely, choose real constants \(\beta<\alpha\) so that
\[
 \operatorname{Re}\xi_b(Q)<\beta<\alpha
                 <\operatorname{Re}\xi_a(Q)                  \tag{2}
\]
for every spectral point in the respective blocks above \(U\).
This follows by placing \(\alpha,\beta\) strictly between the two
central real evaluations in (1), then shrinking. The inequalities
are uniform and include ramification points.

Let \(x(r)=x+rQ\) be a positive-time base segment contained in \(U\).
For a fixed constant ambient map \(M:V_b\otimes K\to V_a\otimes K\),
define
\[
 M\in I_d(F^b,F^a)_x
 \quad\Longleftrightarrow\quad
 M(F^b_s(x))\subset F^a_{s+d}(x)\quad\text{for every }s.
                                                               \tag{3}
\]

**Transport theorem.** If (3) holds at \(r=0\), then
\[
 M\in I_{d+(\alpha-\beta)r}(F^b,F^a)_{x(r)}
 \qquad(r\ge0).                                               \tag{4}
\]
If the initial inclusions hold on an open entrance region, (4)
holds on its positive flowout as a condition on whole sheaf
neighborhoods. In particular transport preserves every fixed
\(I_d\).

## 2. Monotonicity of the actual Milnor cohomology spaces

The basic inclusions are
\[
 \begin{split}
 F^b_{s+\beta r}(x(r))&\subset F^b_s(x),\\
 F^a_s(x)&\subset F^a_{s+\alpha r}(x(r)).
 \end{split}                                                   \tag{5}
\]
These are inclusions in the fixed ambient vector spaces, with the
actual lower-cohomology trivializations.

Here is a microlocal proof that includes ramification. Fix a real
height \(s\), and pull \(W_a\) back along
\[
 r\longmapsto (x(r),s+\alpha r).
 \]
Every nonzero covector of \(W_a\) is a positive multiple of
\((-\operatorname{Re}\xi_a,ds)\). Its evaluation on this curve is
\[
 \alpha-\operatorname{Re}\xi_a(Q)<0.
 \]
The curve is therefore noncharacteristic and the pulled-back
constructible sheaf has microsupport only in the negative cotangent
direction. It remains a subsheaf of the constant space \(V_a\).

A constructible subsheaf of a constant vector space on an interval,
with microsupport only in the negative direction, has increasing
stalk subspaces. To check this at a jump, let \(A_0\) be the stalk
at the jump and \(A_-,A_+\) the two neighboring values.
The absence of the positive covector says that the generization
\(A_0\to A_-\) is an isomorphism. Both generizations are the actual
inclusions in the constant space; hence \(A_-=A_0\subset A_+\).
There are finitely many jumps on a compact interval.
Thus
\[
 W_a(x,s)\subset W_a(x(r),s+\alpha r).                         \tag{6}
\]

For block \(b\), the analogous evaluation is
\(\beta-\operatorname{Re}\xi_b(Q)>0\). The absence of the negative
covector identifies the jump stalk with the right-hand value.
Consequently
\[
 W_b(x(r),s+\beta r)\subset W_b(x,s).                          \tag{7}
\]
Strictness of (2) is exactly what makes this argument
noncharacteristic even at a branch point. No differentiable
labeling of individual branches is assumed.

Periodization is coefficientwise:
\[
 F^\nu_s=
 \left\{\sum_nt^nv_n:v_n\in W_\nu(x,s-n)\right\},
 \qquad \nu=a,b.
 \]
Applying (6)--(7) at each height \(s-n\) proves (5).

## 3. The same maps from relative cohomology

The inclusions above can also be obtained from maps of the actual
sublevel pairs. This identifies their transport without choosing
new thimble bases.

Write a generating family for block \(a\) as \(P_a(x,z)\) on its
fixed compact Milnor tube \(D_a\). On the critical locus,
\(\partial_QP_a=\xi_a(Q)\). Put
\[
 G_r(z)=\operatorname{Re}P_a(x(r),z)-\alpha r .
 \]
At every critical point of \(G_r\), including a degenerate one,
\[
 \partial_rG_r>0                                             \tag{8}
\]
uniformly by (2). The fixed-tube construction has no boundary
critical events in the relevant value band.
Shrink the flow box so all shifted phase windows and the fixed
lower reference remain within the chosen regular collars.

Choose a smooth time-dependent phase vector field \(Z_r\), tangent
to every boundary face of \(D_a\), so that
\[
 \partial_rG_r+d_zG_r(Z_r)>0                                 \tag{9}
\]
in that value band. Here is the elementary construction. Near the
compact critical set take \(Z_r=0\), using (8). Away from it,
\(d_zG_r\ne0\), so an appropriate multiple of a phase gradient
achieves (9). At a boundary stratum use its tangent gradient,
which is nonzero by the fixed-tube boundary condition. The same
construction in corner coordinates is tangent to every adjacent
face. A finite partition of unity preserves tangency and the
strict inequality. The vector field may be chosen zero near the
fixed lower comparison domain \(K_-\), which lies strictly below
the value band.

Let \(\Psi_r:D_a\to D_a\) be its isotopy, fixing \(K_-\).
Inequality (9) prevents a normalized level from crossing downward,
and gives, for every level \(s\) in the relevant window,
\[
 \Psi_r^{-1}
 \{\operatorname{Re}P_a(x(r),z)\le s+\alpha r\}
 \subset
 \{\operatorname{Re}P_a(x,z)\le s\}.                          \tag{10}
\]
Outside the window the cohomology image is already constantly
\(V_a\) or zero.

Restriction in cohomology along (10), followed by the identification
induced by \(\Psi_r\), commutes with restriction to \(K_-\).
It therefore gives the inclusion of image spaces (6) inside the
same \(V_a\). For block \(b\), replace \(\alpha\) by \(\beta\);
the critical derivative is negative. Reverse (9)--(10), and
cohomology restriction gives (7).

Thus these are actual maps of the fixed sublevel cohomology
diagrams. The auxiliary phase isotopies are a way to prove the
inclusions, not extra choices of the ambient transport:
that transport is the identity in the already fixed spaces
\(V_a,V_b\).

## 4. Gain increases for every constant map

Apply (5) to the initial condition (3):
\[
 \begin{split}
 M\bigl(F^b_{s+\beta r}(x(r))\bigr)
 &\subset M(F^b_s(x))\\
 &\subset F^a_{s+d}(x)\\
 &\subset F^a_{s+d+\alpha r}(x(r)).
 \end{split}
 \]
Replace \(s+\beta r\) by the arbitrary height \(q\).
The last target becomes
\(F^a_{q+d+(\alpha-\beta)r}(x(r))\), proving (4).
This works for the full space of constant \(K\)-linear maps,
including all their formal \(t\)-coefficients.

The proof can be applied simultaneously to every trajectory in a
small flow box. Thus it proves preservation of \(I_d\) as a sheaf
condition, rather than only at an isolated pair of endpoints.
For example, a map whose initial gain is at least \(d\) becomes
zero in the layer \(I_d/I_{d'}\) once
\((\alpha-\beta)r>d'-d\). With a strict margin this vanishing
holds on a whole terminal collar.

## 5. Picard--Lefschetz changes and the precise scope

An internal Picard--Lefschetz change cannot create a component
of lower intrinsic gain in this transport. Equations (5)--(10)
are statements in the fixed cohomology spaces before a thimble
basis is chosen. If two bases are adapted to the actual real
filtration, their change preserves that filtration. The
entrywise gain test in an adapted splitting therefore agrees
with (3), and every nonzero component satisfies (4).

A basis adapted to a different complex sector need not split
the actual real filtration. Attaching the critical real heights
to such a basis and reading its matrix entries can give an
incorrect apparent gain. That computation does not contradict
the intrinsic inclusion proved here.

The theorem covers distinct central source points, including
packets where either or both projections ramify. It does not
cover a pair coalescing to the same source point, where the
central cotangent difference vanishes.

Finally, the constant field \(Q\) in (1) generally does not satisfy
\(\operatorname{Im}(e^{-i\theta}dZ(Q))=0\) for every nearby pair.
It preserves and increases real gain, but it need not keep an
individual root on its exact \(\theta\)-alignment hypersurface.
Passing between packets also requires the actual full model
comparisons; these preserve the intrinsic filtration by
conjugation. Neither this lemma nor a change of thimble basis
assigns the missing global complex action labels or establishes
the global compatibility of the branch response.
