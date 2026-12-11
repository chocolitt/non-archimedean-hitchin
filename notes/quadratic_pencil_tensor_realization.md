# Quadratic spectral pencils: cancellation by tensor product

5 September 2026.

An even number of quadratic spectral factors can be realized directly on the orbicurve. The construction pairs two projective rank-two Hitchin bundles and tensors them. Their common central obstruction cancels in the tensor representation. No new constraint on the original arithmetic inertia is required.

## 1. Statement

Let \(\mathcal C\) be a smooth compact effective complex orbicurve with
\(\deg K_{\mathcal C}>0\). Put \(K=K_{\mathcal C}\), and fix
\[
 q\in H^0(\mathcal C,K^2).
\]
We use the convention that a quadratic factor \(\lambda^2-\alpha q\) has eigenforms \(\pm\sqrt{\alpha}\sqrt q\); this notation for eigenforms is local, and no global square root of \(q\) is chosen.

**Theorem.** For every \(\alpha,\beta\in\mathbb C\), there is a semisimple complex \(\mathrm{SL}_4\)-local system on \(\mathcal C\) whose Higgs characteristic polynomial is
\[
 (\lambda^2-\alpha q)(\lambda^2-\beta q).
 \tag{1}
\]
Consequently, for every even integer \(e\), every polynomial
\[
 \lambda^{2e}+c_1q\lambda^{2e-2}+\cdots+c_eq^e
   =\prod_{j=1}^{e}(\lambda^2-\alpha_jq)
 \tag{2}
\]
is realized by a semisimple complex \(\mathrm{SL}_{2e}\)-local system on \(\mathcal C\).

Repeated roots, zero roots, and \(q=0\) are allowed. The theorem imposes no coarse-genus restriction and prescribes no original inertia representation or topological class. Holomorphic pullback gives the same realization statement on every smooth projective \(X\) mapping to \(\mathcal C\). A common scalar Higgs line restores a prescribed trace in a \(\mathrm{GL}_{2e}\) application.

## 2. Rank-two projective Hitchin bundles on one fixed bundle

Consider the genuine orbifold vector bundle
\[
 E=K\oplus\mathcal O_{\mathcal C},\qquad
 \det E=K.
\]
For \(s\in\mathbb C\), define
\[
 \theta_s=
 \begin{pmatrix}
 0&s^2q\\
 1&0
 \end{pmatrix}:
 E\longrightarrow E\otimes K.
 \tag{3}
\]
The entries have their intrinsic line-bundle meanings, and its characteristic polynomial is \(\lambda^2-s^2q\).

The projective Higgs bundles (3) are the rank-two Hitchin section. In particular, they all have the **same underlying holomorphic projective bundle**
\[
 P=\mathbb P(K\oplus\mathcal O_{\mathcal C}).
 \tag{4}
\]
This fact can also be checked without using the general section theorem. Pass to a finite smooth Galois orbifold cover \(C'\to\mathcal C\), where the pullback of \(K\) is \(K_{C'}\). At \(s^2q=0\), the only generic invariant line is the terminal summand \(\mathcal O\), whose degree is zero, strictly smaller than
\(\deg E/2=\deg K_{C'}/2>0\). Thus (3) is stable at zero. The exact scaling identity
\[
 \operatorname{diag}(t,1)\,
          (t\theta_s)\,
          \operatorname{diag}(t,1)^{-1}
   =
 \begin{pmatrix}0&t^2s^2q\\1&0\end{pmatrix}
 \tag{5}
\]
and openness of stability prove stability for every parameter, just as for the odd-rank companion construction.

Stable Higgs bundles on a curve admit Hermitian--Yang--Mills metrics. Projectivizing gives a harmonic bundle with flat \(\mathrm{PGL}_2\)-connection. The construction descends genuinely to \(\mathcal C\): choose a fixed deck-invariant constant-curvature metric on the determinant line \(K_{C'}\), and normalize each Higgs metric to induce it. Uniqueness makes each metric deck invariant.

The primary equivariant input is [Alessandrini--Lee--Schaffhauser, Section 3.3, Proposition 3.20, and Lemma 4.3](https://arxiv.org/pdf/1811.05366). Their formula (4.7) constructs the Hitchin section on a fixed canonically equivariant bundle. In rank two its adjoint bundle is \(\mathcal O\oplus K\oplus K^{-1}=\operatorname{End}_0(K\oplus\mathcal O)\). Thus neither a square root of \(K\) nor an unproved descent of an arbitrary invariant representation enters (4).

## 3. Why a pair has an actual tensor lift

Put
\[
 H=(\mathrm{SL}_2\times\mathrm{SL}_2)/
          \{(I,I),(-I,-I)\}.
\]
There is a finite central covering
\[
 H\longrightarrow\mathrm{PGL}_2\times\mathrm{PGL}_2.
 \tag{6}
\]
Its remaining kernel is \(\mu_2\). The tensor representation of
\(\mathrm{SL}_2\times\mathrm{SL}_2\) on \(\mathbb C^2\otimes\mathbb C^2\)
is trivial on \((-I,-I)\), so it descends to
\[
 H\longrightarrow\mathrm{SL}_4.
 \tag{7}
\]
The determinant in (7) is one because
\(\det(A\otimes B)=\det(A)^2\det(B)^2\).

The bundle \(P\times_{\mathcal C}P\) has a canonical \(H\)-lift. Indeed its diagonal reduction has structure group \(\mathrm{PGL}_2\), and the diagonal homomorphism lifts to \(H\) by
\[
 [A]\longmapsto[(\widetilde A,\widetilde A)],
\]
where \(\widetilde A\) is either \(\mathrm{SL}_2\)-lift. Changing its sign changes both factors, which is trivial in \(H\).

Equivalently, two local \(\mathrm{SL}_2\)-lifting cocycles for the same projective bundle have the same obstruction class \(w\); the obstruction to (6) is their difference, which vanishes. Individual \(\mathrm{SL}_2\)-lifts of \(P\) are not required.

Take the two flat projective connections corresponding to (3) with parameters \(a,b\). Their product lives on the bundle \(P\times_{\mathcal C}P\). It lifts to the specified \(H\)-bundle: pull back its horizontal distribution along the finite covering (6). This is an \(H\)-connection and remains flat, since (6) is an isomorphism on Lie algebras. Its harmonic structure lifts as well. Applying (7) gives an actual \(\mathrm{SL}_4\) harmonic bundle.

The resulting rank-four Higgs bundle has the particularly concrete description
\[
 F=(E\otimes E)\otimes K^{-1}
      =K\oplus\mathcal O^{\oplus2}\oplus K^{-1},
 \qquad
 \Theta=\theta_a\otimes1+1\otimes\theta_b.
 \tag{8}
\]
Here the tensor field is transported through the twist, which has zero Higgs field. The determinant of \(F\) is canonically trivial, and \(\operatorname{tr}\Theta=0\).

One can check the metric assertion directly. Normalize the rank-two metrics to the same determinant metric \(h_K\). Their curvature equations are
\[
 F_{D_{h_s}}+[\theta_s,\theta_s^{*h_s}]
       =\tfrac12F_{D_{h_K}}\,I_2.
 \tag{9}
\]
Tensor the metrics and twist by \(h_K^{-1}\). The two scalar terms in (9) cancel the curvature of \(K^{-1}\), while the mixed tensor commutators vanish. Thus the metric on (8) satisfies the flat harmonic-bundle equation, and its determinant metric is the constant metric in the stated trivialization. All these operations commute with the genuine deck actions.

## 4. The spectral calculation and arbitrary quadratic pencils

Locally write \(v^2=q\). The two rank-two fields have eigenforms \(\pm av\) and \(\pm bv\). Tensoring adds eigenforms, so (8) has eigenforms
\[
 (a+b)v,\quad(a-b)v,\quad(-a+b)v,\quad(-a-b)v.
 \tag{10}
\]
Choose square roots \(u^2=\alpha\), \(v_0^2=\beta\) in \(\mathbb C\), and put
\[
 a=(u+v_0)/2,\qquad b=(u-v_0)/2.
\]
Then (10) gives exactly the four roots of (1). The characteristic polynomial can also be checked without choosing a local root of \(q\):
\[
 \det(\lambda-\Theta)
   =\lambda^4-2(a^2+b^2)q\lambda^2
                     +(a^2-b^2)^2q^2.
 \tag{11}
\]
The displayed choices satisfy
\(2(a^2+b^2)=\alpha+\beta\) and
\((a^2-b^2)^2=\alpha\beta\).

This proves (1), including degeneracies: the rank-two projective Hitchin construction exists at zero as well. For (2), factor the degree-\(e\) scalar polynomial over \(\mathbb C\), pair its roots, apply (1) to each pair, and take the direct sum of the resulting \(\mathrm{SL}_4\)-local systems. The determinant remains trivial. No generic limiting argument is needed.

## 5. Relation to the remaining arithmetic pencil cases

In [the genus-zero analysis](genus_zero_near_balanced_spectral_realization.md), a composed constrained base has the form
\[
 \lambda^{ed}+c_1q_d\lambda^{(e-1)d}+\cdots+c_eq_d^e.
\]
The case \(d=2\), \(e\) even is now settled by (2), directly on the orbicurve. If \(e\) is odd, the earlier odd-index argument already realizes the actual arithmetic datum after pullback, using its central lifting class.

In particular, rank four with signature \((2,2,2,3)\) and no determinant adjustment is covered. More generally this removes the entire primitive-degree-two case from the even/even remainder, in every residue characteristic. The arithmetic hypothesis is used only to identify the desired polynomial with the pulled-back pencil. This proof does not force an additional parity constraint on the original norm sheaf or assert a decomposition of the original arithmetic representation.

The primitive-degree-six, two-factor example in rank twelve over signature \((2,3,7)\) is not covered by this tensor identity. Its roots are two scaled sixth-root orbits; the elementary sum identity (10) is special to quadratic factors. No conclusion about that example is asserted here.
