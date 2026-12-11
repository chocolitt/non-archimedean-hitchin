# A periodic version of Viterbo's construction: proof audit

August 30, 2026.

**Audit verdict.** The periodic construction below survives the checks
recorded here, using ordinary bubble-free, parameterized strip Floer
theory. In particular, the limiting and sheaf-theoretic steps do not
require KPS. This is an extension of the exact construction, not a
theorem about nonexact Lagrangians quoted from Viterbo.

This note verifies the quantization construction only. The older
conditional arithmetic/Hitchin writeups have not been promoted to
unconditional results by this audit.

## 1. The object to be constructed

Write \(M=X_{\mathbf R}\), \(k=\mathbf F _2\), and
\(\ell=\operatorname{Re}\lambda\) on the real cotangent bundle \(T^*M\).
Let \(Y\subset T^*M\) be the given compact smooth complex Lagrangian,
with finite projection to \(M\). Suppose that
\[
  \phi:Y\longrightarrow\mathbf R/\mathbf Z,\qquad d\phi=\ell|_Y.
\]
The desired positive conic Lagrangian is
\[
 \widehat Y_\phi=
 \{(x,\phi(y);-\tau p,\tau):y=(x,p)\in Y,\ \tau>0\}
 \subset T^*(M\times S^1).
\]
We seek an actual object \(F\in D^b(k_{M\times S^1})\) such that
\[
 SS(F)\setminus0=\widehat Y_\phi,\qquad \mu F\simeq k_Y,
\]
with the grading normalized by the complex Lagrangian structure.
When working on \(M\times\mathbf R\), the same notation for the
conic Lagrangian means its full inverse image from the circle.
Ordinary stalks may be infinite-dimensional. In particular this is
not a claim about the usual category of constructible sheaves with
finite-dimensional stalks.

There is an additional desired \(k[[T]]\)-action, with \(T\) equal to
positive full-period continuation. It is not an assertion that the
ordinary stalks are \(T\)-adically complete, or that the microstalk is
free over \(k[[T]]\). The desired microstalk is \(k=k[[T]]/(T)\).

The construction uses the representation only through \(Y\) and its
integral phase. It does not place the original representation on \(Y\)
as a coefficient system.

## 2. A disc-free almost-complex structure with a standard end

The calculation in [generic_angle_cotangent_discs.tex](generic_angle_cotangent_discs.tex)
provides an almost hyper-Hermitian triple and a family \(J_\theta\).
For the metric \(g_f\), one has
\[
 \omega(v,J_\theta v)=\cos\theta\,|v|_{g_f}^2.
\]
On the end where \(f(r)=r\), one also has
\(d^c_{J_\theta}r=\operatorname{Re}(e^{-i\theta}\lambda)\).
A nonconstant \(J_\theta\)-disc with boundary on \(Y\) has
\[
 \int u^*d\lambda=e^{i\theta}\operatorname{Area}_{g_f}(u).
\]
There are only countably many relative periods. A suitable constant
angle \(\theta_0\in(-\pi/2,\pi/2)\) therefore excludes every such disc.

For the strip construction it is useful to make the almost-complex
structure standard at infinity. This requires a small extra argument.
Choose \(R\) beyond both \(Y\) and the threshold where \(f(r)=r\).
Keep \(\theta=\theta_0\) for \(r\le R\), and decrease it slowly to zero
over a sufficiently long logarithmic annulus. Put
\[
 A_\theta=\operatorname{Re}(e^{-i\theta}\lambda),\qquad
 B_\theta=\operatorname{Im}(e^{-i\theta}\lambda).
\]
For \(J=J_{\theta(r)}\),
\[
 dd^c_Jr=\omega_\theta+\theta'(r)\,dr\wedge B_\theta.
\]
Both covectors in the error term have \(g_f\)-norm \(\sqrt r\).
Consequently \(|r\theta'(r)|<1/4\) makes the Levi form positive.
Such a taper exists. The radial maximum principle keeps every
\(Y\)-disc inside the unchanged region. Thus this new \(J_*\) is
disc-free and is of the standard real-cotangent contact type at
infinity. Exactness of \(\omega=d\ell\) excludes spheres.

One must not use a generic constant rotation at infinity for real
conormal boundary conditions: the imaginary part of \(\lambda\) need
not vanish on those conormals. The taper repairs this issue.

## 3. The action cover, not integral mixed-strip areas

For a graph \(P_f=\Gamma_{df}\), consider paths \(\gamma\) from \(Y\)
to \(P_f\). Their action is naturally circle-valued:
\[
 {\cal A}_f(\gamma)
  =\int_\gamma\ell+\phi(\gamma(0))-f(\pi\gamma(1))
   \pmod{\mathbf Z}.
\]
Pull back \(\mathbf R\to\mathbf R/\mathbf Z\). This is the action
cover; it is defined for the entire family of graphs at once.
At an intersection \(y\in Y\cap P_f\), with a lift \(s\) of \(\phi(y)\),
the action is
\[
 A_f(y,s)=s-f(\pi(y)).
\]
Let \(T(y,s)=(y,s+1)\). It increases action by one.

Mixed strips do not generally have integral areas. Their real endpoint
actions have offsets, while the deck exponents are integers. Only the
latter integrality is used.

Use strips with \(Y\) at the bottom boundary and \(\Gamma_{df_s}\)
at the top. With the convention that the differential raises action,
Stokes's formula gives
\[
 E(u)=A_+(u_+)-A_-(u_-)
       +\int_{\mathbf R}\partial_s f_s(\pi u(s,1))\,ds.
\]
If \(f_s\) decreases pointwise, this implies
\[
 0\le E(u)\le A_+(u_+)-A_-(u_-).
 \tag{1}
\]
For a parameterized continuation, use (1) for each fixed parameter
value and its associated monotone graph path. Variation of \(J\)
adds no term to this identity.

## 4. The analytic diagram and a transversality correction

For each finite compact family of graph functions, use domain-dependent
tame almost-complex structures equal to \(J_*\) in a domain collar of
the boundary on \(Y\), and standard outside a sufficiently large
compact set. Every possible \(Y\)-disc bubble sees \(J_*\). A bubble
on a graph has zero area because that graph is exact. Spheres also
have zero area. For this finite family, the graphs have bounded fiber
coordinates, and the radial maximum principle gives the needed
compactness at infinity.

No uniform image bound over all increasingly steep graph
approximations is asserted.

**Correction:** varying \(J\) alone is not sufficient for all
continuation families. At a constant strip its variation contributes
\(\delta J\,du=0\), and a persistent common critical point can have
negative continuation index.

The repair is to start with strictly ordered functions,
\(f_0>f_1>\cdots>f_m\), on compact \(M\). On each transition region,
a strictly decreasing interpolation has a positive monotonicity
margin. Small graph-family perturbations supported in that region
preserve \(\partial_s f_s\le0\), while moving the boundary jets
responsible for constant solutions. Together with interior \(J\)
variations these supply the usual relative regularity argument.
For higher maps, use compactified cubes of continuation paths. Their
faces are previously chosen paths and concatenations of such paths.
Extend relative to the faces by convex interpolation; insert a small
strictly decreasing interpolation in the interior to provide slack
where boundary jets will be varied. Near broken faces use the glued
data. Small perturbations supported away from those faces preserve
the inequality. Identities are normalized separately. Only
continuation strips are used, not additional mixed polygons.

For a local comparison below, graph perturbations are supported in the
active base neighborhood. Outside it, only primitive constants vary.
The stationary exterior intersections need no boundary-jet
perturbation. Their linearized operator has fixed transverse linear
Lagrangian boundary conditions. Stokes makes the area of a decaying
kernel vector zero, and tameness makes that vector zero. The index
is zero, so the operator is invertible, also for varying \(J\).

The strip-moduli framework is older: see
[Abouzaid, Sections 3--4](https://arxiv.org/pdf/1404.2659), especially
the disc-free assumption (3.1), Lemma 3.5, and the higher continuation
cubes in Section 4.2. This is a template for the analytic argument,
not a citation of our theorem. His Remark 3.10 explains why arbitrary
continuation does not preserve the Novikov lattice; our separate
monotone-graph identity is essential.

All choices can be made invariant under common additive shifts of
the graph primitives: that action on chains is free, so make choices
on its orbits, inductively relative to the faces. In particular this
gives the required integer equivariance.

## 5. Completion, thresholds, and strictification

The Floer module \(C_f\) consists of formal sums for which there are
only finitely many nonzero terms below any fixed action level. It is
finite free over \(k((T))\). Write \(C_f^{\ge b}\) for the subcomplex
generated at actions at least \(b\), and use the threshold quotient
\[
 C_f^{<b}=C_f/C_f^{\ge b}.
\]
Every element of this quotient has finite support. Multiplication by
\(T\) is locally nilpotent on it, so any power series in \(T\) acts
by a finite sum on each element. This gives an actual \(k[[T]]\)-module.

Inequality (1) makes the differentials and all higher continuation
operators filtered. Their compactified one-dimensional moduli spaces
have only the broken-strip boundaries, giving the coherent-diagram
relations.

Use direct-sum bar rectification, after taking threshold quotients.
The algebraic mechanism is [Viterbo, Sections 4--5](https://arxiv.org/pdf/1901.09440),
especially Propositions 4.6, 5.3, 5.4, and 5.8.
It produces strict restriction maps and respects action subquotients.
There is no further product totalization or completion in bar length.

To extend from strict to weak order, use the one-sided regularization
\[
 \overline C(f;b)=
       \mathop{\mathrm{colim}}_{\epsilon\downarrow0} C(f+\epsilon;b).
 \tag{2}
\]
For \(f\ge g\), the strict maps from \(f+\epsilon\) to
\(g+\epsilon/2\) induce the desired map. Compositions agree after
cofinal reindexing. Constant shifts leave graph geometry unchanged.

There is an endpoint issue, not literal equality of filtered complexes:
(2) includes the action-\(b\) layer, whereas \(C_f^{<b}\) excludes it.
The extra layer maps to zero under every strict time restriction
\(b\to b'<b\). At any point \(t<b\), choose \(t<b'<b\); the discrepancy
therefore has zero associated sheaf. This argument uses finite support,
and also applies to the direct-sum bar construction.

Here and below the time half-lines form a basis for the *lower*
topology on \(\mathbf R\), not for its usual topology. First sheafify
on that topology, then take inverse image along the continuous map
from the usual real line. The endpoint assertion is an assertion
about the resulting sheaf, not about the raw filtered complexes.

At this stage the graph functions themselves are transverse.
Choose the object data independently of additive constants and use
stationary-graph continuation for constant-shift arrows. This makes
the action-layer description of (2) literal.

Adding a constant does **not** make a nontransverse graph transverse.
When necessary, use a generic graph perturbation within a strict
pointwise margin. The all-probe definition below uses only transverse
graphs, so there is no need to define a complex at a nontransverse
endpoint.

## 6. Raw sheaf and boundedness

Here is a precise choice of spatial indexing, needed for the local
argument. Fix a generic background function \(f_0\). For a relatively
compact basic open \(U\), let \(\mathcal A(U)\) be the category of
transverse smooth graph functions satisfying
\[
 f>f_0\quad\hbox{on }\overline U,
\]
ordered decreasingly. Use the filtered colimit of the rectified
threshold complexes over \(\mathcal A(U)\). An inclusion \(V\subset U\)
gives \(\mathcal A(U)\subset\mathcal A(V)\), hence a restriction map.
Sheafification gives the raw sheaf.

This is a neighborhood/one-sided version of the usual conormal-probe
definition, not a claim about its literal value at an arbitrary \(U\).
To compare their associated sheaves, shrink \(U\) to \(V\) with
\(\overline V\subset U\). Any function strictly above \(f_0\) on
\(U\) has a uniform margin on \(\overline V\). Cutoff probes of the
form \(f_0+\delta-Cq_V\), with arbitrarily small \(\delta>0\), then
lie below that function for large \(C\). Constant shifts replace
threshold \(b\) by \(b+\delta\), and arbitrarily small such shifts
are cofinal when taking the ordinary-time stalk. This gives the
stalkwise comparison with the usual conormal-probe sheaf, including
the exact construction used below.

The background function replaces the phase by \(\phi-f_0\).
Transport the resulting sheaf by \(t\mapsto t+f_0(x)\) at the end.
In the formulas for the target microsupport we suppress this
harmless coordinate change.

Integer deck translations act coherently on this construction.
They will be used for descent after the positive projector.

The raw bar model is not termwise bounded. Its associated sheaf is
cohomologically bounded, for the following reason.

The complex Lagrangian \(Y\) has an integer grading, and its grading
function relative to the metric cotangent polarization is bounded
because \(Y\) is compact. The canonical grading of a graph is,
up to the fixed normalization,
\[
 \frac1\pi\sum_{i=1}^{\dim M}\arctan(\lambda_i),
\]
where the \(\lambda_i\) are the Hessian eigenvalues in the rescaled
metric splitting. Its range is uniformly bounded, independently of
the graph. The intersection
index differs from these phase lifts by a bounded quantity depending
only on \(\dim M\). Thus every Floer generator lies in one fixed
finite degree interval. Deck translation has degree zero.

The objectwise bar comparison is a quasi-isomorphism, including
thresholds. Filtered colimits, sheafification, and inverse image
preserve this uniform cohomological bound. Thus \(F_0\in D^b\),
despite its possibly infinite-dimensional stalks.

## 7. Why short windows suffice for positive microsupport

There is no need to assume that a raw presheaf value is already the
derived section complex of its sheafification.

Fix \(a<t_0<b\). On \(M\times(a,b)\), the restriction from threshold
\(t\) to threshold \(a\) gives, after sheafification, a triangle
\[
 F_{[a,\bullet)}\longrightarrow F_0
       \longrightarrow \operatorname{pr}_M^{-1}H_a
       \overset{+1}{\longrightarrow}.
 \tag{3}
\]
Define the first term as the actual fiber of the threshold map,
using the same endpoint convention in all terms. Before the
one-sided regularization its complex is \(C_f^{[a,t)}\); afterward
the literal endpoint convention can instead be \((a,t]\).
Changing the fixed lower-end convention changes a time-constant
term and does not change positive microlocalization.

The third term in (3) comes from the fixed-threshold-\(a\) diagram.
It is not asserted to be the ordinary restriction of \(F_0\) to
time \(a\). The third term is
constant in the time direction, so its nonzero microsupport has
\(\tau=0\). Consequently the short-window diagram determines \(F_0\)
microlocally on \(\{\tau>0\}\).

This is the precise place where action tails can be discarded for
the local calculation. They have not been discarded from the global
Floer complexes.

## 8. Boundary confinement, including at ramification

Fix \(x_0\). The finite set \(\pi^{-1}(x_0)\) has disjoint coordinate
neighborhoods in \(Y\), each with a real primitive for \(\ell\).
Choose slightly larger neighborhoods and compact collars between
the two boundaries. Their projections avoid some neighborhood
\(U_1\) of \(x_0\).

Choose the collars to avoid the finitely many transverse
intersections with the background graph. For
\(\overline U\subset U_1\), restrict \(\mathcal A(U)\) to all probes
which equal \(f_0-c\) outside \(U_1\), for some \(c>0\). This is a
cofinal restriction, as follows.

Given finitely many \(f_i\in\mathcal A(U)\), choose \(\delta>0\)
and \(V\supset\overline U\), with \(\overline V\subset U_1\), on
which every \(f_i>f_0+2\delta\). Choose a cutoff \(\chi=1\) near
\(\overline U\), supported in \(V\). For sufficiently large \(c\),
\[
 g=f_0+\delta\chi-c(1-\chi)
\]
is strictly below every \(f_i\), strictly above \(f_0\) on
\(\overline U\), and equal to \(f_0-c\) outside \(U_1\).
A small generic perturbation inside \(U_1\) preserves these
inequalities and gives a transverse graph. One may impose any
additional lower bound on \(c\). This proves filtered homotopy
cofinality, and the inclusions commute with spatial restrictions.
One fixed function \(q_U\) without these margins would not
automatically be cofinal.

All these probes have the same geometry on the collars. Their
monotone continuation paths retain that geometry outside \(U_1\);
the graph perturbations are supported inside \(U_1\).
Add similar collars around the finitely many exterior intersections.
Choose small target tubes around all collars, disjoint from all
probe graphs, and require
\[
 J_{\delta,s,t}(z)=J_*(z)
\]
there for every parameter and domain point, with no Hamiltonian
term. Ordinary boundary monotonicity now gives a single number
\(\varepsilon>0\) such that a strip whose \(Y\)-boundary crosses
one of these collars has energy at least \(\varepsilon\).
The number is independent of the probes and parameters.

Take \(b-a<\min(\varepsilon,1)\). By (1), every operation contributing to the
short-window diagram keeps its \(Y\)-boundary in one such chart,
or in a separate neighborhood of one of the exterior intersections.
This includes higher continuation maps.

The assertion is confinement of the **boundary on \(Y\)**. It is not
confinement of the entire strip image. The latter assertion is false
for unrestricted steep graph approximations, even for a zero section.

The restricted collar-probe diagram has its own bar rectification.
Its natural inclusion into the restricted global bar is an
objectwise quasi-isomorphism: both compare to the same length-zero
Floer complex. Thus arbitrary intermediate functions in the global
bar do not invalidate this local argument.

It is legitimate to make these special choices separately for each
local calculation. Changing the almost-complex data, still keeping
\(J_*\) on the \(Y\)-boundary, gives filtered continuation comparisons
at fixed graphs. Homotopies of these comparisons give a coherent
equivalence of diagrams. The same compactness and regularity
arguments apply, and the fixed-graph energy identity has no
filtration loss. Thus the associated sheaf is unchanged.

## 9. Exact completions and the periodic exterior issue

Complete each small Lagrangian chart to a compact exact Hamiltonian
image \(L_j\) of the zero section, agreeing with \(Y\) through its
collar. Such a completion follows by extending a local Hamiltonian
description with a cutoff.

**Use the same ambient Floer equation everywhere for \(Y\) and \(L_j\).**
Agreement of the equation merely near the chart would not suffice,
because strip interiors can leave it. With globally identical data,
the confined-boundary blocks have exactly the same solutions,
linearized equations, and compactifications. After identifying the
blocks, the established exact sheaf construction for \(L_j\) can
be used: a compact Hamiltonian image of the zero section admits a
generating function quadratic at infinity, to which Viterbo's
Theorem 7.4 applies. It is not necessary to localize a Floer-to-Morse
homotopy inside \(Y\).

There is a further periodic correction. In the exact construction,
exterior critical values eventually leave a fixed action window.
This assertion is false for the union of all integer lifts: new
lifts keep entering that window.

The correct statement is a filtered-colimit statement. For a fixed
exterior intersection, the action is \(a_j+c+n\). A low-energy
continuation keeps its \(Y\)-boundary in that intersection's chart,
so it preserves the integer label \(n\). Each fixed generator
therefore eventually exits the window as \(c\) increases. These
exterior blocks have zero filtered colimit.

On an exact completion, the same argument can be written
algebraically:
\[
 C_{\mathrm{per}}^{[a,b)}
       =\bigoplus_{n\in\mathbf Z} C_{\mathrm{exact}}^{[a-n,b-n)}.
 \tag{4}
\]
The differential and continuation maps preserve the summand label.
Filtered colimits commute with this direct sum. No simultaneous
stabilization in \(n\) is required.

First make the additional branches of a completion over \(x_0\)
transverse, so that there are finitely many. A Hamiltonian constant
near one such intersection, and supported away from the prescribed
germ, changes its primitive value while fixing its local geometry.
Independent small changes separate those values, modulo integers,
from the desired phase. Then choose \([a,b]\) sufficiently short
and shrink the base neighborhood. With background \(f_0\), the
values to avoid are the primitives minus \(f_0(x_0)\).
Thus the additional branches do not affect the chosen positive
microlocal chart.

Combining (3), the identical confined-boundary diagrams, and (4)
reduces the positive microsupport calculation to the exact
completion. Its local generating function gives
\[
 SS(F_0)\cap\{\tau>0\}=\widehat Y_\phi,\qquad
 \mu F_0\simeq k_Y.
 \tag{5}
\]
A test graph transverse to \(Y\) gives one nondegenerate Morse
generator, also at ramification. A multiple critical point in a
*fixed fiber* is not a microstalk calculation. Finally, the integer
grading removes shifts, and a rank-one \(\mathbf F _2\)-local system
has no nontrivial scalar monodromy.

## 10. Eliminating horizontal microsupport by an older theorem

Equation (5) alone is not yet the desired full-microsupport assertion.
Define the ordinary Tamarkin projector in the time variable:
\[
  F^+_{\mathbf R}=k_{[0,\infty)}\star_!F_0.
\]
[Guillermou--Schapira](https://webusers.imj-prg.fr/~pierre.schapira/ResPapers/GSTam.pdf),
Proposition 3.17(ii), says that the map \(F^+_{\mathbf R}\to F_0\)
is an isomorphism on positive microsupport. Proposition 3.19 identifies
it as the left-projector representative.

Compactness of \(Y\) gives a bound \(|\xi|\le C\tau\) on (5). This
is a closed strict positive cone after adding its zero covectors.
Their Theorem 3.27, or its specialization Lemma 4.1, therefore gives
\[
 SS(F^+_{\mathbf R})\subset \widehat Y_\phi\cup0.
\]
The positive microstalks are unchanged. These theorems allow arbitrary
modules as stalks; finite-dimensionality is not required.

Convolution commutes canonically with time translations. Hence the
coherent integer action descends \(F^+_{\mathbf R}\) to an actual
sheaf \(F\) on \(M\times S^1\), with the stated positive microstalks
and no other nonzero microsupport.

## 11. The period parameter

All counts commute with the action-cover deck translation \(T\).
Threshold quotients and direct-sum bar models have locally nilpotent
\(T\), so are actual \(k[[T]]\)-modules. The projector can also be
performed in \(k[[T]]\)-module sheaves.

The primitive shift \(f\mapsto f-1\) leaves the graph geometry fixed
and increases all actions by one. Constant continuation preserves
the geometric generator; identifying the shifted action cover
makes this map multiplication by \(T\). Thus \(T\) is the geometric
full-period continuation, not an arbitrarily chosen endomorphism.
Rectification and sheafification preserve this identification.
For clarity, the projector compatibility can be checked directly.
On a lower-topology generator \(k_U\boxtimes k_{(-\infty,b)}\), the
restriction morphism for a time shift \(c\ge0\) is the open-inclusion
map to \(k_U\boxtimes k_{(-\infty,b+c)}\). Suppress \(k_U\) and apply
the projector \(\Pi\) to
\[
 k_{(-\infty,b)}\longrightarrow k_{\mathbf R}
       \longrightarrow k_{[b,\infty)}\longrightarrow.
\]
Since \(\Pi k_{\mathbf R}=0\) and
\(\Pi k_{[b,\infty)}=k_{[b,\infty)}\), one obtains
\[
 \Pi k_{(-\infty,b)}=k_{[b,\infty)}[-1].
\]
The projected inclusion is exactly restriction from
\(k_{[b,\infty)}[-1]\) to \(k_{[b+c,\infty)}[-1]\). This is the
canonical positive continuation induced by the kernel map
\(k_{[0,\infty)}\to k_{[c,\infty)}\).

The calculation is natural in \(U,b,c\), so the functorial
basis-presheaf resolution extends it to all the sheaves in use,
including its composition coherence. Thus after the projector and
deck descent, \(T\) remains the geometric full-period operator.
Locally on positive microsupport it acts by zero.

None of this asserts \(T\)-adic completeness of the resulting
ambient sheaf. The completion needed to define the Floer complexes
and the ordinary stalks of the final sheaf are different objects.

## 12. Scope of the conclusion

Viterbo's stated theorem is for exact Lagrangians; it does not state
this periodic theorem. The extension above must stand on its own
verification of the constrained continuation-strip data, the
short-window local comparison, and their limiting conventions.
The old exact theorem is used only after passing to actual exact
completions. No general Fukaya-to-sheaf equivalence, almost category,
or KPS localization is used.

This note concerns the construction of \(F\). Verifying it does
not by itself re-audit every earlier claim about the arithmetic lattice sheaf
\(\mathcal P\), its right-adjoint comparison, or the final
Hitchin-image implication.
