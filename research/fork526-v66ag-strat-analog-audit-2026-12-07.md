# Fork526 V66AG + stratified analog audit — 2026-12-07

## Provenance

- Source: public Kaggle kernel `listenj/casmi26-fork526`.
- The source title/public leaderboard signal is `0.575`; it is not account-verified.
- The pulled notebook has 43 cells and 23 declared public datasets.
- The added layers include forward-fragment/isomer/cross-physics scorers, analog propagation,
  virtual-tier agreement, and a weak-group stratified rollback.

## Account run

The private reproduction `accelra/casmi26-fork526-candidate` v1 was pushed with
`NvidiaTeslaT4`; the terminal kernel score and competition submission are still pending.
The current account baseline is ref `59428796` at `0.520`.

## TPU decision

The source selects `cuda` through `torch.cuda.is_available()` and calls RDKit/NumPy/LightGBM
for most stages. There is no `torch_xla`, TensorFlow, or JAX execution path. A TPU metadata
variant would fall back to CPU or fail, so TPU hours are reserved and this candidate uses GPU.

## Gate

Promote only after a terminal account code submission with a score strictly above `0.520`;
record the submission ref, score, status, runtime, output hash when available, and any failure
counts before changing the baseline.
