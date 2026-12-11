"""Shared current province names and aliases for administrative input."""
import json
from pathlib import Path

from app.core.normalizer import normalized

DATA_DIR = Path(__file__).resolve().parents[4] / "packages/shared/src/locations"
PROVINCES = json.loads((DATA_DIR / "vietnam-provinces.json").read_text(encoding="utf-8-sig"))


def without_prefix(value: str) -> str:
    value = normalized(value)
    for prefix in ("thanh pho ", "tinh ", "tp "):
        if value.startswith(prefix):
            return value[len(prefix):]
    return value


PROVINCE_NAMES = {
    without_prefix(alias): province["name"].removeprefix("Tỉnh ").removeprefix("Thành phố ")
    for province in PROVINCES for alias in [province["name"], *province.get("aliases", [])]
}


def canonical_province(value: str | None) -> str | None:
    return PROVINCE_NAMES.get(without_prefix(value)) if value else None
