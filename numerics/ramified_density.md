# Density after finite extensions: a pants-gluing argument

The subsequent proof draft in
[`rational_period_converse/main.tex`](rational_period_converse/main.tex)
gives a general converse for rational real periods on the normalized spectral
cover, including even zeros with irrational relative critical heights. The
argument below retains the earlier, simpler dense-family construction.

This is a proof sketch for compact X of genus at least two. It uses the metric
normalization v(p)=1 throughout, so the tree of a finite extension of ramification
index e has edge length 1/e. Its scope is the union over all finite extensions of
Q_p; an auxiliary finite unramified extension is allowed.

## Dense class to realize

Positive rationally weighted pants decompositions are dense in measured
foliations: rationally weighted multicurves are dense, and a multicurve can be
completed to a pants decomposition by adding arbitrarily small positive rational
weights. The Hubbard--Masur homeomorphism carries this dense set to a dense set
of Jenkins--Strebel differentials on X. Restricting to the open principal stratum
still leaves a dense subset of that stratum, and its closure is the whole base.

It therefore suffices to realize a Jenkins--Strebel differential q with a full
pants decomposition of cylinders, rational heights h_e, and simple zeros.

## One uniform compact pants model

Take a sufficiently large finite residue extension k/F_p and a unit t in its
unramified characteristic-zero lift whose reduction has order greater than six.
Use the following matrices for each oriented pair of pants:

    A = [[t, t^-1 - 1], [0, t^-1]]
    B = [[t^-1, 0], [1 - t, t]]
    C = (A B)^-1.

They satisfy ABC=I. Their designated eigenflags are infinity, 0, 1,
respectively, each with eigenvalue t. All three have eigenvalues t,t^-1 and
are diagonalizable by integral determinant-one frames, since t-t^-1 is a unit.

The critical graph in each complementary pair of pants has two trivalent
vertices and is either a theta graph or a dumbbell graph. With compatible
markings, the flags at the two theta vertices are

    (infinity, 0, 1), (infinity, 1, 1-t),

and those at the two dumbbell vertices are

    (infinity, 1, t^-1), (0, 1, t^-1).

These lists are pairwise distinct after reduction. They describe the lifts of
the adjacent cylindrical sectors; repeated global boundary labels in the
dumbbell give different translates of their eigenflags. Label the outer
dumbbell boundary by C. Reversing conventions only applies inverse holonomies
or common projective transformations and does not change nondegeneracy.

Thus collapsing the critical graph of a pants component to a tree vertex can
send the sectors at each simple zero into three distinct directions, and the
two sectors along each regular critical edge into distinct directions.

## Gluing and the harmonic map

Choose e with n_e=e h_e/2 a positive integer for every cylinder. Over a totally
ramified extension of the auxiliary unramified field, choose a uniformizer pi
with v(pi)=1/e. For a boundary matrix M, let S_M in SL_2(O_K) have its first
eigenvector at the designated eigenflag, so

    M = S_M diag(t,t^-1) S_M^-1.

To join pants boundaries with holonomies M,N, use the change of frame

    S_M diag(pi^-n_e,pi^n_e) W S_N^-1,
    W = [[0,-1],[1,0]].

It conjugates N to M^-1. It places the two pants vertices at distance
2n_e/e=h_e, with the segment pointing along the designated eigenflag at both
ends in their respective local coordinates. The segment is fixed pointwise by
the common boundary subgroup, whose eigenvalues are units. Graph-of-groups
gluing, including stable letters for the edges outside a maximal tree, now
defines an actual SL_2(K) representation of the closed surface group. This
construction is in SL_2 throughout and needs no separate projective lift.

On the universal cover, collapse each lifted critical graph to its corresponding
pants vertex, and map each cylindrical strip by its transverse coordinate to
the corresponding segment. This is equivariant. The distinct residue flags
give the standard three-prong harmonic map near every simple zero and a
harmonic map to a line across every regular critical edge. Elsewhere it is the
usual harmonic transverse coordinate on a flat cylinder. It is therefore
harmonic with Hopf differential q, in the convention q=4(partial u)^2.

Global folds between different translates are allowed; the local checks are
what preserve the prescribed Hopf differential. In particular, this is not
claiming an equivariant embedding of the entire small dual tree into the
locally finite Bruhat--Tits tree.

## Conclusion and conventions

The union of images for finite K/Q_p is dense in H^0(X,K_X^2), with compatible
v(p)=1 metrics. A fixed sufficiently large auxiliary unramified field works for
the compact pants model; unbounded ramification then supplies all the rational
heights used in the argument. Varying pants decompositions is essential to this
full-base conclusion. Rational heights in the single numerical tripod family
only fill its particular real chamber.

Renormalizing every extension's tree back to unit edges changes this question:
then ramification does not refine the metric mesh in this way.

References for ingredients (the density argument above is assembled here):

- Hubbard--Masur, *Quadratic differentials and foliations*, especially prescribed
  cylinder heights: https://pi.math.cornell.edu/~hubbard/HubbardMasurFol.pdf
- Kabaya, algebraic eigenvalue and twist gluing of pants representations:
  https://arxiv.org/abs/1110.6674
- Chen--He, the non-Archimedean Hitchin map and harmonic-tree background:
  https://arxiv.org/html/2511.03469v1
