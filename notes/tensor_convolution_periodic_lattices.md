# Tensor convolution of two periodic lattice quantizations

This gives an ordinary lattice sheaf for a product of two spectral varieties
whose lattice sheaves have already been constructed.  In particular, the
rank-two construction gives a rank-four construction for the product of two
ramified spectral curves, including their transverse branch crossings.

Put \(k=\mathbb F_2\), \(B=k[[t]]\), and \(K=k((t))\).  The circle is
\(\mathbb R/\mathbb Z\).  We use the strict convention
\[
 L_h(s)=t^{\lfloor s-h\rfloor+1}B,\qquad L_h(s+1)=tL_h(s).       \tag{1}
\]
Thus the increasing-circle holonomy of the ambient local system is
\(t^{-1}\).  The geometric period map is multiplication by \(t\).

## 1. Inputs and statement

For \(i=1,2\), suppose we have a smooth finite embedded holomorphic
Lagrangian \(Y_i\subset T^*X_i\), of degree \(r_i\), and a circle primitive

\[
 f_i:Y_i\longrightarrow\mathbb R/\mathbb Z,\qquad
 df_i=\operatorname{Re}\lambda_i.
\]

Suppose the ordinary sheaf \(F_i\subset E_i\) is an already constructed
periodic Milnor lattice quantization.  Concretely, \(E_i\) is a rank-\(r_i\)
\(K\)-local system on \(X_i\times S^1\), with scalar circle holonomy
\(t^{-1}\), and the stalks of \(F_i\) form a decreasing strict periodic
lattice filtration in it.  Locally, after separating the finitely many
central phase blocks and choosing fixed lattice frames, these are the
periodizations of

\[
 W_i\otimes_k B+tV_{i,B}\subset V_{i,B},
 \qquad V_{i,B}=V_i\otimes_kB.                                  \tag{2}
\]

Here \(W_i\subset \(V_i\)_{U_i\times\mathbb R}\) is the ordinary reduced
sublevel cohomology sheaf of a holomorphic Milnor generating family.  It
equals \(V_i\) sufficiently far below the critical values and is zero
sufficiently far above them.  Extension by those constant values produces
no extra front.  These local descriptions are properties of the actual
inputs; no new choice of comparisons between generating-family charts is
assumed.  They hold for the sheaves constructed in
`rank_two_nonintersecting_wall_construction.md`.

**Product theorem.** There is a canonical ordinary lattice sheaf

\[
 F_1\mathbin{\widehat\star}F_2\subset E_\Sigma
 \quad\hbox{on }X_1\times X_2\times S^1                         \tag{3}
\]

of rank \(r_1r_2\), quantizing

\[
 Y_\Sigma=Y_1\times Y_2\subset T^*(X_1\times X_2),
 \qquad f_\Sigma=f_1+f_2.
\]

Its nonzero microsupport is precisely the positive conic lift of this
spectral variety and primitive, and its normalized microstalk sheaf is
\(k_{Y_\Sigma}\).  The construction is functorial in isomorphisms of the
input lattice sheaves, associative, and symmetric.  The hat in (3) is
only notation for the periodic lattice operation: its stalks are finite
free \(B\)-modules, so a further tensor-product completion is unnecessary.

## 2. The ambient local system and the explicit lattice

Let

\[
 a:X_1\times X_2\times S^1\times S^1
       \longrightarrow X_1\times X_2\times S^1,
 \qquad a(x_1,x_2,s_1,s_2)=(x_1,x_2,s_1+s_2).
\]

The local system \(E_1\boxtimes_KE_2\) has trivial holonomy on the kernel
circle of \(a\): its two factors contribute \(t^{-1}\) and \(t\).
It therefore descends to a rank-\(r_1r_2\) local system \(E_\Sigma\).
One can specify the descent without any quotient choices.  If
\(A_i=E_i|_{X_i\times\{0\}}\), then

\[
 E_\Sigma=(A_1\boxtimes_K A_2)\boxtimes_K\mathcal L_{t^{-1}},
\]

using the multiplicative structure of the rank-one character local
system \(\mathcal L_{t^{-1}}\) on \(S^1\).

In the resulting common ambient fiber, the required lattice is

\[
 \boxed{\quad
 L_\Sigma(x_1,x_2,s)
 =\sum_{u+v=s} L_1(x_1,u)\otimes_B L_2(x_2,v).
 \quad}                                                        \tag{4}
\]

The sum uses real phase lifts.  Replacing \((u,v)\) by \((u+n,v-n)\)
does not change a summand.  Replacing \(s\) by \(s+1\) multiplies the
result by \(t\), so (4) is well defined on the circle with the required
period structure.

For the stalk calculation, split each periodic lattice chain into a
basis with weights \(h_{i\alpha}\).  The elementary identity

\[
 \min_{u+v=q}\bigl(\lfloor u\rfloor+\lfloor v\rfloor+2\bigr)
       =\lfloor q\rfloor+1                                     \tag{5}
\]

gives

\[
 L_\Sigma(s)=\bigoplus_{\alpha,\beta}
 t^{\lfloor s-h_{1\alpha}-h_{2\beta}\rfloor+1}
 B(e_{1\alpha}\otimes e_{2\beta}).                             \tag{6}
\]

For example, write \(q=m+c\), \(0\leq c<1\), and choose the fractional
part of \(u\) strictly larger than \(c\); this attains the minimum in
(5).  The argument also covers an integral \(q\), so the strict value at
the front has not been lost.  Formula (6) proves finite freeness and the
sum of the primitive phases.  Formula (4), rather than a choice of a
splitting basis, makes the construction intrinsic.

## 3. Why the formula defines an ordinary sheaf

There is a useful sheaf-cohomology verification of (4).  Put
\(M=F_1\boxtimes_BF_2\subset a^{-1}E_\Sigma\).  The inclusion and the
orientation of the kernel circle give a morphism of ordinary sheaves

\[
 R^1a_*M\longrightarrow
 R^1a_*a^{-1}E_\Sigma\simeq E_\Sigma.                           \tag{7}
\]

This map is injective, and its image has exactly the stalks (4).
Indeed, proper base change reduces the assertion to the kernel circle.
Split both input chains at the fixed base points.  For one pair of
weights put \(q=s-h_1-h_2=m+c\), \(0\leq c<1\), and use
\(r=u-h_1\pmod1\) on the circle.  The coefficient lattice on that circle
is \(t^{m+2}B\) on the closed arc \(0\leq r\leq c\), and \(t^{m+1}B\)
on the complementary open arc.  If \(c=0\), the closed arc is one point.
The smaller lattice occurs at every boundary point.

The two-vertex cellular calculation, or the exact sequence separating
the open arc from the smaller constant lattice, gives

\[
 H^0(S^1,M)=t^{m+2}B,\qquad
 H^1(S^1,M)=t^{m+1}B.                                         \tag{8}
\]

The map from the second group to \(H^1(S^1,K)=K\) is the inclusion of
that lattice.  Direct sums prove the assertion for arbitrary ranks.
Thus (7) defines an ordinary subsheaf, not merely pointwise lattices.
It also shows \(a_*M=tF_\Sigma\) under the analogous degree-zero map.
In particular, the full derived circle convolution has two cohomology
sheaves; it should not be identified with \(F_\Sigma\) in one degree.

The construction (7) is a verification and an alternative formula for
the explicit subsheaf (4).  Its geometric meaning and its microsupport
are better checked by the following residue-field calculation.

## 4. The local cohomological convolution

First take one phase block in each input, described by \(W_i\subset V_i\)
as in (2), extended to all real levels.  On the real phase addition map

\[
 b:U_1\times U_2\times\mathbb R^2
      \longrightarrow U_1\times U_2\times\mathbb R
\]

define

\[
 W_\Sigma=R^1b_!(W_1\boxtimes_kW_2).                           \tag{9}
\]

This is the only nonzero cohomology sheaf of the derived direct image:

\[
 Rb_!(W_1\boxtimes_kW_2)\simeq W_\Sigma[-1].                  \tag{10}
\]

To see this at any fixed \(x_1,x_2,s\), split the two decreasing
finite-dimensional filtrations.  On the fiber \(v=s-u\), one summand
has support

\[
        s-h_{2\beta}<u<h_{1\alpha}.
\]

It is the extension by zero of \(k\) from that bounded open interval,
or is zero when the interval is empty.  Its compactly supported
cohomology is \(k\) in degree one and zero in every other degree.
Consequently (10) holds also when critical values coincide or a
critical point is degenerate: splitting the filtration at a fixed
parameter does not require that parameter to be Morse.

The inclusion into the constant coefficient sheaf, followed by the
trace \(R^1b_!(V_1\otimes V_2)=V_1\otimes V_2\), embeds (9) in
the latter constant vector space.  It identifies the stalk with

\[
 \sum_{u+v=s}W_1(x_1,u)\otimes_k W_2(x_2,v)
 =\operatorname{span}_k\{e_{1\alpha}\otimes e_{2\beta}:
                         h_{1\alpha}+h_{2\beta}>s\}.         \tag{11}
\]

After shrinking the base, all weights in these two blocks and all their
sums lie in phase windows of width less than one.  Equations (6) and
(11) then identify the local product lattice with

\[
                  W_\Sigma\otimes_kB+tV_{\Sigma,B}.           \tag{12}
\]

For several central phase blocks use their pairwise convolutions and
their direct sum, with the required integral phase translations.
A fixed splitting of each central lattice chain supplies these blocks:
between two successive central lattices every nearby lattice is the
inverse image of its residue subspace in that single graded quotient.
Thus this block operation gives the actual input lattices, not just
their associated graded objects.

The support closure in (9) is proper over every bounded output phase
window: both inputs vanish at uniformly bounded upper levels, which
also bounds both inputs below when their sum is bounded below.
Therefore the proper-support microsupport estimate applies.  A
cotangent vector \((\xi_1,\xi_2,\tau)\) pulls back under \(b\) to
\((\xi_1,\tau;\xi_2,\tau)\).  Since each \(W_i\) has only its positive
spectral microsupport and the zero section, a nonzero contributing
covector must have \(\tau>0\) and satisfy

\[
 \xi_i=-\tau\operatorname{Re}\lambda_i(y_i),\qquad
 s=f_1(y_1)+f_2(y_2).
\]

There are no other nonzero covectors.  Equation (10) transfers this
estimate to the ordinary sheaf \(W_\Sigma\) without a truncation issue.
At a regular product-sheet point the open-interval calculation gives
one disappearing generator and normalized microstalk \(k\).
The product spectral variety is smooth and embedded, so microlocal
propagation and closedness give the same statement everywhere,
including the ramification locus.  In characteristic two this rank-one
degree-zero microlocal local system is canonically constant.

Finally, (12) has the exact sequence

\[
 0\longrightarrow tV_{\Sigma,B}\longrightarrow F_\Sigma
       \longrightarrow W_\Sigma\longrightarrow0.
\]

Its first term is locally constant.  Hence \(F_\Sigma\) has precisely
the same nonzero microsupport and normalized \(k\)-microstalk as
\(W_\Sigma\).  Notice that the convolution (9) is over \(k\).  Taking a
derived tensor product over \(B\) of two microstalks killed by \(t\)
would produce an extra Tor term and is not this calculation.

## 5. Thom--Sebastiani at a transverse branch crossing

For two double-cover branch charts, first subtract their locally
defined scalar primitive phases.  The remaining generating functions
can be written

\[
 P_1(z_1,u)=z_1u-u^3/3,\qquad
 P_2(z_2,v)=z_2v-v^3/3.
\]

Their sum is the genuine two-variable generating family

\[
 P_\Sigma(z_1,z_2,u,v)
       =z_1u-u^3/3+z_2v-v^3/3.                                \tag{13}
\]

Its critical equations are \(u^2=z_1, v^2=z_2\); the source is smooth
and the two branch divisors meet transversely.  At their crossing the
Milnor number of (13) is four.  Thom--Sebastiani identifies its relative
vanishing cohomology with the tensor product of the two rank-two
relative vanishing cohomologies.  The degrees are \(1+1=2\), equivalently
reduced Milnor-fiber degrees \(0+0+1=1\).  We use the topological theorem
over \(k\), for complex analytic functions: the coefficient field has
characteristic two, whereas the analytic spaces have characteristic
zero.  A natural relative-cohomology version is
[Massey's Thom--Sebastiani theorem](https://arxiv.org/abs/math/9908101),
with the relative-cohomology shift convention stated there.

For completeness, one can compare the entire filtered sheaf, rather
than just invoke this rank calculation.  Let \(W_P\subset V_P\) be the
ordinary reduced sublevel cohomology sheaf of (13), formed in a fixed
Milnor tube.  The same proper-sublevel calculation as for the inputs
gives its clean microsupport, simple normalized microstalk \(k\), and
strict closed-level convention.  The cohomological convolution (9)
has these properties by the preceding section.  At
\((z_1,z_2,s)=(0,0,0)\) both ordinary stalks vanish: the whole critical
block has been included at the closed central level.  Their common
cosphere fiber is finite (here it is one point).

The zero-stalk microlocal comparison lemma in
`actual_harmonic_milnor_local_comparison.tex` now supplies a unique
ordinary isomorphism germ

\[
                         W_\Sigma\simeq W_P.                 \tag{14}
\]

This step has a short intrinsic justification.  In the Sato triangle
for derived internal Hom, the term
\(D'W_\Sigma\otimes_k W_P\) has zero stalk at the central point.
Properness of the cosphere projection identifies the remaining Hom
stalk with the finite sum of microlocal Hom stalks.  Simplicity makes
each one \(k\) in degree zero.  Choosing their nonzero elements gives a
morphism germ, whose cone is locally constant with zero central stalk,
hence zero on a smaller neighborhood.  Over \(\mathbb F_2\) the choice
of each nonzero element is unique.

Shrink the spatial base further so that both sheaves have a lower
constant collar inside this neighborhood.  Their downward monotonicity
then shows that (14) is induced by its fixed lower-collar isomorphism
\(V_1\otimes V_2\simeq V_P\).  Every vector section extends down a
narrow vertical tube to that collar, which determines its image.
Thus (14) identifies all the filtered subspaces, including their
boundary values, and after extending scalars it identifies (12) with
the actual periodic Milnor lattice of (13).

This proves the needed filtered Thom--Sebastiani compatibility through
the branch crossing.  It does not deduce a filtration comparison from
the equality of dimensions alone.  The convolution supplies the
ordinary sheaf, and the zero-stalk argument identifies it with the
cohomological sum-family model.  The same argument works for products
of other already available Milnor blocks.  Restoring the two scalar
primitive phases translates the output level by their sum and restores
the full original covectors.

## 6. Actual gluing and commuting wall intersections

If \(g_{ab}^{(i)}\) are any of the actual transition maps for the two
input lattice sheaves, the product comparisons are

\[
                   g_{ab}^{(1)}\otimes g_{cd}^{(2)}.           \tag{15}
\]

They preserve (4), and their triple cocycle is an equality because the
two input triple cocycles are equalities.  This proves global descent;
no choice of a lift of a graded transition map is involved.

In particular, along a wall from the first factor and one from the
second, the maps are \(U_1\otimes I\) and \(I\otimes U_2\).  Their
commutator is the identity.  For shears \(U_1=I+A, U_2=I+C\), both
orders give

\[
 I+A\otimes I+I\otimes C+A\otimes C.                          \tag{16}
\]

The mixed term is present; it agrees in the two orders.  Consequently
there is no new outgoing wall at this commuting intersection.  The
local branch-crossing extension is the actual Milnor lattice (13),
by (14), so this verifies compatibility on the branch divisors as well
as on their complement.

Associativity follows either from (4), whose iterated sum is the sum
over \(s_1+s_2+s_3=s\), or from the summed-weight formula (6).
Functoriality of the explicit lattices gives the usual coherent
associators and commutors.

## 7. Factor swaps and the precise descent statement

For two identical inputs, swapping the bases and flipping the tensor
factors preserves (4), and the flip squared is the identity.  Hence the
product construction has an honest \(S_2\)-equivariant structure.
The relative-cohomology Koszul signs and the reversal of the kernel
circle orientation in (7) are both harmless over \(\mathbb F_2\).
Iteration gives the corresponding symmetric-group equivariance.

It follows that the construction descends over any free quotient with
the corresponding coherent action on the inputs.  It also defines an
equivariant sheaf on a quotient stack.  Descent as a same-rank ordinary
local system to a coarse quotient with fixed points requires trivial
stabilizer actions and does not follow in general.  For example, at a
diagonal fixed point of the swap, the flip on \(E_x\otimes E_x\) is
nontrivial when \(\dim_K E_x>1\): it exchanges \(e_1\otimes e_2\) and
\(e_2\otimes e_1\), also in characteristic two.

## 8. Pullback to a common base

Let \(X\) be smooth and \(g:X\longrightarrow X_1\times X_2\) holomorphic.
Assume the scheme-theoretic fiber product

\[
 Y=X\times_{X_1\times X_2}(Y_1\times Y_2)
\]

is smooth and its pulled-back spectral covectors give an embedding
\(Y\hookrightarrow T^*X\).  Pulling (3) back along
\(\widetilde g=g\times\operatorname{id}_{S^1}\) gives an ordinary lattice
subsheaf \(\widetilde g^{-1}F_\Sigma\subset\widetilde g^{-1}E_\Sigma\).
Its rank is \(r_1r_2\), and its primitive is the pulled-back phase sum.

The map \(\widetilde g\) is automatically noncharacteristic for this
microsupport: a nonzero microsupport covector has \(\tau>0\), and its
pullback still has the same nonzero \(ds\)-component.  The inverse-image
microsupport estimate therefore gives only the claimed pulled-back
positive spectral Lagrangian.  The finite smooth spectral cover is
generically étale; at its regular sheets the lattice is the strict
summed-phase lattice (6).  Its normalized microstalk is \(k\) there.
Smooth-Lagrangian propagation gives equality of microsupport and the
same microstalk everywhere.  The hypotheses that the fiber product is
smooth as a scheme and that its covectors are embedded are used here;
taking the reduced set of a singular or nonreduced fiber product is
not sufficient.

The result therefore also handles smooth embedded transverse
pullbacks of product spectral varieties.  It makes no assertion that
an arbitrary spectral cover with normal-crossing branch locus
admits such a global factorization or has commuting transition maps.
