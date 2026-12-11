# Coherent positive-braid transport of integral block galleries

5 September 2026.

The integral maps in
[the flag-gallery lifting note](positive_braid_flag_gallery_witt_lifts.md)
are independent of the sequence of positive braid relations used to
construct them. This holds for full flags and for blocks of arbitrary
positive dimensions. It removes ambiguity from rewriting a fixed positive
braid word. It does not remove genuine monodromy of a parameter family or
identify arbitrary braid conjugacies with trivial transport.

## 1. The precise published coherence input

[Deligne, *Action du groupe des tresses sur une catégorie*, Theorem 1.5
and Variant 1.11](https://publications.ias.edu/sites/default/files/Number74.pdf)
give a coherence theorem for the positive monoid of a finite Coxeter
group: length-additive multiplication isomorphisms, compatible with
length-additive triple products, extend coherently to the whole monoid.
Application 2, printed page 163, applies this to relative-position
correspondences on the flag variety of a split reductive group over a
field. The resulting correspondence attached to a positive braid has
canonical identifications with its word presentations.

[Digne–Michel–Rouquier, *Cohomologie des variétés de Deligne–Lusztig*,
Proposition–Definition 2.2.18](https://arxiv.org/pdf/math/0410454)
states the useful concrete consequence: the system of gallery-variety
isomorphisms attached to equal positive words is transitive. Its proof
attributes the ordinary positive-monoid case to Deligne's Application 2.
Thus two sequences of the specified relation maps with the same initial
and final words give the same map. These sources state their geometric
applications over fields; the integral and block refinements below are
deductions with explicit proofs.

## 2. Integral full-flag coherence

Write \(G_{\beta}\) for the **open** full-flag gallery scheme over
\(\mathbb Z\) of a positive word \(\beta\). Each step has relative
position exactly the indicated simple reflection. Proposition 1 of the
flag-gallery note constructs the maps for elementary positive Artin
relations by transverse sums and intersections of subbundles.

**Theorem 1.** For positive words \(\beta,\beta'\) representing the
same positive braid, every sequence of these elementary relation maps
induces the same endpoint-preserving isomorphism
\[
                     T_{\beta,\beta'}:G_{\beta}\longrightarrow G_{\beta'}
                     \quad\text{over }\mathbb Z.
\]
These maps commute with arbitrary base change and satisfy
\[
 T_{\beta',\beta''}\circ T_{\beta,\beta'}=T_{\beta,\beta''},
 \qquad T_{\beta,\beta}=\operatorname{id}.
 \tag{1}
\]
They restrict to the closed-gallery schemes and to any common condition
on the initial and final flags.

**Proof.** After fixing a first full flag, one step chooses a line in a
free rank-two quotient complementary to the old line. Locally on the
base this choice is an affine line. Thus \(G_{\beta}\) is an iterated
affine-line bundle over the full flag scheme. It is smooth, hence flat,
over \(\mathbb Z\). The target \(G_{\beta'}\) is separated over
\(\mathbb Z\).

Our elementary maps over \(\mathbb Q\) are precisely the maps in the
published theorem: a reduced length-three segment is recovered uniquely
from its endpoints, and both constructions replace it by the unique
segment of the other reduced type. Commuting steps just interchange
independent choices. Therefore any two proposed composite maps agree
over \(\mathbb Q\).

Two morphisms from a flat \(\mathbb Z\)-scheme to a separated
\(\mathbb Z\)-scheme that agree over \(\mathbb Q\) agree everywhere.
Indeed, their equalizer is a closed subscheme; its ideal vanishes after
tensoring with \(\mathbb Q\), and no nonzero local section of that
ideal can be killed by a nonzero integer inside the flat source's
structure sheaf. Applying this observation proves equality of the
composites over \(\mathbb Z\). Equation (1) follows by concatenating
paths of relation maps. All maps were defined integrally by operations
commuting with base change, so their common value has that property.

The proof is deliberately made on the open gallery schemes. One need
not assert flatness of a closed-gallery locus or of any subsequently
imposed incidence locus: equality of the ambient maps restricts to those
loci whenever the maps preserve them. In particular the endpoint maps
are preserved, so closing the gallery is allowed. \(\square\)

## 3. Coherence for unequal blocks

Fix positive dimensions \(m_1,\ldots,m_s\), totaling \(r\). Use the
block-gallery schemes of Proposition 4 of the flag-gallery note. A swap
of adjacent dimensions \(a,b\) exchanges complementary subspaces in
their common rank-\(a+b\) quotient. The ordered dimension sequence
changes with the word. Different words for the same braid induce the
same final ordering of the labeled blocks, hence the same final flag
type.

**Theorem 2.** The integral block-gallery maps for positive braid
relations are independent of the relation path. They preserve endpoints,
commute with base change, and satisfy (1). Consequently the same is true
after imposing the closing condition whenever the final flag type is
the initial one.

**Proof by refinement.** Temporarily refine every quotient in the first
partial flag to a full flag. The space of choices is the product, over
the gallery scheme, of the full flag bundles of those quotients. Its
projection to the block-gallery scheme is smooth and surjective, hence
faithfully flat. No refinement has been chosen in the assertion.

A block swap canonically transports these internal flags. In its common
quotient, write the old first block as \(A\) and the new first block
as \(B\), so \(V=A\oplus B\). The original internal flag of the
second block is a flag in \(V/A\), which transfers to \(B\) through
\(B\simeq V/A\). The internal flag of \(A\) transfers to the new
second block through \(A\simeq V/B\). All unaffected quotients retain
their flags.

The two resulting full flags differ by the permutation that moves the
\(a\) consecutive first-block entries past the \(b\) consecutive
second-block entries without changing either internal ordering. This
permutation has length \(ab\). Fill between the full flags by its
unique reduced gallery. Iterating produces a full-flag gallery whose
positive word is obtained by replacing each block crossing by this
\(ab\)-crossing shuffle. Fix any reduced expression for each shuffle.

A three-block braid move becomes two reduced full-flag galleries for the
same permutation reversing those three blocks. Both have length
\(ab+ac+bc\), so their full-flag words are related by ordinary positive
braid relations. Their refinements agree at both ends: the direct-sum
description \(V=A\oplus B\oplus C\) in the proof of Proposition 4
shows that both routes simply carry the same three internal flags into
the reverse order. Thus the block relation map is the result of the
full-flag relation transport followed by forgetting the internal flags.
The corresponding assertion for commuting block swaps follows from
their disjoint quotients.

It follows that any sequence of block relation maps lifts, on the
initial refinement space, to a sequence of ordinary positive relation
maps between the corresponding expanded full-flag words. By Theorem 1
its resulting full-flag map depends only on its endpoints. Forgetting
the internal flags shows that the two block maps agree after this
faithfully flat base change. They therefore agree as morphisms of
schemes over \(\mathbb Z\). The remaining assertions follow in the
same way as in Theorem 1. \(\square\)

This proof does not require a global choice of a basis or internal flag
in any repeated block. The refinements serve only to test equality of
the maps; they are forgotten before the conclusion. In particular no
semisimplicity of a block's monodromy is assumed.

## 4. The consequence for coefficient lifts

Fix a positive braid element and a system of word charts for it, with
changes generated by positive braid relations. If a prescribed
\(k\)-valued gallery has an \(A\)-valued lift in one chart, transport
that lift by \(T_{\beta,\beta'}\) to every other chart. These
transports reduce to the corresponding original \(k\)-galleries.
Theorem 1 or 2 proves the cocycle compatibility, independently of the
chosen paths of positive rewrites. This works for \(A=W(k)\) in every
residual characteristic and for arbitrary block dimensions.

Thus, in a parameter-family application, an ambiguity consisting solely
of different positive rewritings of the **same based braid** is removed.
One still has to identify the actual sheaf data on each chart with these
gallery data and check the attachments at simultaneous crossings and
at the central singularity. Coherence of gallery maps does not itself
prove those geometric identifications.

## 5. What coherence does not trivialize

Cyclic rotation of a closed word is not the same operation as a
positive relation map preserving the distinguished initial flag.
Already for two strands,
\[
 G^{\mathrm{cl}}_{\sigma_1^2}
   =\{(L_0,L_1)\in\mathbb P^1\times\mathbb P^1:L_0\ne L_1\}
\]
over a field. Moving the cut by one crossing leaves the written word
\(\sigma_1^2\) unchanged but acts by
\((L_0,L_1)\mapsto(L_1,L_0)\), a nonidentity automorphism. It changes
which flag is distinguished as the initial one.

Accordingly, if a parameter loop moves the angular cut, permutes the
identification of strands, or acts by a nontrivial braid conjugacy, the
associated descent or equivariance problem must still be solved.
Likewise, these results do not prove that every lift can be chosen
invariant under an additional automorphism group. They eliminate
relation-path ambiguity, not all monodromy in a varying family.
