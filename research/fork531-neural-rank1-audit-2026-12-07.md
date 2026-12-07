# Fork531 neural rank-1 swap audit — 2026-12-07

## Provenance

- Source: public Kaggle kernel `listenj/casmi26-fork531`, v1.
- The notebook documents a verified public LB of `0.531`.
- The new layer uses V10, V9, V7 CrossPhys, and V11 scorers to change rank 1 only on
  guarded ICE-blind lists; all other candidates and rows remain unchanged.
- Source notebook SHA256: `266918C6CC6284DADB3C9C4C7DC36FF913508CA76E2EFC615A132F3AEF06D5E9`.

## Account run

The private package `accelra/casmi26-fork531-candidate` is a GPU reproduction.
The account baseline is `0.520` (V525 ref `59428796`; V520 tie ref `59482213`).
Promote only on a terminal account score strictly above `0.520`.

## TPU decision

The notebook uses PyTorch CUDA and RDKit/NumPy/LightGBM. It has no XLA, TensorFlow,
or JAX execution path, so TPU would fall back to CPU or fail and is not used.
