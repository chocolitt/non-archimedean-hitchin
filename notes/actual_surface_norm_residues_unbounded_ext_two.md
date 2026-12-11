# Actual harmonic surface residues can have unbounded local second Ext

Date: 2026-09-06.

Finite central microsupport and a vanishing ordinary stalk do not force local second self-Ext to vanish, even for actual arithmetic norm sheaves. At fixed rank two it can have arbitrarily large dimension, with ambient holomorphic phases and smooth spectral normalizations. The examples below nevertheless lift over every coefficient DVR. They distinguish vanishing of an obstruction space from vanishing of its actual coefficient obstruction classes.

## 1. The example and its exact derived Hom

Fix \(n\geq2\), put
\[
 f(z_1,z_2)=z_1^n+z_2^2,\qquad h=\operatorname{Re}f,
\]
and work near \(o=(0,0)\) in \(\mathbb C^2\times\mathbb R_t\). For a field \(k\), let
\[
 F_0=k_{\{t<0\}},\qquad F_f=k_{\{t<h(z)\}},\qquad
 F=F_0\oplus F_f,
 \tag{1}
\]
where these are extensions by zero from the indicated open sets.

Both summands have zero stalk at \(o\). Their positive conormal Legendrians have the same single central cosphere point \(p=[dt]\), because \(dh(0)=0\). Away from their intersection each has microrank one. Their complex spectral supports are the two graphs
\[
 Y_0=\{\xi=0\},\qquad Y_f=\{\xi=df\}\subset T^*\mathbb C^2.
\]
They intersect only at the origin. Thus the reduced degree-two spectral surface has an isolated singular point, and its normalization is the disjoint union of two smooth surface germs. Both primitives, \(0\) and \(f\), are ambient holomorphic functions.

**Proposition.** In the actual ordinary sheaf germ category,
\[
 R\operatorname{Hom}_{o}(F_0,F_f)
 \simeq R\operatorname{Hom}_{o}(F_f,F_0)
 \simeq k^{n-1}[-2],
 \tag{2}
\]
while each summand has self-Hom \(k\) in degree zero. Consequently
\[
 \operatorname{Ext}^1_o(F,F)=0,\qquad
 \operatorname{Ext}^2_o(F,F)=k^{2(n-1)}.
 \tag{3}
\]
These are also the corresponding local real microlocal Hom groups at \(p\). No real-to-complex microlocal comparison is used.

### Direct sheaf calculation

Take a small contractible base neighborhood \(B\) and a height interval \((-\delta,\delta)\), with \(\delta>\sup_B|h|\). Such product neighborhoods can be chosen cofinally. Put
\[
 U=B\times(-\delta,0),\qquad
 Z=\{(z,t)\in U:h(z)\leq t\}.
\]
Open-extension adjunction and the open/closed triangle give
\[
 R\operatorname{Hom}(F_0,F_f)
 \simeq\operatorname{fib}\bigl(R\Gamma(U,k)
                    \longrightarrow R\Gamma(Z,k)\bigr).
 \tag{4}
\]
The projection \(Z\to\{z\in B:h(z)<0\}\) is a homotopy equivalence: its interval fibers contract to \(t=h(z)/2\). Since \(U\) is contractible, (4) is
\[
 \widetilde R\Gamma(\{h<0\}\cap B,k)[-1].
 \tag{5}
\]
The same statement holds after shrinking, so it computes the derived germ. For self-Hom the open set is restricted to itself, and ordinary cohomology of the contractible subgraph is \(k\).

### Explicit topology, without a comparison theorem

Use weighted neighborhoods
\[
 B_\epsilon=\{|z_1|^{2n}+|z_2|^4<\epsilon^{4n}\}.
\]
Under weighted scaling \(z_1\mapsto\lambda^2z_1\), \(z_2\mapsto\lambda^nz_2\), the polynomial \(f\) scales by \(\lambda^{2n}\). A branch of the logarithm on the left half-plane therefore identifies \(\{h<0\}\cap B_\epsilon\), up to contractible angle and radial factors, with
\[
 C_n=\{z_1^n+z_2^2=-1\}.
\]
More explicitly, write \(f(z)=-\rho e^{i\theta}\), with \(|\theta|<\pi/2\), and scale to a point \(y\in C_n\). If \(\Psi(y)=|y_1|^{2n}+|y_2|^4\), the allowed radial interval is
\(0<\rho<\epsilon^{2n}/\sqrt{\Psi(y)}\). Rescaling this interval to \((0,1)\) gives a product with two contractible factors. The descriptions commute with shrinking through homotopy equivalences.

The smooth affine curve \(C_n\) is a connected double cover of the \(z_1\)-plane, branched at the \(n\) distinct roots of \(-1\). Its Euler characteristic is \(2-n\). It retracts to a compact connected oriented surface with nonempty boundary, so its only reduced cohomology is a free group of rank \(n-1\) in degree one. Equation (5) proves the first equality in (2). The coordinate change \(t'=t-h(z)\) exchanges the reverse Hom calculation with the same calculation for \(-h\), whose negative region has the identical topology. This proves (2) and (3).

Finally, the derived vanishing-stalk Sato identification applies: the shared central cosphere fiber is the singleton \(p\), and the target stalk is zero. It identifies the derived ordinary germ Hom with \(\mu\operatorname{hom}_p\), in all degrees. The exact triangle and its hypotheses are recorded in [the ordinary/microlocal comparison lemma](actual_harmonic_milnor_local_comparison.tex), using Kashiwara–Schapira, Proposition 5.6.3 and the proof of Corollary 5.6.4.

There is also an explicit perverse-Hom interpretation in this example. Identify the real phase lift with \(Y=Y_0\cup Y_f\), and let \(\nu:\widetilde Y=Y_0\sqcup Y_f\to Y\) be its normalization. The two diagonal microlocal Hom sheaves are constant on their smooth components. Each off-diagonal Hom sheaf is supported at their sole intersection, and (2) computes its stalk. Hence the actual microlocal endomorphism sheaf is
\[
 K\simeq \nu_*k_{\widetilde Y}\oplus k_o^{2(n-1)}[-2].
 \tag{6}
\]
Thus \(K[2]\) is perverse and Verdier self-dual on this complex surface germ. The point obstruction space of [the stratified obstruction note](stratified_microlocal_deformation_obstructions.md) is
\[
 B_o=\operatorname{Hom}_{\operatorname{Perv}(Y,k)}(k_o,K[2])
     \simeq k^{2(n-1)}.
 \tag{7}
\]
The smooth normalization summands contribute no point subobject. In particular, even these additional perverse-Hom and duality properties do not force the point obstruction space to vanish for actual arithmetic residues.

## 2. This is the actual residue of an apartment norm

Let \(K\) be any characteristic-zero non-Archimedean local field, with valuation ring \(A\), uniformizer \(\pi\), and residue field \(k\). Define
\[
 \nu_z(c_1e_1+c_2e_2)
 =\min\{v_K(c_1),\ v_K(c_2)+h(z)\}.
 \tag{8}
\]
Its apartment coordinates are \((0,h)\). Since \(h\) is pluriharmonic, (8) is a locally energy-minimizing pluriharmonic building map. The apartment is convex, so minimizing in it is also minimizing in the building.

Near the central phase zero, take the strict norm-lattice sheaf \(\mathcal P\). Its constant lower and upper lattices are \(A^2\) and \(\pi A^2\), and
\[
 \mathcal P/\pi A^2\simeq F_0\oplus F_f.
 \tag{9}
\]
Thus the calculation is for an actual arithmetic phase residue, not an arbitrary diagram assembled from unrelated building lattices. It works at every residue prime. Its generic microrank is one on each component of the reduced spectral cycle.

These germs also occur on projective surfaces with global semisimple arithmetic local systems. Take the square elliptic curve \(E=\mathbb C/(\mathbb Z+i\mathbb Z)\). There is a cyclic degree-\(n\) cover \(C_n'\to E\) totally ramified over two points: send the two puncture loops to opposite generators of \(\mathbb Z/n\), and the handle generators to zero, then compactify the connected cover. Let \(C_2'\to E\) be the analogous double cover. These are smooth projective curves.

On \(X=C_n'\times C_2'\), let \(\alpha\) be the sum of the two pullbacks of \(dz\). The real periods of \(\alpha\) are integers. Near a pair of ramification points its primitive is exactly \(z_1^n+z_2^2\), after local coordinate choices. If
\(\ell(\gamma)=\int_\gamma\operatorname{Re}\alpha\in\mathbb Z\), then
\[
 \rho(\gamma)=\operatorname{diag}(1,\pi^{-\ell(\gamma)})
\]
is a semisimple arithmetic representation. On the universal cover, a primitive \(h\) of \(\operatorname{Re}\alpha\) gives (8), with \(h(\gamma z)=h(z)+\ell(\gamma)\). It is equivariant in the convention \(\nu_{\gamma z}(\rho(\gamma)v)=\nu_z(v)\), and gives the desired local germ. Its full spectral cycle is the zero section together with the graph of \(\alpha\).

## 3. What this says about the remaining surface bridge

The central Sato splitting separates distinct first-order cotangent values. Here both branches have the same first-order value, and the central cosphere has only one point. The off-diagonal groups in (2), which measure their higher-order contact, remain inside that one central microlocal piece. Smooth normalization and ambient holomorphic primitive functions do not bound their dimensions: \(n\) is arbitrary while the rank remains two.

Nevertheless the same formula (1), with coefficients in any complete DVR \(\mathcal O\), is a vertexwise flat constructible lift of the entire residue. Its reduction is exactly \(F\). Thus all actual coefficient obstruction classes vanish in this example, despite (3). The computation even holds over \(\mathcal O\), with free \(\mathcal O^{n-1}\) cross-Hom in degree two. It exhibits an explicit unobstructed coefficient lift with zero first Ext and large second Ext.

There is also a direct global formal quantization in this example: on \(\mathcal O_X[[h]]^2\), use
\[
 h\,d+\operatorname{diag}(0,\alpha).
\]
It is integrable because \(d\alpha=0\). Thus this is not a counterexample to coefficient transfer, quantization, or spectral realization.

The precise conclusion is that finite central support, the zero-stalk splitting, and smooth normalizations cannot replace a calculation of the actual mixed-characteristic obstruction classes by a general second-Ext vanishing argument on surfaces. A transfer proof must use further structure to make those classes zero, or construct an explicit integral object, as the common apartment does here. Nor does this calculation establish the required real-to-complex angular descent or untwisting for a general singular object.

The spectral germ here is locally reducible. No counterexample to second-Ext vanishing for every irreducible normal rank-one singular germ is claimed, and no actual nonzero arithmetic coefficient obstruction is exhibited.
