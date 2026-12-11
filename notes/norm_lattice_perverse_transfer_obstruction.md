# Why the actual norm lattice is not a positive integral microlocal lift

Date: 2026-09-05.

This note gives a local obstruction to one specific proposed transfer: use the actual mixed-characteristic lattice sheaf, then discard microlocally invisible constituents to obtain a characteristic-zero rank-one object. The obstruction applies at every residue characteristic and already at a single smooth jump. It does not prove that the residue microsheaf has no other integral lift.

## 1. The integral object supplied by the norm filtration is microlocally torsion

Let \(\mathcal O\) be a DVR with uniformizer \(\pi\), residue field \(k\), and fraction field \(K\). Work on one of the finite local charts in the arithmetic norm construction. The \(K\)-local system has been trivialized, and there are constant full-rank lattices
\[
L_+\subset\mathcal P\subset L_-\subset V_{\mathrm{const}}
\]
such that
\[
0\longrightarrow (L_+)_{\mathrm{const}}
\longrightarrow\mathcal P\longrightarrow F\longrightarrow0.
\tag{1}
\]
Here \(F\) is the actual adjacent residue quotient. In a one-step chart it is killed by \(\pi\); a bounded chart with more steps has a quotient killed by a power of \(\pi\). These assertions concern the ordinary quotient, not derived reduction.

Let \(\Omega\) be a cotangent open set disjoint from the zero section. Localizing constructible \(\mathcal O\)-complexes by objects whose microsupport misses \(\Omega\), (1) gives
\[
[\mathcal P]_\Omega\simeq[F]_\Omega.
\tag{2}
\]
This is an isomorphism of objects in the localized category, not just an equality of Grothendieck classes. Its reason is that a constant sheaf has no nonzero microsupport.

In particular, in a one-step chart the visible integral object supplied by \(\mathcal P\) is killed by \(\pi\). Also, directly from full rank,
\[
\mathcal P\otimes_{\mathcal O}K
\simeq V_{\mathrm{const}},\qquad
F\otimes_{\mathcal O}K=0.
\tag{3}
\]
The maps between the generic lattice stalks are the identity in the fixed trivialization.

**No invisible repair lemma.** Replacing \(\mathcal P\) or \(F\) by an \(\mathcal O\)-object isomorphic to it in this microlocal localization cannot turn it into an integral rank-one object with nonzero generic microrank. Its generic fiber is still invisible in \(\Omega\).

For the generic-fiber assertion, coefficient extension preserves the vanishing of the finite microlocal test complexes. Thus it preserves the class of invisible objects and descends to the localization. Apply it to (2) and (3).

More generally, the objects with invisible generic fiber form a thick triangulated subcategory: finite cones, shifts, and direct summands do not escape it. Adding other objects with invisible generic fiber therefore cannot supply the missing generic rank. This assertion does not concern arbitrary nonlinear operations or functors that introduce new microsupport.

## 2. The unwanted reduction term is visible on the same component

At a smooth point of the retained rank-one spectral front, choose the degree normalization for which
\[
\mu_{\mathcal O}(\mathcal P)\simeq k.
\]
Ordinary lattice stalks of \(\mathcal P\) are free over \(\mathcal O\); its microstalk nevertheless is torsion, because the microstalk measures a quotient of adjacent lattices.

Perfect coefficient base change gives
\[
\mu_k(\mathcal P\otimes_{\mathcal O}^{L}k)
\simeq k\otimes_{\mathcal O}^{L}k.
\tag{4}
\]
The latter has one copy of \(k\) in degrees \(-1\) and \(0\). At a single microstalk it is isomorphic to \(k[1]\oplus k\). Both terms are visible at exactly the chosen spectral covector.

Therefore the extra term in derived reduction cannot be discarded as an \(\Omega\)-invisible constituent. The microlocal Euler characteristic of (4) is zero, whereas the desired rank-one perverse microstalk has Euler characteristic one. No global splitting of the derived reduction as a \(k\)-linear sheaf is asserted: its attachment and descent data can retain a nontrivial extension.

Suppose a complex microlocal comparison has supplied a perverse interpretation, compatible with coefficient extension and normal Morse tests. Then (4) also shows that the derived residue fiber of this particular integral object is not perverse near the chosen covector. It has perverse microstalk cohomology in two degrees. The positive decomposition criterion from [the cycle-transfer note](perverse_cycle_transfer_and_positivity.md#1-what-a-positive-decomposition-lift-would-prove) requires a perverse derived residue fiber and cannot be applied to this object.

The general normal-Morse and coefficient-extension statements used here are recorded in [Vilonen–Williamson, §3.3](https://arxiv.org/pdf/1208.1198). Integral perversity and derived reduction are treated in [Juteau, §2](https://www.numdam.org/item/10.5802/aif.2461.pdf).

## 3. A complete perverse calculation on a complex disk

The preceding issue can be seen inside an ordinary complex perverse category, without flags or a singular Lagrangian. This is an illustrative lattice model, not a claim that this particular norm function is harmonic.

Let \(D\) be a complex disk, \(i:\{0\}\hookrightarrow D\), and \(j:D^*=D\setminus\{0\}\hookrightarrow D\). In this section \(\mathcal O_D\) denotes the constant sheaf with value the coefficient DVR \(\mathcal O\), not the holomorphic structure sheaf. Set
\[
S=\ker\bigl(\mathcal O_D\longrightarrow i_*k\bigr),
\qquad P=S[1].
\tag{5}
\]
The map in (5) is evaluation at the origin followed by reduction. The stalk of \(S\) at zero is \(\pi\mathcal O\), and every other stalk is \(\mathcal O\). Thus every ordinary stalk is free of rank one. In bases identifying \(\pi\mathcal O\) with \(\mathcal O\), the generization at the origin is multiplication by \(\pi\).

Write \(\delta_k=i_*k\). The defining exact sequence of sheaves gives a triangle
\[
\delta_k\longrightarrow P\longrightarrow\mathcal O_D[1]
\longrightarrow\delta_k[1].
\]
Since \(\delta_k\) and \(\mathcal O_D[1]\) are perverse, \(P\) is perverse and this is the short exact sequence
\[
0\longrightarrow\delta_k\longrightarrow P
\longrightarrow\mathcal O_D[1]\longrightarrow0
\tag{6}
\]
in the integral perverse heart. In particular, ordinary stalkwise freeness did not make \(P\) torsion-free in that heart. Its nonzero microlocal part is the torsion subobject \(\delta_k\). After inverting \(\pi\), \(P_K=K_D[1]\).

Since \(S\) is flat as a sheaf of \(\mathcal O\)-modules,
\[
P\otimes_{\mathcal O}^{L}k=(S\otimes_{\mathcal O}k)[1].
\]
The residue generization at zero is now zero. There is an exact sequence of ordinary \(k\)-sheaves
\[
0\longrightarrow\delta_k\longrightarrow S\otimes_{\mathcal O}k
\longrightarrow j_!k_{D^*}\longrightarrow0.
\tag{7}
\]
The extension \(j_!k_{D^*}[1]\) is perverse on the disk. Applying perverse cohomology to the shift of (7) gives
\[
{}^pH^{-1}(P\otimes_{\mathcal O}^{L}k)=\delta_k,
\qquad
{}^pH^0(P\otimes_{\mathcal O}^{L}k)=j_!k_{D^*}[1],
\tag{8}
\]
with no other perverse cohomology.

Let \(Z_D\) be the zero section and \(\Delta=T^*_0D\). A generic normal Morse calculation gives
\[
CC(\delta_k)=[\Delta],\qquad
CC(j_!k_{D^*}[1])=[Z_D]+[\Delta].
\]
Consequently
\[
CC(P\otimes_{\mathcal O}^{L}k)
=-[\Delta]+[Z_D]+[\Delta]=[Z_D]
=CC(P_K).
\tag{9}
\]
Selecting only \({}^pH^0\) of the residue object would retain an extra positive conormal component. It would no longer have the cycle of the generic fiber of \(P\). The term canceling that component in (9) is precisely the visible negative-degree perverse term, not an invisible summand.

This example is not a nonlifting example: \(\delta_k\) certainly has the free integral lift \(i_*\mathcal O\). That lift is a different integral microlocal object, with microstalk \(\mathcal O\), whereas the object furnished by (5) has microstalk \(k\).

## 4. The exact additional task for the arithmetic construction

One can still seek a different integral perverse object \(A_{\mathcal O}\) whose derived reduction contains the desired modular object with only positive invisible extra constituents. The criterion in the cycle-transfer note then applies. But the actual norm lattice \(\mathcal P\), or its ordinary torsion quotient \(F\), is not that object, and invisible modifications of them cannot make it one.

Thus an arithmetic transfer theorem must replace the visible torsion integral object by a free integral microlocal deformation, rather than merely discard locally constant lattice terms. A vertexwise flat lift of the residue diagram with pure microlocal tests does achieve this, as proved in [the diagram-lifting criterion](mixed_characteristic_diagram_lifting_criterion.md). It is additional data, not the same as the original full-rank lattice diagram.

The argument here provides a precise local obstruction to the proposed use of the actual lattice sheaf; it does not settle whether harmonicity forces the existence of a different positive lift across a singular spectral front.
