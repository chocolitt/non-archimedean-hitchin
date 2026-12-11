# Thimble comparisons and descent of periodic Milnor lattices

September 1, 2026.

This audit gives an explicit sufficient form of cohomological descent and a new obstruction to obtaining it functorially from all arithmetic lattice comparisons. An order-two arithmetic automorphism of the local cubic model has no order-two lift to its characteristic-two periodic first thickening. This does not obstruct comparison maps chosen directly from the spectral geometry.

Put \(A=\mathbb Z_2\), \(k=\mathbb F_2\), \(B=k[[t]]\), and \(R_2=k[t]/(t^2)\). The original lattice is \(\mathcal P\), its reduction is \(Q\), and the spectral surface and prescribed positive lift are \(Y\) and \(\Lambda\). The adjunction and period identities used in Section 4 are the working comparison package in [periodic_lattice_completion_and_gluing.md](periodic_lattice_completion_and_gluing.md). The new matrix obstruction in Sections 5–6 is independent of that package.

## 1. The comparisons that would give an honest construction

On one Milnor phase window, write
\[
0\longrightarrow W_i\xrightarrow{\iota_i}V_i
 \xrightarrow{\pi_i}U_i\longrightarrow0,
\qquad U_i=V_i/W_i,
\tag{1}
\]
where \(V_i\) is constant and \(W_i\) is the image of restriction from closed-sublevel cohomology. The local lattice is
\[
\mathcal L_i=(W_i\otimes_kB)+t(V_i\otimes_kB).
\tag{2}
\]
If an overlap provides a constant linear isomorphism \(a_{ij}:V_j\to V_i\) taking the entire subsheaf \(W_j\) to \(W_i\), then
\[
g_{ij}=a_{ij}\otimes_kB
\tag{3}
\]
is an actual lattice isomorphism. A cocycle of the \(a_{ij}\) gives a cocycle of the \(g_{ij}\).

An actual comparison of the full filtered sublevel pairs supplies such a map: it must identify the bottom comparison spaces and commute with restriction from every sublevel in the window. Homotopies through such comparisons induce the same cohomology map.

A stable equivalence of generating-function germs along the critical locus is weaker. It identifies local vanishing blocks, with a quadratic suspension when needed. The fact that it is an equivalence of germs does not itself identify the connecting region between distinct critical neighborhoods or the bottom comparison space. In particular, when a cluster splits, comparisons of the separate vanishing blocks do not specify the middle term of (1) together with a preferred map.

The algebraic ambiguity is already present in
\[
0\to ke_1\to ke_1\oplus ke_2\to k\bar e_2\to0.
\]
The transvection \(e_2\mapsto e_2+e_1\) fixes the subspace and quotient but changes the middle space. It fixes no lift of \(\bar e_2\). Thus a comparison of associated graded pieces does not provide a functorial splitting.

This distinction is consistent with [Courte–Shende, Theorem A](https://arxiv.org/html/2606.00687v1): semilocal generating-function data and an actual global sheaf are separate inputs in their homotopy-pullback description. That theorem is not an existence result for the periodic sheaf needed here.

## 2. A tilted thimble field can retain the original phase

Let \(S=u+iv\) be a local holomorphic phase function. Choose a Hermitian metric, regarded as a real Riemannian metric \(g\), and set
\[
h_\theta=\operatorname{Re}(e^{-i\theta}S),
\qquad Z_\theta=-\nabla h_\theta.
\]
The Cauchy–Riemann equations imply
\[
\nabla v=J\nabla u,\qquad
g(\nabla u,J\nabla u)=0,\qquad
|\nabla h_\theta|=|\nabla u|.
\]
Consequently, with real gradients and their real norm,
\[
dS(Z_\theta)=-e^{i\theta}|\nabla u|^2,\qquad
du(Z_\theta)=-\cos\theta|\nabla u|^2.
\tag{4}
\]
There is no normalization factor in (4).

For \(|\theta|<\pi/2\), this is gradient-like for the original \(u=\operatorname{Re}S\). At a holomorphic Morse point its unstable manifold has real dimension equal to the complex number of phase variables. Its thimbles can therefore compute the original sublevel handles. The lattice jumps remain at \(u|_Y=f\); the circle primitive is not rotated.

A general boundary cutoff may preserve monotonicity while losing the constant complex direction in (4). Locally, one can instead choose a Milnor tube over a thin rectangle in the \(S\)-plane with long sides parallel to \(e^{i\theta}\), and caps outside the chosen original-real-part window. On regular boundary pieces use horizontal lifts of that direction, matching \(Z_\theta\) near the critical points. Parameter-dependent tubes are allowed. This is a local construction, not a global auxiliary phase space.

For a prospective Stokes shear there is a direct lattice check. If \(\nu_x(e_i)=a_i=\operatorname{Re}S_i\), the map
\[
e_i\longmapsto e_i+c\,t^ne_j,\qquad i\ne j,\quad c\in k^\times,
\tag{5}
\]
preserves all strict lattices \(\{\nu_x>\tau\}\) exactly when
\[
n+a_j\ge a_i.
\tag{6}
\]
The extra term then has at least the original norm, and the inverse shear has the same property. The converse follows by choosing a threshold between the two norms. Thus an action identity
\[
S_j-S_i+P=e^{i\theta}\ell,\qquad
\ell>0,\quad \operatorname{Re}P=n\in\mathbb Z
\]
implies (6) for an acute angle. This verifies compatibility with the original integral filtration; it does not construct the coefficients or prove relations among the shears.

## 3. What exclusion of period rays would need to prove

A closed directed chain in a common phase space, whose segments have actions \(-e^{i\theta}\ell\), \(\ell>0\), has total action on that ray. If its total action is a period of \(\lambda|_Y\), an angle avoiding all nonzero period rays excludes it.

To apply this to descent still requires:

1. Comparison chains between the different auxiliary phase spaces with this same constant-direction property.
2. An identification of a closed comparison chain's action with a period of \(\lambda|_Y\).
3. A proof that all cocycle or differential-square defects are represented by those chains, with finite contributions at each relevant filtration order.

Stable equivalence near the critical locus establishes none of these three assertions by itself. Local thimbles are not paths in \(Y\).

For example, \(S_x(z)=xz-z^3/3\) has trivial period group on its source germ, but its critical-value difference \(4x^{3/2}/3\) meets every ray as \(x\) varies. Generic angles do not eliminate the handle-slide walls. Their maps and consistency relations still have to be constructed.

## 4. The explicit first periodic thickening

For (1)–(2),
\[
\mathcal L_i/t\mathcal L_i=W_i\oplus U_i,\qquad
E_i=\mathcal L_i/t^2\mathcal L_i=W_i\oplus V_i\oplus U_i.
\tag{7}
\]
On \(E_i\),
\[
t(w,v,u)=(0,\iota_iw,\pi_i v).
\tag{8}
\]
The maps \(j(w,u)=(0,\iota_iw,u)\) and \(r(w,v,u)=(w,\pi_i v)\) give \(0\to Q_i\to E_i\to Q_i\to0\), with \(t=jr\). Its extension class is (1), placed in the \(U_i\to W_i[1]\) block.

The rest of this section concerns the original compact
\(N=X_{\mathbb R}\times S^1\), with \(X\) projective; it is not an
adjunction assertion for the noncompact cubic neighborhood in
Sections 5–6. Using the working global adjunction \(Q=G(k_Y)\) and triangle
\[
k_Y[1]\xrightarrow{i}\mu Q\xrightarrow{p}k_Y
 \xrightarrow{\alpha}k_Y[2],
\]
the long exact Hom sequence gives
\[
0\to H^1(Y,k)\to\operatorname{Ext}^1(Q,Q)
 \xrightarrow{e}H^0(Y,k)\xrightarrow{\alpha\cdot}H^2(Y,k),
\quad e(\beta)=p[1]\mu(\beta)i.
\tag{9}
\]
Model (8) has \(e=1\). Thus a normalized global first thickening exists exactly when \(\alpha=0\). In microlocal comparison homotopies its correction equation is \(\delta b=a\), where \([a]=\alpha\). This is the exact first equation the proposed maps must solve.

## 5. An arithmetic involution with no equivariant lattice lift

In the cubic Milnor model there are three negative ends. A middle sublevel joins two ends and leaves the third separate. As the base parameter varies, its intermediate subspaces include all three lines in \(V=k^2\):
\[
W_1=ke_1,\quad W_2=ke_2,\quad W_3=k(e_1+e_2).
\tag{10}
\]
The three partitions can also be seen from \(S_{\zeta^2x}(\zeta z)=S_x(z)\), where \(\zeta^3=1\): the rotation cyclically permutes the negative ends.

Choose the integral model \(\mathcal P=W_A+2A^2\), periodized by multiplication by two. Every matrix congruent to the identity modulo two preserves it, whether or not it preserves \(W_A\). In particular,
\[
\gamma=\operatorname{diag}(-1,1),\qquad \gamma^2=I
\tag{11}
\]
acts on the whole periodic sheaf. Set \(D=\operatorname{diag}(1,0)\) over \(k\). Its action on \(Q_W=W\oplus V/W\) is
\[
q_\gamma(w,u)=(w,u+\pi_WD\iota_Ww).
\tag{12}
\]
Indeed, \(\gamma=I+2D_A\), with \(D_A=\operatorname{diag}(-1,0)\). On \(w\), the term \(2D_Aw\) contributes the quotient in (12); the correction to \(2v\) belongs to \(4A^2\subset2\mathcal P\).

There is no \(B\)-linear automorphism \(G\) of the fixed characteristic-two periodic lattice model that lifts (12) and satisfies \(G^2=I\).

To prove this, rationalize. The automorphism becomes a constant matrix on the connected local real-time cover. On the lower collar the lattice is \(B^2\), and the prescribed residue is the identity. Hence
\[
G=I+tC,\qquad C\in M_2(B).
\]
Its action on \(Q_W\) is (12) with \(D\) replaced by \(\bar C=C\bmod t\). Thus \(\bar C-D\) preserves all three lines (10), so
\[
\bar C=D+cI,\qquad c\in k.
\tag{13}
\]
Both matrices in (13) have nonzero square. But in characteristic two
\[
G^2=I+t^2C^2;
\]
the involution identity would force \(\bar C^2=0\), a contradiction.

The ambient matrix failure occurs in its coefficient of \(t^2\), visible modulo \(t^3\) on the lower collar. The changing chamber lattices make it visible already on the periodic first thickening, as the following independent calculation shows.

## 6. Failure already on \(\mathcal L/t^2\mathcal L\)

This calculation does not assume that an automorphism of the first thickening extends to a formal \(B\)-automorphism.

Choose a basis \((w,u)\) with \(w\) spanning an intermediate line \(W\). The lower, middle, and upper lattices are
\[
V_B,\quad Bw\oplus tBu,\quad tV_B.
\]
Using these bases and identifying the upper collar with the lower by the period, the two inclusions have matrices
\[
I_W=\begin{pmatrix}1&0\\0&t\end{pmatrix},
\qquad
K_W=\begin{pmatrix}t&0\\0&1\end{pmatrix}.
\tag{14}
\]
They remain the restriction matrices over \(R_2\).

Suppose an involution on \(E=\mathcal L/t^2\mathcal L\) lifts \(q_\gamma\). Its matrix on the connected lower collar is \(A=I+tA_1\), for \(A_1\in M_2(k)\). Periodicity gives the same matrix on the upper collar. Write
\[
A_1=\begin{pmatrix}a&c\\d&e\end{pmatrix}
\]
in the basis \((w,u)\). The middle matrix \(C_W\) has prescribed residue
\[
C_W\bmod t=\begin{pmatrix}1&0\\b_W&1\end{pmatrix},
\qquad b_W=\pi_WD\iota_W.
\]
The sheaf-map identities
\[
AI_W=I_WC_W,\qquad C_WK_W=K_WA
\]
give, by multiplication in \(R_2\),
\[
d=b_W,\qquad
C_W=\begin{pmatrix}1+ta&0\\b_W+ts&1+te\end{pmatrix}
\quad\text{for some }s\in k.
\tag{15}
\]
The condition \(d=b_W\) for all three lines means that \(A_1-D\) preserves all three lines. Therefore
\[
A_1=D+c'I,\qquad \operatorname{tr}(A_1)=1.
\tag{16}
\]
For \(W_3\), one has \(b_{W_3}=1\). Squaring (15) yields
\[
C_{W_3}^{\,2}=I+t\,b_{W_3}(a+e)E_{21}
            =I+tE_{21}\ne I.
\tag{17}
\]
This proves the contradiction at the first periodic thickening.

An exhaustive calculation over all sixteen matrices \(A_1\in M_2(\mathbb F_2)\), and all sixteen first-order middle corrections in each line, confirms the equations. Exactly \(D\) and \(D+I\) satisfy the three compatibility requirements; neither permits an involutive middle matrix on \(W_3\). The proof above is independent of that computation.

## 7. Scope and relation to actual thimble geometry

The involution (11) preserves \(\mathcal P\) because it is congruent to the identity modulo two. It does not preserve the third integral partition line of \(W_A\). Hence it is not an automorphism of the full integral sublevel-cohomology diagram (1).

In the three-end description, geometric permutations give \(S_3\), acting faithfully on \(V\bmod2\simeq k^2\). The arithmetic involution is nontrivial integrally but acts trivially on that single bottom residue, so it does not arise from such a permutation. More generally, an actual isomorphism of filtered sublevel pairs would preserve the integral \(W_A\), which this involution does not.

The conclusion is therefore specific: no equivariant procedure can transport every arithmetic automorphism of this \(\mathcal P\), retain its specified action on \(Q\), and lift it to the fixed characteristic-two first periodic Milnor thickening. A nonlinear geometric realization followed by functorial cohomology cannot have all these properties either: it would preserve \(\gamma^2=I\), contradicting (17).

This is not an obstruction to the local quantization itself; formula (2) constructs it. It does not assert that the actual transition cocycle of the global arithmetic problem contains (11) with this relation. It does not exclude a careful choice of comparison maps directly from \(Y\).

There is also no conflict with the global identity
\(\operatorname{End}(Q)=H^0(Y,k)\). The cubic neighborhood has
noncompact base, and \(Q\) has full support there. The
[Sato–Sabloff comparison in Kuo–Li, Theorem 3.15](https://arxiv.org/html/2408.04085v1#S3.SS3)
requires compact Legendrians and compact intersection of the sheaf
supports. These conditions hold in the original compact setting but
not for this unrestricted local neighborhood. Restricting the global
right-adjoint value to an open set need not give the corresponding
local right-adjoint value. In particular, this local \(Q\) is not
being identified with \(\mu_{\mathrm{local}}^r(k_{Y_{\mathrm{local}}})\).
The nontrivial \(q_\gamma\), although microlocally the identity, is
allowed here. The first-thickening argument in Section 4 is global;
the equivariance obstruction in Sections 5–6 uses only the explicit
local restriction diagrams.

For comparison, the central-zero-stalk argument in [actual_harmonic_milnor_local_comparison.tex](actual_harmonic_milnor_local_comparison.tex) gives local uniqueness of the ordinary residue model after constant lower and upper collars are fixed. Such a statement does not lift automorphism actions on the full periodic special fibre; the calculation above detects that distinction.

## 8. Outcome of this attempt

Coherent maps of full filtered sublevel pairs would give the desired descent by (3). Tilted thimbles are compatible with the original phase by (4)–(6). The attempted automatic supply of comparison maps from all arithmetic \(\mathcal P\)-maps fails by the explicit involution computation.

The remaining geometric task is to construct the full comparisons and their two-parameter homotopies directly, or to prove a precise directed-chain description of their curvature. Exclusion of period rays alone does not establish that description. No global lattice cocycle has been constructed in this audit.
