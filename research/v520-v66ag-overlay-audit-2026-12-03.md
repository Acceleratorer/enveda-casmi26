# V520 V66AG overlay audit — 2026-12-03

## Evidence

- Public kernel: `kozykappa/casmi26-lb-0-520-v66ag-overlay-ice-gl`.
- Kaggle metadata reports 37 cells, GPU T4, the competition source, and 16
  declared dataset sources.
- The pulled source notebook is byte-identical to the recorded SHA256 in the
  candidate README. It has no saved outputs, so its title score is not an
  account-verified result.
- Public title score is `0.520`; the current verified account baseline remains
  submission `59213344` at `0.513`.

## Gate

After the weekly GPU quota refresh, run
`scripts/run_v520_after_quota.ps1`. Require a terminal kernel status, a full
400-row artifact, local contract validation, output SHA256, and a Kaggle score
strictly above `0.513` before promotion.

## Provenance

- Pulled with Kaggle CLI on 2026-12-03.
- Source notebook SHA256:
  `F7C0E515FAACFB752AD1ADC488E42614086B25A911372A509B36D4CF83810AFE`.
