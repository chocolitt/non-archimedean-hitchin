# Four-dimensional topology and assembly of type-A spectral data

5 September 2026. This note proves the topological and limiting steps
needed to assemble separate projective factors on a smooth projective
surface. The existence of approximating projective Higgs bundles with
the specified central obstruction is an explicit input. In particular,
the note does not dispose of the remaining fixed-class construction in
the negative top-coefficient-degree branch of the orbicurve argument.

For the objective of realizing a GL spectral cycle, retaining a principal
G-bundle is sometimes unnecessary. The subsequent
[representationwise construction](type_a_representationwise_spectral_assembly.md)
assembles genuine linear factor realizations directly. Its Section 5
proves an unconditional arithmetic case for connected monodromy whose
derived group is an actual direct product of almost-simple groups and
whose unbounded simple factors each have complex differential rank at
most one. That alternative does not invalidate the topological lemmas
here, or prove the required fixed-class input for a general central
quotient.

## 1. The two relevant characteristic classes

Let \(P\) be a topological principal \(\mathrm{PGL}_m(\mathbb C)\)-bundle,
where \(m\geq2\). Write

\[
 w(P)\in H^2(X,\mathbb Z/m),\qquad
 q_4(P)=c_2(\operatorname{ad}P)\in H^4(X,\mathbb Z).
 \tag{1}
\]

Here \(w\) is the obstruction to lifting through
\(\mathrm{SL}_m\to\mathrm{PGL}_m\), and \(\operatorname{ad}P\) is the
complex vector bundle with fiber \(\mathfrak{sl}_m\). We fix one
identification \(\mu_m\simeq\mathbb Z/m\) throughout. Thus (1) does not
refer to a putative rank-\(m\) vector bundle underlying \(P\).

The usual compact deformation retract identifies this problem with
principal \(\mathrm{PU}(m)\)-bundles. Woodward's classification is
recalled, with these definitions, in
[Duncan, Section 4.2](https://arxiv.org/pdf/1311.5611).
For \(m=2\), these are \(w_2\) and \(-p_1\) of the corresponding
oriented real three-plane bundle. The following argument proves exactly
the four-dimensional consequence used here.

**Lemma 1 (topological comparison).** Let \(X\) have the homotopy type of
a CW complex of dimension at most four. Assume that multiplication by
\(2m\) is injective on \(H^4(X,\mathbb Z)\). If two principal
\(\mathrm{PGL}_m(\mathbb C)\)-bundles have the same classes (1), they are
topologically isomorphic.

**Proof.** There is a homotopy fibration

\[
 B\mathrm{SU}(m)\longrightarrow B\mathrm{PU}(m)
 \xrightarrow{\,w\,}K(\mathbb Z/m,2).
 \tag{2}
\]

The fiber is three-connected and has \(\pi_4=\mathbb Z\). Given equal
classes \(w(P)=w(P')\), choose a homotopy between the two maps to the
base of (2). Transport along that homotopy and compare the resulting
lifts of a single base map. They can be identified on the three-skeleton.
Their sole difference obstruction on a four-complex is a class

\[
 \delta\in H^4(X,\mathbb Z).
\]

The coefficient system is constant: the base of (2) is simply connected.
The class \(\delta\) vanishes exactly when this comparison extends to a
homotopy of the lifts. We need no canonical choice of \(\delta\).

On the fiber \(B\mathrm{SU}(m)\), the adjoint class restricts to

\[
 c_2(\operatorname{End}_0 V)=2m\,c_2(V).
 \tag{3}
\]

This follows directly from the Chern roots of \(V\), whose sum is zero.
Comparing the two lifts on each four-cell, their glued difference is a
map from \(S^4\) into the fiber. Formula (3) therefore gives

\[
 q_4(P')-q_4(P)=2m\,\delta.
 \tag{4}
\]

The left side is zero, so the hypothesis on \(H^4\) gives \(\delta=0\).
The classifying maps are homotopic. \(\square\)

**Corollary 2 (flat projective bundles on a projective surface).** On a
smooth connected projective complex surface, two flat
\(\mathrm{PGL}_m(\mathbb C)\)-bundles are topologically isomorphic if
their \(\mu_m\)-lifting obstructions agree.

Indeed, the adjoint flat bundles have vanishing rational Chern classes.
The underlying manifold is closed, connected and oriented of real
dimension four, so \(H^4(X,\mathbb Z)=\mathbb Z\). Consequently both
integral classes \(q_4\) vanish and Lemma 1 applies. The same conclusion
holds if the two bundles are initially specified as harmonic bundles
with zero rational adjoint second Chern class.

There is no assumption that \(H^2\) or \(H^3\) is torsion-free, or that
\(w\) lifts to an integral class. In particular, we do not first lift
the projective bundles to \(\mathrm{U}(m)\). Nor do we extend Lemma 1 to
arbitrary higher-dimensional bases: the additional obstruction discussed
in [Antieau--Williams](https://arxiv.org/pdf/1209.2219) concerns the
six-dimensional problem. The direct four-skeleton proof above avoids
that issue entirely.

## 2. A finite central lift carries the flat connection

Let \(G\) be a connected complex reductive group with derived factors
of type A. Put

\[
 A=G/G_{\mathrm{der}},\qquad
 H=G_{\mathrm{ad}}\times A
   \simeq\prod_{i=1}^s\mathrm{PGL}_{m_i}\times(\mathbb C^*)^a.
\]

The natural map

\[
 \phi:G\longrightarrow H
 \tag{5}
\]

is a finite central isogeny, with kernel
\(Z(G)\cap G_{\mathrm{der}}\). Its differential is an isomorphism.

**Lemma 3 (simultaneous lifting).** Fix a topological principal
\(G\)-bundle \(P_0\) and set \(Q_0=P_0\times^G H\). If a flat
principal \(H\)-bundle \(Q\) is topologically isomorphic to \(Q_0\),
then it has a flat principal \(G\)-lift. If the flat \(H\)-bundle is
reductive, the lift is reductive as well.

**Proof.** Transport the topological lift \(P_0\) through a chosen
isomorphism \(Q_0\simeq Q\). Smooth representatives of these bundles
and the isomorphism exist. The resulting map \(P\to Q\) is a covering
map. Pull back the horizontal distribution of the flat connection;
equivalently, apply \((d\phi)^{-1}\) to its local connection forms.
The transition laws agree because the kernel of (5) is discrete and
central. Curvature is transported by \(d\phi\), hence is zero.

The algebraic monodromy of the lift maps onto the algebraic monodromy
of \(Q\), with finite kernel. Its unipotent radical must map to the
unipotent radical of the reductive quotient; it therefore lies in a
finite group and is trivial. \(\square\)

The harmonic reduction also lifts: compatible maximal compact subgroups
give the same symmetric space under (5). Thus the projective Higgs
fields and central Higgs forms of the lift are recovered by
\((d\phi)^{-1}\). This is compatible with the principal-bundle
non-abelian Hodge correspondence; see
[Simpson, Moduli II, Section 9](https://www.numdam.org/item/PMIHES_1994__80__5_0.pdf).

Neither surjectivity on points over a nonarchimedean field nor a
restriction on the residue characteristic relative to the central
kernel occurs in this lemma. The existing simultaneous topological
lift is the datum that matters.

## 3. Torus factors and bounded projective factors

Fix a reference reductive complex representation
\(\rho_0:\pi_1(X)\to G\). In arithmetic applications it comes from
one embedding into \(\mathbb C\) of a finitely generated field
containing the coefficients of the original representation and its
group maps. This embedding supplies a reference topology. It is not
claimed to preserve the nonarchimedean harmonic datum.

For a reference torus character \(\chi_0:\pi_1(X)\to\mathbb C^*\), put
\(\chi_u=\chi_0/|\chi_0|\). The unitary character \(\chi_u\) has the
same topological line bundle as \(\chi_0\), including its torsion first
Chern class: the positive real factor is contractible and contributes
a trivial topological line. If \(\beta\in H^0(X,\Omega_X^1)\) is any
desired central form, equip the associated unitary holomorphic line
with Higgs field \(\beta\). Its unitary metric is harmonic because
\(\beta\) is closed on projective \(X\). This gives the requested
central spectrum in the reference topology. Do this in each torus
coordinate.

For a projective factor whose desired spectrum is zero, let
\((Q_i,\theta_i)\) be the reference complex harmonic Higgs bundle. For
every \(t\ne0\),

\[
 (Q_i,t\theta_i)
 \tag{6}
\]

remains polystable and has the same underlying principal-bundle
topology. Indeed, its invariant parabolic reductions and invariant
Levi reductions are the same as those for \(\theta_i\). Non-abelian
Hodge theory supplies a harmonic metric for (6); the original metric
need not remain harmonic. Its degree-\(k\) spectral tensor is multiplied
by \(t^k\), and therefore tends to zero as \(t\to0\).

This provides the bounded-factor approximation needed below. It requires
neither a unitary projective representation in the same obstruction
class nor properness of a projective-group Hitchin map.

## 4. The conditional assembly and closure theorem

For a projective type-A factor, its *standard spectral datum* means the
full unordered multiset of trace-free cotangent eigenforms, encoded by
all elementary symmetric tensors. It includes their multiplicities.
Although the standard linear representation does not descend to
\(\mathrm{PGL}_m\), these invariants of its Lie algebra are
\(\mathrm{PGL}_m\)-invariant and are well defined.

**Theorem 4.** Let \(X\) be a smooth connected projective complex
surface, \(G\) a connected reductive complex group with derived factors
of type A, and \(\iota:G\to\mathrm{GL}_N\) an algebraic representation.
Fix a reference reductive flat \(G\)-bundle \(P_0\), target standard
spectral data \(b_i\) for its projective factors, and target holomorphic
torus forms \(\beta\). For every index with \(b_i\ne0\), assume there
are reductive flat complex \(\mathrm{PGL}_{m_i}\)-bundles \(Q_{i,n}\)
such that

\[
 w(Q_{i,n})=w(Q_{0,i}),\qquad
 h(Q_{i,n})\longrightarrow b_i.
 \tag{7}
\]

Here \(Q_{0,i}\) is the corresponding projective quotient of \(P_0\),
and convergence is in the finite-dimensional space of standard
spectral tensors on \(X\). Then the rank-\(N\) spectral datum obtained
from \((b_i,\beta)\) by the weights of \(\iota\) is realized by a
semisimple complex local system on \(X\).

In an arithmetic application, the desired datum is obtained in this
way by the usual apartment-coordinate functoriality. The theorem does
not itself construct the approximations (7).

**Proof.** For nonzero factors use (7), and for zero factors use (6)
with \(t_n\to0\). By Corollary 2 all these flat projective bundles
have the reference topological type. Supply the central forms in the
reference torus topology by Section 3. Their product is a flat
\(H\)-bundle topologically isomorphic to \(Q_0\).

This product is reductive. To see this even if the factor monodromies
are correlated, take the algebraic closure of the joint image. Its
unipotent radical projects to a normal unipotent subgroup of each
reductive factor closure, hence projects trivially to every factor.
It is therefore trivial. Lemma 3 gives a reductive flat \(G\)-lift.
Applying \(\iota\) gives a semisimple rank-\(N\) local system.

Its spectral forms are obtained from the factor Cartan forms and
\(\beta\) by \((d\phi)^{-1}\) and then by the weights of \(\iota\),
with their weight multiplicities. This operation is independent of
the chosen labeling within each factor: the weight multiset is
invariant under the product of their Weyl groups.

The resulting rank-\(N\) spectral tensors converge to the target.
Here is a direct continuity justification that retains joint covectors
on a surface. For any finite-dimensional vector space \(V\), the map

\[
 V^m/\mathfrak S_m\longrightarrow\bigoplus_{k=1}^m
       \operatorname{Sym}^k V,\qquad
 \{v_j\}\longmapsto\bigl(e_k(v_1,\ldots,v_m)\bigr)_k
 \tag{8}
\]

is injective: unique factorization of
\(\prod_j(T-v_j)\) in \(\operatorname{Sym}(V)[T]\) recovers the
unordered linear factors. It is proper onto its image. Indeed,
contracting the coefficients with any element of \(V^*\) gives a
one-variable polynomial; the usual root bound, applied to a basis of
\(V^*\), bounds every coordinate of every \(v_j\). Thus (8) is a
homeomorphism onto its image. Weight operations are continuous on
the finite Weyl quotients. This proves pointwise convergence of all
rank-\(N\) coefficients. To conclude convergence of global tensors,
evaluate at finitely many points and tangent directions detecting
each finite-dimensional space \(H^0(X,\operatorname{Sym}^k\Omega_X^1)\).
Such a finite detecting set exists by elementary linear algebra.

Finally, the Hitchin map for rank-\(N\) polystable Higgs bundles with
vanishing rational Chern classes on projective \(X\) is proper, so its
image is closed. It contains the target limit. Non-abelian Hodge
theory gives the desired semisimple complex local system. Properness
here is the ordinary vector-bundle result
[Simpson, Moduli II, Theorem 6.11](https://www.numdam.org/item/PMIHES_1994__80__5_0.pdf).
\(\square\)

The choices of projective realizations and topological isomorphisms
need not form a continuous family. They are made separately at each
approximating tuple. There is also no assertion here that the final
limit retains a specified \(G\)-reduction; the conclusion is precisely
the required \(\mathrm{GL}_N\) spectral realization. Singular,
reducible and repeated limiting spectral components are all allowed.

## 5. What a rank-one differential assumption supplies

Suppose now that the data come from an arithmetic representation with
connected reductive algebraic monodromy \(G\), and \(\iota\) is the
faithful original representation. On a splitting cover write its
trace-free weight forms as \(\lambda_\mu\). If

\[
 \lambda_\mu\wedge\lambda_\nu=0
 \quad\text{for every pair of weights,}
 \tag{9}
\]

then every standard projective factor also has pairwise-wedge-zero
eigenforms. Here is the needed spanning argument. For a maximal torus,
the differences \(\mu-w\mu\), with \(w\) in the Weyl group, span the
dual of the derived Cartan algebra. Each simple factor is seen by a
faithful representation, and its reflection representation is
irreducible, so its nonzero weight differences span that factor.
The central parts cancel in each difference. Evaluating them gives
differences of the forms in (9), hence all these derived forms lie in
the same line at the generic point. The standard weights of each
type-A Lie algebra are linear combinations of these differences.

The assembly theorem needs less: each unbounded projective factor may
separately have differential rank at most one, without wedge-zero
relations between different factors. Their cotangent directions can
be independent. The factorization theorem then applies separately
to each such factor. Nevertheless, using that factorization to verify
(7) still requires a spectral construction retaining the full
reference \(\mu_{m_i}\)-class. An unqualified spectral realization
on an orbicurve, or matching only local inertia restrictions, is not
a substitute for (7).

The present assembly uses connected \(G\). It does not preserve
unspecified outer actions of a disconnected monodromy group, and no
claim about non-type-A simple factors is made.
