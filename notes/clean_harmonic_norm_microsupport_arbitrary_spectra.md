# Clean arithmetic norm microsupport for arbitrary spectral cycles

5 September 2026. This is a local theorem about the **actual** norm sheaf
of a harmonic building map. It removes smoothness, normality, and
generic-multiplicity-one hypotheses from the clean-support conclusion of
[harmonic_lattice_microsupport.tex](harmonic_lattice_microsupport.tex).
It does not construct complex coefficients, a microdifferential comparison,
or a quantization lattice.

## 1. Hypotheses and statement

Let \(K\) be a non-Archimedean local field of characteristic zero,
\(A\) its valuation ring, \(\varpi\) a uniformizer, and \(k\) its finite
residue field. Normalize \(v_K(\varpi)=1\). Put \(V=K^r\).

Let \(B\) be a small complex ball of dimension one or two. Suppose

\[
 u:B\longrightarrow\mathcal B^{\mathrm{enl}}(\mathrm{GL}(V)),
 \qquad x\longmapsto\nu_x,
\]

is a continuous locally energy-minimizing pluriharmonic norm map.
Thus \(\nu_x(cv)=v_K(c)+\nu_x(v)\). Use the building's Euclidean metric;
locally it is uniformly equivalent to

\[
 d_\infty(\nu,\nu')=\sup_{v\ne0}|\nu(v)-\nu'(v)|.
\]

Assume its usual spectral coefficients define a finite holomorphic
Lagrangian cycle in \(T^*B\), with total generic degree \(r\). This is the
spectral cycle supplied by the standard harmonic-building construction
in the projective application. Denote its reduced support by \(Y\).

On an apartment-regular open set, a constant norm basis gives

\[
 \nu_x\!\left(\sum_i c_i e_i\right)
   =\min_i\{v_K(c_i)+a_i(x)\},
 \qquad \lambda_i=2\partial a_i,
 \qquad da_i=\operatorname{Re}\lambda_i.
 \tag{1}
\]

We retain this normalization throughout.

The strict lattice sheaf on \(B_{\mathbb R}\times\mathbb R\) is

\[
 \mathcal P_{(x,t)}=\{v\in V:\nu_x(v)>t\}.
 \tag{2}
\]

More precisely, its sections are locally constant \(V\)-valued sections
satisfying this condition. It obeys
\(\mathcal P_{(x,t+1)}=\varpi\mathcal P_{(x,t)}\); statements about its
support can therefore use height modulo one.

**Theorem.** After shrinking around \(x_0\in B\), the following hold.

1. At every phase \(t_0\), the nonzero microsupport of \(\mathcal P\)
   in the cotangent fiber over \((x_0,t_0)\) consists of finitely many
   positive rays. Their spatial covectors are precisely the spectral
   covectors carrying that phase, as specified below. In particular
   there are no extra vertical-in-the-base covector directions at a
   collision or branch point.

2. Write the local reduced spectral support as a finite union of
   irreducible analytic representatives \(Y_a\), with generic cycle
   multiplicities \(m_a\). For each \(Y_a\), there is a continuous weak
   holomorphic primitive \(H_a\) of the Liouville form, normalized at its
   distinguished point. There is a finite multiset \(C_a\) of constants
   in \(\mathbb R/\mathbb Z\), with total multiplicity \(m_a\), such that

   \[
   \begin{split}
   \operatorname{SS}(\mathcal P)\setminus0
    =\bigcup_{a,\ c\in C_a}\bigl\{&
       (\pi(q),\,c+\operatorname{Re}H_a(q);
          -\tau\operatorname{Re}\ell(q),\,\tau):\\
       &q\in Y_a,\quad \tau>0\bigr\}.
   \end{split}
   \tag{3}
   \]

   Here heights are read modulo one, \(\ell(q)\) is the tautological
   covector at \(\pi(q)\), and repeated entries in \(C_a\) do not change
   the set on the right. Different irreducible germs may have different
   constants, including when they meet.

3. The sheaf is real-constructible. On the reduced étale spectral locus,
   the generic microstalk at the front with constant \(c\) is a copy of
   \(k^{d_{a,c}}\), in the ordinary local Morse degree, where \(d_{a,c}\)
   is the multiplicity of \(c\) in \(C_a\). Thus
   \(\sum_c d_{a,c}=m_a\).
   No assertion about the rank or concentration of singular microstalks
   is made.

4. At an isolated central norm phase, the ordinary residue
   \(F=\mathcal P/(L_+)\), between adjacent constant lattices, has zero
   central stalk, finite-dimensional \(k\)-stalks, and the same nonzero
   microsupport in that phase window. Its central cosphere fiber is
   finite, even for singular or multiple spectral cycles.

The phrase in part 1 excludes additional rays such as
\((\xi,0)\) with \(\xi\ne0\). The ray \(dt\), corresponding to the
actual zero spectral covector, is allowed. Smoothness of the
Legendrian in (3) is not asserted.

The proof has four separate ingredients: a finite-coefficient cone
estimate, actual building splitting, regularity off the reduced
spectral discriminant, and local phase continuation.

## 2. The cone estimate does not require constructibility in advance

Suppose \(\nu\) is \(L\)-Lipschitz in \(d_\infty\). Then

\[
 \operatorname{SS}(\mathcal P)
 \subset\{(x,t;\xi,\tau):\tau\ge0,\ |\xi|\le L\tau\}.
 \tag{4}
\]

Here is the finite argument, included to indicate exactly where
finiteness of the residue field enters. On a small product neighborhood
choose a constant lattice \(\Lambda\) and \(N\) with

\[
 \varpi^N\Lambda\subset\mathcal P\subset\varpi^{-N}\Lambda.
\]

The quotient \(Q=\varpi^{-N}\Lambda/\varpi^N\Lambda\) is a finite
\(A\)-module as a set. Put
\(F=\mathcal P/\varpi^N\Lambda\subset Q_{\mathrm{constant}}\).
For every submodule \(D\subset Q\), membership of a finite set of lifted
generators gives an open set

\[
 U_D=\{D\subset F_{(x,t)}\}
     =\{t<h_D(x)\},\qquad
 h_D(x)=\min_j\nu_x(v_j).
\]

Every \(h_D\) is \(L\)-Lipschitz. The finite augmented bar complex

\[
 C_n=\!\!\bigoplus_{D_0\subsetneq\cdots\subsetneq D_n\subset Q}
              (D_0)_{U_{D_n},!}
 \longrightarrow F
 \tag{5}
\]

is a resolution. At a stalk its indexing poset is the submodule poset
of \(F_{(x,t)}\), with terminal object \(F_{(x,t)}\); consequently the
augmented complex is exact. The arrows are the submodule inclusion
when deleting the first entry, identities at intermediate entries,
and extension-by-zero maps when deleting the last entry.

A strict Lipschitz subgraph has the cone bound (4): it is invariant
locally under the downward cone
\(\{(v,s):s<-L|v|\}\), whose opposite polar is the displayed cotangent
cone. The usual sheaf cone criterion applies before any constructibility
assertion. One primary formulation is Schapira,
[*Topologies and sheaves on causal manifolds*,
Lemmas 2.3–2.4](https://arxiv.org/abs/2505.10364).
Finite \(A\)-modules have finite free resolutions because \(A\) is a
DVR, so the same bound holds with coefficients \(D_0\). It passes
through (5) and through the constant lower lattice to \(\mathcal P\).

Thus (4) uses neither a simple microstalk nor a pre-existing
constructible stratification. There is no prime restriction.

## 3. Actual derivative-flat splitting, and fixed norm blocks

The analytic input is Gromov–Schoen,
[*Harmonic maps into singular spaces and p-adic superrigidity*](https://numdam.org/item/PMIHES_1992__76__165_0.pdf):

- Lemma 6.2, pp. 221–223, describes the union of tangent-cone apartments
  containing the derivative flat as a totally geodesic product.
- Theorem 6.3(ii), p. 223, puts the **entire image** of a sufficiently
  small domain ball in this product. The flat component is smooth
  harmonic and carries the first derivative. The remaining component
  has order greater than one at the center, or is constant.
- Their local gradient estimate, Theorem 2.4, together with that order
  bound makes the residual Lipschitz constants tend to zero on shrinking
  balls. Their proof on p. 229 explicitly uses this consequence.
- If the whole first derivative is zero, the same estimate applies to
  the whole map; a locally constant map is harmless.
- Theorem 6.4 supplies a dense apartment-regular locus whose complement
  has real Hausdorff codimension at least two.

The last statement does not alone make the singular locus discrete
on a curve. No such inference is used here.

One must still translate this metric product into blocks in the fixed
vector space \(V\). At a lattice vertex represented by \(\Lambda\),
a small building neighborhood is the cone of weighted flags in
\(\Lambda/\varpi\Lambda\), together with the scalar coordinate.
A generic direction in the derivative flat and its opposite give
opposite partial flags. Their intersections give a decomposition

\[
 \Lambda/\varpi\Lambda=\bigoplus_\beta W_\beta,
 \tag{6}
\]

indexed by distinct coordinate-weight functionals on the derivative
flat. Every apartment containing that flat respects both flags and
therefore respects (6). All nearby norms in the local product
consequently split under (6).

Choose arbitrary compatible lattice lifts
\(\Lambda=\bigoplus_\beta\Lambda_\beta\).
They split the actual nearby norms, not just their tangent cones.
Indeed, in a \(d_\infty\)-ball of radius less than \(1/2\), the value
of a vector is determined by its leading valuation layer and the
weighted filtration on its nonzero residue. Residues in different
\(W_\beta\) cannot cancel, while higher valuation layers cannot change
this leading value. Hence the value of a sum of block vectors is the
minimum of their values.

At a nonvertex, use the fixed periodic lattice chain of the central
norm. Shrink to less than half the minimum positive cyclic gap of
its distinct phases. Different central layers stay ordered; apply
(6) inside each graded piece and lift compatibly with the chain.
In a specified central phase window, the other layers contribute
only constant lattice pieces.

The resulting fixed vector-space blocks realize a local product of
norm buildings. The derivative-flat contribution to each block is
a scalar smooth height \(a_\beta(x)\). After replacing \(t\) by
\(t-a_\beta(x)\), that block is a norm sheaf whose Lipschitz constants
tend to zero as the neighborhood shrinks.

Apply (4) in these coordinates and intersect the resulting bounds at
the center. At any \((x_0,t_0)\) only the rays

\[
 \tau\bigl(dt-da_\beta(x_0)\bigr),\qquad\tau>0,
 \tag{7}
\]

can occur, for blocks active at that phase. At an inactive phase
the lattice sheaf is locally constant.

To identify these with spectral covectors, approach \(x_0\) through
the dense apartment-regular locus. The flat contribution in block
\(\beta\) tends to \(da_\beta(x_0)\), and every residual contribution
tends to zero. The multiset of regular spectral covectors therefore
tends to the derivative-weight multiset, with block multiplicities.
Continuity of the holomorphic characteristic coefficients gives the
same limiting multiset for the spectral cycle. The real-part
identification between complex and real cotangent bundles consequently
identifies \(da_\beta(x_0)\) with the real part of the corresponding
spectral covector.

This proves the finite-direction assertion independently of phase
continuation, normality, or multiplicity one.

## 4. Regularity away from the reduced spectral discriminant

Choose a proper analytic subset \(D\subset B\) so that over
\(B^\circ=B\setminus D\), the reduced spectral support is étale and
smooth, its sheets have distinct cotangent values, and every sheet
has its fixed cycle multiplicity. Such a \(D\) exists because the
reduced finite spectral map is generically étale in characteristic
zero. On a curve, shrink so that \(D\) contains at most the central
point; identically repeated roots have been removed in forming the
reduced support.

Fix \(x\in B^\circ\). Its distinct spectral values are exactly the
distinct derivative weights of Section 3. The fixed norm splitting
therefore groups the nearby representation into blocks indexed by
these distinct eigenforms, possibly further separated by their central
phases. In each block all spectral roots are the
same holomorphic one-form, repeated with its multiplicity.

Separate each enlarged block building into its scalar height and its
projective building. On the dense apartment-regular locus, the
projective block energy is a positive constant multiple of

\[
 \sum_i\left|da_i-\frac{1}{m_\beta}\sum_j da_j\right|^2.
 \tag{8}
\]

It is zero, because the block eigenforms are identical. The exceptional
set has measure zero by Gromov–Schoen's codimension bound. The projected
block map is locally Lipschitz, so its energy is zero and it is constant
on the connected neighborhood.

Only the scalar block heights can vary. They are harmonic functions,
and a fixed norm basis for each constant projective block makes the
whole map apartment-valued locally. Thus \(u\) is apartment-regular
everywhere over \(B^\circ\).

It would be incorrect to declare the **whole residual factor** from
Section 3 constant: Euclidean directions in the block center,
orthogonal to the original derivative flat, can still vary. Formula
(8) eliminates precisely the projective block factors, which is all
that is required.

In particular the spectral discriminant, rather than an unsupported
claim about dimension-zero closed sets, gives the punctured-disk
regularity needed in the curve case.

## 5. Weak primitives and the finite phase multisets

Work near one of the finitely many points of \(Y\) over \(x_0\).
Choose small irreducible analytic representatives \(Y_a\) and then
shrink \(B\) so that the finite spectral preimage is covered by these
representatives. They can be chosen with connected dense open parts

\[
 Y_a^\circ=Y_a\cap\pi^{-1}(B^\circ).
\]

Here one uses the usual connectedness of the regular locus of an
irreducible complex analytic germ after deleting a proper analytic
subset. Equivalently, pass to its local normalization and delete the
inverse image of the discriminant; this avoids any assumption that
the original ring is normal.

D'Agnolo–Kashiwara,
[*On quantization of complex symplectic manifolds*,
Lemma 2.5.1 and Proposition 2.5.3](https://arxiv.org/pdf/1008.5273),
give a continuous local primitive \(H_a\) of the Liouville form,
holomorphic on \(Y_a^{\mathrm{reg}}\) and on the normalization, with
\(H_a(q_a)=0\). Its complex contact graph is analytic and projects
homeomorphically to \(Y_a\), biholomorphically over the regular locus.
Normality and isolated singularities are not hypotheses of this result.

By Section 4 the norm map is apartment-regular over \(B^\circ\).
For the root labeled by \(q\in Y_a^\circ\), take the norm phases of
its block, with their multiplicities. This is an intrinsic multiset
of \(m_a\) elements of \(\mathbb R/\mathbb Z\): the norm's filtration
jumps do not depend on the chosen apartment basis. Every height in
this block has derivative \(\operatorname{Re}\lambda_a\). Consequently

\[
 \{\text{phases above }q\}-\operatorname{Re}H_a(q)
 \tag{9}
\]

is locally constant as a finite multiset. Connectedness makes it one
fixed multiset \(C_a\).

Individual entries of a repeated-root block need not be labeled.
Their possible permutation around a loop does not affect (9).
Nor is a primitive assumed on the base ball for an individual
multivalued eigenform. The primitive lives on the spectral germ.
On a curve this can alternatively be checked with Puiseux coordinates
\(z=w^N\): each eigenform pulls back to a holomorphic one-form with a
single-valued primitive on the \(w\)-disk.

The real graph of \(c+\operatorname{Re}H_a\) is subanalytic. Indeed it
is the real-part projection of the finite analytic contact graph,
locally restricted to a relatively compact neighborhood. On its
dense smooth part the contact equation is

\[
 dt-\operatorname{Re}\lambda=0.
\]

Taking its positive conification therefore gives a subanalytic
Lagrangian subset of \(T^*(B_{\mathbb R}\times\mathbb R/\mathbb Z)\).
There are only finitely many \(a\) and \(c\).

This constructs the right-hand side of (3). It does not flatten that
graph by an ambient smooth contact transformation. The weak primitive
can fail to extend to an ambient holomorphic or smooth function.

## 6. Equality of microsupport, including the singular fibers

Over \(B^\circ\), the apartment formula (1) gives

\[
 \mathcal P_{(x,t)}
   =\bigoplus_i
       \varpi^{\lfloor t-a_i(x)\rfloor+1}A e_i.
 \tag{10}
\]

Its nonzero microsupport is exactly the positive conormals to the
labeled fronts. A jump of multiplicity \(d\) has nonzero microstalk
\(k^d\), with the usual local Morse shift. Different spectral roots
give different spatial covectors even when their phases coincide.

At a singular base point, Section 3 gives the possible rays (7).
Keep direction and phase paired: choose an active block \(\beta\)
at \((x_0,t_0)\), choose \(x_n\in B^\circ\) tending to \(x_0\), and
choose an apartment weight in this same fixed central-chain block.
Continuity of the norm filtration keeps its phase tending to \(t_0\).
The residual gradient estimate makes its cotangent value tend to the
derivative weight of \(\beta\).

The associated spectral points have, by finiteness of the projection,
a convergent subsequence \(q_n\to q\) in one of the \(Y_a\). The finite
list \(C_a\) permits a further subsequence with one fixed constant.
Continuity of \(H_a\) and of the tautological covector shows that the
paired limit is exactly a point on the right-hand side of (3).
This proves the microsupport inclusion there.

For clarity, continuity of norm phases used here is stronger than
continuity of a freely chosen norm basis and does not require such a
basis. Around a central norm, its distinct jump values modulo one
have disjoint small windows. Sup-norm closeness keeps the number of
jumps in each window, counted by residue dimensions, equal to the
dimension of that central graded piece and keeps all its values close
to the central phase. This follows directly by preserving the strict
inequalities at the endpoints of the windows. The same argument
applies to each fixed block of Section 3.

Conversely, every point of each right-hand graph is a limit of its
points over \(B^\circ\), because \(Y_a^\circ\) is dense and \(H_a\)
is continuous. Those regular front points lie in microsupport by
(10). Closedness of microsupport gives the reverse inclusion in (3).

Thus no extra direction is hidden at a singular spectral point.
This is an estimate for the full actual sheaf, not an inference from
its generic microstalk rank.

The set in (3) is subanalytic and Lagrangian. The subanalytic
isotropic-microsupport criterion in Kashiwara–Schapira,
*Sheaves on Manifolds*, Section 8.4, now gives weak real
constructibility. The stalks of \(\mathcal P\) are finite free
\(A\)-modules, so it is real-constructible. This argument uses
constructibility only after proving the microsupport bound.

## 7. The actual finite-field residue and the inertia application

Fix a central jump \(\theta\) modulo one. Choose
\(I=(\theta-\delta,\theta+\delta)\), of length less than one and
containing no other central jump. Set

\[
 L_-=\mathcal P_{(x_0,\theta-\delta)},\qquad
 L_+=\mathcal P_{(x_0,\theta+\delta)}.
\]

After shrinking the spatial ball and moving the endpoints into collars,
continuity gives

\[
 \varpi L_-\subset L_+\subset\mathcal P\subset L_-.
\]

Both \(L_-\) and \(L_+\) are constant sheaves on the selected
neighborhood when used as the respective bounds. Hence

\[
 F=\mathcal P/(L_+) \subset (L_-/L_+)_{\mathrm{constant}}
 \tag{11}
\]

is an ordinary finite-dimensional \(k\)-sheaf. It is the full constant
quotient in the lower collar and zero in the upper collar. At the
central point \(m=(x_0,\theta)\), strictness in (2) gives

\[
 F_m=0.
\]

The constant lower submodule in (11) has zero nonzero microsupport,
so (11) preserves the nonzero microsupport of \(\mathcal P\).
Its central cosphere fiber is the finite set specified by (3), with
at most \(r\) elements.

This verifies the formerly conditional **finite actual cosphere fiber**
hypothesis in Section 6 of
[the arbitrary-rank orbicurve inertia criterion](arbitrary_rank_orbicurve_local_inertia_criterion.md)
for these harmonic norm maps.

For example, suppose an honest finite-order operator \(U^m=1\)
acts equivariantly over \(z\mapsto\zeta_m z\) on a curve chart,
and every spectral covector over \(z=0\) is nonzero. The induced
action on the just-proved actual finite cosphere fiber is free:
the spatial covector is multiplied by \(\zeta_m^{-1}\), while
the height covector is fixed. The zero-stalk Sato splitting and
full-period norm-filtration argument in that companion note
therefore apply in every residue characteristic. They give a free
\(A[\langle U\rangle]\)-lattice and hence equal characteristic-zero
multiplicities of all cyclic characters. No diagonalization of
the residue representation is used.

The hypotheses here retain the actual equivariant norm family and
an honest finite-order linear lift. The conclusion does not follow
from an abstract invariant characteristic polynomial alone.

## 8. Scope of the new result

For a fixed semisimple local system on a smooth projective surface,
the norm sheaf already descends to \(X_{\mathbb R}\times\mathbb R/\mathbb Z\)
by the representation and the valuation-period identification. Applying
the theorem in local trivializations therefore proves its global real
constructibility and clean microsupport. No new gluing choice is needed
for this arithmetic sheaf. This does not give uniform ordinary-sheaf
bounds as the representation or spectral cycle varies.

Established here:

- arbitrary spectral singularities, intersecting components and
  generic multiplicities are compatible with the exact support
  formula (3) for the actual arithmetic norm sheaf;
- actual central phase residues are bounded ordinary
  real-constructible \(k\)-sheaves, have zero central stalk, and have
  finite cosphere fibers;
- the argument uses a finite residue field but imposes no lower bound
  on its characteristic.

Not established here:

- singular microstalks are simple, or even concentrated in one degree;
- a faithful character of \(k^\times\) lifts the full finite-field
  object or its extension maps to characteristic zero;
- the real Legendrian graph is ambient-contact-equivalent to a
  height-zero symplectic skeleton;
- any regular microdifferential, untwisted deformation-quantization,
  global integral-lattice, or pointwise Riemann–Roch comparison.

In particular this strengthens the arithmetic **input** to the
spectral-realization problem. It does not by itself solve
arithmetic-to-complex transfer or prove \(d_y=0\).
