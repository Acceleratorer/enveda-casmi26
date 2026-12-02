# V66AG parent rerank candidate

Private Kaggle package based on the public `dennis6886/casmi26-parent-spectrum-reranking` reproduction of José Pedro Solano's V66AG pipeline.

- Keeps consensus rank 1 protected.
- Uses the documented `CUSTOM` reciprocal rank fusion and tail restore.
- Public held-out evidence reports `0.41251 → 0.41830` MRR@25 for the tail change; the source notebook reports V66AG at `0.517` on its public submission.
- These numbers are research evidence, not an Accelra score. Submit only a full, locally validated 400-row artifact that beats the verified `0.513` account baseline.

The notebook remains byte-preserved from the pulled public source except for private metadata. The post-quota runner is `scripts/run_v66ag_after_quota.ps1`.
