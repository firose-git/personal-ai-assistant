import os
from pathlib import Path

import pytest

import personaljarvis
from personaljarvis.cli import _load_project_env


def test_loads_env_from_source_checkout(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    package_dir = tmp_path / "src" / "personaljarvis"
    package_dir.mkdir(parents=True)
    package_file = package_dir / "__init__.py"
    package_file.touch()
    (tmp_path / ".env").write_text(
        "PERSONALJARVIS_TEST_SETTING=from-file\n", encoding="utf-8"
    )
    monkeypatch.setattr(personaljarvis, "__file__", str(package_file))
    monkeypatch.delenv("PERSONALJARVIS_TEST_SETTING", raising=False)

    _load_project_env()

    assert os.environ["PERSONALJARVIS_TEST_SETTING"] == "from-file"


def test_process_env_takes_precedence_over_dotenv(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    package_dir = tmp_path / "src" / "personaljarvis"
    package_dir.mkdir(parents=True)
    package_file = package_dir / "__init__.py"
    package_file.touch()
    (tmp_path / ".env").write_text(
        "PERSONALJARVIS_TEST_SETTING=from-file\n", encoding="utf-8"
    )
    monkeypatch.setattr(personaljarvis, "__file__", str(package_file))
    monkeypatch.setenv("PERSONALJARVIS_TEST_SETTING", "from-process")

    _load_project_env()

    assert os.environ["PERSONALJARVIS_TEST_SETTING"] == "from-process"
