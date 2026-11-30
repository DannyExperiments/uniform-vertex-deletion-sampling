# Exact uniform sampling of vertex-deletion yes-instances

[![Exact diagnostic](https://github.com/DannyExperiments/uniform-vertex-deletion-sampling/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/uniform-vertex-deletion-sampling/actions/workflows/diagnostics.yml) [![Partial Lean verification](https://github.com/DannyExperiments/uniform-vertex-deletion-sampling/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/uniform-vertex-deletion-sampling/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/uniform-vertex-deletion-sampling/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/uniform-vertex-deletion-sampling/actions/workflows/pdf.yml) [![Repository verification](https://github.com/DannyExperiments/uniform-vertex-deletion-sampling/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/uniform-vertex-deletion-sampling/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666168-blue)](https://doi.org/10.5281/zenodo.24666168)

An exact uniform fair-bit sampler with expected 2^O(k) poly(n) bit time for labeled yes-instances of Cluster Vertex Deletion, Split Vertex Deletion, and Feedback Vertex Set in Tournaments. The three clauses use a shared algorithm.

The sampler needs only (n,k), and outputs a whole graph or tournament. The theorem covers labeled instances and expected time. It supplies no improvement to exact deterministic counting.

The source is Úrsula Hébert-Johnson's dissertation, §5.3, p. 223. [Institutional source](https://escholarship.org/content/qt9646w20k/qt9646w20k.pdf#page=234)

![A marked-pair example where four or three deletion witnesses give the same accepted mass.](figures/witness-multiplicity.svg)

## Explore the example in 3D

![Animated proof example](figures/guide.gif)

[Download the offline guide](figures/guide.html) and open it locally to rotate the diagram.

The upper and lower levels compare four and three deletion witnesses. The orange point marks the deletion that leaves the obstruction behind.

- [Manuscript PDF](paper/main.pdf) and [LaTeX source](paper/main.tex)
- [Original proof text](proof/PROOF.md) and [catalog provenance](PROVENANCE.md)
- [Reproducibility](REPRODUCIBILITY.md) and [claims and evidence](CLAIMS_EVIDENCE_MATRIX.md)
- [Literature audits](audits/) and [AI disclosure](AI_DISCLOSURE.md)

Catalog entries 126-Q4005, 127-Q4006, 128-Q4007. The citation identity is DannyExperiments. Current verification status is recorded in [STATUS.md](STATUS.md).
