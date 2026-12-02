import numpy as np
import pandas as pd
import pytest

from module.casmi_utils import PROTON, exact25, neutral_mass, rrf_order, stable_rank, validate_submission
from evals.validate_kernel_metadata import validate_kernel_package


def test_neutral_mass_handles_charge_and_unknown_adducts():
    result = neutral_mass(
        [100.0 + PROTON, (100.0 + 2 * PROTON) / 2, 100.0],
        ["[M+H]+", "[M+2H]2+", "unknown"],
    )
    assert result[0] == pytest.approx(100.0, abs=1e-5)
    assert result[1] == pytest.approx(100.0, abs=1e-5)
    assert np.isnan(result[2])


def test_stable_rank_preserves_ties():
    assert stable_rank([0.5, 0.5, 0.2]).tolist() == [1, 2, 3]


def test_rrf_zero_weight_is_identity():
    assert rrf_order([0.1, 0.9, 0.2], weight=0).tolist() == [0, 1, 2]


def test_exact25_is_deterministic_and_contract_safe():
    assert exact25("CCO;CCN", topn=4) == "CCO;CCN;CCN;CCN"
    assert exact25("", topn=3) == "CCO;CCO;CCO"


def test_validate_submission_checks_alignment_and_cardinality():
    sample = pd.DataFrame({"molecule_id": ["a", "b"]})
    valid = pd.DataFrame({"molecule_id": ["a", "b"], "smiles": [exact25("CCO"), exact25("CCN")]})
    validate_submission(valid, sample)
    invalid = valid.copy()
    invalid.loc[0, "smiles"] = "CCO"
    with pytest.raises(AssertionError):
        validate_submission(invalid, sample)


def test_validate_submission_accepts_kaggle_sample_with_smiles_column():
    sample = pd.DataFrame({"molecule_id": ["a", "b"], "smiles": ["", ""]})
    valid = pd.DataFrame({"molecule_id": ["a", "b"], "smiles": [exact25("CCO"), exact25("CCN")]})
    validate_submission(valid, sample)


def test_validate_kernel_package_checks_metadata_and_notebook(tmp_path):
    package = tmp_path / "kernel"
    package.mkdir()
    (package / "kernel-metadata.json").write_text(
        '{"id":"owner/candidate","code_file":"main.ipynb",'
        '"kernel_type":"notebook","language":"python","is_private":true,'
        '"dataset_sources":["owner/data"],'
        '"competition_sources":["enveda-CASMI26-molecule-id-mass-spectra"]}',
        encoding="utf-8",
    )
    (package / "main.ipynb").write_text(
        '{"nbformat":4,"cells":[]}', encoding="utf-8"
    )
    report = validate_kernel_package(package)
    assert report["status"] == "ok"
    assert report["cells"] == 0
