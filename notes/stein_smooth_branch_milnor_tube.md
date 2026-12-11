# An actual Milnor lattice on a tube around a smooth branch stratum

September 2, 2026.

The transverse generating family can be made global along a noncompact
smooth branch stratum.  Its tangential parameter must be retained.
The construction below gives an ordinary periodic lattice, together
with its full finite étale descent, before a global quantization of
the spectral surface has been constructed.  It does not prescribe
the comparison with a Milnor model at a missing singular point of
the branch divisor.

## 1. Statement and the finite covers

Let \(X\) be a complex surface and let \(Y\subset T^*X\) be a smooth
embedded holomorphic Lagrangian surface, finite of degree \(r\) over
\(X\).  Write \(\lambda\) for its Liouville form and suppose that
\[
 f:Y\longrightarrow\mathbb R/\mathbb Z,
 \qquad df=\operatorname{Re}\lambda
 \tag{1}
\]
is specified.  Put \(k=\mathbb F_2\), \(B=k[[t]]\), and \(K=k((t))\).

Remove the singular points and intersections of the reduced branch
divisor.  Let \(D^\circ\) be one connected smooth branch stratum in
the resulting surface.  Assume in this note that \(D^\circ\) is
noncompact.  It is then a Stein Riemann surface, closed in that
surface.

**Smooth-stratum tube theorem.** There is an open neighborhood \(T\)
of the entire \(D^\circ\), containing no other branch stratum, and an
ordinary sheaf
\[
                     F_T\subset E_T
             \quad\hbox{on }T\times S^1
 \tag{2}
\]
such that \(E_T=F_T[1/t]\) is a rank-\(r\) \(K\)-local system,
every stalk of \(F_T\) is free of rank \(r\) over \(B\), and the
local models are the actual Milnor lattice models of \(Y|_T\) and
the phase (1).  Its normalized microlocal sheaf is \(k_{Y|_T}\).
The geometric period convention is \(F(s+1)=tF(s)\).

After one finite étale cover of \(T\), the construction is a direct
sum, with one summand for every cycle of the local spectral
monodromy, including the cycles of length one.  A cycle of length
\(m>1\) is represented by a single holomorphic generating function
with one phase variable and one retained tangential parameter.
The resulting comparison maps satisfy the ordinary cocycle
literally, rather than only after microlocalization.

For a compact smooth branch component, use instead the
[compact branch-tube construction](smooth_branch_higher_ramification_milnor_tube.md).
Thus compactness of a smooth stratum is not a restriction on the
existence of its tube object.

Start with a sufficiently small topological tube of \(D^\circ\),
allowing its radius to tend to zero at the missing points.  The
meridian of its punctured normal disk bundle is central in its
fundamental group.  Its permutation monodromy therefore preserves
the set of cycles of the meridian.  The action on that cycle set
kills the meridian and extends to the unpunctured tube.  A finite
étale cover labels all the cycles.

For one labelled cycle of length \(m>1\), the remaining monodromy
centralizes an \(m\)-cycle and hence is cyclic.  The corresponding
block \(\pi_a:Y_a\to T_0\) is a cyclic degree-\(m\) cover, with
ramification \(R_a\simeq D_0\).  Its generator \(\iota_a\) is
characterized by the positive normal meridian.  Locally,
\[
 \pi_a(z,w)=(z^m,w),\qquad
 \iota_a(z,w)=(\zeta_m z,w).
 \tag{3}
\]
The tube can be chosen so that the source block retracts onto
\(R_a\).  This is the usual tubular retraction for this finite
branched disk-bundle model.  A length-one cycle is an actual graph
sheet over \(T_0\).

All subsequent finite covers can be dominated by one finite Galois
étale cover.  We work on that cover when choosing equivariant data
and finally descend to the original tube.

## 2. The primitive and the finite root torsor

The following part of the compact tube construction does not use
compactness.  For a labelled ramified block define the closed
holomorphic form \(\alpha_a\) on the base by
\[
 \pi_a^*\alpha_a
       =\frac1m\sum_{j=0}^{m-1}\iota_a^{j*}\lambda.
 \tag{4}
\]
It descends holomorphically across \(D_0\).  In (3), an invariant
\(dz\)-coefficient is divisible by \(z^{m-1}\), and an invariant
\(dw\)-coefficient is a function of \(z^m,w\).

The difference in (4) restricts to zero on \(TR_a\).  The tubular
retraction therefore makes all its periods zero, giving a unique
holomorphic primitive
\[
 dH_a=\lambda-\pi_a^*\alpha_a,\qquad H_a|_{R_a}=0.
 \tag{5}
\]
Its deck average is zero.

To check the order of vanishing, write
\[
 \lambda=p(z,w)\,d(z^m)+q(z,w)\,dw.
 \]
Closedness gives \(q_z=mz^{m-1}p_w\).  Since \(Y\hookrightarrow
T^*X\) is an immersion, its derivative on the kernel of \(d\pi_a\)
at \(R_a\) is nonzero.  Consequently \(p_z(0,w)\ne0\).  It follows
that
\[
 H_a(z,w)=\frac{m}{m+1}p_z(0,w)z^{m+1}+O(z^{m+2}).
 \tag{6}
\]

Let
\[
 H_{a,1}=\frac1m\sum_{j=0}^{m-1}
                   \zeta_m^{-j}H_a\circ\iota_a^j .
 \tag{7}
\]
On a smaller tube it satisfies
\[
 H_{a,1}\circ\iota_a=\zeta_mH_{a,1},\qquad
 \operatorname{div}(H_{a,1})=(m+1)R_a.
 \tag{8}
\]
Local defining roots \(u^{m+1}=H_{a,1}\) have constant
\(\mu_{m+1}\) transition functions and satisfy
\(\iota_a^*u=\zeta_m u\).  Thus \(x=u^m\) descends locally to the
base.  If \(J_a\) is the descended function \(H_{a,1}^m\), then
\[
 x^{m+1}=J_a,\qquad
 \operatorname{div}(J_a)=(m+1)D_0.
 \tag{9}
\]
The torsor of these local defining roots is finite étale on the
whole tube.  Equivalently, take the normalization of the root
equation in (9).  The unnormalized equation has intersecting
branches over \(D_0\), and is not the cover used here.

Trivializing the finitely many root torsors and taking a common
Galois refinement gives global functions on each pulled-back block:
\[
 x_a,\qquad u_a=H_{a,1}/x_a,\qquad
 u_a^m=x_a,\qquad u_a^{m+1}=H_{a,1}.
 \tag{10}
\]
The quotient extends holomorphically over \(R_a\).
Both \(u_a\) and \(x_a\) are transverse to the respective central
curves.

The divisions in (4) and (7) take place over \(\mathbb C\).
They do not average characteristic-two cohomology, and do not
divide the integral circle phase (1).

## 3. Equivariant holomorphic retractions

Here the noncompactness of \(D^\circ\) supplies a replacement for
the compact-fiber argument in the earlier tube construction.
By
[Siu's Stein neighborhood theorem](https://people.math.harvard.edu/~siu/siu_reprints/siu_stein_neighborhood_invent1976.pdf),
a Stein neighborhood can be chosen inside the topological tube.
The primitives already constructed in §2 are simply restricted
to it.  Its finite étale covers are Stein.

Let \(G\) be the finite deck group of the common cover.  Shrink to a
\(G\)-invariant Stein neighborhood on which all \(dx_a\) are
nonzero.  Such a neighborhood exists: choose a Stein neighborhood
inside that open set and intersect its finitely many \(G\)
translates.  A finite intersection of Stein open sets is Stein,
as is seen by its closed diagonal in their product.

For each block, Cartan's theorem B applied to the exact sequence
\[
 0\longrightarrow\ker dx_a\longrightarrow T_{T'}
       \xrightarrow{dx_a}\mathcal O_{T'}\longrightarrow0
 \tag{11}
\]
gives a holomorphic vector field \(Z_a^0\) with
\(dx_a(Z_a^0)=1\).

The group permutes the blocks.  With connected components
understood, its root coordinates satisfy
\[
 x_{ga}(gz)=\epsilon_{g,a}x_a(z),
           \qquad \epsilon_{g,a}^{m+1}=1,
 \tag{12}
\]
where the \(\epsilon_{g,a}\) are constants satisfying the
composition law.  For the stabilizer \(G_a\), replace \(Z_a^0\) by
\[
 Z_a=\frac1{|G_a|}\sum_{h\in G_a}
                 \epsilon_{h,a}^{-1}h_*Z_a^0.
 \tag{13}
\]
Then \(dx_a(Z_a)=1\) and \(h_*Z_a=\epsilon_{h,a}Z_a\).
Extend this choice around the block orbit by
\[
              Z_{ga}=\epsilon_{g,a}^{-1}g_*Z_a .
 \tag{14}
\]
The stabilizer identity makes (14) independent of the representative
chosen.  This averaging is again over complex holomorphic vector
fields, not over the coefficient field \(k\).

Let \(\varphi_a^\tau\) be the local complex flow of \(Z_a\).  On a
smaller variable-radius tube set
\[
 q_a(z)=\varphi_a^{-x_a(z)}(z)\in D'.
 \tag{15}
\]
The flow exists for these times after shrinking around the entire
zero section; no uniform radius on the noncompact curve is
required.  Since \(x_a(\varphi_a^\tau(z))=x_a(z)+\tau\),
\[
 (x_a,q_a):T'\ \longrightarrow\ \mathbb C\times D'
 \tag{16}
\]
is biholomorphic onto an open neighborhood of the zero section
after a further shrink.  Its inverse is
\((x,w)\mapsto\varphi_a^x(w)\).  The flow identity and (14) give
\[
 q_{ga}(gz)=gq_a(z).
 \tag{17}
\]

Different blocks can use different retractions \(q_a\).  There are
only finitely many, so their neighborhoods and their finitely many
deck translates have a common neighborhood of \(D'\).  This gives
all the equivariance needed below; no equivariant tubular theorem
beyond (11)--(17) is being assumed.

## 4. The parametric Legendre family retains the tangent covectors

Fix one ramified block and abbreviate \(x=x_a\), \(u=u_a\),
\(w=q_a\).  Its source is the branched product \(u^m=x\) over \(D'\).
The primitive is now a globally defined holomorphic function on a
variable-radius neighborhood of the zero section:
\[
 H=H(u,w),\qquad H(u,w)=u^{m+1}+O(u^{m+2}).
 \tag{18}
\]
The coefficient of \(u^{m+1}\) is exactly one by (10).
There is no assertion that the higher coefficients are constant
along \(D'\).

Define
\[
 p(u,w)=\frac{\partial_uH(u,w)}{m u^{m-1}}
       =\frac{m+1}{m}u+O(u^2).
 \tag{19}
\]
It has a holomorphic inverse \(u=U(v,w)\) near the whole zero
section, with variable radii if needed.  The actual generating
function is
\[
 \Phi(x,w;v)=xv+H(U(v,w),w)-vU(v,w)^m .
 \tag{20}
\]
It obeys the exact identities
\[
 \Phi_v=x-U(v,w)^m,\qquad
 \Phi_x=v,\qquad
 \Phi_w=H_w(U(v,w),w).
 \tag{21}
\]
The terms containing \(U_v\) or \(U_w\) cancel by (19).
Here the last formula is an identity of holomorphic one-forms
along the curve, independent of a local coordinate for \(w\).

The critical locus is
\[
 u^m=x,\qquad v=p(u,w),
 \tag{22}
\]
and its critical value is \(H(u,w)\).  It is a regular generating
family because \(\partial_x\Phi_v=1\).  Its full critical
cotangent vector, including the tangent direction, is
\[
       p(u,w)\,dx+H_w(u,w)\,dw=dH(u,w).
 \tag{23}
\]
Together with (5), this is the original spectral block after
translation by the common closed form \(\alpha_a\).

The circle-valued function
\[
                   g_a=f-\operatorname{Re}H_a
 \tag{24}
\]
descends to the base tube.  Its derivative is
\(\operatorname{Re}\pi_a^*\alpha_a\); its difference under
\(\iota_a\) is therefore locally constant, and vanishes on
\(R_a\).  The descent is smooth and locally real analytic:
a local real primitive of \(\operatorname{Re}\alpha_a\)
pulls back to (24) up to a constant.  Thus
\[
                         dg_a=\operatorname{Re}\alpha_a .
 \tag{25}
\]
The original real phase is exactly
\(g_a+\operatorname{Re}\Phi\).  Neither the tangent covectors
nor the original integral real periods have been changed.

## 5. An ordinary whole-circle lattice with variable Milnor radii

For clarity, there is no need to choose a uniform phase disk over
the noncompact curve.  Formula (20) at \(x=0\) has the expansion
\[
 \Phi(0,w;v)=c_m v^{m+1}+O(v^{m+2}),\qquad
           c_m=-\frac{m^m}{(m+1)^{m+1}}\ne0.
 \tag{26}
\]
Its leading coefficient is independent of \(w\).

Choose a positive smooth radius \(r_a(w)\), small enough that
this leading term controls the function and its angular
derivative on phase annuli with radii between \(r_a(w)/2\)
and \(2r_a(w)\).  The radii can be chosen equivariantly under
the finite group.  Shrink the base tube in the \(x_a\)-direction
so that every critical point is in \(|v|<r_a(w)/4\), and choose
a positive continuous comparison height \(b_a(w)<1/8\) such
that:

1. all critical values have real parts in
   \((-b_a(w)/4,b_a(w)/4)\);
2. on every boundary circle in this annulus, the real sublevels
   with \(|s|\le b_a(w)\) meet that circle in \(m+1\) intervals,
   with transverse endpoints;
3. each such interval contains the marked negative direction
   \(v/|v|=\exp(2\pi i j/(m+1))\), \(0\le j\le m\).

These choices follow directly from (26), first making the
higher-order terms small and then the term \(xv\) small.
They are uniform on compact subsets of \(D'\).  Finite minima
and invariant smooth minorants give simultaneous choices for
all blocks.

Let \(D_{a,w}=\{|v|\le r_a(w)\}\) and let \(K_{a,w}\) be the
\(m+1\) marked negative boundary points.  The phase disks form
a proper family over the base tube: their restriction over
every compact parameter set is compact.  Their comparison
spaces are canonically
\[
 V_a=H^1(D_{a,w},K_{a,w};k)
              =k^{m+1}/k(1,\ldots,1).
 \tag{27}
\]
After the root cover these marked directions identify \(V_a\)
with a constant rank-\(m\) local system.

For \(|s|<b_a(w)\), put
\[
 A_{x,w}(s)=
   \{v\in D_{a,w}:\operatorname{Re}\Phi(x,w;v)\le s\},
 \qquad
 W_{a,x,w}(s)=
 \operatorname{im}\big[
 H^1(D_{a,w},A_{x,w}(s);k)\longrightarrow V_a
 \big].
 \tag{28}
\]
Every sublevel component meets the boundary and contains at
least one marked negative end; bounded holes are excluded by
the maximum principle for the harmonic function
\(\operatorname{Re}\Phi\).  The map in (28) is injective.
Equivalently, \(W_a(s)\) is the subspace of functions on the
marked ends that are constant on each sublevel component,
modulo constants.

The relative-cohomology construction, with its actual
restriction maps, is the ordinary finite Milnor sheaf of
[the local model](general_local_milnor_lattice_models.tex).
It equals \(V_a\) on a lower collar and zero on an upper
collar.  Extend by these constant collars to the normalized
height interval \([-1/2,1/2]\).

The variable radii cause no extra gluing choice.  Locally
compare with a fixed nearby radius.  In the annulus between
the two radii, condition 2 makes each sublevel a union of
the same \(m+1\) strips joining its two boundary circles.
The inclusion of the smaller disk pair into the larger one
is a homotopy equivalence of pairs, by a boundary-collar
isotopy preserving those strips.  Its actual cohomology
restriction is therefore an isomorphism, identified with
the identity on the marked-end space (27).
Comparisons through a common smaller radius commute
exactly.  Thus (28) is a single globally defined ordinary
subsheaf of \(V_a\), locally equal to the usual fixed-radius
Milnor sheaf, including its critical-height stalks.

Set
\[
                  L_a(s)=W_a(s)\otimes_k B+t(V_a\otimes_k B).
 \tag{29}
\]
On the normalized interval it has stalks free of rank \(m\)
and lies between \(t(V_a\otimes B)\) and \(V_a\otimes B\).
Its constant collars glue with \(L_a(s+1)=tL_a(s)\).
Translate the circle variable by \(g_a\) from (24).
This gives an ordinary periodic lattice with the original
phase, and localization an ordinary \(K\)-local system.

For a length-one cycle, use its actual graph phase \(f_a\)
and the graph staircase.  In a local lift \(h_a\) of \(f_a\),
its lattice is
\[
             t^{\lfloor s-h_a\rfloor+1}B .
 \tag{30}
\]
Its changes of lift are the corresponding integer period
identifications.  This includes all unramified components
of \(Y|_T\), not only the ramified ones.

The convention \(L(s+1)=tL(s)\) means that the ambient
holonomy along the increasing circle generator is
\(t^{-1}\): the quotient identifies \((s,v)\) with
\((s+1,tv)\).  No substitution \(t\mapsto t^{-1}\) in \(B\)
is being made.

## 6. Literal descent and transverse Milnor monodromy

The choices in §3 were made equivariantly.  Under a deck
transformation sending one block to another, write
\[
 x'=\epsilon x,\qquad u'=\epsilon^{-1}u,\qquad
 w'=g_R(w),\qquad \epsilon^{m+1}=1 .
 \tag{31}
\]
The primitive is unchanged as a function on the spectral
cover.  Consequently
\[
 H_{\rm new}(u',w')=H_{\rm old}(\epsilon u',w),\qquad
 p_{\rm new}(u',w')=\epsilon^{-1}
                                  p_{\rm old}(\epsilon u',w).
 \tag{32}
\]
With \(v'=\epsilon^{-1}v\), the entire generating functions
satisfy
\[
           \Phi_{\rm new}(x',w';v')
                       =\Phi_{\rm old}(x,w;v).
 \tag{33}
\]
This follows by substitution into (20); it preserves all
terms and both cotangent directions.  The circle centers
are likewise the same under the deck comparison.

The disks, marked ends, and pairs in (28) can be chosen
equivariantly.  Equations (31)--(33) give actual maps of
these pairs.  Their cohomology maps satisfy the group
relations, preserve every sublevel lattice and its
period, and therefore descend the direct sum of (29)
and (30) to (2).

This is ordinary finite étale descent of sheaves with
specified isomorphisms.  It requires no exactness of a
group-averaging operator over \(k\), even if the order
of the covering group is even.

Locally, the normalized microstalk is one-dimensional in
the usual holomorphic grading.  Its transition maps are
nonzero, so over \(k=\mathbb F_2\) they are identity.
This proves the claimed normalized microlocal sheaf.

The bottom spaces \(V_a\) need not be constant before
the finite cover.  Multiplication of \(v\) by an
\((m+1)\)-st root of unity cyclically permutes the
marked negative ends in (27).  Thus the finite root
torsor supplies its actual reduced permutation
monodromy.  This is monodromy of the transverse Milnor
cohomology along loops in \(D^\circ\); the ordinary
normal meridian is contractible in the unpunctured
base tube.

In particular, after labelling the blocks their
\(V_a\), their duals, and the \(\operatorname{Hom}(V_b,V_a)\)
are honest finite-rank local systems on a whole tube,
before any ambient quantization on all of \(X\) has
been glued.

## 7. The cusp annulus does not acquire a singular-point comparison for free

The following explicit example separates the tube theorem
from the remaining gluing problem.  Use the full quartic
model
\[
 \Psi(v;x,y)=\frac{v^4}{4}+\frac{xv^2}{2}+yv,\qquad
                 \Psi_v=v^3+xv+y .
 \tag{34}
\]
Write its ordered critical roots on the Galois cover as
\[
 v_1=(-w+z)/2,\quad v_2=(-w-z)/2,\quad v_3=w .
 \tag{35}
\]
Then
\[
 x=-(3w^2+z^2)/4,\qquad y=(wz^2-w^3)/4,
 \qquad c_1-c_2=wz^3/4 .
 \tag{36}
\]
Here \(c_i=\Psi(v_i;x,y)\).

Along the smooth branch \(z=0,\ w\ne0\), the first two
critical points form an Airy block and the third is a
graph block.  The centered Airy primitive is
\[
           H=(c_1-c_2)/2=wz^3/8 .
 \tag{37}
\]
Its normalized transverse root is
\[
                       u=z\,w^{1/3}/2 .
 \tag{38}
\]
Going once around \(w=0\) gives the nontrivial cube-root
torsor.  The Airy bottom space is
\(V_2=k^3/k(1,1,1)\), and its monodromy is a three-cycle
on these ends.  In one basis the induced matrix is
\[
                     M_3=
                     \begin{pmatrix}0&1\\1&1\end{pmatrix},
                     \qquad M_3^3=1,\quad M_3\ne1.
 \tag{39}
\]
Reversing the root-frame convention replaces \(M_3\)
by its inverse and does not change the conclusion.
The graph line has trivial spatial monodromy.
Both center phases are real parts of single-valued
holomorphic functions in this example, so no integer
phase character alters these spatial monodromies.

The direct-sum tube construction therefore has ambient
\(K\)-monodromy conjugate to \(M_3\oplus1\) around this
loop.  On the other hand, the actual quartic model on
the entire parameter ball has the constant bottom
space
\[
                         k^4/k(1,1,1,1).
 \tag{40}
\]
Its ambient \(K\)-local system has identity spatial
monodromy on the same loop.  The loop lies in the
smooth branch stratum and becomes contractible when
the cusp point is filled in.

Thus the two ordinary ambient local systems are not
isomorphic on this annulus, although their local
normalized Milnor models agree.  The tube theorem
does not select the Stokes correction that matches
the full cusp object.  It supplies actual whole
Milnor blocks and their monodromy on a smooth stratum;
compatibility with the singular-point pieces remains
additional data to construct.

## 8. Finite whole-block curve maps extend to a thin tube

There is a useful precise extension statement for supplied
curve data.  It does not require a choice of individual
thimbles through ramification.

On \(D'\), every centered critical value of a ramified
block is zero.  In a local real lift \(h_a\) of its circle
center, restriction of (29) is therefore
\[
       L_a|_{D'}(s)
           =t^{\lfloor s-h_a\rfloor+1}(V_a\otimes B).
 \tag{41}
\]
The same formula applies to a graph block with
\(\dim V_a=1\).  Thus a homogeneous whole-block map
\(t^n M_{ab}\), with
\(M_{ab}\in\operatorname{Hom}_k(V_b,V_a)\), has central
real gain
\[
                         n+h_a-h_b .
 \tag{42}
\]
The integers change with a change of phase lifts so
that (42) is invariant.

**Finite whole-block extension lemma.** Let \(K_0\) be
a compact subset of a smooth branch stratum.  Suppose
a finite cover of a neighborhood of \(K_0\) is equipped
with finitely many flat whole-block matrices, or flat
whole-block matrix cochains, written locally as finite
sums of the maps in (42).  Suppose every correction
term has gain at least \(\delta>0\) on the closed
overlap stars on which it is used.  Then these terms
extend to actual morphisms of the full ordinary
Milnor lattices on a common thin tube.  Invertible
matrices of the form \(1+A\) with these correction
terms extend as automorphisms.  Every specified
linear, composition, boundary, or Čech identity
extends literally.

In particular, a supplied finite Čech cocycle of
these automorphisms gives an ordinary lattice on
the tube by gluing copies of \(F_T\).  The lemma
does not assert that a partial projected packet
determines such a cocycle.

To prove the lemma, choose one smooth tubular
retraction \(q\) onto the branch curve.  A local
system on the tube is canonically identified,
using the tubular homotopy, with the pullback
of its restriction to the curve.  Apply this
to the already constructed ambient local system
and its block coefficient spaces.  Pull back
the finite base cover and all flat matrices
along \(q\), keeping the circle coordinate.
Their identities already hold as identities
of ambient maps.

On a sufficiently thin tube, every critical
real height in block \(a\), in the chosen local
lift, differs by less than \(\delta/4\) from
\(h_a(q(x))\).  The same holds in block \(b\).
This follows from the continuity of the
centered critical values and of the centers,
uniformly on the specified compact stars.
Consequently every term in (42) has all its
target-source critical-height differences
at least \(\delta/2\).

The elementary min--max bounds for the Milnor
lattice now show that *every* constant map
\(M_{ab}:V_b\to V_a\), with its displayed power
of \(t\), preserves the actual lattice and
raises its intrinsic real filtration by
at least \(\delta/2\).  This statement uses
the whole sublevel spaces; it does not
choose a splitting into moving critical
points.  It also applies to diagonal
block terms with positive integer gain.

For \(1+A\), successive powers of \(A\)
raise the filtration uniformly.  The
series for its inverse converges in the
finite free \(B\)-lattices, and defines
an actual inverse sheaf morphism.
All restrictions and compositions are
restrictions of the same ambient flat
maps, so the previously specified
identities hold on the tube.  Strict
positive gain also makes each correction
act trivially on normalized microstalks.
This proves the assertion about the
microlocal normalization of a glued
lattice.

The amount of gain matters.  The
estimate above preserves positivity,
but lowers a bound \(\delta\) to
\(\delta/2\).  If a correction must
remain in a specified ideal \(I_a\),
use the stronger hypothesis that
every retained root has central gain
at least \(a+\eta\), for some
\(\eta>0\) on its compact stars.
Choosing both endpoint height errors
less than \(\eta/4\) then extends it
with gain at least \(a+\eta/2\), hence
inside \(I_a\).

A general half-open gain-band
cochain can approach its lower
threshold \(a\) without such a
margin.  The positive extension
lemma alone does not extend that
cochain at precision \(I_a\).
Those threshold classes require
the actual gain/cap sheaf and
its retained boundary data, or
a separately justified variable
collar construction.

The pullback preserves the finite
normal Milnor monodromy of §6.  When
the original data are given on the
finite block-labelling cover, carry
out the construction equivariantly
and apply its existing finite descent.

What this supplies is a genuine
spatial side or collar representative
for an already supplied whole
\(\operatorname{Hom}(V_b,V_a)\) column
or cochain.  Identifying arbitrary
prescribed transverse-face data with
that column, and matching the
singular-point models of §7, are
separate comparison problems.
