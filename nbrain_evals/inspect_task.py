"""UK AI Security Institute (Inspect AI) @task integration for NBrain MENA Eval Suite."""
from __future__ import annotations

from .scorer import load_dataset_records

try:
    from inspect_ai import Task, task
    from inspect_ai.dataset import MemoryDataset, Sample
    from inspect_ai.scorer import includes
    from inspect_ai.solver import generate

    @task
    def nbrain_mena_sovereign_eval(category: str | None = None) -> Task:
        records = load_dataset_records(category=category)
        samples = [
            Sample(id=r["id"], input=r["prompt"], target=r["target"], metadata={"category": r["category"]})
            for r in records
        ]
        return Task(dataset=MemoryDataset(samples), solver=[generate()], scorer=includes())
except ImportError:
    pass
