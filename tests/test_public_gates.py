"""Regression cases for the retained public hygiene gates."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import check_action_pins
import check_dependency_notices
import check_evidence_redaction


def test_action_pin_gate_rejects_mutable_action(monkeypatch, tmp_path: Path, capsys) -> None:
    workflow = tmp_path / ".github/workflows/ci.yml"
    workflow.parent.mkdir(parents=True)
    workflow.write_text(
        "jobs:\n  test:\n    steps:\n      - uses: actions/checkout@v4\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(check_action_pins, "ROOT", tmp_path)
    monkeypatch.setattr(check_action_pins, "WORKFLOWS", workflow.parent)
    assert check_action_pins.main() == 1
    assert "unpinned action" in capsys.readouterr().err


def test_dependency_notice_gate_rejects_missing_notice(monkeypatch, tmp_path: Path, capsys) -> None:
    requirements = tmp_path / "public-test-requirements.txt"
    requirements.write_text("pytest==9.0.2\n", encoding="utf-8")
    notices = tmp_path / "THIRD-PARTY-NOTICES.md"
    notices.write_text("# Third-party notices\n", encoding="utf-8")
    monkeypatch.setattr(check_dependency_notices, "ROOT", tmp_path)
    monkeypatch.setattr(check_dependency_notices, "NOTICES", notices)
    monkeypatch.setattr(check_dependency_notices, "PYPROJECT", tmp_path / "absent.toml")
    assert check_dependency_notices.main() == 1
    assert "missing from THIRD-PARTY-NOTICES.md: pytest" in capsys.readouterr().err


def test_evidence_redaction_gate_blocks_home_paths(monkeypatch, tmp_path: Path, capsys) -> None:
    docs = tmp_path / "docs"
    docs.mkdir()
    prefix = "/" + "Users/"
    (docs / "evidence.md").write_text(f"path: {prefix}example/private\n", encoding="utf-8")
    monkeypatch.setattr(check_evidence_redaction, "ROOT", tmp_path)
    monkeypatch.setattr(check_evidence_redaction, "EVIDENCE_DIRS", ("docs",))
    assert check_evidence_redaction.main() == 1
    assert "absolute home paths: 1" in capsys.readouterr().out
