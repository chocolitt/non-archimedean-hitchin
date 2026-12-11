# Integer diagonal layers of the ordinary gain filtration

September 2, 2026.

For the approximate atlas of actual periodic Milnor lattices, the
ordinary band beginning at an integer has the derived global
sections of the spectral variety, with no shift. A band ending at
that integer is acyclic. The distinction is caused by the strict
endpoint convention in the universal gain parameter.

The argument uses the actual local models and their comparisons.
It does not assume that the lattice sheaves have already been
globally glued.

## 1. Setup and the diagonal residue

Use the hypotheses and notation of
[ordinary gain bands away from integers](ordinary_gain_bands_away_from_integers.md).
Thus \(X\) is compact, \(Y\) is smooth, \(\pi:Y\to X\) is finite,
\(Y\) is embedded in \(T^*X\), and actual local periodic models \(F_i\)
have actual comparisons whose triple defects lie in
\(1+I_\epsilon\). Shrink \(\epsilon\) so that \(0<\epsilon<1\).
The quotient
\[
 \mathcal C_{a,b}=(I_a/I_b)_{\mathrm{desc}}
 \qquad (0<b-a\le\epsilon)
 \tag{1}
\]
is an actual ordinary sheaf, even though the individual \(I_a\)'s
need not descend.

Write
\[
 I_{c+}=\bigcup_{\delta>0}I_{c+\delta}.
 \tag{2}
\]
This is a union of subsheaves of actual flat ambient matrices.
For the universal gain sheaf \(\mathscr I\), before descent,
\[
 i_c^{-1}\mathscr I=I_{c+}.
 \tag{3}
\]
Indeed a germ in the open \(d\)-coordinate has to work at some
gain strictly larger than \(c\). Conversely any such positive
margin supplies a product neighborhood in \((x,d)\).

Let \(L_i=\mu F_i\) be the normalized rank-one microlocal local
system on the corresponding source chart. Microlocalization of
actual endomorphisms gives a local exact sequence
\[
 0\longrightarrow I_{0+}\longrightarrow I_0
   \xrightarrow{\ \mu\ }
   \pi_*\operatorname{End}(L_i)\longrightarrow0 .
 \tag{4}
\]
The kernel equality is
[the positive-gain theorem](microlocal_kernel_positive_gain.md).
Surjectivity is a statement about germs. At a base point, use the
actual decomposition into its finitely many source-cluster
Milnor models. The constant projection onto each whole cluster
preserves its full periodic lattice. These projections induce
the individual scalar idempotents on the distinct source germs,
which generate the stalk of the right side of (4).

This decomposition is supplied by central critical-point
excision and the actual comparison of its real residues; see
[the value-excision note](central_cluster_value_excision_and_uniform_comparisons.md).
It is not a splitting into individual nearby ramified sheets.

The endomorphism local system of a rank-one local system is
canonically \(k\). Actual comparisons commute with (4), and
conjugation acts trivially on these scalars. Multiplication by
\(t^m\), followed by \(t^{-m}\) in the residue map, therefore
gives a canonical descended quotient
\[
 I_m/I_{m+}\simeq \pi_*k_Y
 \tag{5}
\]
for every integer \(m\). This notation denotes the descended
local quotient, not a global unquotiented \(I_m\).

## 2. The band starting at an integer

For \(0<h\le\epsilon\), (5) gives the following actual
short exact sequence, hence distinguished triangle:
\[
 0\longrightarrow
    \mathcal D^+_{m,h}
 \longrightarrow \mathcal C_{m,m+h}
 \xrightarrow{\ \operatorname{res}_m\ }\pi_*k_Y
 \longrightarrow0 ,
 \qquad
 \mathcal D^+_{m,h}
       =(I_{m+}/I_{m+h})_{\mathrm{desc}} .
 \tag{6}
\]
All its maps are induced by inclusions and the microlocal scalar
map, so they are compatible with the supplied comparisons.

Let
\[
 \mathscr C_h=\mathscr I/T_h^{-1}\mathscr I,\qquad
 p:X\times\mathbf R_d\longrightarrow\mathbf R_d .
\]
By (3), and because \(m+h\) is nonintegral,
\[
 \mathcal D^+_{m,h}\simeq i_m^{-1}\mathscr C_h.
 \tag{7}
\]
The finite difference-kernel computation gives only positive
nonzero \(d\)-covectors in \(SS(\mathscr C_h)\).
Proper direct image along compact \(X\) therefore gives
\[
 SS(Rp_*\mathscr C_h)\subset\{\tau\ge0\}.
 \tag{8}
\]
On the line, a constructible complex satisfying (8) has its
stalk at a singular point canonically isomorphic to its
right-hand germ. This is the usual two-sided interval
description of constructible sheaves; \(k_{[a,b)}\) illustrates
the endpoint convention.

For \(d>m\) sufficiently close to \(m\), both \(d\) and \(d+h\)
lie strictly between \(m\) and \(m+1\). The offinteger
acyclicity theorem gives
\[
 (Rp_*\mathscr C_h)_d
       =R\Gamma(X,\mathcal C_{d,d+h})=0 .
\]
Equations (7)--(8) and proper base change imply
\[
 R\Gamma(X,\mathcal D^+_{m,h})=0 .
 \tag{9}
\]
Consequently the residue map in (6) is a canonical isomorphism
on derived global sections:
\[
 \boxed{\quad
 R\Gamma(X,\mathcal C_{m,m+h})
       \xrightarrow{\ \sim\ }R\Gamma(Y,k).
 \quad}
 \tag{10}
\]
There is no shift in (10). The finiteness of \(\pi\) identifies
\(R\pi_*k_Y\) with \(\pi_*k_Y\): proper base change reduces the
higher stalks to the cohomology of finite discrete fibers.

## 3. A derived left-continuity lemma

To treat a band ending at \(m\), ordinary stalkwise
intersections are insufficient. The required statement is a
derived limit of sheaves.

Let \(W\subset p^{-1}V\) be one actual finite Milnor model on
\(U\times\mathbf R_s\), extended by its lower constant and upper
zero tails. Write \(T_cW(x,s)=W(x,s+c)\), and set
\[
 \mathcal H_c
  =Rp_*R\mathcal Hom(W,T_cW),
 \qquad p:U\times\mathbf R_s\to U .
 \tag{11}
\]
Then, as germs on \(U\),
\[
 \mathcal H_c
   \simeq
 \{M\in\underline{\operatorname{End}}(V):
                   MW(x,s)\subset W(x,s+c)\ \text{for all }s\}
 \tag{12}
\]
is concentrated in degree zero for every \(c\).

For \(c\ne0\), the nonzero microsupports of \(W\) and \(T_cW\)
are disjoint. Equality of their cotangent vectors would force
identical embedded spectral endpoints, whose phase difference
in this one finite model is zero. The Petrowsky isomorphism
therefore gives
\[
 R\mathcal Hom(W,T_cW)
       \simeq D'W\otimes T_cW .
\]
For \(A=D'W\otimes T_cW\), its lower tail is the constant
\(\operatorname{End}(V)\) and its upper tail is zero. The
triangle obtained by compactifying the height line is
\[
 Rp_*A\longrightarrow \underline{\operatorname{End}}(V)
       \longrightarrow Rp_!A[1]\xrightarrow{+1}.
 \tag{13}
\]
The last arrow out of the constant term is precisely the
epimorphism defining the ordinary difference kernel in
[the convolution calculation](local_difference_sheaf_convolution.md).
Thus its fiber is that kernel, proving (12) for \(c\ne0\).

For \(c=0\), work at a fixed \(x_0\), and use the actual local
decomposition \(W=\bigoplus_aW_a\) into whole central source
clusters. Different clusters have disjoint nonzero
microsupports, so their derived Hom terms are again covered by
(13). For the self-pair of one cluster, put
\(z_a=(x_0,h_a)\). The finite model has
\[
 (W_a)_{z_a}=0,\qquad
 SS(W_a)\cap S^*_{z_a}(U\times\mathbf R)
                         =\{p_a\}.
\]
Its simple microlocal endomorphism sheaf has stalk \(k[0]\)
at \(p_a\). The Sato triangle therefore gives
\[
 \bigl(R\mathcal Hom(W_a,W_a)\bigr)_{z_a}
                             \simeq k[0].
 \tag{14}
\]
To relate (14) to the height pushforward in (11), choose an
arbitrarily small interval about \(h_a\) and shrink the base so
that it contains all nearby heights of that cluster. Below the
interval the internal Hom is the constant
\(\operatorname{End}(V_a)\); above it it is zero.
Mayer--Vietoris removes these two tails, since restriction from
the lower tail to its overlap is an isomorphism.
Taking germs in the base and then arbitrarily small height
intervals identifies the stalk of
\(Rp_*R\mathcal Hom(W_a,W_a)\) with (14).
It has no higher cohomology.

Finally, the degree-zero maps in (11) are exactly the ambient
matrix maps in (12): restrict to a common lower collar to
recover the matrix, and use \(W\subset p^{-1}V\) for uniqueness.
This proves (12), including the self-pair at ramification.

The use of the Sato triangle in (14) is the full derived
vanishing-stalk argument, not merely its degree-zero
injectivity consequence. See
[the local comparison proof](actual_harmonic_milnor_local_comparison.tex)
and [Schapira's review, formula (22)](https://orbilu.uni.lu/bitstream/10993/15720/1/1106.1576v2-Microlocal-theory.pdf).

For any sequence \(\delta_n\downarrow0\), the monotone
translation maps also give
\[
 W\xrightarrow{\ \sim\ }
                  R\!\varprojlim_n T_{-\delta_n}W .
 \tag{15}
\]
Here the limit is derived in the category of sheaves. One
direct verification of (15) is useful. Choose arbitrarily
small relatively compact balls in \(U\times\mathbf R_s\)
whose boundaries are transverse to a Whitney stratification
for \(W\). Their boundaries are noncharacteristic and remain
so under all sufficiently small height translations.
Use each closed ball for the proper projection; a regular
noncharacteristic collar identifies its derived sections
with those on the open ball, uniformly for these translations.
The translated family is defined for both positive and
negative small parameters. Its projection on the closed ball
to this parameter interval is proper and noncharacteristic:
an interior covector has the form \((\xi,\tau,-\tau)\),
and a boundary cancellation would make
\((\xi,\tau)\) conormal to the sphere.
Its derived sections on the ball are
therefore locally constant in that parameter.
The actual monotone map \(W\to T_{-\delta}W\), supplied on the
whole closed interval \(0\le\delta\le\delta_0\), is the
identity at zero. It is consequently an isomorphism on these
derived sections for all sufficiently small \(\delta\).
The maps are compatible as \(\delta\) decreases.
On this neighborhood basis the derived inverse system
stabilizes to the sections of \(W\), proving (15).
This argument uses the ordinary translation of \(W\), not
pointwise limits of varying spectral eigenspaces.

Internal derived Hom in its second variable and ordinary
derived direct image preserve homotopy limits. From (11)--(15),
\[
 R\!\varprojlim_n\mathcal H_{c-\delta_n}
                         \simeq\mathcal H_c .
 \tag{16}
\]
This proves derived left continuity of the actual finite
matrix Hom sheaves. The same assertion for a bounded range of
periodic gains follows coefficient by coefficient: remove one
common constant formal tail and use the finite decomposition
into the powers \(t^q\). The coefficient of \(t^q\) is (11)
with parameter \(c-q\). At the integer \(c=q\), (14) is the
essential step preventing an extra higher derived-limit term.

## 4. The band ending at an integer

Suppose
\[
 m-1<a<m,\qquad m-a\le\epsilon .
\]
Choose \(c_n\uparrow m\) with \(a<c_n<m\). The canonical
quotient maps form an inverse system of globally descended
ordinary sheaves
\[
 \mathcal C_{a,c_{n+1}}\longrightarrow
                         \mathcal C_{a,c_n}.
\]
Locally remove the common formal tail in all the numerators
and denominators. Equation (16), applied to the remaining
finite coefficient sheaves, gives
\[
 \mathcal C_{a,m}
       \xrightarrow{\ \sim\ }
           R\!\varprojlim_n\mathcal C_{a,c_n}.
 \tag{17}
\]
This is a canonical local quasi-isomorphism and hence a
global one. The quotient maps and the map in (17) commute
with every actual comparison. No individual global \(I_c\)
is used.

Each term on the right is acyclic on compact \(X\), by the
offinteger theorem. Since derived global sections preserve
homotopy inverse limits, (17) yields
\[
 \boxed{\quad R\Gamma(X,\mathcal C_{a,m})=0. \quad}
 \tag{18}
\]
Thus one can use the actual finite-width quotient ending
exactly at \(m\). There is no need to interpret an infinite
sequence of corrections at gains approaching \(m\) as a
convergent ambient matrix correction.

For a band crossing exactly one integer,
\[
 a<m<b,\qquad b-a\le\epsilon,
\]
the canonical exact sequence
\[
 0\longrightarrow\mathcal C_{m,b}
 \longrightarrow\mathcal C_{a,b}
 \longrightarrow\mathcal C_{a,m}\longrightarrow0
 \tag{19}
\]
and (10), (18) give
\[
 R\Gamma(X,\mathcal C_{a,b})\simeq R\Gamma(Y,k).
 \tag{20}
\]
The isomorphism is the canonical span consisting of the
inclusion in (19) and the scalar residue map in (6).

## 5. The universal jump and its shifts

Let \(0<h\le\epsilon\), and write \(A=R\Gamma(Y,k)\).
The results above and proper base change determine the
universal sliding band:
\[
 \boxed{\quad
 Rp_*\mathscr C_h
   \simeq \bigoplus_{m\in\mathbf Z}
                       A\otimes k_{[m-h,m)} .
 \quad}
 \tag{21}
\]
The sum is locally finite in the parameter \(d\).
Indeed the stalk vanishes in every gap between these
intervals, by offinteger acyclicity; inside one interval
(20) supplies \(A\); and (8) gives the closed-left,
open-right endpoint convention. The identifications with
\(A\) commute with the actual monotone continuation maps,
because those maps preserve \(t^m\) times the scalar
microlocal endomorphism. Thus (21) is compatible with
continuation, rather than only a list of isomorphic stalks.

More explicitly, for \(m-h<d<d+u<m\), set
\(b=d+h\) and \(b'=d+u+h\). The continuation
\(\mathcal C_{d+u,b'}\to\mathcal C_{d,b}\) restricts on the
integer subquotients to
\(\mathcal C_{m,b'}\to\mathcal C_{m,b}\).
This map commutes with both scalar residue maps to
\(\pi_*k_Y\), hence is the identity on \(A\).
At the left endpoint, the universal slice has the exact
sequence
\[
 0\longrightarrow \pi_*k_Y
 \longrightarrow (I_{m-h}/I_{m+})_{\mathrm{desc}}
 \longrightarrow \mathcal C_{m-h,m}\longrightarrow0.
\]
The last term is acyclic by (18), and continuation from the
interior again induces the same scalar residue.
This verifies the canonical identifications at that endpoint
as well as in the open interval.

Here are explicit conventions for the shift at the right
endpoint \(m\). Put \(G=Rp_*\mathscr C_h\), and let
\(j:(m-\rho,m)\hookrightarrow(m-\rho,m+\rho)\), with
\(0<\rho<\min(h,1-h)\). Then
\[
 G_m=0,\qquad (Rj_*j^{-1}G)_m=A .
\]
Consequently the unshifted right-death cone is
\[
 \operatorname{Cone}\bigl(G_m\to(Rj_*j^{-1}G)_m\bigr)
                                      \simeq A,
 \tag{22}
\]
whereas the local-cohomology convention for the positive
conormal Morse group is
\[
 \bigl(R\Gamma_{\{d\ge m\}}G\bigr)_m
                                      \simeq A[-1].
 \tag{23}
\]
These are the same jump with different stated conventions.
The ordinary fixed band in (10) is \(A[0]\), not \(A[-1]\).
At the left endpoint \(m-h\), the positive conormal Morse
group is \(A[0]\).

For a rank-one graph over \(X\),
\(I_c=t^{\lceil c\rceil}B\), so
\[
 I_m/I_{m+h}=k_X,\qquad I_a/I_m=0\quad(m-1<a<m).
\]
Its universal band is exactly
\(\bigoplus_m k_X\otimes k_{[m-h,m)}\), verifying every
endpoint and shift above.

For a smooth étale cover, the same local scalar calculation
gives \(\pi_*k_Y\), with the actual permutation of source
sheets under monodromy. Equations (10) and (21) therefore
give \(R\Gamma(Y,k)\), rather than a chosen direct sum of
copies of \(R\Gamma(X,k)\). The proof of (14) shows why the
same answer persists at ramification.

## 6. What this identifies about a descent obstruction

When an additive obstruction layer is the actual quotient
\(\mathcal C_{m,m+h}\), its degree-two cohomology is canonically
\[
 H^2(X,\mathcal C_{m,m+h})\simeq H^2(Y,k).
 \tag{24}
\]
The same is true of a sufficiently short band crossing \(m\),
by (20). With an arbitrary rank-one microlocal local system,
the coefficient on \(Y\) is
\(\operatorname{End}(L)\), canonically \(k_Y\).

Normalized microstalk data determines this coefficient and
the scalar residue map. It does not determine the value of a
particular degree-two obstruction class, prove that class
zero, or identify it with a named characteristic class.
Those require an additional comparison of the actual
descent cocycle. The present calculation isolates the
integer diagonal contribution without supplying such a
vanishing.
