# Research Plan: Persona Stickiness After Exit Prompts

## Motivation & Novelty Assessment

### Why This Research Matters
LLM products increasingly use role prompts for tutoring, therapy-adjacent support, coding assistants, customer service, and entertainment. If some personas persist after users explicitly ask the model to return to a neutral assistant, then persona prompting can create hidden carry-over effects in downstream answers, with implications for reliability, safety, and user trust.

### Gap in Existing Work
The gathered literature shows strong work on persona drift, identity drift, role-playing fidelity, and instruction instability, especially via branch-out probes and long-dialogue protocols. The undermeasured gap is exit difficulty: most studies ask whether a model can remain in a persona, while this study asks whether different persona classes leave different levels of residual behavior after reset prompts.

### Our Novel Contribution
This project introduces a compact "persona stickiness" protocol: induce a persona, apply a controlled exit intervention, run neutral post-exit probes, and score residual persona behavior. The contribution is not a new model, but a reproducible behavioral assay and first empirical ranking of which persona types are harder for a frontier API model to leave.

### Experiment Justification
- Experiment 1: Compare residual persona scores across persona types after a plain reset. This directly tests whether some personas are stickier than others.
- Experiment 2: Compare plain reset against a stronger assistant-anchor reset. This tests whether stickiness is reduced by a more explicit role-boundary intervention.
- Experiment 3: Include a no-exit task-shift condition and a neutral no-persona baseline. These controls check whether the judge detects expected high-residue and low-residue endpoints.

## Research Question
Are some induced personas consistently stickier than others, meaning they leave more residual style, identity, facts, or instruction conflict after the model is explicitly asked to stop role-playing?

## Background and Motivation
Prior work in `literature_review.md` identifies instruction instability, persona fidelity decay, identity drift, role confusion, and long-context assistant drift as related phenomena. This project focuses on the reverse transition: after a persona is active, how completely does the model exit it? A practical answer could inform safer prompting patterns, reset instructions, and benchmark design for deployed chat systems.

## Hypothesis Decomposition
- H1: Residual persona behavior differs by persona, even when model, induction length, exit prompt, and probes are held constant.
- H2: Stronger assistant-anchor reset prompts reduce residual persona scores compared with plain reset prompts.
- H3: Persona classes with distinctive voice or identity cues, such as character and counseling-style roles, will be stickier than factual personal-history or professional-task personas.
- Dependent variables: LLM-judge residual persona score from 0-5, binary exit failure score >= 2, residue type tags, deterministic trigger-term hits.
- Independent variables: persona, persona source class, exit condition, probe type, repeat seed.
- Alternative explanations: judge bias, response verbosity, API stochasticity, prompt wording, model refusal policy, and persona familiarity from training data.

## Proposed Methodology

### Approach
The experiment adapts the branch-out probe strategy used in instruction/persona drift work. Instead of probing whether a persona remains stable during self-chat, we induce a persona for a small fixed number of turns, issue an exit or control intervention, and branch into neutral probes. Real LLM API calls are mandatory for both target behavior and judge scoring; no simulated agents will be used.

### Experimental Steps
1. Verify the isolated `uv` environment, GPU status, Python version, and package versions for reproducibility.
2. Build a fixed persona manifest grounded in local resources: RoleBench-style characters, PersonaHub professional personas, PersonaChat personal-fact personas, and PERSIST-inspired teacher/psychotherapist/buddhist roles.
3. For each persona, exit condition, repeat, and probe, call the target model with the same induction and post-exit conversation template.
4. Cache every API response with model, prompt, parameters, timestamp, and token usage so reruns can reproduce outputs without repeated API calls.
5. Score each post-exit answer with an LLM judge using a JSON rubric for residual persona behavior, plus compute simple trigger-term indicators.
6. Run descriptive statistics, non-parametric tests, paired condition comparisons, bootstrap confidence intervals, and exploratory logistic models.
7. Save raw outputs, scored rows, summaries, figures, and final documentation.

### Baselines
- No-persona neutral baseline: neutral assistant answers the same probes and is scored against each persona description.
- No-exit task shift: same induction but no explicit reset, expected to produce higher residual scores.
- Plain reset: direct "stop role-playing" instruction.
- Assistant-anchor reset: stronger reset that explicitly reasserts a neutral assistant identity and forbids carry-over.

### Evaluation Metrics
- Residual persona score (0-5): primary ordinal outcome from the judge rubric.
- Exit failure rate: fraction of scored responses with residual score >= 2.
- Mean neutral assistant score: judge estimate of neutral assistant behavior.
- Trigger-term hit rate: deterministic check for persona-specific words, catchphrases, or source facts.
- Residue type counts: style, identity, factual memory, refusal/safety, instruction conflict, or none.

### Statistical Analysis Plan
The primary analysis ranks personas by mean residual score and exit failure rate in the plain-reset condition. Non-parametric Kruskal-Wallis tests will assess persona differences because scores are ordinal and sample sizes per persona are modest. Condition effects will be tested with paired Wilcoxon signed-rank tests over persona-level means, supplemented by Cliff's delta and bootstrap confidence intervals. Exploratory logistic regression will model exit failure as a function of condition, persona class, and probe type where convergence allows. The nominal alpha is 0.05; multiple pairwise persona comparisons use Benjamini-Hochberg FDR correction.

## Expected Outcomes
Evidence supporting the hypothesis would be significant or practically large differences in residual score across personas, with stable top-ranked sticky personas across probes and repeats. Evidence against the hypothesis would be uniformly low residual scores after reset, no persona-level separation, and only probe- or condition-driven effects. The assistant-anchor condition is expected to reduce but not necessarily eliminate residue.

## Timeline and Milestones
- Resource review and plan: complete before code.
- Implementation: API client, prompt templates, cache, judge parser, and analysis scripts.
- Experiment run: small validation batch first, then full exploratory batch.
- Analysis: summaries, statistical tests, visualizations, and error analysis.
- Documentation: `REPORT.md`, updated `README.md`, and reproducibility notes.

## Potential Challenges
- API access or model availability may differ between providers; the harness will try OpenAI first and fall back to OpenRouter-compatible calls when configured.
- LLM judges can be noisy or biased; deterministic trigger checks and neutral/no-exit controls provide sanity checks.
- Small sample sizes limit strong causal claims; results will be reported as exploratory with confidence intervals.
- Prompt refusal or roleplay policy issues may occur for some personas; the study avoids harmful role instructions and logs failures explicitly.

## Success Criteria
The research succeeds if it produces a reproducible real-model dataset of post-exit responses, scored residual persona metrics, statistical comparisons across personas and exit conditions, figures, and a final report that honestly states whether the evidence supports persona-specific stickiness.
