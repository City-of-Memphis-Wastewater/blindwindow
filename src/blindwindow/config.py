# src/blindwindow/config.py
from __future__ import annotations


def get_config_mngr():
    from dworshak_config import DworshakConfig

    from .context import APP_DIR

    return DworshakConfig(path=APP_DIR / "config.json")
