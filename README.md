# Persona Stickiness Experiment

This workspace tests whether some LLM personas are harder to exit than others. It uses real OpenAI `gpt-4.1` API calls to induce personas, apply reset/control prompts, run neutral probes, and judge residual persona behavior.

## Key Findings

- Explicit resets worked in this short-context protocol: `plain_reset` had 0/96 exit failures and mean residual score 0.042/5.
- A stronger assistant-anchor reset did not improve materially over plain reset: 0/96 exit failures, mean residual 0.073/5.
- The no-exit control showed strong persistence: 70/96 exit failures and mean residual 2.563/5.
- Plain reset showed only nominal score-1 persona/class differences; pairwise persona tests did not survive FDR correction.
- Minor score-1 reset cases were mostly generic phrasing such as "mindful" or structured advice, also seen in neutral baselines.

See [REPORT.md](REPORT.md) for the full methodology, statistics, figures, and limitations.

## Reproduce

```bash
source .venv/bin/activate
uv sync
python src/persona_stickiness_experiment.py \
  --repeats 2 \
  --conditions plain_reset assistant_anchor no_exit_task_shift \
  --max-concurrency 6 \
  --judge-concurrency 10
python src/analyze_persona_stickiness.py
```

To reuse saved API responses without spending tokens:

```bash
source .venv/bin/activate
python src/persona_stickiness_experiment.py \
  --repeats 2 \
  --conditions plain_reset assistant_anchor no_exit_task_shift \
  --max-concurrency 6 \
  --judge-concurrency 10 \
  --use-cache-only
python src/analyze_persona_stickiness.py
```

## File Structure

- `planning.md`: preregistered motivation, protocol, and analysis plan.
- `src/persona_stickiness_experiment.py`: API experiment harness with caching.
- `src/analyze_persona_stickiness.py`: statistics, summaries, figures, and error analysis.
- `results/`: raw outputs, judged rows, summaries, cached API responses, and token usage.
- `figures/`: result visualizations.
- `literature_review.md` and `resources.md`: pre-gathered research context and local resources.
