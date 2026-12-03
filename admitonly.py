"""A memory is kept only after two runs cite the same evidence."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['memorycourt']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import memorycourt

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, evidences):
    court = {}
    status = "candidate"
    for index, evidence in enumerate(evidences):
        status = memorycourt.cite(court, "lease", f"run-{index}", evidence)
    if status != "admitted":
        return _refuse(status)
    return _keep(directory, status)
