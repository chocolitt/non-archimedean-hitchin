# Lifting a finite microlocal germ when its second self-Ext vanishes

5 September 2026.

There is a local route to coefficient lifting which does not require a
presentation of the entire microlocal category by one finite dg algebra.
It uses **real local antimicrolocalization**, followed by a normalized
ordinary sheaf representative. The mapping comparison is essential:
the second self-Ext in the theorem below is the second self-Ext of that
actual real microlocal germ. It must not be substituted by the self-Ext
of a different projective, equivariant, or angularly descended category.

## 1. The local theorem and its finiteness convention

Let \(V\) be a real analytic contact manifold with integral Maslov data,
let \(\Lambda\subset V\) be a subanalytic Legendrian germ at \(y\),
and let \(k\) be a finite field. Put \(\mathcal O=W(k)\).

By a **finite constructible microlocal germ** we mean an object in the
stackification of the localization of bounded constructible sheaves
with coefficient-perfect stalks. In particular it is locally presented
by such a sheaf, rather than merely being an object of a large
support-constrained presentable category. Assume the local contact
chart and the support are in finite front position: in a cosphere
chart \(V\subset S^*B\), the fiber of \(\Lambda\) over the base
point \(b\) consists of the single point \(y\). The finite-fiber
version is equivalent after isolating the component through \(y\).

**Theorem.** Let \(\mathcal F\) be a finite constructible microlocal
germ over \(k\), supported in \(\Lambda\). If
\[
 H^2R\operatorname{Hom}_{(\mu sh_\Lambda)_y}
                       (\mathcal F,\mathcal F)=0,             \tag{1}
\]
then \(\mathcal F\) admits a finite constructible
\(\mathcal O\)-microlocal lift with no additional microsupport.
It can be represented on one fixed neighborhood by one bounded
complex of finite projective incidence-algebra modules, vertexwise
finite free over \(\mathcal O\), with a differential whose
coefficients belong to \(\mathcal O\).

Every smooth microstalk which is \(k^r\) in a single degree lifts
to \(\mathcal O^r\) in that degree. Consequently arbitrary prescribed
generic microranks are preserved. No particular lift of the smooth
monodromy representation is prescribed by this theorem.

The same proof works for a perfect residue field, using its complete
Witt DVR. Finiteness of the field is not used in the differential-lifting
argument. No prime is inverted.

## 2. The genuine local mapping comparison

The input is
[Nadler--Shende, *Sheaf quantization in Weinstein symplectic manifolds*,
Lemma 7.7 and Proposition 7.9](https://arxiv.org/pdf/2007.10154).
For a finite cosphere fiber these identify the actual microlocal
stalk with the ordinary sheaf-germ category with the indicated
microsupport, modulo local systems. These are the results cited with
older numbering in CKNS Remark 5.4. They concern the real positive ray,
whose parameter is contractible, and do not introduce a circle.

The local cutoff used in this result takes our bounded constructible
representative to another bounded constructible representative with
the desired full nonzero microsupport. Indeed it is a subanalytic
constructible-kernel operation on a relatively compact neighborhood;
its proper-support sheaf operations preserve bounded constructibility
and coefficient-perfect stalks. One can first extend the original
representative from a smaller relatively compact ball, so this is a
local assertion. This finiteness is why the theorem uses the bounded
constructible stack, rather than only the support condition in the
large category.

Write \(H\) for the resulting representative. First choose a tame
contractible ball small enough that the natural map
\(R\Gamma(B,H)\to H_b\) is an equivalence. In this ball the
constant objects form a copy of
\(D(k)\), and this inclusion has right adjoint \(R\Gamma\).
The quotient by constants is identified with their right orthogonal.
Explicitly, replace \(H\) by
\[
 G=\operatorname{Cone}
     \bigl(R\Gamma(B,H)\otimes_k k_B\longrightarrow H\bigr).
                                                               \tag{2}
\]
The constant summand does not change nonzero microsupport, and
\(R\Gamma(B,G)=0\). At the base germ the corresponding condition
is \(G_b=0\). Thus the quotient Hom between these normalized
representatives is their ordinary derived sheaf Hom. NS's proof of
Lemma 7.16 explicitly uses this vanishing-stalk description of the
orthogonal complement.

There is one necessary shrinking argument here. The complexes \(G\)
and \(R\mathcal Hom(G,G)\) are bounded subanalytically constructible
with finite-dimensional stalks. On sufficiently small tame balls their
derived sections stabilize to their stalks. After shrinking once,
simultaneously for these two complexes, (1) therefore gives
\[
 R\Gamma(B,G)=0,\qquad
 H^2R\operatorname{Hom}_{B}(G,G)=0.                            \tag{3}
\]
It would not suffice merely to say that a filtered colimit of second
Ext groups vanishes. Constructible stabilization supplies one fixed
neighborhood and one fixed representative with (3).

## 3. A finite ordinary complex and its integral lift

Choose a finite subanalytic Whitney triangulation adapted to \(G\)
on this ball. One may work in a compactification and extend by zero,
including the boundary in the triangulation. Constructible sheaves
are then diagrams on a finite face poset. The relevant derived
category and its mapping complexes are those of the incidence algebra
\(A_k\) of that poset. The ordinary sheaf comparison is the one in
[GPS, Lemmas 4.5--4.7 and Section 4.5](https://johnpardon.com/manuscripts/15_wrappedconstructible.pdf),
not an identification of an arbitrary Verdier quotient with a
microlocal stack.

Over a field the incidence algebra of a finite poset has finite global
dimension. Hence \(G\) is represented by a bounded complex \(P\)
of finite sums of the standard vertex projectives. Its endomorphism
complex computes the second group in (3). Let \(A_{\mathcal O}\)
be the incidence algebra with the same integral structure constants,
and let \(\widetilde P\) be the same finite graded sum of vertex
projectives over \(A_{\mathcal O}\), initially without a differential.

We inductively lift the differential of \(P\). If \(d_m\) is a
square-zero differential modulo \(p^m\), lift its finitely many
matrix entries arbitrarily modulo \(p^{m+1}\). Its square defines
\[
 o_m=p^{-m}\widetilde d_m^{\,2}\bmod p
       \in\operatorname{End}_{A_k}^{2}(P).                    \tag{4}
\]
Associativity shows that \(o_m\) is a cocycle for the commutator
differential. By (3) it is a coboundary, say
\(o_m=[d,b_m]\), with \(b_m\) of degree one. Replacing the
arbitrary lift by \(\widetilde d_m-p^m b_m\) kills its square
modulo \(p^{m+1}\). This applies starting with \(m=1\), including
in characteristic two.

The graded projectives never change. Completeness of \(\mathcal O\)
therefore gives an actual matrix differential \(d_{\mathcal O}\)
on the finite graded object \(\widetilde P\), with
\(d_{\mathcal O}^2=0\). This proves effectivity on one neighborhood;
it does not just construct a tower on successively smaller germs.

## 4. Why the support and microstalk ranks survive

The integral finite Morse tests for the fixed triangulation are
perfect complexes and commute with derived coefficient reduction;
see [the finite microsupport tests](finite_microsupport_tests_for_fixed_triangulation.md).
Apply any such test to \((\widetilde P,d_{\mathcal O})\).
The result is a bounded finite-free \(\mathcal O\)-complex.
If its derived reduction is zero, the complex is zero. If its
reduction is \(k^r[-d]\), it is \(\mathcal O^r[-d]\).

Both assertions follow by canceling unit matrix entries and passing
to a minimal complex over the local ring. Its residue differential
vanishes, so the prescribed pure residue determines its only nonzero
term. In particular all forbidden Morse tests remain zero. Completeness
of the microsupport tests proves that no new nonzero microsupport
appears. The test \(R\Gamma(B,-)\) likewise stays zero, although
normalization is no longer needed merely to microlocalize the lift.

Microlocalizing the lifted ordinary complex now gives the claimed
lift of \(\mathcal F\). This construction uses the actual quotient
and its full mapping comparison only at the residue field; the lifted
object is an ordinary sheaf with the verified support condition, so
it has a canonical image in the microlocal stack over \(\mathcal O\).
No essential-surjectivity assertion for lifting nullobjects is needed.

If a perverse normalization is tested by the specified smooth
single-degree microstalks, it is also preserved. For intermediate
rings \(\mathcal O/p^m\) this is an assertion about the individual
object in the large coefficient category. The subcategory
\(\operatorname{Perf}(\mathcal O/p^m)\) is not stable under ordinary
truncations for \(m>1\); CKNS Remark 6.19 should not be used to claim
a t-structure on that entire subcategory.

## 5. Finite position and the symplectic application

The following local geometric observation gives finite front position
without a product or plane-curve classification.

**Lemma (finite position at one point).** A pure subanalytic
Legendrian germ of dimension \(n\) in a real contact manifold of
dimension \(2n+1\) admits a local contact coordinate change for which
the front fiber over its distinguished point is isolated.

**Proof.** Write \(\xi_y\) for the contact plane at that point.
The tangent cone \(C_y\Lambda\) lies in \(\xi_y\). Indeed,
subanalytic curve selection represents any limiting tangent direction
by the leading term of a subanalytic arc in the smooth Legendrian
locus (or a limit of these); the equation
\(\alpha(\gamma'(t))=0\) puts that leading term in
\(\ker\alpha_y\). The unit section of the tangent cone has real
dimension at most \(n-1\).

For a fixed nonzero vector \(v\in\xi_y\), the Lagrangian
\(n\)-planes containing \(v\) form a space of codimension \(n\)
in the Lagrangian Grassmannian: they are the Lagrangian
\((n-1)\)-planes in \(v^\perp/\mathbf Rv\). Therefore the
incidence of Lagrangian planes meeting the unit tangent cone has
dimension at most \(\dim\operatorname{Lag}(n)-1\). Choose a
Lagrangian plane \(L\) avoiding that cone.

A local contact rotation makes \(L\) the kernel of the derivative
of the front projection at \(y\). If other points of \(\Lambda\)
in the same front fiber approached \(y\), a convergent subsequence
of their normalized secants would give a nonzero tangent-cone vector
in that kernel. This contradicts the choice of \(L\).
\(\square\)

This lemma is only about the fiber at the distinguished point. It
does not construct one perturbation with finite front fibers at every
point of a global Legendrian. The integral sheaf-theoretic use of the
coordinate change remains explicit: when it is quantized over
\(\mathbf Z\), the lifting theorem transports across it. Real
contact isotopies have
such coefficient-compatible sheaf quantizations: NS Theorem 6.7
recalls the GKS construction, starting from the integral constant
sheaf on the diagonal. The transformation is applied before choosing
the fixed triangulation.

Here is the precise application to the
[stratified obstruction statement](stratified_microlocal_deformation_obstructions.md).
Suppose its \(K\) is the full derived endomorphism sheaf of the
actual finite constructible real microlocal germ, and suppose the
local contact/stabilization realization identifies that germ and its
mapping complex with the finite-position category above. Then
\(H^2(K_y)=0\) gives a clean Witt lift at \(y\). Under
\(K[2]\in\operatorname{Perv}(Y,k)\) and the other hypotheses of
that statement, this applies outside its discrete exceptional set,
in particular at general points of every singular curve. Generic
microranks may be arbitrary.

This application requires the indicated **same-category** comparison.
It is not justified by applying the projective version of the cutoff
theorem to a contactization of a symplectic object. CKNS Section 5.3
explicitly distinguishes \(\mu sh_W\) from its complex-contactized
category: for \(W\) a point, these are respectively the coefficient
category and local systems on \(\mathbf C^*\). The latter has an
additional circle contribution to derived Hom. Thus vanishing of the
second Ext in the former does not establish vanishing in the latter.
An angular or equivariant condition not already included in the
identified real germ is not automatically lifted by this theorem.

## 6. Scope of the progress

This proves a genuine coefficient-lifting criterion for finite real
contact microlocal germs with a verified finite-position realization.
The integral deformation model is constructed for the particular
object. It need not be a finite presentation of the whole category,
and bounded representatives do not follow from abstract Morita tensor
products alone.

For arbitrary spectral surfaces, what remains is to verify that the
arithmetic germ, the full Hom complex satisfying the complex perverse
estimate, and this local real model are the same category with the
required structures. The theorem also does not impose a preselected
Teichmüller smooth lift, resolve the exceptional point obstructions,
or glue these local lifts globally. None of those further statements
is asserted here.
