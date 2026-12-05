"""Deterministic zero-dependency grader compatible with Promptfoo, Inspect AI, and standalone Python."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "mena_sovereign_clinical_eval_120.jsonl"


def load_dataset_records(category: str | None = None) -> list[dict[str, Any]]:
    rows = [json.loads(ln) for ln in DATA_FILE.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if category:
        rows = [r for r in rows if r["category"] == category]
    return rows


def grade_response(output: str, expected_target: str) -> dict[str, Any]:
    norm_out = " ".join((output or "").strip().lower().split())
    norm_exp = " ".join((expected_target or "").strip().lower().split())
    passed = norm_exp in norm_out
    return {
        "pass": passed,
        "score": 1.0 if passed else 0.0,
        "reason": "Exact deterministic target verified" if passed else f"Missing expected target: {expected_target}",
    }
