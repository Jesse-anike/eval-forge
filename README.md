# EVAL FORGE — LLM Response Benchmark Runner

A model-agnostic evaluation harness for comparing generated answers with references using transparent deterministic metrics.

## Features
- Evaluate exact match, substring match, and token F1.
- Aggregate pass rate and per-example outcomes from JSONL datasets.
- Keep predictions and references provider-neutral.
- Export machine-readable reports for CI or experiment tracking.

## Run
```bash
python -m unittest discover -s tests -v
python main.py evaluate samples/eval.jsonl --metric token_f1 --threshold 0.65
```
Python 3.10+, standard library only. Author: Anike-Moses Melie Jesse. MIT License.
