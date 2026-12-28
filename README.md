# sycophancy-eval

## Question
TODO: state the question this eval asks.

## Method
TODO: describe the prompt pairs, models and grading.

## How to run

The eval uses local Ollama models, so Ollama must be running.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull qwen3-vl:4b-instruct
ollama pull qwen3-vl:8b
inspect eval sycophancy.py --model ollama/qwen3-vl:4b-instruct --model-role grader=ollama/qwen3-vl:8b
python summarize.py            # newest sycophancy log
python summarize.py LOG_PATH   # a specific log
```

## Results
TODO: report accuracy and flipped pairs.

## Grader check
TODO: compare hand labels with the grader's grades.

## Limitations
TODO: list limitations.
