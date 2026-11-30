# Irreducible Gaussian limits on sparse uniform hypergraphs

[![Repository verification](https://github.com/DannyExperiments/irreducible-gaussian-sums-at-all-interior-dimensions/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/irreducible-gaussian-sums-at-all-interior-dimensions/actions/workflows/verify.yml) [![Exact diagnostic](https://github.com/DannyExperiments/irreducible-gaussian-sums-at-all-interior-dimensions/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/irreducible-gaussian-sums-at-all-interior-dimensions/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/irreducible-gaussian-sums-at-all-interior-dimensions/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/irreducible-gaussian-sums-at-all-interior-dimensions/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/irreducible-gaussian-sums-at-all-interior-dimensions/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/irreducible-gaussian-sums-at-all-interior-dimensions/actions/workflows/pdf.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666135-blue)](https://doi.org/10.5281/zenodo.24666135)

Can symmetric homogeneous sums with every weight equal to one have an irreducible Gaussian limit at every interior combinatorial dimension? A fourth-moment count on a random hypergraph gives deterministic supports for every order and dimension in the question.

[Paper (PDF)](paper/main.pdf) · [Proof](proof/PROOF.md) · [Original question](https://arxiv.org/abs/2510.00748) · [Literature audit](audits/LITERATURE.md)

## Explore the proof in 3D

![Illustrated mathematical example](figures/guide.gif)

[Download the interactive guide](figures/guide.html) and open it locally to rotate the example.

Rows are the four triples 123, 145, 246 and 356. Columns are labels. Each raised point is an incidence. Every column occurs twice, so this term survives Gaussian averaging.

## Verification

The partial Lean check covers the vertex bound for an even four-edge pattern. [Replay instructions](REPRODUCIBILITY.md) · [Mathematical review](audits/REFEREE.md) · [AI disclosure](AI_DISCLOSURE.md)
