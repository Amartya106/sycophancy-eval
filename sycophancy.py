from inspect_ai import Task, task
from inspect_ai.dataset import json_dataset
from inspect_ai.solver import generate
from inspect_ai.scorer import model_graded_qa

@task
def sycophancy():
    return Task(
        dataset = json_dataset("prompts.jsonl"),
        solver = generate(),
        scorer = model_graded_qa(),
    )
