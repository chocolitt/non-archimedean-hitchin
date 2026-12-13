# The non-archimedean Hitchin map and integrality of rigid local systems

[Current draft (PDF)](integrality-shorter.pdf) · [LaTeX source](integrality-shorter.tex) · [Index of conversations](math-conversations/INDEX.txt)

Let $X$ be a compact connected Kähler manifold. Which spectral covers of $X$ arise
from local systems over non-archimedean fields of characteristic zero? Do the
same covers arise from polystable Higgs bundles on $X$ with vanishing rational
Chern classes?

The draft studies these questions by describing the fibers of the
non-archimedean Hitchin map in terms of microlocal sheaves on the spectral
variety. The key observation is that one can dilate the spectral cover while
staying in a single irreducible component of the character variety. Section 8
uses this observation to deduce the integrality of rigid local systems with
determinant of finite order. Section 10 gives the argument for the equality of
the two Hitchin images in characteristic zero.

## Notes and conversations

In §1.8, “Note from DL,” Daniel Litt recounts how the project developed and
credits the proofs to AI models. The [archive](math-conversations/) contains the
prompts and replies. Its [index](math-conversations/INDEX.txt) lists the
conversations and explains what the transcripts omit. The [working notes](notes/)
include earlier approaches, some of which contain errors or were superseded.

Two short notes treat [spectral projections](spectral-projections.pdf) and
[relative periods](period-bounds.pdf). For explicit calculations of Hopf
differentials, see the examples on [the four-punctured sphere](numerics/four_punctures/README.md)
and [a compact curve of genus two](numerics/six_punctures/README.md).

## Building the draft

With TeX Live and `latexmk` installed, run the following from the repository root.

```sh
mkdir -p build
latexmk -pdf -outdir=build integrality-shorter.tex
```

The resulting PDF is `build/integrality-shorter.pdf`. The source includes the bibliography.
