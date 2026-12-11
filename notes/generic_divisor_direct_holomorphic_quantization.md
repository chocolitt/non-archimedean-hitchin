# Direct holomorphic quantization near a generic spectral divisor

5 September 2026.

**Subsequent extensions.** The
[primitive half-canonical construction](smooth_normalization_primitive_halfcanonical_quantization.md)
gives a formal quantization on the whole selected divisor tube for
every immersed normalization component, with arbitrary ramification
and mixed primitive characters. The
[cyclic-coefficient construction](cyclic_residue_normalization_quantization.md)
also gives a holomorphic connection linear in \(\hbar\) locally
on the base when the first centered normal order is \(em+1\),
and for every transverse degree-three component after a suitable
choice of spectral sheaf. The latter statement does not yet include
descent around the entire divisor. Neither construction supplies
matching with a previously fixed complement object; that issue is
made explicit in the
[fixed-microline criterion](immersed_divisor_fixed_microline_matching.md).

There is a direct route to a holomorphic quantization near a generic
divisor when the individual transverse components of the spectral
normalization have degree at most two. It permits arbitrarily many
such components to meet at the same cotangent point, arbitrary
generic multiplicities, and permutation of the components along the
divisor. It uses closedness of the spectral one-forms and finite-cover
geometry; no arithmetic coefficient lift, actual norm block, or
preserved norm phase is required.

The output is an actual holomorphic family of integrable
\(\hbar\)-connections on a vector bundle near the entire divisor.
In particular it gives the formal connection required by the
[global quantization bridge](global_dq_lattice_higgs_bridge.md), but
only on this neighborhood. Matching it with one connection on the
complement of the divisor remains a separate global problem.

## 1. Statement and notation

Let \(X\) be a smooth complex algebraic surface and let
\(Y\subset T^*X\) be a reduced algebraic spectral surface finite over \(X\).
Keep a positive integer multiplicity on each irreducible component
of \(Y\); thus the datum to be realized is a spectral cycle, which
may come from a nonreduced spectral scheme. Assume that the
tautological one-form is closed on the smooth locus of the
normalization
\[
                          \nu:\Sigma\longrightarrow Y.
\tag{1}
\]
These closed forms are supplied by the pluriharmonic building
construction in the application. The theorem below is formulated
geometrically and does not otherwise use a representation.

Let \(D\subset X\) be a smooth connected portion of an algebraic
divisor. Delete finitely many exceptional points so that the
following generic properties hold. The normalization \(\Sigma\)
is smooth above \(D\), the reduced inverse image of \(D\) has
disjoint smooth branches, and the map on each transverse component
has the form
\[
                (u,s)\longmapsto(z=u^e,s),\qquad D=\{z=0\}.
\tag{2}
\]
All local ramification indices and the leading nonzero coefficients
used below are constant and nonvanishing along the remaining
components. We may use a tube of varying radius around noncompact
\(D\), shrinking it whenever necessary.

The integer \(e\) in (2) counts sheets of one transverse
normalization component. It does not count all the sheets meeting at
one cotangent point. Several distinct normalization points can have
exactly the same image in \(Y\) above \(D\).

**Theorem.** Suppose every transverse ramification index in (2) is
\(1\) or \(2\). There is a neighborhood \(U\) of \(D\), a
holomorphic vector bundle \(E\) on \(U\), and a family
\[
 \nabla_{\hbar}:E\longrightarrow E\otimes\Omega_U^1,
 \qquad
 \nabla_{\hbar}(fs)=f\nabla_{\hbar}s+\hbar\,df\otimes s,
 \qquad \nabla_{\hbar}^{2}=0,
\tag{3}
\]
depending polynomially on \(\hbar\), whose central Higgs field
\(\theta=\nabla_0\) has exactly the prescribed spectral cycle
over \(U\), with every generic multiplicity retained.

The bundle may be chosen to carry a flat connection with finite
monodromy, and (3) has the form
\(\nabla_{\hbar}=\hbar\nabla^{\mathrm{flat}}+\theta\).
Finite monodromy here refers to this underlying flat connection,
not to the generally different flat connection
\(\hbar^{-1}\nabla_{\hbar}\) for nonzero \(\hbar\).

The theorem does not prescribe the central coherent sheaf's gluing
on a nonnormal spectral surface, the original microlocal local
system, or any chosen local arithmetic reduction. It realizes the
spectral cycle.

## 2. The cover labeling normalization components

Normalize the reduced inverse image of \(D\) in \(\Sigma\),
retaining its components dominating \(D\). After the generic
exclusions above, the resulting map
\[
                             C\longrightarrow D
\tag{4}
\]
is finite étale. Its fiber labels the individual transverse
normalization components. Using \(\Sigma\), rather than \(Y\),
in this definition keeps distinct normalization branches separate
even when their central cotangent images agree.

Choose a tubular neighborhood \(U\) retracting onto \(D\).
The finite covering (4) extends to a finite covering
\[
                              q:U_C\longrightarrow U.
\tag{5}
\]
The covering has a unique complex structure making \(q\) a local
biholomorphism; it is a finite étale holomorphic map. The inverse
image of \(D\) is identified with \(C\).

In \(\Sigma\times_U U_C\), the tautological label on \(C\)
selects one transverse component. Finiteness permits separating it
from all the other normalization points near \(C\). After shrinking
the tube it gives a selected finite component over each connected
component of \(U_C\), of degree \(e\) as in (2). Its generic
cycle multiplicity, denoted by \(m\), is constant there.

It suffices to construct a connection for this selected component
on \(U_C\), with rank \(em\), and push it forward by (5).
Locally (5) is a disjoint union of copies of the base, so pushforward
is a direct sum of the constructed connections. The identity
\(\Omega^1_{U_C}=q^*\Omega^1_U\) gives (3), and integrability
can be checked on these local sheets. The underlying flat bundle
also retains finite monodromy: induction of a finite-image
representation from a finite-index subgroup has finite image.
For example its matrices lie in a finite permutation group acting
on a finite product of the original finite matrix images.

Each original normalization component occurs exactly once among
the labels in (4). Thus this pushforward preserves the desired
generic spectral multiplicities. The cover is the actual label
cover; pushing one selected component from a larger Galois cover
without correcting for its stabilizer would repeat components.

## 3. Components of transverse degree one

If \(e=1\), the selected normalization component is locally a
graph over the base and, after shrinking, has degree one everywhere
on its selected tube. Its eigenform is a global holomorphic closed
one-form \(\lambda\) there. On the trivial rank-\(m\) bundle set
\[
                         \nabla_{\hbar}=\hbar\,d+\lambda I_m.
\tag{6}
\]
It is integrable because \(d\lambda=0\), and its central spectral
cycle is the graph of \(\lambda\) with multiplicity \(m\).
Periods of \(\lambda\) need not vanish or be integral: (6) uses
the one-form itself, not a globally chosen primitive.

## 4. Components of transverse degree two

Write \(B\) for one connected component of \(U_C\) with
\(e=2\), and again denote its central divisor by \(D\).
The selected normalized double cover has its involution \(\sigma\).
The invariant mean \(\alpha\) of its two eigen-covectors descends
to a holomorphic closed base one-form on \(B\). Subtract it.

Locally use \((u,s)\mapsto(z=u^2,s)\). The remaining covector
can be written
\[
                         p(u,s)\,dz+q(u,s)\,ds,
\tag{7}
\]
with both coefficients odd in \(u\). Closedness of its pullback
to the normalization says
\[
                            \partial_u q=2u\,\partial_s p.
\tag{8}
\]
At a generic point, the first nonzero odd transverse coefficient has
the form
\[
 p=u^kP(z,s),\qquad q=u^{k+2}Q(z,s),
 \qquad k\ge1\text{ odd},\quad P(0,s)\ne0.
\tag{9}
\]
Equation (8) gives the order of \(q\); the integration constant
is zero by oddness. If \(p\) vanished identically, (8) and oddness
would also give \(q=0\), contrary to two distinct generic sheets.

There is an odd primitive, normalized to vanish over \(D\),
\[
                  H=u^{k+2}A(z,s),\qquad A(0,s)\ne0.
\tag{10}
\]
The normalization determines the local primitive uniquely. On
overlaps the primitives agree after label matching, since their
differences are constants vanishing on the divisor. In particular
\(\sigma^*H=-H\), and its square descends to a global holomorphic
function on \(B\):
\[
                    G=H^2,\qquad\operatorname{div}(G)=ND,
                         \qquad N=k+2\ge3\text{ odd}.
\tag{11}
\]
This is also obtained by integrating the closed trace-free form on
a normalization tube retracting onto the inverse-image divisor:
its periods vanish because its restriction to that divisor is zero.

Choose local transverse coordinates \(w_i\) satisfying
\[
                           w_i^N=G.
\tag{12}
\]
They are coordinates because locally
\(G=z^N A(z,s)^2\), so \(w_i=zA(z,s)^{2/N}\) after choosing
a root of the unit. On connected overlaps,
\[
                    w_j=\zeta_{ij}w_i,
                       \qquad\zeta_{ij}\in\mu_N
\tag{13}
\]
with constant \(\zeta_{ij}\) satisfying the exact cocycle.
The two eigenforms now have the exact expression
\[
                \alpha\ \pm\ \frac N2 w_i^{N/2-1}\,dw_i.
\tag{14}
\]
The half-integer powers are on the local double normalization.
Tangential coordinate changes may depend on \(w_i\); this does
not change (12)--(14).

## 5. The matrix connection and its descent

On a normal-form chart put
\[
 \Phi_i=\alpha I_2+
 \begin{pmatrix}
  0&1\\[2pt]
  (N/2)^2w_i^{N-2}&0
 \end{pmatrix}dw_i,
 \qquad
 g_{ij}=\begin{pmatrix}\zeta_{ij}&0\\0&1\end{pmatrix}.
\tag{15}
\]
These matrices give the identities
\[
                       \Phi_j=g_{ij}\Phi_i g_{ij}^{-1},
               \qquad dg_{ij}=0.
\tag{16}
\]
Indeed, the upper-right entry scales by \(\zeta_{ij}\), while
the lower-left entry scales by
\(\zeta_{ij}^{N-1}=\zeta_{ij}^{-1}\). This is exactly the
conjugation in (16).

Use the convention that a section has coordinate columns related
by \(s_j=g_{ij}s_i\). The cocycle (13) defines a holomorphic
rank-two bundle \(E_B\) with a flat connection given locally by
\(d\). Its monodromy lies in the finite group \(\mu_N\).
Equations (16) show that
\[
                              \nabla_{\hbar,i}=\hbar\,d+\Phi_i
\tag{17}
\]
glues to a global \(\hbar\)-connection on \(E_B\).

Its curvature is
\[
                       \hbar\,d\Phi_i+\Phi_i\wedge\Phi_i=0.
\tag{18}
\]
For the first term, \(d\alpha=0\) and every other entry is a
function of \(w_i\) times \(dw_i\). For the second, the scalar
\(\alpha I_2\) has canceling mixed wedge terms, and the
remaining matrix-valued form is a multiple of \(dw_i\).
This checks flatness for every \(\hbar\), including the Higgs
integrability assertion at \(\hbar=0\).

The eigenforms of \(\Phi_i\) are exactly (14). More explicitly,
if \(\xi\) is the coefficient of the trace-free Higgs field in
the \(dw_i\) direction, its polynomial is
\[
                         \xi^2-(N/2)^2w_i^{N-2}.
\tag{19}
\]
All trace-free tangential coefficients are zero. Consequently the
central spectral cycle is the selected double component with
multiplicity one. Taking \(m\) copies retains its prescribed
multiplicity. Together with (6) and the finite étale pushforward
in Section 2, this proves the theorem.

The same matrix formula works for an unramified two-graph cluster
with \(N\ge4\) even, provided the two multiplicities agree. If
the multiplicities differ, they distinguish the two unramified
branches globally and (6) can be applied to each separately. This
alternative is not needed when using the individual normalization
labels of Section 2.

## 6. A higher-degree cyclic case

The same construction works in higher degree under a specific
additional hypothesis. On a selected degree-\(e\) component,
subtract the invariant mean \(\alpha\) and normalize the local
primitives to vanish over \(D\). Suppose their entire orbit is
\[
                         \{\zeta_e^jH:0\le j<e\},
\tag{20}
\]
where \(\zeta_e\) is a primitive \(e\)-th root of unity; write
\(H_j=\zeta_e^jH\). This
means that the primitive has a single character for the cyclic
deck group, rather than a sum of different characters. Suppose
locally, with \(z=u^e\),
\[
               H=u^n A(z,s),\qquad A(0,s)\ne0,
                        \qquad n>e,\quad\gcd(n,e)=1.
\tag{21}
\]
The coprimality ensures that the generic spectral degree is \(e\).

The normalized primitive orbit is permuted on overlaps. Hypothesis
(20) therefore makes \(G=H^e\) a global holomorphic function,
with divisor \(nD\). Choose \(w_i^n=G\). As before,
\(w_j=\zeta_{ij}w_i\) with an exact constant \(\mu_n\)-cocycle.
The centered primitives are the branches of \(w_i^{n/e}\).

Let \(C_i\) be the \(e\)-by-\(e\) matrix with ones on the
superdiagonal, bottom-left entry
\((n/e)^e w_i^{n-e}\), and all other entries zero. Set
\[
 \Phi_i=\alpha I_e+C_i\,dw_i,
 \qquad
 D_{ij}=\operatorname{diag}
        (\zeta_{ij}^{e-1},\zeta_{ij}^{e-2},\ldots,\zeta_{ij},1).
\tag{22}
\]
Then \(\Phi_j=D_{ij}\Phi_iD_{ij}^{-1}\). Each superdiagonal
entry scales by \(\zeta_{ij}\). The bottom-left entry scales
by \(\zeta_{ij}^{n-e+1}=\zeta_{ij}^{1-e}\), exactly the ratio
of the last and first diagonal entries of \(D_{ij}\).

These constant transition matrices give an actual rank-\(e\)
bundle, and \(\hbar\,d+\Phi_i\) glues to an integrable family.
The curvature computation is the same as (18). Its centered
characteristic equation is
\[
                       \xi^e-(n/e)^e w_i^{n-e}=0.
\tag{23}
\]
Its eigenforms are precisely \(\alpha+dH_j\), whose centered
primitives appear in (20), and its normalization has parameter
\[
                         w=t^e,\qquad\xi=(n/e)t^{n-e}.
\tag{24}
\]
Thus the theorem extends to normalization components satisfying
(20)--(21), with multiplicity copies and the same finite-cover
pushforward. Rank is \(e\), not \(e^2\), before taking the
prescribed multiplicity copies.

Cyclic normalization by itself does not imply (20). Nor does one
leading pure-character term suffice if higher terms contain other
characters. The whole primitive orbit and its normalized overlap
identifications are the hypotheses used in this section.

## 7. Scope of the advance

This constructs an integral holomorphic quantization model on the
whole generic tube: completion of (3) gives a locally free
\(\mathcal O_U[[\hbar]]\)-module with an integrable formal
\(\hbar\)-connection and the desired central spectral cycle.
It requires no comparison from real constructible microsheaves to
holomorphic microdifferential modules and no phase-period condition.
It also supplies finite-cover descent explicitly, preserving rank.

The condition \(e\le2\) is on each transverse normalization
component. It allows many components, including nonplanar unions
and repeated cycles, to collide along the divisor. There is no
assumption that the entire cotangent cluster has degree two.

There is nevertheless an essential remaining restriction. For
\(e\ge3\), the trace-free primitive may contain several different
characters of the cyclic deck group. Then its powers do not generally
descend to a single base function with constant root-of-unity
coordinate transitions, and the one-variable matrix formula above
does not apply automatically. Section 6 covers the single-character
case, but a local closed-form family with several such terms must
still be quantized or treated by another construction.

No compatibility with a predetermined quantization on
\(X\setminus D\) has been proved. The smooth line and central
coherent spectral sheaf produced here can differ from the proposed
arithmetic ones. Exceptional points removed from \(D\), higher
ramification with several deck characters, and global matching
remain part of the unrestricted spectral-realization objective.
