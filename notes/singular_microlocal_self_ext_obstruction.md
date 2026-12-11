# A point-supported term in singular microlocal self-extensions

Date: 2026-09-05.

This note identifies a local obstruction space that is not determined by
the smooth microline. In particular, a rational-homology-sphere link does
not, by the argument below alone, imply that the full microlocal object
has vanishing second self-Ext. This is relevant to lifting coefficients
from a finite field to characteristic zero. It is not a proof that an
arithmetic object lifts, or that any local Riemann--Roch defect vanishes.

## 1. Hypotheses and notation

Let \(W\) be a complex symplectic fourfold, let \((Y,y)\subset W\)
be a reduced Lagrangian surface germ with an isolated singularity, and
let \(k\) be a field. Take a sufficiently small representative of the
germ, put \(U=Y\setminus\{y\}\), and write
\[
 j:U\hookrightarrow Y,\qquad i:\{y\}\hookrightarrow Y.
\]
Assume that \(U\) is connected. Let \(\mathcal F\) be a perverse
**complex-constructible microsheaf** with support \(Y\), whose microstalk
has rank one along \(U\). All required complex angular descent and
orientation data are part of this hypothesis. An arbitrary real
microsheaf produced by a building map has not thereby been shown to
satisfy it.

Denote its internal derived endomorphism sheaf, regarded as a complex
of ordinary sheaves on \(Y\), by
\[
 K=\mathcal H om_{\mu sh}(\mathcal F,\mathcal F).
\]
The notation denotes the full derived Hom complex, not only its
degree-zero cohomology. We use two properties:
\[
 P:=K[2]\text{ is perverse},\qquad K|_U\simeq k_U.
 \tag{1}
\]
For clarity, both statements in (1) are explicit hypotheses of the
proposition below. The first is supplied in the appropriate equivariant
symplectic setting by the Hom-perversity theorem of
[Cote--Kuo--Nadler--Shende, *Perverse microsheaves*, Theorem 1.6 and its
proof in Section 6.3](https://arxiv.org/html/2209.12998v3).
That symplectic statement retains the exactness, weight-one
\(\mathbf C^*\)-action, and invariant-category hypotheses of the
paper. Alternatively, a contactification must come with the required
descent of its Hom complex; the extra smooth \(\mathbf C^*\)
direction must be removed before using the shift \([2]\).
We do not silently apply the theorem to an arbitrary real sector
object. Its construction allows discrete commutative coefficient rings. The
second follows from the rank-one hypothesis and the description of the
microlocal category along a smooth Lagrangian: the endomorphisms of a
rank-one local system form the constant local system \(k\). The twists
of the line cancel in its endomorphisms.

Write
\[
 E_y^q=H^q(i^*K),\qquad
 B_y(\mathcal F)=H^2(i^!K),\qquad
 G_y(\mathcal F)=H^3(i^!K).
 \tag{2}
\]
Here \(E_y^q\) is the local self-Ext group of the microlocal germ.
It is not automatically the self-Ext group of an ordinary sheaf
representative on a larger base, or of a chosen finite diagram.

Let \(L_y\) be the link of the isolated singularity. Local conical
structure identifies the stalk of \(Rj_*k_U\) at \(y\) with
\(R\Gamma(L_y,k)\). Equivalently, one can use the direct limit of
cohomology of sufficiently small punctured neighborhoods throughout.

## 2. The exact sequence

**Proposition.** Under (1), there is a natural exact sequence
\[
\boxed{
0\longrightarrow E_y^1
\longrightarrow H^1(L_y,k)
\longrightarrow B_y(\mathcal F)
\longrightarrow E_y^2
\longrightarrow H^2(L_y,k)
\longrightarrow G_y(\mathcal F)
\longrightarrow0.
}
\tag{3}
\]
Moreover \(E_y^0=k\), and \(E_y^q=0\) for \(q>2\).

**Proof.** Recollement for ordinary sheaves, applied to \(K\), gives
the triangle of complexes of vector spaces
\[
 i^!K\longrightarrow i^*K\longrightarrow
 i^*Rj_*j^*K\xrightarrow{+1}.
 \tag{4}
\]
Since \(P=K[2]\) is perverse, its costalk at the zero-dimensional
stratum lies in \(D^{\geq0}\), and its stalk lies in \(D^{\leq0}\).
Consequently
\[
 i^!K\in D^{\geq2},\qquad i^*K\in D^{\leq2}.
 \tag{5}
\]
Use \(j^*K=k_U\) in (4). The degree-zero part identifies \(E_y^0\)
with \(H^0(L_y,k)=k\). The long exact sequence in degrees one
through three, together with (5), is exactly (3). The last assertion
also follows from (5). \(\square\)

The point contribution has a useful intrinsic description:
\[
\boxed{
 B_y(\mathcal F)=
 \operatorname{Hom}_{\operatorname{Perv}(Y,k)}(k_y,K[2]).
}
\tag{6}
\]
Indeed, adjunction identifies the right side with
\(H^0(i^!P)=H^2(i^!K)\). Since the skyscraper perverse sheaf
\(k_y\) is simple, a nonzero element of this Hom space is a point
subobject of the ordinary perverse sheaf \(K[2]\).

Notice the categories in this assertion. A point subobject of
\(K[2]\), which is an ordinary perverse sheaf on \(Y\), is not a
microsheaf supported only at \(y\) in the original symplectic space.
Involutivity of the microsupport of \(\mathcal F\) cannot be applied
to exclude the subobject in (6).

## 3. Links with vanishing first and second cohomology

**Corollary.** If
\(H^1(L_y,k)=H^2(L_y,k)=0\), then
\[
 E_y^1=0,\qquad
 E_y^2\simeq B_y(\mathcal F),\qquad
 G_y(\mathcal F)=0.
 \tag{7}
\]
Thus, in this case, vanishing of the second local self-Ext is equivalent
to the absence of a point subobject in the ordinary perverse sheaf
\(K[2]\).

For example, for \(n\geq3\), the four-monomial surface
\[
 Y_n=(u^n,u^{n-1}v,uv^{n-1},v^n)
\]
has the same punctured germ as its normalization
\(\mathbf C^2/\mu_n\), where \(\mu_n\) acts by scalar
multiplication. Its link is the lens space \(L(n,1)\), up to the
irrelevant orientation convention. When \(\operatorname{char}k\)
does not divide \(n\), its first and second cohomology vanish.
Hence (7) applies to **any object satisfying the hypotheses of
Section 1 on this germ**, if such an object exists.

This proves local first-order rigidity in that category. It does not
prove coefficient-lifting unobstructedness: the group \(B_y\) has not
been shown to vanish. No example with \(B_y\ne0\) is constructed
here either.

There is a simple illustration of the logical limitation of (1).
If \(Y\) is a \(k\)-homology-manifold surface germ, the ordinary
perverse sheaf
\[
 P=k_Y[2]\oplus k_y,
 \qquad K=P[-2]=k_Y\oplus k_y[-2]
\]
satisfies (1), but \(B_y=E_y^2=k\). The link of a scalar quotient
in characteristic coprime to its order gives such a germ. This is
**only an example of an ordinary sheaf complex with the stated
perversity and restriction properties**. It is not asserted to be
the internal endomorphism complex of any microsheaf. It shows why
those two properties and the link topology alone cannot prove the
additional vanishing.

More generally, if \(B_y(\mathcal F)=0\), (3) gives an injection
\[
 E_y^2\hookrightarrow H^2(L_y,k).
 \tag{8}
\]
The additional hypothesis in this implication is essential to the
proof. Ordinary full faithfulness of restriction across codimension
two does not supply it.

## 4. Why this matters for characteristic transfer

In an integral finite model of the *full* microlocal category, lifting
an object through a square-zero coefficient extension is governed by
its second self-Ext, provided the usual deformation comparison for
that model has been established. Equation (3) explains what is missing
from a proposed argument using only the punctured line: its deformation
and obstruction groups \(H^1(L_y,k)\), \(H^2(L_y,k)\) need not
exhaust those of the full singular object.

The rank-one condition makes the smooth endomorphism local system
constant. It does not identify the singular extension of that
endomorphism complex. For a lens-space link away from its torsion
primes, the entire possible second local self-Ext is the point term
in (6).

A proof that the actual arithmetic object has no such point term,
together with a compatible integral deformation model, would therefore
give a substantive coefficient-lifting criterion in this class. Neither
assertion has been proved here. Nor does the argument identify
\(B_y(\mathcal F)\) with the coherent local correction \(d_y\).
The unrestricted spectral-realization goal remains open.

## 5. A discarded shortcut

For characteristic-zero holonomic DQ modules, local cohomology vanishes
below the codimension of the deleted subset in the Lagrangian support;
see [Petit, Lemma 2.20](https://orbilu.uni.lu/bitstream/10993/19310/1/codim3v36arxiv.pdf).
One might try to improve the resulting bound by arguing that every map
from a coherent module into a local-cohomology sheaf has coherent image
supported on the deleted set, hence zero by involutivity.

That coherence assertion requires proof. A quotient of a coherent
analytic sheaf in the category of all sheaves need not be coherent.
For a simple warning, the germ map
\(\mathcal O_Y\to i_*\mathcal O_{Y,y}\) is surjective as a map of
sheaves of \(\mathcal O_Y\)-modules, but its target need not be
coherent: its kernel has zero stalk at \(y\) and equals
\(\mathcal O_Y\) away from \(y\). Thus no stronger self-Ext
vanishing is deduced by this shortcut.

The recollement proof above uses only the stated constructibility and
perversity properties; it makes no unsupported coherence inference.
