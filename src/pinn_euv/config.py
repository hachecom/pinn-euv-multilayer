"""YAML configuration loading with a fixed random seed."""

from pathlib import Path
from typing import Any

import yaml


def load_config(path: str | Path) -> dict[str, Any]:
    """Load a YAML config file and require an integer ``seed`` key."""
    with open(path, encoding="utf-8") as fh:
        cfg = yaml.safe_load(fh)
    if not isinstance(cfg, dict) or not isinstance(cfg.get("seed"), int):
        raise ValueError(f"{path}: config must be a mapping with an integer 'seed'")
    return cfg
