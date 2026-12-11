# Separating spectral sheets on a compact subvariety

Let \(X\) be smooth complex projective. Let \(b\) be the full Hitchin
datum of a semisimple complex \(\mathrm{SL}_r\)-local system.
On a smooth resolution \(a:Y\to X\) of a finite Galois cover splitting
the sheets, write \(\lambda_1,\ldots,\lambda_k\) for its distinct
eigenforms in \(\Omega_Y^1\). Multiplicities are allowed.

**Criterion.** Suppose there is a connected smooth projective \(F\)
and a morphism \(j:F\to Y\) such that

* \(\lambda_i(j(x))\ne\lambda_l(j(x))\) in the **ambient**
  cotangent space \(T^*_{j(x)}Y\) for every \(x\in F,\ i\ne l\);
* the image of \(\pi_1(F)\) in \(\Gamma=\pi_1(X)\) has finite index.

Then \(b\) belongs to the fixed-scale Berkovich \(\mathrm{SL}_r\)
Hitchin image over every finite extension of \(\mathbb Q_p\).
There is no restriction on the generic dimension of the span of the
sheets, the residue prime, or the singularities of the spectral cover.
If \(k=1\), the trace-free datum is zero.

## Proof

Write \(\rho\) for the given complex representation. Choose
\(J\triangleleft\Gamma\) of finite index with connected reductive
Zariski closure \(H=\overline{\rho(J)}\), and write \(X_J\to X\)
for the corresponding cover. Use a connected component \(Y'\) of
\(Y\times_X X_J\) which contains the image of a connected lift
\(F'\to Y'\) from the appropriate finite étale cover of \(F\).
The image of \(\pi_1(F')\) in \(J\) has finite index, so its
monodromy is Zariski dense in \(H\). The forms \(\lambda_i\) on
\(Y'\) remain pairwise distinct as ambient covectors along \(F'\).

Take any irreducible \(H\)-module \(U\) in the restriction of the
standard representation. The pullback of its harmonic bundle to
\(Y'\) is a summand of the harmonic bundle for \(\rho\); therefore
its distinct generic eigenforms are among the globally labelled
\(\lambda_i\). The multiplicities of each label in \(U\) are constant
on the connected complement of their collision set, and the resulting
factorization extends by the identity theorem. If at least two labels
occur, their spectral projectors are holomorphic in a neighborhood of
the whole image of \(F'\) and commute with its Higgs field.
Indeed locally contract with a vector field separating the distinct
roots and take the primary subspaces of this endomorphism; integrability
makes them simultaneous primary subspaces, independent of the chosen
contraction. The labels glue these local projectors. On \(F'\) the
projectors remain nontrivial holomorphic endomorphisms intertwining
the restricted Higgs field even if the restrictions of its eigenforms
to \(T^*F'\) coincide. The restriction is harmonic, so full faithfulness
of nonabelian Hodge makes these projectors flat. This contradicts
irreducibility on the Zariski-dense image. Consequently \(U\) has a
single eigenform, repeated \(\dim U\) times.
[The geometric projector lemma](spectral_rank_geometric_restriction_and_companions.tex)

For each irreducible constituent of \(\rho\), choose a \(J\)-isotype
\(W\); its stabilizer \(G\) has finite index and the constituent is
\(\operatorname{Ind}_G^\Gamma W\). This isotype has scalar spectrum
on \(X_J\). Its projectivization on \(X_G\) consequently has zero
trace-free spectral datum, as can be checked after the finite cover.
The scalar form is determined by the real log-periods of \(\det W\)
divided by \(m=\dim W\).

Choose one cyclotomic identification into \(\overline{\mathbb Q}_p\).
The [marked bounded projective replacement theorem](bounded_projective_replacement_marked_central_extension.tex)
gives a bounded \(p\)-adic determinant-one system on the marked lift
extension of \(\mathbf P W\), with its tautological scalar action on
\(\mu_m\). The original complex \(W\) on the same extension is a
scalar character \(\chi\) times its determinant-one lift, with
\(\chi|_{\mu_m}\) the inverse tautological character and
\(\chi^m=\det W\). Across all the blocks use one finitely generated
subgroup of \(\mathbb C^\times\) containing the values of these
characters and all central scalars and permutation signs. Choose
homomorphisms to \(\overline{\mathbb Q}_p^\times\), equal to the
chosen identification on torsion, whose log-moduli converge to the
corresponding complex real log-periods (with the common rank-one
spectral normalization). This is possible on the free abelian
quotient since rational multiples of \(\log p\) are dense in
\(\mathbb R\). Multiplying by each transported \(\chi\) cancels the
central action. The resulting block has the desired limiting scalar
spectrum and determinant the value of this same homomorphism on
\(\det W\). Inducing and summing gives determinant exactly one,
because the signs are preserved. Each approximant lies over a finite
extension. Closedness of the fixed-scale Berkovich image finishes the
proof.
[Properness of the building map](asymptotic_complex_and_building_hitchin_images.tex)

## An Albanese criterion in arbitrary spectral rank

Suppose \(\dim Y\ge2\). For each divisorial component \(E\) of the
zero locus of any \(\lambda_i-\lambda_l\), take the abelian subvariety
generated by the differences of the points of its Albanese image
(equivalently, the image of the Albanese of a resolution of \(E\)).
Let \(A\) be the quotient of \(\operatorname{Alb}(Y)\) by the sum of
these finitely many subvarieties. If the image of \(Y\to A\) has
dimension at least two, the criterion applies.

Indeed take a general smooth complete-intersection surface \(S\) in
\(Y\), with \(S=Y\) in dimension two. It maps onto a surface in \(A\)
and meets the higher-codimension components of the collision sets
in a finite set or the empty set. Every divisorial collision component
maps to a point of \(A\). Choose a general very ample hyperplane in
\(A\) avoiding the images of all these divisors and remaining points.
Its inverse image \(F\) in \(S\) is smooth and irreducible by Bertini,
because the image of \(S\) is a surface. One has \(F^2>0\). Nori's
weak Lefschetz theorem gives a finite-index image of \(\pi_1(F)\)
in \(\pi_1(S)\), and ordinary weak Lefschetz gives a surjection
from \(\pi_1(S)\) onto \(\pi_1(Y)\). The map \(a\) has finite-index
fundamental-group image, as one checks on its finite étale open
locus. Thus \(F\) has both required properties.
[Nori, *Zariski’s conjecture and related problems*](https://www.numdam.org/article/ASENS_1983_4_16_2_305_0.pdf)

In particular the conclusion holds when the Albanese of \(Y\) is
simple and \(Y\) has Albanese dimension at least two. Each nonzero
sheet difference is pulled back from an invariant one-form on
\(\operatorname{Alb}(Y)\). The Albanese of any divisor on which it
vanishes has image annihilated by that invariant form. Simplicity
forces this image to be zero.

## Different compact varieties may separate different groups of sheets

More generally take a collection of partitions of the distinct labels.
For each partition require a smooth projective test variety having
finite-index fundamental-group image in \(\Gamma\) and along which
eigenforms in **different** parts are distinct as ambient forms
everywhere. Inside a part roots may collide. The sum of the primary
projectors for one part is still a global holomorphic projector near
the image of the test variety: locally choose a contraction separating
the eigenvalues in different parts at the point in question; the two
monic factors then have invertible resultant nearby. The proof above
shows that every irreducible \(H\)-constituent has all its roots in
a single part. Fix the same \(J\) and the same component \(Y'\) for
all the tests; each test lifts there after taking a finite cover
since \(Y'\to Y\) is a surjective finite étale map.
Consequently it suffices that the common refinement
of the partitions be the partition into singletons.

For one partition, the Albanese quotient test need only contract
the divisorial zeros of differences between its different parts.
Moreover all deck translates of any successful partition also have
test varieties, by composing the test morphism with the automorphisms
of the equivariant splitting resolution. If the deck group acts
primitively on the distinct generic sheets, the common refinement
of the translates of any nontrivial partition is the singleton
partition. Thus in this case **one nontrivial partition** suffices,
regardless of collisions within its parts.
