"""Smoke test that the tmp_personaljarvis_home fixture works."""

from __future__ import annotations

from pathlib import Path

from personaljarvis.core import config as config_mod


def test_fixture_redirects_default_config_dir(tmp_personaljarvis_home: Path) -> None:
    assert config_mod.DEFAULT_CONFIG_DIR == tmp_personaljarvis_home
    assert tmp_personaljarvis_home.exists()
    assert (tmp_personaljarvis_home / ".state").exists()
    assert (tmp_personaljarvis_home / ".state" / "models").exists()


def test_fixture_redirects_config_path(tmp_personaljarvis_home: Path) -> None:
    assert config_mod.DEFAULT_CONFIG_PATH == tmp_personaljarvis_home / "config.toml"
