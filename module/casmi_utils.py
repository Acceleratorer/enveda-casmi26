"""Pure utilities for CASMI 2026 submission checks and rank fusion.

The Kaggle notebooks intentionally keep their runtime isolated because they are
executed in Kaggle's container.  These functions contain only deterministic
logic that is useful both locally and inside a notebook smoke test.
"""

from __future__ import annotations

from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import Any

import numpy as np


MASS = {
    "C": 12.0,
    "H": 1.00782503207,
    "N": 14.0030740048,
    "O": 15.994914619,
    "P": 30.97376163,
    "S": 31.97207100,
    "F": 18.99840322,
    "Cl": 34.96885268,
    "Br": 78.9183371,
    "I": 126.904473,
    "Na": 22.9897692809,
    "K": 38.96370668,
}
ELECTRON = 0.00054857990
PROTON = MASS["H"] - ELECTRON
H2O = 2 * MASS["H"] + MASS["O"]
NH4 = MASS["N"] + 4 * MASS["H"]
FORMATE = MASS["C"] + 2 * MASS["H"] + 2 * MASS["O"]
ACETATE = 2 * MASS["C"] + 4 * MASS["H"] + 2 * MASS["O"]


ADDUCTS: dict[str, tuple[int, int, float]] = {
    "[M+H]+": (1, 1, PROTON),
    "[M+NH4]+": (1, 1, NH4 - ELECTRON),
    "[M+Na]+": (1, 1, MASS["Na"] - ELECTRON),
    "[M+K]+": (1, 1, MASS["K"] - ELECTRON),
    "[M-H2O+H]+": (1, 1, PROTON - H2O),
    "[M-2H2O+H]+": (1, 1, PROTON - 2 * H2O),
    "[M+2H]2+": (1, 2, 2 * PROTON),
    "[M]+": (1, 1, -ELECTRON),
    "[M-H2O]+": (1, 1, -ELECTRON - H2O),
    "[M-H]-": (1, 1, -PROTON),
    "[M-H2O-H]-": (1, 1, -PROTON - H2O),
    "[M+CH2O2-H]-": (1, 1, FORMATE - PROTON),
    "[M+C2H4O2-H]-": (1, 1, ACETATE - PROTON),
    "[M+Cl]-": (1, 1, MASS["Cl"] + ELECTRON),
    "[M]-": (1, 1, ELECTRON),
    "[M-2H]-": (1, 2, -2 * PROTON),
    "[M+Na-2H]-": (1, 1, MASS["Na"] - 2 * PROTON),
    "[2M+H]+": (2, 1, PROTON),
    "[2M+Na]+": (2, 1, MASS["Na"] - ELECTRON),
    "[2M+NH4]+": (2, 1, NH4 - ELECTRON),
    "[2M+K]+": (2, 1, MASS["K"] - ELECTRON),
    "[2M-H]-": (2, 1, -PROTON),
    "[3M+H]+": (3, 1, PROTON),
    "[3M-H]-": (3, 1, -PROTON),
}


def neutral_mass(mz: Sequence[float] | np.ndarray, adduct: Sequence[str] | np.ndarray) -> np.ndarray:
    """Convert precursor m/z values to neutral mass for known adducts.

    Unknown adducts remain ``nan`` so callers can explicitly exclude them from
    mass windows instead of silently using a wrong formula.
    """

    mz_arr = np.asarray(mz, dtype=float)
    ad_arr = np.asarray(adduct, dtype=object)
    mz_arr, ad_arr = np.broadcast_arrays(mz_arr, ad_arr)
    out = np.full(mz_arr.shape, np.nan, dtype=float)
    for name, (multiplier, charge, delta) in ADDUCTS.items():
        mask = ad_arr == name
        if np.any(mask):
            out[mask] = (mz_arr[mask] * charge - delta) / multiplier
    return out


def stable_rank(values: Iterable[float]) -> np.ndarray:
    """Return one-based stable ranks where the largest value is rank one."""

    arr = np.asarray(list(values), dtype=float)
    if not np.isfinite(arr).all():
        raise ValueError("candidate scores must be finite")
    order = np.argsort(-arr, kind="stable")
    ranks = np.empty(len(arr), dtype=int)
    ranks[order] = np.arange(1, len(arr) + 1)
    return ranks


def rrf_order(neural_scores: Iterable[float], weight: float = 0.25, offset: float = 3.0) -> np.ndarray:
    """Fuse the baseline order with a neural score using reciprocal ranks."""

    if weight < 0 or offset < 0:
        raise ValueError("weight and offset must be non-negative")
    scores = np.asarray(list(neural_scores), dtype=float)
    baseline = np.arange(1, len(scores) + 1, dtype=float)
    if weight == 0 or len(scores) == 0:
        return np.arange(len(scores), dtype=int)
    neural = stable_rank(scores).astype(float)
    fused = 1.0 / (offset + baseline) + weight / (offset + neural)
    return np.argsort(-fused, kind="stable")


def exact25(value: Any, topn: int = 25, fallback: str = "CCO") -> str:
    """Normalize a semicolon-separated candidate list to exactly ``topn`` items."""

    if topn < 1:
        raise ValueError("topn must be positive")
    tokens = [token for token in str(value).split(";") if token]
    if not tokens:
        tokens = [fallback]
    return ";".join((tokens + [tokens[-1]] * topn)[:topn])


def validate_submission(frame: Any, sample: Any, topn: int = 25) -> None:
    """Raise ``AssertionError`` when a submission violates the competition contract."""

    required = {"molecule_id", "smiles"}
    if set(getattr(frame, "columns", ())) != required:
        raise AssertionError(f"submission columns must be exactly {sorted(required)}")
    sample_columns = set(getattr(sample, "columns", ()))
    if "molecule_id" not in sample_columns:
        raise AssertionError("sample must contain molecule_id")
    if len(frame) != len(sample):
        raise AssertionError("row count mismatch")
    if not frame["molecule_id"].equals(sample["molecule_id"]):
        raise AssertionError("molecule_id alignment mismatch")
    if frame["molecule_id"].duplicated().any():
        raise AssertionError("duplicated molecule_id")
    if frame["smiles"].isna().any():
        raise AssertionError("null smiles")
    counts = frame["smiles"].map(lambda value: len(str(value).split(";")))
    if not (counts == topn).all():
        raise AssertionError(f"every row must contain exactly {topn} candidates")


def find_file(root: str | Path, name: str) -> Path:
    """Find a named Kaggle input artifact without embedding an absolute path."""

    root_path = Path(root)
    matches = sorted(root_path.rglob(name), key=lambda path: (len(path.parts), str(path)))
    if not matches:
        raise FileNotFoundError(f"{name!r} not found below {root_path}")
    return matches[0]
