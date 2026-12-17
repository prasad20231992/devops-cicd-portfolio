"""Prompt registry: prompts live in git as YAML, selected by version.

Rolling back = changing PROMPT_VERSION (an env var or config), no code deploy.
"""
import os
import pathlib

import yaml

PROMPT_DIR = pathlib.Path(__file__).parent / "prompts"


def load_prompt(name: str = "triage", version: str | None = None) -> dict:
    version = version or os.environ.get("PROMPT_VERSION", "v2")
    path = PROMPT_DIR / f"{name}_{version}.yaml"
    if not path.exists():
        raise FileNotFoundError(f"no prompt {name} {version}")
    data = yaml.safe_load(path.read_text())
    for key in ("version", "model", "system"):
        if key not in data:
            raise ValueError(f"{path.name} is missing '{key}'")
    return data


def list_versions(name: str = "triage") -> list[str]:
    return sorted(p.stem.split("_", 1)[1] for p in PROMPT_DIR.glob(f"{name}_v*.yaml"))
