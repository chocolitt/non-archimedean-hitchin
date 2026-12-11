# The aligned gain packet as a local sheaf transform

September 2, 2026.

For two supplied Milnor models attached to different source points, the
image of the actual gain sheaf in the alignment coefficient sheaf has
no nonzero covector purely in the gain direction. This holds through
ramification inside either block. The proof uses the local complex
difference-value object to identify the image, and then applies a
noncharacteristic restriction and a real half-line projector.

This is a local theorem. It does not construct comparisons between
unrelated Milnor centers or supply proper spatial boundary data.

## 1. Inputs and the statement

Write \(k=\mathbf F_2\), \(B=k[[t]]\), and
\[
 h(z)=\operatorname{Re}z,\qquad
 \eta(z)=\operatorname{Im}(e^{-i\theta}z),\qquad \cos\theta>0.
\]
Let \(U\) be a sufficiently small complex parameter neighborhood.
For \(b=s,t\), retain an actual admissible finite Milnor model
\[
 W_b\subset p^{-1}V_b
\]
for the ORIGINAL real part of its phase. Its lower end is the finite
local system \(V_b\), its upper end is zero, and its height jumps have
the open endpoint convention. Retain also the actual complex-value
and cap comparisons, including the common far-left cap used to
identify the ends for different real-linear value coordinates.

Put
\[
 H=\operatorname{Hom}_k(V_s,V_t).
\]
Fix one genuine complex connector \(\gamma\), with
\(n=h(\gamma)\in\mathbf Z\) in the chosen integral phase lifts.
The difference critical values and covectors are
\[
 Z_{\alpha\beta}
    =c_{t,\alpha}-c_{s,\beta}+\gamma,\qquad
 dZ_{\alpha\beta}=\lambda_{t,\alpha}-\lambda_{s,\beta}.
 \tag{1}
\]
At a ramified point the second formula denotes the difference of the
ambient spectral covectors. It does not differentiate the critical
value after pulling it back to a ramified cover.

Assume the two source blocks are separated:
\[
 \lambda_{t,\alpha}-\lambda_{s,\beta}\ne0
 \quad\hbox{for every nearby critical pair.}               \tag{2}
\]
For disjoint neighborhoods of two different points of the embedded
spectral Lagrangian over the central base point, (2) follows after
shrinking.

Let \(\mathscr A=\underline H/\mathscr K\) be the actual alignment
coefficient sheaf of
[the packet note](intercluster_boundary_coefficient_sheaf.md).
At a point \(x\), its quotient map is identified with
\[
 D_x(M)=
 \sum_{\eta(c_{t,J})-\eta(c_{s,I})+\eta(\gamma)=0}
          E_{t,J}M E_{s,I},\qquad
 \mathscr K_x=\ker D_x.                                  \tag{3}
\]
The \(E\)'s are the cohomological value-bin projections. Equal
critical-value groups are kept whole.

There is an important distinction between a fixed-gain sheaf on
\(U\) and the following universal gain sheaf on \(U\times\mathbf R_a\).
Define \(\mathscr I\) to consist of locally constant \(H\)-valued
maps \(M\) satisfying, on their entire domain,
\[
 t^n M(F^s_r(x))\subset F^t_{r+a}(x)
       \quad\hbox{for every }r\in\mathbf R.               \tag{4}
\]
Here \(F^b\) is the actual periodic lattice obtained from \(W_b\).
Set
\[
 \mathscr B=\operatorname{im}
       \bigl(\mathscr I\longrightarrow p^{-1}\mathscr A\bigr).
 \tag{5}
\]
Both (4) and (5) require one actual locally constant map on a
neighborhood. Separate projected values on several resolved walls
are not substituted for such a map.

The local conclusion is
\[
 \boxed{
 SS(\mathscr B)\setminus0\ \subset\
 \left\{
 (x,a;\xi,\tau):
 \begin{array}{l}
 \eta(Z_{\alpha\beta}(x))=0,\quad \tau\ge0,\\
 \xi=-\tau\,h(dZ_{\alpha\beta})
                   +\sigma\,\eta(dZ_{\alpha\beta}),\
                   \sigma\in\mathbf R
 \end{array}
 \right\}.}
 \tag{6}
\]
For \(\tau>0\) one can additionally impose
\(a=h(Z_{\alpha\beta}(x))\). The displayed bound is deliberately
coarser in the horizontal case \(\tau=0\).

In particular, (2) implies
\[
 SS(\mathscr B)\cap
 \{(x,a;0,\tau):\tau\ne0\}=\varnothing.                   \tag{7}
\]
The coefficient sheaf at a multiple critical value is essential
for this assertion.

## 2. The universal gain sheaf is the finite difference kernel

The coefficientwise periodization formula is
\[
 F^b_r(x)=
 \left\{\sum_{\ell}t^\ell v_\ell:
              v_\ell\in W_b(x,r-\ell)\right\}.
 \tag{8}
\]
The zero upper tail ensures that these are Laurent series with a
uniform finite lower bound. For the single coefficient \(t^nM\),
(4) is therefore equivalent to
\[
 M W_s(x,u)\subset W_t(x,u+a-n)
                  \quad\hbox{for every }u.              \tag{9}
\]
This is a statement about actual subspaces in the fixed ends.
One may verify it using an adapted basis at a single fiber without
using such bases to define any comparison.

If source and target basis vectors disappear at real heights
\(r_s,r_t\), respectively, (9) permits a nonzero corresponding
entry exactly when
\[
 n+r_t-r_s\ge a.                                        \tag{10}
\]
But \(a\) is an OPEN coordinate of the domain of a section of
\(\mathscr I\). The same locally constant matrix must satisfy
(10) at slightly larger \(a\). Consequently its value at
\((x,a)\) has strictly greater gain than \(a\).

Conversely strict gain at every point of an open domain implies
(9) there. Thus equality of the sheaves follows from equality of
their section conditions:
\[
 \boxed{\mathscr I=W_h(C_{\mathrm{diff},\gamma})
                 \ \subset\ p^{-1}H.}                 \tag{11}
\]
Here \(C_{\mathrm{diff},\gamma}\) is the acyclic complex-value
object constructed in
[the complex convolution note](local_complex_difference_convolution.md),
and \(W_h\) is its closed-left-cap transform. That note proves,
as an equality of actual maps into \(H\), that \(W_h(C_{\rm diff})\)
is the ordinary finite difference kernel. Its stalk condition is
precisely the strict version of (10), including ramified fibers.

This also explains the endpoint distinction. If the gain of a
constant root is identically \(a_0\), it belongs to the fixed-gain
sheaf \(I_{a_0}\) on \(U\), but it has zero germ in the universal
\(\mathscr I\) at \((x,a_0)\). Pulling the universal sheaf back to
\(a=a_0\) need not recover that fixed-gain sheaf.

All statements here concern the fixed connector/coefficient copy
of \(H\). Extraction of that copy after an arbitrary formal
\(B\)-basis change is not being asserted.

## 3. A restriction lemma for a strip and its central line

The following elementary fact is useful.

**Restriction lemma.** Let \(C\) be a bounded constructible complex
on a strip in a complex line, locally constant away from finitely
many points, with regular collars at its two ends. Suppose every
singular point in the strip lies on its central real line \(\ell\).
Then restriction induces isomorphisms
\[
 R\Gamma(\text{strip},C)\ \xrightarrow{\sim}\
                 R\Gamma(\ell,C|_\ell),                 \tag{12}
\]
and
\[
 R\Gamma(\text{strip}\cap\{h\le a\},C)
     \ \xrightarrow{\sim}\
 R\Gamma(\ell\cap\{h\le a\},C|_\ell).                    \tag{13}
\]
The second assertion includes a critical value on the closed cap
boundary.

To prove this, cover a bounded part of the strip by a chain of
small critical neighborhoods and regular corridors, with regular
contractible overlaps meeting the central line. For a sufficiently
small critical neighborhood, sections of the constructible
complex compute its central stalk; the same is true after
restriction to the central interval. At a cap boundary, use the
corresponding conical closed half-neighborhood and the interval
ending at its vertex. On a regular corridor and its overlap both
restriction maps are the identity on a local-system complex.
Mayer--Vietoris proves (12)--(13). A regular movement of the
boundaries and the regular end collars permit the indicated
cover to be used for the original strip.

This proof does not assert that a punctured strip retracts onto
its punctured central line. That assertion would be false and
would not prove (12) for a general constructible complex.

## 4. Restriction and normalization identify the packet quotient

For the rest of the note put \(C=C_{\mathrm{diff},\gamma}\).
It has
\[
 Rp_{\mathbf C*}C=0,
\]
regular collars, and a specified far-left end \(H\).
Let
\[
 i:U\times\mathbf R_a\longrightarrow U\times\mathbf C,
 \qquad i(x,a)=\left(x,\frac{a e^{i\theta}}{\cos\theta}\right),
 \qquad F=i^{-1}C.
 \tag{14}
\]
Thus the line is \(\eta=0\), and its parameter is \(h=a\).
Its negative regular end is the same \(H\), using the actual
common left-cap comparison. Write
\[
 T=Rp_{\mathbf R*}F.
\]
Restriction to the negative end gives a specified map
\[
 T\longrightarrow H.                                   \tag{15}
\]

There is a canonical identification
\[
 \boxed{T=\mathscr K\subset H,\qquad
          \operatorname{Cone}(T\to H)=\mathscr A.}        \tag{16}
\]
Here and below these are derived identifications with ordinary
sheaves; concentration in degree zero is part of the conclusion.

We prove (16) fiberwise, while retaining the restriction map (15).
Fix \(x\), and divide the value plane into narrow horizontal bins
by regular \(\eta\)-cuts. The central bin contains exactly the
critical values with \(\eta=0\). Let \(L\) be a common far-left
cap meeting every bin and every overlap strip. Relative
Mayer--Vietoris and regular-strip vanishing give
\[
 R\Gamma(D,L;C_x)
       \simeq \bigoplus_J R\Gamma(D_J,L_J;C_x).
\]
Since \(R\Gamma(D,C_x)=0\), this becomes the canonical splitting
\[
 H\simeq\bigoplus_J V_J,\qquad
 V_J=\operatorname{Cone}
     \bigl(R\Gamma(D_J,C_x)\to R\Gamma(L_J,C_x)\bigr).
 \tag{17}
\]
The cap restriction identifies every \(R\Gamma(L_J,C_x)\) with
\(H\); the resulting maps \(H\to V_J\) are the projections in
(17). In particular every \(V_J\) is ordinary, and
\[
 R\Gamma(D_J,C_x)\longrightarrow H
\]
is the inclusion of the complementary kernel.

These value-plane bin projections are the projections already
used in (3). To check the identification, apply the actual cap
comparison with the real difference convolution in the \(\eta\)
coordinate. For a regular cut, its quotient of \(H\) is identity
on the source/target rectangles with negative difference and
zero on the positive rectangles. The opposite cap, with the
same common-left-end identification, identifies the complementary
summand. These two kernel descriptions identify the projector,
not only its rank. Refinement isolates each difference bin.
This is exactly the single-block cap comparison and additive
convolution argument of Section 7 of
[the real convolution note](local_difference_sheaf_convolution.md).

Apply (12) to the central bin. It identifies
\(R\Gamma(\ell,C_x|_\ell)\to H\) with the kernel of its bin
projection, namely \(\ker D_x\). If the central bin is empty,
this map is the identity of \(H\), as it should be.

The real-line projection used to define \(T\) admits a uniform
proper compactification: outside a fixed interval \(F\) is its
regular end local systems. Extending by these end values gives
a proper projection with the same ordinary direct image.
Consequently base change identifies its stalk at \(x\) with
the just-computed line cohomology. Thus (15) is a monomorphism
of ordinary sheaves with stalks \(\ker D_x\), proving (16).
This proves the sheaf identification, including generizations;
it does not choose unrelated identifications on individual
fibers.

## 5. The safe transform and its actual image

For a complex on \(U\times\mathbf R\), put
\[
 P_{\mathbf R}(F)
       =\operatorname{Cone}(p^{-1}Rp_*F\to F),\qquad
 \mathsf L(G)=G*_{\mathbf R} k_{[0,\infty)},
\]
where \(*\) is ordinary direct-image convolution in height.
Define
\[
 \boxed{\mathscr B_{\rm val}
           =\mathsf L(P_{\mathbf R}(i^{-1}C)).}           \tag{18}
\]
The negative end of \(P_{\mathbf R}F\) is
\(\operatorname{Cone}(T\to H)=\mathscr A\). Its closed-left-cap
transform consequently has a natural map to \(p^{-1}\mathscr A\).

There is also a natural map
\[
 W_h(C)\longrightarrow\mathscr B_{\rm val}.              \tag{19}
\]
It is restriction of relative cochains for the pair
\((\mathbf C,\{h\le a\})\) to the pair
\((\ell,\ell\cap\{h\le a\})\). Explicitly its target is
\[
 \operatorname{Cone}
 \left(R\Gamma(\ell,C_x|_\ell)\longrightarrow
       R\Gamma(\ell\cap\{h\le a\},C_x|_\ell)\right).
 \tag{20}
\]
The source has zero total-plane cohomology, so its corresponding
cone is \(W_h(C)(x,a)\).

At a fixed fiber, apply relative Mayer--Vietoris to
\((D,D\cap\{h\le a\})\) using the horizontal bins of Section 4.
Work on a bounded \(a\)-window and choose the common far-left
cap below its lower endpoint; all sheaf statements are local
in \(a\), so this suffices.
The relative cohomology of every overlap vanishes, because its
critical-free strip meets the far-left cap. This decomposes the
WHOLE finite cap sheaf into its bin summands, naturally at every
real height. Restriction (13) identifies the central-bin summand
with (20). Therefore (19) is its projection.

In particular \(\mathscr B_{\rm val}\) is ordinary, (19) is
surjective, and its map to \(p^{-1}\mathscr A\) is injective.
The diagram with the two specified lower ends identifies their
composite with
\[
 W_h(C)\ \longrightarrow\ H\ \longrightarrow\ \mathscr A.
\]
Combining this with (11) proves the desired equality as actual
subsheaves:
\[
 \boxed{\mathscr B_{\rm val}
       =\operatorname{im}
          (\mathscr I\to p^{-1}\mathscr A)
       =\mathscr B.}                                   \tag{21}
\]

The direct images in this argument use closed caps. Their
noncompact ends are product end complexes, and can be compactified
uniformly before applying proper base change. The negative end
after normalization is \(\mathscr A\), which can be singular in
the base. It is not being treated as a base local system.

Notice what (21) does and does not prove: it identifies the image
of one genuine gain-preserving germ. It does not reconstruct a
gain-preserving matrix merely from separately admissible
projections at different normal crossing parameters.

## 6. The microsupport estimate

The local complex difference object satisfies
\[
 SS(C)\setminus0\subset
 \left\{
 (x,z;\xi,\ell):
 z=Z_{\alpha\beta}(x),\quad
 \xi=-\ell(dZ_{\alpha\beta}),\quad \ell\ne0
 \right\}.                                             \tag{22}
\]
Its regular radial collars create no extra nonzero output
covectors. This is the full complex bound of the complex
convolution note.

The inclusion (14) is noncharacteristic under (2).
A conormal to its image has base covector zero and value
covector \(\ell=\sigma\eta\). Equation (22) could contain
such a nonzero covector only if
\[
 \eta(dZ_{\alpha\beta})=0
\]
as a real covector. A nonzero complex-linear covector is
surjective onto \(\mathbf C\) as a real-linear map, so its
composition with the nonzero real functional \(\eta\)
cannot vanish. Thus this would contradict (2).

The noncharacteristic pullback estimate now gives
\[
 SS(F)\setminus0\subset
 \left\{
 \begin{array}{l}
 \eta Z_{\alpha\beta}=0,\quad a=hZ_{\alpha\beta},\\
 \xi=-\tau\,h(dZ_{\alpha\beta})
                   +\sigma\,\eta(dZ_{\alpha\beta}),\
 \tau,\sigma\in\mathbf R .
 \end{array}\right\}.                                  \tag{23}
\]
This is the restriction of a real functional
\(\ell=\tau h-\sigma\eta\) to the value line.

For \(T=Rp_*F\), the proper compactification described above
shows that a nonzero base covector must arise from (23) with
\(\tau=0\). Its regular ends add none. Consequently the term
\(p^{-1}T\) added by \(P_{\mathbf R}\) contributes only
\[
 (\xi,0)=(\sigma\eta(dZ_{\alpha\beta}),0).                 \tag{24}
\]

Convolution with \(k_{[0,\infty)}\) keeps only \(\tau\ge0\).
Indeed the tensor-product estimate is noncharacteristic in
the two independent height variables, and addition requires
their covectors to agree. For \(\tau>0\), the half-line
factor is at its endpoint, so (23) also gives
\(a=hZ_{\alpha\beta}\).

There is one end to check in this convolution. On a bounded
output window, the positive end of the first height variable
is zero because of the half-line constraint. At its negative
end the integrand is the pullback of \(\mathscr A\).
Compactification can therefore add covectors from
\(SS(\mathscr A)\), but only with \(\tau=0\). By (16) and
the estimate for \(T\), these are already covered by (24).
This proves (6).

Finally \(h\) and \(\eta\) are linearly independent, since
\(\cos\theta>0\). For \(\tau>0\), the functional
\(-\tau h+\sigma\eta\) is nonzero. Under (2), its composition
with \(dZ_{\alpha\beta}\) cannot vanish. There are no
negative-\(\tau\) covectors. This proves (7).

For example, for the Airy source
\(S_s(x,u)=xu-u^3/3\) and graph target \(b_0+cx\), \(c\ne0\),
the branch fiber \(x=u=0\) has a rank-two packet when the
central complex action lies on the chosen line. Its possible
covectors nevertheless satisfy
\[
 \xi=-\tau h(c\,dx)+\sigma\eta(c\,dx).
\]
They cannot be pure nonzero gain covectors. The false critical
point obtained by differentiating the difference value only
on the ramified endpoint curve is absent.

## 7. The open-ray formula needs a family endpoint convention

Fiberwise, it is tempting to write the packet using the cone
\[
 \operatorname{Cone}\bigl(
 R\Gamma((a,\infty),F_x)\longrightarrow V_{+\infty,x}
 \bigr).
 \tag{25}
\]
For the graph object \(C=j_!k_{\mathbf C\setminus\{g\}}\),
this gives the correct vector space \(k\) exactly when
\(\eta g=0\) and \(a<hg\). However naive ordinary direct
image from the moving OPEN-ray domain does not realize
(25) as a sheaf in \(a\).

Already let \(F=j_!k_{\mathbf R\setminus\{0\}}\), and project
the domain \(\{(a,u):u>a\}\) to \(a\). Near \(a=0\), the
triangle \(F\to k_{\mathbf R}\to k_{\{0\}}\) gives zero
cohomology on the total ray family: both constant terms
have one-dimensional sections and their map is an
isomorphism. But the fiber at \(a=0\) is the open positive
ray, on which \(R\Gamma(F)=k\). Base change at the moving
endpoint fails. The naive cone therefore has a nonzero
equality stalk, whereas the required packet has zero there.

Formula (18), equivalently the closed relative cap (20),
is an actual sheaf functor with the required endpoint.
For graphs it gives exactly
\[
 \mathscr B=
 k_{\{\eta g=0,\ a<hg\}}
\]
with closed support in the alignment direction and the
open endpoint in the gain direction.

## 8. Naturality and scope

All transforms and maps used above are ordinary restriction,
duality already incorporated in \(C_{\rm diff}\), relative
cochains, normalization, and addition. They commute with
the supplied actual two-block complex-value/cap comparisons
and their matched connectors. Therefore (21) and (6) are
local properties of the actual sheaf image (5).

If those actual gain and packet sheaves have already been
descended on overlaps, the local estimate can be used for
the descended image without first descending the auxiliary
complex-value object. This assertion requires the overlap
maps defining \(\mathscr I\) and \(\mathscr A\) to be the
actual compatible comparisons; an arbitrary isomorphism
of real-height models need not lift to a value comparison.

The note proves neither existence of those missing global
comparisons nor a statement about a base pushforward with
uncontrolled spatial boundary. It supplies the local
ramification estimate needed by such an argument.

The argument concerns one fixed connector, and also applies to
finite direct sums of such local models. Passing to infinitely
many labels or a completed coefficient tower requires its own
finiteness and completion argument.
