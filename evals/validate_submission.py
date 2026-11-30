"""Validate a generated submission against Kaggle's sample contract."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

# Keep the documented direct script invocation working from the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from module.casmi_utils import validate_submission


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("submission", type=Path)
    parser.add_argument("sample", type=Path)
    parser.add_argument("--topn", type=int, default=25)
    args = parser.parse_args()

    submission = pd.read_csv(args.submission, dtype=str, keep_default_na=False)
    sample = pd.read_csv(args.sample, dtype=str, keep_default_na=False)
    validate_submission(submission, sample, topn=args.topn)
    report = {
        "submission": str(args.submission),
        "sample": str(args.sample),
        "rows": int(len(submission)),
        "topn": args.topn,
        "status": "ok",
    }
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
