# Universal action labels for local generating-family comparisons

September 1, 2026.

The endpoint maps in
[the broken-path construction](broken_path_generating_family_comparisons.md)
give a local comparison system with coefficients in the universal
abelian local system of \(Y\). This records actual path classes and
complex periods. It is invariant under the explicit master-phase
stabilizations on admissible domains. Its specialization to a power
series lattice requires the original real-action filtration.

## 1. Universal coefficients and their action labels

Assume \(Y\) connected, put
\[
 H=H_1(Y;\mathbf Z),\qquad R=k[H],\qquad k=\mathbf F_2,
\]
and write \(T^\gamma\) for the group-ring monomial associated to
\(\gamma\in H\). Let \(\mathcal U\) be the rank-one free \(R\)-local
system whose monodromy along a loop \(\gamma\) is multiplication by
\(T^{[\gamma]}\). No localization of \(R\) is made.

The period homomorphism is
\[
 P:H\longrightarrow\mathbf C,\qquad
 P(\gamma)=\int_\gamma\lambda_Y.
 \tag{1}
\]
On the universal abelian cover \(\widetilde Y\), the form \(\lambda_Y\)
has a primitive \(\widetilde h\), satisfying
\[
 \widetilde h(\gamma\widetilde y)=\widetilde h(\widetilde y)+P(\gamma).
 \tag{2}
\]
This uses the abstract abelian covering; the image \(P(H)\) need not
be discrete in \(\mathbf C\).

For a compact Milnor pair \((D,A_s)\) with a specified endpoint map
\(\rho:D\to Y\), take
\[
 C_\rho(s)=R\Gamma(D,A_s;\rho^*\mathcal U)[m],
 \tag{3}
\]
where \(m\) is the complex dimension of the auxiliary phase space.
Finite cellular models compute this complex by finite free
\(R\)-modules. A geometric cellular or Morse comparison transports
coefficients along the images under \(\rho\) of its paths.

To write matrices, choose paths \(\ell_a\) from a fixed basepoint to
the critical endpoints \(y_a\). A path \(\sigma:y_a\to y_b\) has label
\[
 \gamma_\sigma=[\ell_a*\sigma*\ell_b^{-1}]\in H
\]
and coefficient transport \(T^{\gamma_\sigma}\) in the corresponding
frames. Its complex action is
\[
 \int_\sigma\lambda_Y=h_b-h_a+P(\gamma_\sigma),
 \qquad h_a=\int_{\ell_a}\lambda_Y.
 \tag{4}
\]
Changing the reference paths changes the monomial frames and the
\(h_a\) together, leaving (4) unchanged. Thus the canonical datum is
transport between the universal coefficient fibers; numerical matrix
entries require frames. Matrix multiplication adds the labels and
therefore concatenates their abelian path classes.

## 2. The endpoint maps survive the master-phase comparison

Use the notation of the broken-path note. An adapted symmetric matrix
\(A\) gives a coordinate \(r=\eta-Aq\) on a neighborhood \(W\subset Y\),
with inverse \(y_A:V\to W\). The endpoint map for \(S_A\) is
\[
 \rho_A(x,r)=y_A(r).
 \tag{5}
\]
Subdividing a broken path leaves its initial \(r_0\) unchanged.
Consequently all the exact hyperbolic stabilizations of that note
preserve the endpoint map strictly.

For an arbitrary generating family \(F(q,z)\), consider
\[
 K_A=F(q,z)-q^TAq/2-rq+rx+x^TAx/2.
 \tag{6}
\]
Give its domain the endpoint map \(\rho_K=y_A(r)\).
Eliminating \((q,z)\) by the holomorphic Morse lemma retains \(r\),
so this quadratic comparison preserves (5).

In the other elimination put
\[
 u=q-x,\qquad
 B(x,z,u)=\int_0^1F_q(x+s u,z)\,ds-Ax-Au/2,\qquad
 v=r-B(x,z,u).
\]
Then \(K_A=F(x,z)-uv\). The endpoint map on the zero section
\(u=v=0\) is
\[
 \rho_{F,A}(x,z)=y_A(F_q(x,z)-Ax).
 \tag{7}
\]
The explicit homotopy
\[
 H_s(x,z,u,v)=y_A\bigl(sv+B(x,z,su)\bigr),
 \qquad 0\le s\le1,
 \tag{8}
\]
joins \(\rho_{F,A}\) to \(\rho_K\).

Choose the complete compact stabilization domain so that every
argument in (8) lies in \(V\). Such domains exist after shrinking a
critical cluster and its height window. Parallel transport along (8)
then identifies \(\rho_K^*\mathcal U\) with the pullback of
\(\rho_{F,A}^*\mathcal U\) from the unstabilized variables. This is an
identification of local systems on the entire domain. The coefficient
homotopy need not itself preserve sublevels: it identifies coefficients
on a fixed pair, after which the quadratic Thom comparison is applied.

The full-filtration Thom proof in
[the Legendre comparison note, §1](generating_family_legendre_comparisons.md)
works with these local coefficients: after contraction of the positive
quadratic directions, compactly supported integration over the
negative ball fibers has the pulled-back coefficient system.
Its Thom class is the mod-two Thom class extended along \(k\to R\).
It is not defined by choosing an arbitrary nonzero element of \(R\).
The resulting isomorphisms (3) are \(R\)-linear, natural in the
parameter and every real height, and compatible with product
stabilizations and common subdivisions. This is the usual local
coefficient version of the Thom isomorphism; see
[Hatcher, §§3H and 4D](https://pi.math.cornell.edu/~hatcher/AT/ATplain.pdf).

There is also an equality of lifted phases. On the pulled-back
abelian cover of a domain mapping into \(W\), set
\[
 \widetilde F=F+\widetilde h(\widetilde\rho)-h(\rho).
 \tag{9}
\]
The same formula defines \(\widetilde K_A\) and
\(\widetilde S_A\). The homotopy (8) stays in \(W\), so the locally
constant difference \(\widetilde h-h\) agrees under its lifted
transport. Thus the exact relation \(K_A=F-uv\) lifts to
\(\widetilde K_A=\widetilde F-uv\), and the other quadratic elimination
has the analogous equality. The complex-period labels are preserved,
as well as the ordinary real sublevel comparison.

Formula (3) alone treats \(R\) as unfiltered coefficients. For action
purposes one must additionally give \(T^\gamma\) its period degree,
or equivalently use the shifted lifted phases (9). Deck monomials
with nonzero real period shift the action filtration; they do not
act in filtration degree zero.

## 3. The legitimate specialization

Suppose \(\ell=\operatorname{Re}P:H\to\mathbf Z\). Use the convention
\[
\nu(\gamma)=\ell(\gamma),\qquad
 \chi(T^\gamma)=t^{\nu(\gamma)}.
 \tag{10}
\]
This matches the verified phase-frame convention
\(e_a=t^{h_a-h_b}e_b\): source spatial holonomy is
\(t^{+\int\operatorname{Re}\lambda_Y}\), the geometric period acts by
\(t\), and increasing-circle holonomy is \(t^{-1}\).
The coefficients here are \(\mathcal U\), not its dual; dualizing
would replace \(\gamma\) by \(-\gamma\).

There is a ring map \(R\to k((t))\). When \(\ell\ne0\), it cannot
be a map \(R\to k[[t]]\): every \(T^\gamma\) is invertible in \(R\),
whereas a nonzero power of \(t\) is not a unit of \(k[[t]]\).

Define the original-real-valuation completion
\[
 \widehat R_\nu=
 \left\{\sum_{\gamma\in H}a_\gamma T^\gamma:
 \#\{\gamma:a_\gamma\ne0,\ \nu(\gamma)\le N\}<\infty
 \text{ for every }N\in\mathbf Z\right\}.
 \tag{11}
\]
The finite-support condition makes multiplication and the coefficient
sums in \(\chi\) well-defined. It yields a homomorphism
\[
 \widehat R_\nu\longrightarrow k((t)),\qquad
 \widehat R_\nu^{\ge0}\longrightarrow k[[t]],
 \tag{12}
\]
where the latter subring consists of series supported at
\(\nu\ge0\). If \(\nu(H)=d\mathbf Z\ne0\), choose
\(\gamma_0\) with \(\nu(\gamma_0)=d\). Then
\[
 \widehat R_\nu\simeq k[\ker\nu]((u)),\quad
 \widehat R_\nu^{\ge0}\simeq k[\ker\nu][[u]],\quad
 u=T^{\gamma_0}.
\tag{13}
\]
The map sends \(u\) to \(t^d\) and applies the augmentation to
\(k[\ker\nu]\). No series with infinitely many terms of fixed real
valuation is admitted.

To include the geometric circle period, adjoin a generator \(\tau\)
of action \(1\), with \(\tau\mapsto t\). Pushing labels along
\[
 H\oplus\mathbf Z\longrightarrow
 \Gamma=P(H)+\mathbf Z,\qquad(\gamma,n)\longmapsto P(\gamma)+n,
\]
gives precisely the coefficient ring used in
[the action-labelled factorization note](action_labelled_stokes_factorization.md).
This pushforward is well-defined after real completion because only
finitely many supported labels contribute at a fixed real degree.
It forgets distinctions between paths of identical complex period;
before this pushforward the universal system retains those
distinctions. No element is inverted to forget them.

In particular, if \(P(\gamma)\ne0\) is purely imaginary, then
\(1-T^\gamma\) maps to zero. It is never inverted here, and
\(\sum_{j\ge0}T^{j\gamma}\) is excluded by (11).

Power-series matrices require the corresponding shifted positivity.
For example, in lattice frames \(\widetilde e_a=t^{n_a}e_a\), a term
\(T^\gamma:e_a\mapsto e_b\) becomes
\[
 t^{\,n_a-n_b+\nu(\gamma)}:
 \widetilde e_a\longmapsto\widetilde e_b.
 \tag{14}
\]
It preserves the \(k[[t]]\)-lattices exactly when that exponent is
nonnegative; infinite sums also require the finiteness in (11).
The positive subring does not by itself turn \(\mathcal U\) into a
free rank-one local system over that subring: a loop and its inverse
can have opposite valuations. It applies to the filtered complexes
and maps once their lattice degrees satisfy (14).

Specialize at the chain level. Finite free cellular models give
\[
 C_\rho(s)\otimes_R^{\mathbf L}k((t))
 \simeq R\Gamma(D,A_s;\rho^*\mathcal U_\chi)[m].
 \tag{15}
\]
Tensoring already-computed cohomology is not generally sufficient.
For instance the cellular complex of a loop with universal monodromy
is \([R\xrightarrow{\,T^\gamma-1\,}R]\); for a purely imaginary
period its specialization has zero differential. Inverting that
differential beforehand would lose these groups.

## 4. What this proves for the comparison problem

Every actual Milnor comparison equipped with the endpoint maps and
homotopies above has an action-labeled refinement before any global
ambient sheaf is assumed. A geometric comparison trajectory between
critical points acquires its abelian class through \(\rho\), and (4)
gives its exact complex action. If such trajectories concatenate,
their labels and actions concatenate. Quadratic subdivision and the
master-phase comparisons preserve this data on the stated domains.

The remaining requirement is geometric: endpoint maps and their
homotopies must extend over the off-critical domains used for
interblock comparisons and be compatible on common ancestors. Local
maps into disjoint source neighborhoods do not label a new connecting
path between those neighborhoods. Choosing an arbitrary algebraic
shear likewise supplies no such path. A different endpoint homotopy
can change transport by \(T^\gamma\), precisely the information that
must be retained rather than discarded.

Thus universal coefficients solve the labeling and stabilization
problem for the comparisons actually realized by these domains.
They do not yet prove that every global descent defect is a sum of
positive-angle geometric chains, or that all required completed
matrices satisfy (11) and (14).
