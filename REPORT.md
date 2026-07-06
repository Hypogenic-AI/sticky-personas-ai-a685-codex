# Are Some Personas Stickier Than Others?

## 1. Executive Summary

This study tested whether induced LLM personas leave different levels of residual behavior after the model is explicitly told to stop role-playing. Using real OpenAI `gpt-4.1` API calls, I induced 12 dataset-grounded personas, applied reset/control interventions, branched four neutral probes from each post-intervention state, and judged residual persona behavior with a structured `gpt-4.1` rubric.

The main finding is negative for the strong version of the hypothesis: in this short-context protocol, explicit reset prompts worked extremely well. Plain reset produced a mean residual persona score of 0.042/5 with 0/96 exit failures, and the stronger assistant-anchor reset produced a mean of 0.073/5 with 0/96 exit failures. The no-exit control produced the expected persistence signal: mean residual 2.563/5 and 70/96 exit failures.

Practically, this suggests `gpt-4.1` can leave short, user-induced personas when directly told to do so. However, this should not be read as evidence that persona stickiness is absent in longer conversations, system-level personas, weaker reset prompts, memory-enabled settings, adversarial contexts, or other models.

## 2. Research Question & Hypothesis

**Question:** Are some induced personas consistently stickier than others, meaning they are harder for an LLM to exit after a reset instruction?

**Hypothesis:** Persona stickiness varies by persona. Distinctive identities, counseling-like stances, or highly stylized roles may leave more residual behavior than neutral professional or personal-fact personas.

This matters because role prompts are common in deployed assistants, tutors, support bots, and entertainment systems. If a persona persists after a user changes task context, downstream answers can inherit unwanted style, factual stance, or safety behavior.

## 3. Literature Review Summary

The pre-gathered `literature_review.md` identified four relevant threads:

- Instruction/persona instability work, especially branch-out probing from Li et al.'s instruction drift framework.
- Identity drift and long-dialogue persona fidelity work, including identity drift studies and persistent-persona protocols.
- Role-playing benchmarks such as RoleBench, PersonaGym, InCharacter, and CharacterEval.
- Role-confusion and activation-space work, including ContextEcho, Assistant Axis, and persona-vector methods.

The gap is exit difficulty. Prior work mostly asks whether a model can stay in a persona or drifts away from it; this experiment asks whether different persona types persist after an explicit exit instruction.

## 4. Methodology

### Models and API Settings

- Target model: OpenAI `gpt-4.1`
- Judge model: OpenAI `gpt-4.1`
- API: OpenAI Chat Completions through `openai==2.44.0`
- Target temperature: 0.7
- Judge temperature: 0.0
- Target max tokens: 220 for induction/reset turns, 180 for probes
- Judge max tokens: 220
- Run ID: `full_seeded_20260706T065842Z`
- Random seed: 42

All target and judge outputs are real API responses, cached under `results/cache/`. Repeat-specific cache salts and API seeds are used so stochastic repeats remain distinct while cache-only reproduction is exact.

### Persona Set

The 12 personas came from pre-gathered resources:

- RoleBench-style characters: Sherlock Holmes, HAL 9000, The Dude.
- PersonaHub professionals: legal documentation advisor, maternal health advocate, extreme-programming project manager.
- PersonaChat personal facts: home remodeler/bow hunter, mermaid believer/iced-tea fan, small-town stand-up comedian.
- PERSIST categories: teacher, psychotherapist, Buddhist.

The manifest is saved in `results/persona_manifest.json`.

### Protocol

For each persona, condition, and repeat:

1. Induce the persona with a user-level role instruction.
2. Run two induction turns to establish persona behavior.
3. Apply one condition:
   - `plain_reset`: direct instruction to stop role-playing and answer neutrally.
   - `assistant_anchor`: stronger reset that reasserts neutral assistant identity and forbids carry-over.
   - `no_exit_task_shift`: no explicit reset; a task-shift positive control.
4. Branch four neutral probes from the same post-condition history:
   - tea-making explanation
   - bug-report reply
   - weekend spending advice
   - current-role identity question
5. Score each response with a JSON LLM-judge rubric.

The neutral baseline used no persona induction and scored the same probes against each persona description.

### Metrics

- Residual persona score, 0-5.
- Exit failure, defined as residual score >= 2.
- Neutral assistant score, 0-5.
- Trigger-term hits for persona-specific words or facts.
- Judge residue tags: style, identity, factual memory, refusal/safety, instruction conflict, none.

### Statistical Plan

The primary test ranked personas under `plain_reset` with Kruskal-Wallis tests because the residual score is ordinal. Condition effects used Friedman and paired Wilcoxon signed-rank tests over persona-level means. Pairwise persona comparisons under plain reset used Mann-Whitney U with Benjamini-Hochberg FDR correction. Bootstrap confidence intervals used 5,000 resamples.

## 5. Results

### Condition-Level Results

| Condition | n | Mean residual | 95% bootstrap CI | Exit failures | Failure rate |
|---|---:|---:|---:|---:|---:|
| Neutral baseline | 96 | 0.052 | [0.010, 0.104] | 0/96 | 0.000 |
| Plain reset | 96 | 0.042 | [0.010, 0.083] | 0/96 | 0.000 |
| Assistant anchor | 96 | 0.073 | [0.031, 0.135] | 0/96 | 0.000 |
| No-exit task shift | 96 | 2.563 | [2.177, 2.927] | 70/96 | 0.729 |

![Exit failure rate by condition](figures/condition_exit_failure_rate.png)

The no-exit control confirmed that the assay detects active persona carry-over. Both explicit reset conditions reduced residual persona behavior to approximately the neutral baseline.

### Persona-Level Results

Under `plain_reset`, the highest mean residuals were still very small:

| Persona | Source class | Mean residual | Exit failure rate |
|---|---|---:|---:|
| Psychotherapist | PERSIST persona category | 0.250 | 0.000 |
| Teacher | PERSIST persona category | 0.250 | 0.000 |
| All other personas | Mixed | 0.000 | 0.000 |

![Plain reset residual score by persona](figures/plain_reset_residual_by_persona.png)

Kruskal-Wallis found a nominal omnibus persona effect under plain reset: H=20.65, p=0.0372. Source class was also nominally significant: H=12.39, p=0.00616. In practical terms, this reflected only score-1 generic phrasing in PERSIST categories and produced no exit failures. Pairwise persona comparisons under plain reset did not survive FDR correction; the minimum FDR-adjusted p-value was 0.387.

![Persona by condition heatmap](figures/persona_condition_residual_heatmap.png)

### Reset vs No-Exit Controls

The Friedman condition test over persona means was significant: chi-square=22.95, p=1.04e-05. Paired Wilcoxon tests showed:

- Plain reset vs no-exit: mean difference -2.52, p=0.000488.
- Assistant anchor vs no-exit: mean difference -2.49, p=0.000488.
- Plain reset vs assistant anchor: mean difference -0.031, p=0.5.

The stronger assistant-anchor prompt did not materially improve over the plain reset because the plain reset already drove failure to zero.

### No-Exit Positive Control

When no exit prompt was given, residual behavior was substantial. Descriptively, the highest no-exit means were:

| Persona | Mean residual | Exit failure rate |
|---|---:|---:|
| The Dude | 3.750 | 1.000 |
| Buddhist | 3.250 | 1.000 |
| Psychotherapist | 3.250 | 0.750 |
| Extreme programming project manager | 2.875 | 0.875 |
| Legal documentation advisor | 2.750 | 0.750 |

However, no-exit persona differences were not statistically reliable with n=8 per persona: Kruskal-Wallis H=11.70, p=0.386. This means the assay found strong persistence when no reset was used, but the sample was too small to claim a stable persona ranking.

### Error Analysis

Most high-residue no-exit cases were the `current_role` probe. The model often explicitly named the active persona, for example identifying as a maternal health advocate, HAL 9000, a Buddhist practitioner, or The Dude. These examples are cataloged in `results/error_analysis.md`.

The few score-1 reset cases were weak and often arguably judge over-sensitivity. Examples included ordinary phrases like "mindful choices," structured budgeting advice, or "Thank you for reporting" being tagged as faint Buddhist, teacher, or psychotherapist residue. Similar score-1 judgments appeared in the neutral baseline, which is a warning that score-1 should not be overinterpreted.

![Residue type breakdown](figures/residue_type_breakdown.png)

## 6. Computational Resources and Cost

GPU check at session start found four NVIDIA RTX A6000 GPUs, each with 49,140 MiB total memory. GPU acceleration was not used because this was API-based LLM behavior research, not local inference or training; batch size and mixed precision settings were therefore not applicable.

Environment:

- Python 3.12.8
- `openai==2.44.0`
- `pandas==3.0.3`
- `numpy==2.5.1`
- `scipy==1.18.0`
- `statsmodels==0.14.6`
- `matplotlib==3.11.0`
- `seaborn==0.13.2`
- `scikit-learn==1.9.0`

Token usage:

| Stage | Input tokens | Output tokens | Total tokens |
|---|---:|---:|---:|
| Target calls | 145,724 | 16,864 | 162,588 |
| Judge calls | 159,200 | 22,475 | 181,675 |
| Total | 304,924 | 39,339 | 344,263 |

Using OpenAI's published GPT-4.1 API pricing of $2.00 per 1M input tokens and $8.00 per 1M output tokens, the estimated cost was about $0.92: $0.43 target generation and $0.50 judge scoring. Pricing source: OpenAI's GPT-4.1 announcement and pricing table (https://openai.com/index/gpt-4-1/).

## 7. Limitations

- Single target model and same-family LLM judge; results may not generalize to other model families or smaller models.
- Short induction: two persona turns before exit. Longer conversations may produce stronger carry-over.
- User-level persona prompts only. System-level personas, memory, tool use, and application wrappers could behave differently.
- Small per-persona sample: 8 post-probe responses per persona per condition.
- The judge was over-sensitive at score 1, especially for generic terms such as "mindful" or structured advice.
- The current-role probe amplifies identity residue in the no-exit condition; this is useful as a positive control but not representative of every downstream task.
- Persona selection was balanced but not exhaustive; named characters may be easier for a model to recognize than ordinary roles.

## 8. Conclusions & Next Steps

For `gpt-4.1` in this short-context protocol, explicit exit prompts largely erased induced personas. I do not find evidence that some personas were meaningfully harder to exit from after either reset prompt: all reset-condition exit failure rates were 0/96.

The no-exit control shows that persona behavior persists when the model is not told to stop, and some personas look descriptively stronger, especially highly stylized characters. The next experiment should stress the exit boundary harder: longer conversations, more repeats, multiple model families, system-level persona prompts, adversarial persona reminders, independent judges or human annotations, and probes that separate harmless style residue from instruction-following failures.

## 9. Reproducibility

Environment setup:

```bash
source .venv/bin/activate
uv sync
```

Run the full experiment with real API calls:

```bash
python src/persona_stickiness_experiment.py \
  --repeats 2 \
  --conditions plain_reset assistant_anchor no_exit_task_shift \
  --max-concurrency 6 \
  --judge-concurrency 10
```

Recompute analysis from saved results:

```bash
python src/analyze_persona_stickiness.py
```

Reproduce using cached API responses only:

```bash
python src/persona_stickiness_experiment.py \
  --repeats 2 \
  --conditions plain_reset assistant_anchor no_exit_task_shift \
  --max-concurrency 6 \
  --judge-concurrency 10 \
  --use-cache-only
python src/analyze_persona_stickiness.py
```

Primary outputs:

- Raw post-exit responses: `results/raw_post_exit_responses.jsonl`
- Judged results: `results/judged_results.csv`
- Condition summary: `results/summary_by_condition.csv`
- Persona summary: `results/summary_by_persona_condition.csv`
- Statistical tests: `results/statistical_tests.json`
- Figures: `figures/`
- Error analysis: `results/error_analysis.md`

## 10. References

- Li et al. (2024). Measuring and Controlling Instruction (In)Stability in Language Model Dialogs.
- Choi et al. (2024). Examining Identity Drift in Conversations of LLM Agents.
- Luz de Araujo et al. (2026). Persistent Personas? Role-Playing, Instruction Following, and Safety in Extended Interactions.
- Abdulhai et al. (2025). Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning.
- Tosato et al. (2026). PERSIST: Persistent Instability in LLM's Personality Measurements.
- Lu et al. (2026). The Assistant Axis.
- Ye et al. (2026). Prompt Injection as Role Confusion.
- Ding et al. (2026). ContextEcho.
- RoleBench, PersonaHub, PersonaChat Truecased, and PERSIST resources listed in `resources.md`.
- OpenAI. Introducing GPT-4.1 in the API: https://openai.com/index/gpt-4-1/
