# Independent arithmetic certificates

From the repository root:

```bash
python verification/verify_exact.py > /tmp/signedctx-exact.json
cmp /tmp/signedctx-exact.json verification/exact-results.json
python verification/verify_thermal.py > /tmp/signedctx-thermal.json
cmp /tmp/signedctx-thermal.json verification/thermal-results.json
python verification/verify_manuscript_numbers.py
```

These scripts use Python's standard library and no production imports. Run normally,
without `python -O`, because assertions are part of the certificates. The exact
script recomputes the two resolutions, every rounding-box vertex, finite grids
and edge/counterexample controls. The thermal script certifies group-polynomial
arithmetic, not thermal QFT itself. The manuscript checker tests fractions,
directed decimal inequalities, joint-image and cap formulas; its amplitude print
uses ordinary floating pi and is supplementary, not a directed transcendental
interval certificate.

Universal validity is established by the manuscript proofs. Grid counts are
regression checks and do not prove real-variable inequalities. Input decimals
are exact computational data, not high-precision physical measurements.

`logs/` preserves baseline and revision checks. Optional figures use
`make_figures.py` and `requirements-figures.txt`. The PDF figure metadata omits
creation dates to improve reproducibility. `exact-results.json` and
`thermal-results.json` are deterministic reference outputs.
