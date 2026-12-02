"""Validate a Kaggle notebook package before upload."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


COMPETITION = "enveda-CASMI26-molecule-id-mass-spectra"


def validate_kernel_package(package: str | Path) -> dict[str, Any]:
    root = Path(package)
    metadata_path = root / "kernel-metadata.json"
    if not metadata_path.is_file():
        raise AssertionError("kernel-metadata.json is missing")

    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    kernel_id = metadata.get("id")
    code_file = metadata.get("code_file")
    if not isinstance(kernel_id, str) or kernel_id.count("/") != 1:
        raise AssertionError("metadata.id must be owner/slug")
    if not isinstance(code_file, str) or Path(code_file).name != code_file:
        raise AssertionError("metadata.code_file must be a file name")
    if metadata.get("kernel_type") != "notebook":
        raise AssertionError("kernel_type must be notebook")
    if metadata.get("language") != "python":
        raise AssertionError("language must be python")
    if not metadata.get("is_private", False):
        raise AssertionError("candidate packages must be private")
    if COMPETITION not in metadata.get("competition_sources", []):
        raise AssertionError("competition source is missing")
    if not metadata.get("dataset_sources"):
        raise AssertionError("dataset_sources must not be empty")

    notebook_path = root / code_file
    if not notebook_path.is_file():
        raise AssertionError(f"code file is missing: {code_file}")
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    if notebook.get("nbformat", 0) < 4 or not isinstance(notebook.get("cells"), list):
        raise AssertionError("code file is not a valid notebook")

    return {
        "status": "ok",
        "id": kernel_id,
        "code_file": code_file,
        "cells": len(notebook["cells"]),
        "dataset_sources": len(metadata["dataset_sources"]),
        "private": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("package", type=Path)
    args = parser.parse_args()
    print(json.dumps(validate_kernel_package(args.package), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
