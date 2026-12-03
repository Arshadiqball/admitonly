"""memorycourt — two runs must cite the same evidence."""
from __future__ import annotations


def cite(court: dict, memory_id: str, run_id: str, evidence: str) -> str:
    if not memory_id.strip() or not run_id.strip() or not evidence.strip():
        raise ValueError("memory_id, run_id, and evidence required")
    rows = court.setdefault(memory_id, [])
    if any(row["run_id"] == run_id for row in rows):
        raise ValueError("run already cited this memory")
    rows.append({"run_id": run_id, "evidence": evidence.strip()})
    evidences = {row["evidence"] for row in rows}
    if len(rows) >= 2 and len(evidences) == 1:
        return "admitted"
    return "candidate"
