# A proper relative-cohomology packet in the action coordinate

September 2, 2026.

There is an actual local continuation complex attached to a whole
separated Milnor difference packet. Its construction uses the supplied
complex difference sheaf and a fixed proper pair in one base coordinate.
It does not require choosing a branch of the finite critical-point map.
The result is a local system of relative-cohomology complexes in the
complex action. Identifying this complex with the acting ordinary gain
quotient remains a separate comparison.

## 1. The finite critical packet and the actual sheaf

Fix one source block, one target block, and one genuine action label
\(\gamma\), with their full endpoint coefficient systems. Let
\(C=C_{\mathrm{diff},\gamma}\) be the actual complex on
\(U_x\times\mathbf C_z\) constructed in
[the complex difference note](local_complex_difference_convolution.md).
Write \(x=(x_1,x_2)\), where \(x_1,x_2\) are complex coordinates.
All the source and target endpoints lie in their respective fixed
contractible source charts. On their pair space put

\[
 Z=S_t-S_s+P_\gamma,
 \qquad dZ=b_1\,dx_1+b_2\,dx_2,
 \qquad b_1=\xi_{t,1}-\xi_{s,1}.
\tag{1}
\]

Assume the central endpoints are distinct and choose \(x_1\) so
that \(b_1\ne0\) throughout a sufficiently small representative.
The [finite action-coordinate lemma](finite_action_coordinate_lifts.md)
then gives a finite proper map

\[
 \Phi=(Z,x_2):P\longrightarrow B\subset\mathbf C_z\times\mathbf C_{x_2}.
\tag{2}
\]

The nonzero microsupport of \(C\) is contained in the actual stationary
relation

\[
 z=Z(p),\qquad
 (\xi_{x_1},\xi_{x_2},\ell)
    =(-\ell\circ b_1,-\ell\circ b_2,\ell),
 \qquad 0\ne\ell\in(\mathbf C_{\mathbf R})^*.
\tag{3}
\]

In particular \(\xi_{x_1}\ne0\). The coefficient system and every
normalization term in \(C\) are retained; (3) concerns that actual
complex, not a sheaf guessed from its critical locus.

After shrinking \(B\), choose a closed disc or a rounded rectangle
\(D\) in the \(x_1\)-plane such that every critical point above
\(\overline B\) lies in its interior, with a uniform boundary collar.
Choose a closed contractible cap \(E\subset D\), with nonempty
interior, disjoint from that critical packet. Take both sets within
the domain of \(C\). The sheaf is locally constant on their boundary
collars wherever a boundary is used. These choices are possible by
properness of (2) and the finiteness of its central fiber.

## 2. The relative packet is an actual local system

Let \(p_D:D\times B\to B\) and \(p_E:E\times B\to B\). Define

\[
 \boxed{\quad
 \mathcal V=
 \operatorname{Cone}\bigl(
    Rp_{D*}(C|_{D\times B})
      \longrightarrow Rp_{E*}(C|_{E\times B})\bigr).
 \quad}
\tag{4}
\]

Thus \(\mathcal V_b=R\Gamma(D,E;C_b)[1]\). The shift in (4)
is part of the definition: for \(C_b=j_!k_{D\setminus\{c\}}\),
with \(c\notin E\), it gives \(k[0]\).

**Proposition.** Both terms of (4), and hence \(\mathcal V\), are
finite local systems of bounded complexes on \(B\). A path in \(B\)
therefore gives a canonical derived continuation map on the full
packet. Homotopies of paths give the corresponding coherent
homotopies. This includes paths through ramification of (2).

**Proof.** The two projections are proper. At an interior point,
a covector pulled back from \(B\) has zero \(x_1\)-component, so
(3) excludes every nonzero such covector. Near \(\partial D\) the
complex is locally constant; extension from the closed domain adds
only boundary-normal covectors in the \(x_1\)-direction. These also
cannot be nonzero pullbacks from \(B\). The same assertion holds
for the cap \(E\), which contains no critical point. The proper
direct-image microsupport estimate consequently puts both direct
images in the zero section of \(T^*B\). Their finite constructibility
follows from the compact domains and the supplied finite local model.
They are therefore local systems of finite complexes, and so is
their cone. See the proper direct-image and noncharacteristic
estimates in [Schapira, Section 3.2](https://perso.imj-prg.fr/pierre-schapira/wp-content/uploads/schapira-pub/Newspaces.pdf).
\(\square\)

At a generic Morse parameter, one can sweep \(D\) from the cap
\(E\), separating its finitely many critical-value bins. Critical
points with a persistent common value are kept in one bin and
separated in disjoint critical phase balls. Each local
critical contribution is the normalized graph model
\(j_!k\) and contributes \(k[-1]\) to the relative pair.
Relative Morse triangles show that (4) is concentrated in degree
zero, of rank equal to the total critical multiplicity. The
local-system conclusion propagates this calculation across all
ramification. For two complete blocks this rank is
\(\dim V_s\dim V_t\). This rank computation is not being substituted
for a comparison map with the original \(\operatorname{Hom}(V_s,V_t)\).

## 3. Cochains, restrictions, and the original action

For a compact parameter interval \(I\subset B\), use finite relative
cellular cochains for
\((D\times I,E\times I)\), with coefficients in the supplied
complex \(C\). Restriction to either endpoint gives a
quasi-isomorphism by Section 2. These are actual cochain maps. Their
span defines continuation; a mapping-cylinder replacement, or a
common subdivision, realizes its inverse and composition up to
the specified chain homotopies. A parameter square gives the usual
prism homotopy between its two boundary continuations.

No canonical chain-level inverse to every quasi-isomorphism is
asserted. The canonical object is the derived, homotopy coherent
continuation supplied by the single proper family. Coordinate
restrictions and already supplied stable comparisons commute with
(4); common subdivisions give the same higher comparisons. This
does not manufacture full value-sheaf comparison maps between
unrelated generating-family ancestors.

The endpoint maps on the full domains transport the universal
coefficient system along actual paths. Consequently the construction
retains genuine connector labels before specialization. On one
contractible source-target packet these coefficient frames are
fixed; no new monomial is assigned to a matrix retrospectively.

Along \(z=z_0+e^{i\theta}u\), at fixed \(x_2\), each critical
branch has

\[
 \frac{dx_1}{du}=\frac{e^{i\theta}}{b_1},\qquad
 \frac{dx_2}{du}=0,
 \qquad
 \int\|\operatorname{Re}(\xi_t-\xi_s)\|\,|dx|
       \le C\,\Delta u.
\tag{5}
\]

Thus every resolved critical constituent of the transported whole
packet has the same uniform weighted path bound. Also
\(\operatorname{Re}z\) increases by \(\cos\theta\,\Delta u\).
The cochain construction does not select one of the nonunique
Puiseux continuations at a branch point; all constituents are
retained by the proper family.

## 4. What the implicit phase exchange proves

For the full local phase

\[
 H(x_1,x_2,q)=S_t(x,q_t)-S_s(x,q_s)+P_\gamma
\tag{6}
\]

one can shrink the entire auxiliary ball so that \(H_{x_1}\) is
nonzero there. The holomorphic implicit-function theorem gives
\(x_1=T(z,x_2,q)\) with

\[
 \{H(x_1,x_2,q)=z\}=
       \{T(z,x_2,q)=x_1\},\qquad
 T_q=-H_q/H_{x_1},\qquad T_z=1/H_{x_1}.
\tag{7}
\]

The critical locus of \(T\) is exactly the pair space (2), now
projected to \((z,x_2)\). This is an identity of the full local
hypersurfaces and their coefficient systems, not just a
correspondence of critical points.

On any common proper auxiliary domain \(Q\), let \(\rho\) be the
projection from the incidence hypersurface to
\((x_1,x_2,z)\). Formula (7) identifies the actual unreduced
complex \(G=R\rho_*k\), including all its restriction maps.
It also identifies the arrow from the retained auxiliary cochains
\(R\Gamma(Q;k)\to G\). Hence cones formed from this **same**
arrow agree. When the chosen total tubes are contractible, this
is the usual normalization \(\operatorname{Cone}(k\to G)[m-1]\),
with \(m\) the number of auxiliary variables.
For an isolated central germ such a comparison can use ordinary
contractible Milnor tubes and nested parameter/value radii. The
radii must be nested: already for \(H=b_1x_1\), one cannot require
all critical values in both directions to lie strictly inside the
same independent parameter and value windows. For \(H=x_1\),
discs of radii \(R\) in \(x_1\) and \(S\) in \(z\) would require
\(R<S\) for completeness of all \(H\)-value fibers and \(S<R\)
for completeness of all \(T\)-value fibers. A local incidence
identity uses nested windows; it does not give simultaneous
full-packet collar completeness in both projections. In particular,
the original whole-\(z\)-line normalization sees values outside a
small new \(z\)-parameter window.

For a supplied ancestor with a nonconstant normalization or regular
background term, that term must instead be carried through (7).
Equality of the fiber hypersurfaces does not authorize replacing
it by the normalization of \(T\). Formula (4) retains those terms
and is valid without such a replacement. A term actually pulled
back from \(B\) contributes zero to (4), because restriction
\(R\Gamma(D;k)\to R\Gamma(E;k)\) is an isomorphism; this is a
proved cancellation, not an omitted background.

## 5. The precise remaining comparison with ordinary gain coefficients

The original coefficient sheaf is the actual image of a real-gain
condition in an alignment packet, or a quotient of two such images.
It is defined by all original-real sublevels. Under (7), a sublevel
\(\operatorname{Re}H\le d\) is not a \(T\)-sublevel. It cannot
be replaced by one when proving an ordinary \(B=k[[t]]\)-linear
map or a statement at an exact gain threshold.

To apply (4) to a supplied gain-layer source, one needs a cochain
comparison from that source's **complete** packet data to this
relative pair, commuting with its original-real cap maps and its
next-gain quotient. Then (4) transports that datum through
ramification, and its parameter prisms transport all its relations.
Section 2 proves the target continuation system, but does not by
itself supply this filtered comparison.

Even at one unramified root, the cap must be chosen on the forward
side appropriate to the original gain condition. For example take
\(H=x_1\), \(\theta=0\), a disc \(D=\{|x_1|\le R\}\), and
\(|a|\ll R\). At \(z=0\) the normalized value sheaf is

\[
 C_0=j_!k_{D\setminus\{0\}},\qquad
 B_a=k_{\{\operatorname{Im}x_1=0,\ a<\operatorname{Re}x_1\}}|_D.
\tag{8}
\]

For every small regular cap \(E\) away from \(0\),
\(R\Gamma(D;C_0)=0\), \(R\Gamma(E;C_0)=k\), so
\(R\Gamma(D,E;C_0)[1]=k\). But if \(E\) lies near \(iR\),
then \(R\Gamma(D;B_a)=R\Gamma(E;B_a)=0\), and its relative
complex is zero. Here \(B_a\) is the half-open interval sheaf
\(k_{(a,R]}\) on the real diameter; its vanishing global cohomology
follows from the restriction isomorphism
\(R\Gamma([a,R];k)\to R\Gamma(\{a\};k)\).
If instead \(E\) is a small cap near \(+R\), then
\(R\Gamma(E;B_a)=k\), and its relative complex is \(k\).
Thus an arbitrary regular cap proves the local-system assertion
of Section 2, but can give the wrong comparison with the actual
gain source. A forward cap is an essential part of the desired
filtered comparison, already in this graph example.

For a multiple critical packet, agreement of properly oriented
graph restrictions or equality of dimensions is insufficient:
the original cap comparisons and the regular background attachments
must be included. The Airy versus split-Morse example in
[the value-descent interface note](labelled_neutralization_value_descent_obstruction.md)
explains precisely why critical-point data alone do not recover
them. Proper base change and Fubini do commute the relative
\(x_1\)-cochains with restrictions to original \(z\)-caps when
the full product domains, relative collars, and normalization
arrows are retained. They do not replace a whole-line or
forward-corridor normalization by constancy on a small \(z\)-disc.
Thus the finite action-coordinate lemma has a genuine local
cochain continuation consequence, but not yet a continuation
theorem for every ordinary gain-layer cochain.
