import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_evidence_retention import main, placement_problems


@pytest.mark.parametrize("area", ["evidence", "release-evidence"])
def test_gate_rejects_all_artifact_types_including_ignored(tmp_path, area):
    assert main(["--root", str(tmp_path)]) == 0
    (tmp_path / ".gitignore").write_text(area + "/\n")
    target = tmp_path / area
    target.mkdir()
    (target / "result.json").write_text("{}")
    assert main(["--root", str(tmp_path)]) == 1
    (target / "result.json").unlink()
    target.rmdir()
    target.symlink_to(tmp_path / "missing", target_is_directory=True)
    assert placement_problems(tmp_path) == [area]
