# Transfer of characteristic cycles: a positive criterion and its limitation

This note concerns a possible alternative to lifting an entire finite-field microlocal object: lift only its positive characteristic cycle. The distinction between an ordinary perverse sheaf on a base neighborhood and its localization on a cotangent open set is essential. The example below obstructs the former construction, but Fourier transformation repairs it after the zero section is discarded. It is not a counterexample to spectral realization for projective surfaces or to a general microlocal lifting assertion.

## 1. What a positive decomposition lift would prove

Let \(M\) be a smooth complex manifold with a finite complex Whitney stratification, and let \(\Omega\subset T^*M\) be a conic open set. Use the characteristic-cycle convention in which perverse sheaves have nonnegative multiplicities. A perverse sheaf is called \(\Omega\)-invisible if its microsupport misses \(\Omega\).

Let \(\mathcal O\) be a discrete valuation ring with fraction field \(K\) of characteristic zero and residue field \(k\) of characteristic \(p\). To discuss complex coefficients one can take \(\mathcal O\) to be a localization of a number ring, choose \(K\hookrightarrow\mathbb C\), and subsequently extend scalars. Suppose that \(A_{\mathcal O}\) is a constructible integral complex for which both

\[
A_K=A_{\mathcal O}\otimes_{\mathcal O}K,\qquad
A_k=A_{\mathcal O}\otimes_{\mathcal O}^{L}k
\]

are perverse. For example, a torsion-free object of the integral perverse category has perverse derived reduction. Suppose, in the perverse Grothendieck group, that

\[
[A_k]=[P_k]+\sum_i n_i[R_i],\qquad n_i\geq0,
\tag{1}
\]

where every \(R_i\) is \(\Omega\)-invisible. Then

\[
CC(A_K)|_\Omega=CC(P_k)|_\Omega.
\tag{2}
\]

Indeed, normal Morse complexes commute with derived coefficient extension, and the Euler characteristic of a perfect integral complex is the same over the fraction and residue fields. Thus \(CC(A_K)=CC(A_k)\). Apply additivity to (1). Because \(A_K\) is perverse, the support of its characteristic cycle is its microsupport: equation (2) supplies an actual characteristic-zero object with exactly the required microranks and no additional microsupport in \(\Omega\).

The standard characteristic-cycle facts used here are recorded in [Vilonen–Williamson, §3.3](https://arxiv.org/pdf/1208.1198). The condition on integral perversity and reduction is discussed in [Juteau, §2](https://www.numdam.org/item/10.5802/aif.2461.pdf).

This criterion is weaker than lifting \(P_k\) itself: the additional reduction factors may be present provided they are invisible in the cotangent region under consideration. It is also a positivity condition. In the Serre quotient of the chosen perverse category by its invisible objects, (1) gives a positive lift of the relevant class. This statement does not identify that Serre quotient with every possible category of global sections of a microlocal stack; it applies to the specified representatives.

More generally, a positive sum of characteristic-zero perverse sheaves with the desired restricted cycle is enough. When the target is a single irreducible component with multiplicity one, positivity is especially restrictive: among the summands carrying that component, exactly one can occur, with coefficient and microrank one. Extra visible components of that summand cannot be canceled by adding other perverse sheaves.

Consequently, a decomposition-matrix computation would be useful if it produced a row, or a nonnegative combination of rows, with the prescribed cycle after invisible components are omitted. A virtual inverse of a decomposition matrix does not establish this.

## 2. A concrete sufficient condition for an IC representative

There is a directly checkable special case. Let \(Z\) have pure complex dimension \(d\) and only isolated singularities, let \(j:U=Z^{\mathrm{reg}}\hookrightarrow Z\), and let \(\mathcal L_k\) be a rank-one local system on \(U\) admitting a rank-one integral lift \(\mathcal L_{\mathcal O}\). For a rank-one local system over a finite field this lift exists: its monodromy has finite order prime to \(p\), and can be lifted using roots of unity in a suitable number ring localized at \(p\).

Write \(L_y\) for the topological link of a singular point, and use the same notation for the restricted local system as on \(U\). If

\[
H^d(L_y;\mathcal L_{\mathcal O})
\quad\text{is torsion-free over }\mathcal O
\quad\text{for every singular }y,
\tag{3}
\]

then

\[
IC_Z(\mathcal L_{\mathcal O})\otimes_{\mathcal O}^{L}k
\simeq IC_Z(\mathcal L_k).
\tag{4}
\]

Here \(IC\) denotes the usual perverse middle extension, with restriction \(\mathcal L[d]\) to \(U\). Near an isolated singularity its stalk is obtained by the truncation

\[
\tau_{\leq-1}R\Gamma(L_y;\mathcal L_{\mathcal O})[d].
\]

Derived reduction commutes with this truncation if the next cohomology group, \(H^d(L_y;\mathcal L_{\mathcal O})\), has no torsion. To see the exact issue, a torsion summand in the omitted degree zero produces a degree-minus-one term after tensoring with \(k\); this term is absent if one truncates before reduction. Condition (3) eliminates precisely that obstruction. The same calculation on the restriction morphisms gives (4), not just an equality of stalk dimensions.

This is the isolated-singularity form of [Juteau, Proposition 2.35 and formula (2.64)](https://www.numdam.org/item/10.5802/aif.2461.pdf), which describes the failure of middle extension to commute with reduction in terms of torsion in the boundary perverse cohomology.

It follows that if the modular **IC representative** is clean, its complex IC lift is clean with the same cycle. The words “IC representative” are a hypothesis: an arbitrary microlocal object need not be the localization of the IC extension of a rank-one local system on a chosen front.

For a fixed integral local system on a fixed finite stratified model, only finitely many rational primes divide the relevant link torsion. This does not supply a prime bound uniform in varying local systems or singularities, and in particular does not address all primes.

## 3. An effective virtual cycle need not be the cycle of a perverse object

Consider the four-dimensional quadratic cone

\[
Q=\{z_0^2+z_1^2+z_2^2+z_3^2+z_4^2=0\}
\subset\mathbb C^5,
\qquad U=Q\setminus\{0\}.
\]

Let

\[
\Lambda=\overline{T^*_U\mathbb C^5},\qquad
\Delta=T^*_0\mathbb C^5.
\]

Both are five-dimensional complex Lagrangian varieties. We claim

\[
CC(IC_Q(\mathbb F_2))=[\Lambda],\qquad
CC(IC_Q(\mathbb C))=[\Lambda]+[\Delta].
\tag{5}
\]

Here and below the sheaves on \(Q\) are extended by zero to the ambient space.

### Link and stalk calculation

Write \(z=x+iy\) on the link of the cone. The conditions are

\[
|x|=|y|,\qquad x\cdot y=0.
\]

After rescaling, the link is the Stiefel manifold \(V_2(\mathbb R^5)\), equivalently the unit tangent bundle \(UTS^4\). Its sphere bundle

\[
S^3\longrightarrow UTS^4\longrightarrow S^4
\]

has Euler class twice a generator. The Gysin sequence therefore gives integral cohomology

\[
H^0(L;\mathbb Z)=H^7(L;\mathbb Z)=\mathbb Z,
\qquad H^4(L;\mathbb Z)=\mathbb Z/2,
\]

and zero in the other positive degrees below seven. The homotopy sequence also gives \(\pi_1(L)=0\), so \(U\) is simply connected.

Over \(\mathbb C\), the link has no cohomology in degrees one through six. The stalk of \(IC_Q(\mathbb C)\) at zero is therefore \(\mathbb C[4]\), and \(IC_Q(\mathbb C)=\mathbb C_Q[4]\).

Over \(\mathbb F_2\), the link has nonzero cohomology in degrees three and four as well as zero and seven. The truncation defining IC retains degrees zero and three of the link, so the IC stalk has one-dimensional cohomology in sheaf degrees \(-4\) and \(-1\). Its Euler characteristic is zero. The complex IC stalk has Euler characteristic one.

For a generic linear function, for example \(f=z_0\), the nearby fiber on \(Q\) is a smooth three-dimensional affine quadric and has the homotopy type of \(S^3\). The nearby-cycle Euler characteristic is therefore zero with either field of coefficients. The multiplicity of \(\Delta\) is the dimension of the perverse vanishing cycles, hence the stalk Euler characteristic minus the nearby-cycle Euler characteristic. It is zero over \(\mathbb F_2\) and one over \(\mathbb C\). The generic multiplicity of \(\Lambda\) is one in both cases. This proves (5).

### The decomposition matrix and the positivity failure

Take \(\mathcal O=\mathbb Z_{(2)}\). The integral IC complex is \(\mathcal O_Q[4]\). Its reduction \(\mathbb F_{2,Q}[4]\) is perverse because \(Q\) is a local complete intersection. On the two-stratum space \(Q=U\sqcup\{0\}\), there are exactly two simple perverse sheaves with either field: the constant IC extension and the skyscraper sheaf \(\delta_0\). The generic constituent and the stalk Euler characteristic give

\[
d[IC_Q(\mathbb C)]=[IC_Q(\mathbb F_2)]+[\delta_0],
\qquad d[\delta_0]=[\delta_0].
\tag{6}
\]

In particular, this decomposition map is an isomorphism of the two Grothendieck groups. The virtual class

\[
v=[IC_Q(\mathbb C)]-[\delta_0]
\tag{7}
\]

reduces to \([IC_Q(\mathbb F_2)]\) and has effective characteristic cycle \(CC(v)=[\Lambda]\).

Nevertheless no complex perverse sheaf on a full base neighborhood has characteristic cycle exactly \([\Lambda]\). Such a sheaf would be supported on \(Q\), with generic rank one. Since \(U\) is simply connected, its Jordan–Hölder factors would contain \(IC_Q(\mathbb C)\) once. That factor already contributes \(\Delta\) with positive multiplicity, and the other perverse factors cannot cancel it.

Equivalently, the complex simple cycle vectors, in coordinates \((\Lambda,\Delta)\), are \((1,1)\) and \((0,1)\). Producing \((1,0)\) requires the coefficients \(1,-1\). The group-theoretic lifting problem is solvable while the positive lifting problem is not.

## 4. Why this is not a microlocal counterexample away from zero

The Fourier caveat changes the interpretation of the preceding example. The cone \(Q\) is projectively self-dual. Under the cotangent Fourier rotation

\[
(z,\xi)\longmapsto(\xi,-z),
\]

\(\Lambda\) is preserved, while \(\Delta\) is sent to the zero section. The normalized complex Fourier–Sato transform preserves perversity for the homogeneous objects in question. Consequently

\[
CC\bigl(\mathsf F(IC_Q(\mathbb C))\bigr)
=[\Lambda]+[T^*_{\mathbb C^5}\mathbb C^5].
\tag{8}
\]

See [Brylinski, Corollaries 7.23, 7.25, and 7.26](https://www.numdam.org/item/AST_1986__140-141__3_0.pdf) for normalized Fourier perversity and its action on characteristic cycles.

Thus \(\mathsf F(IC_Q(\mathbb C))\) **does** give a characteristic-zero rank-one clean object on the nonzero cotangent locus. It has support outside \(Q\) on the base; requiring an IC representative supported on \(Q\) would incorrectly exclude it. Equation (8) does not give a perverse object with full characteristic cycle \(\Lambda\) in a neighborhood that includes the zero covector.

The dimension is also relevant. This example has \(\dim_{\mathbb C}Q=4\) and \(\dim_{\mathbb C}\Lambda=5\), so it is outside the spectral-surface problem. Its lower-dimensional quadratic analogue does not automatically give the same obstruction: the punctured two-dimensional quadratic cone has fundamental group \(\mathbb Z/2\), permitting a nontrivial complex rank-one local system. No dimension-reduction claim is made here.

## 5. Consequences for the proposed transfer strategy

The example proves that an effective virtual characteristic cycle, even with a unique virtual lift through an isomorphism of decomposition groups, need not have an effective perverse representative. Finite-group character lifting or a Grothendieck-group surjectivity theorem cannot by itself remove that issue.

There is a second scope distinction in the coefficient-independence theorem for real-constructible Grothendieck groups: its proof permits arbitrary real stratified refinements and forgets monodromy at the Grothendieck-group level. It does not assert that the inverse class is represented by a complex-constructible perverse object with a prescribed microsupport constraint. See [Vilonen–Williamson, §3.5, especially Lemma 3.2](https://arxiv.org/pdf/1208.1198).

For a microlocal realization argument the precise useful target is therefore a **positive lift after the genuinely invisible constituents have been discarded**, as in (1), or a direct torsion-vanishing criterion such as (3) when an IC representative is available. The quadric example neither proves nor refutes that this target is always attainable in the microlocal category relevant to arithmetic spectral surfaces.

Even a successful positive transfer would produce only the characteristic-zero microlocal object. Turning that object into a global untwisted good holomorphic quantization module, or a coherent finite-base formal connection lattice, remains a separate step in the general spectral-realization argument.
