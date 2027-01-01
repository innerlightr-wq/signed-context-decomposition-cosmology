# Manuscript — fourth revision

Both the [LaTeX source](signed_context_trace_anomaly.tex) and [compiled PDF](signed_context_trace_anomaly.pdf) are tracked here.

**Elias De Jesús, _Two Blind Observables on a Signed Gauge Decomposition: Sharp Cancellation Bounds for the Turok–Boyle Observation Map_. January 2027, fourth revision.**

This is a repository revision, not a new Zenodo deposition. Historical DOIs `10.5281/zenodo.21780964` and `10.5281/zenodo.20701311` identify earlier artifacts and must not be presented as DOIs for this PDF. The concept DOI remains `10.5281/zenodo.20681973`. No deposition metadata was changed.

Build from this directory:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error signed_context_trace_anomaly.tex
```

The build converges bibliography, references and contents automatically. Regenerate figures first from the repository root with `python verification/make_figures.py` after installing `requirements-figures.txt`. The bibliography here serves the paper; the root bibliography also retains broader historical provenance entries.

See [fourth-revision audit](../docs/FOURTH_REVISION_AUDIT.md), [changelog](REVISION_CHANGELOG.md), and [reproduction commands](../README.md#reproduce). The old assertion that the manuscript was not committed was stale and is corrected here. Its historical text is retained in `docs/history/2026-09/README.md`.
