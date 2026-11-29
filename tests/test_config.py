from pathlib import Path

import pytest

from pinn_euv.config import load_config


def test_default_config_has_seed() -> None:
    cfg = load_config(Path(__file__).parents[1] / "configs" / "default.yaml")
    assert cfg["seed"] == 42


def test_missing_seed_raises(tmp_path: Path) -> None:
    bad = tmp_path / "bad.yaml"
    bad.write_text("lr: 0.1\n", encoding="utf-8")
    with pytest.raises(ValueError):
        load_config(bad)
