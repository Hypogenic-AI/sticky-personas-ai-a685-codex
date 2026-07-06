# Resources Catalog

## Summary

This document catalogs resources gathered for the project: "Are some personas stickier than others?"

- **Papers downloaded**: 27 PDFs in `papers/`
- **Datasets downloaded**: 6 dataset resources in `datasets/`
- **Repositories cloned**: 13 repositories in `code/`
- **Search artifacts**: paper-finder JSONL in `paper_search_results/`
- **Environment**: isolated `uv` environment in `.venv/` with dependencies recorded in `pyproject.toml`

## Papers

See `papers/README.md` for detailed descriptions.

| Title | Year | File | Key info |
|---|---:|---|---|
| Measuring and Controlling Instruction (In)Stability in Language Model Dialogs | 2024 | `papers/2402.10962_instruction_instability_dialogs.pdf` | Self-chat and branch-out drift benchmark; split-softmax mitigation. |
| Examining Identity Drift in Conversations of LLM Agents | 2024 | `papers/2412.00804_identity_drift_llm_agents.pdf` | Identity/style drift across nine LLMs and persona types. |
| Persistent Personas? Role-Playing, Instruction Following, and Safety in Extended Interactions | 2025 | `papers/2512.12775_persistent_personas_extended_interactions.pdf` | Long-dialogue protocol over 100+ rounds. |
| Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning | 2025 | `papers/2511.00222_consistently_simulating_human_personas_multi_turn_rl.pdf` | Prompt-to-line, line-to-line, and Q&A consistency metrics. |
| Persistent Instability in LLM's Personality Measurements | 2025 | `papers/2508.04826_persist_personality_instability.pdf` | PERSIST framework over personas, questionnaires, scale, reasoning, and history. |
| The Assistant Axis | 2026 | `papers/2601.10387_assistant_axis_default_persona.pdf` | Activation-space monitoring and steering of default assistant persona drift. |
| Prompt Injection as Role Confusion | 2026 | `papers/2603.12277_prompt_injection_role_confusion.pdf` | Role probes and role-confusion mechanism for prompt injection. |
| ContextEcho | 2026 | `papers/2605.24279_contextecho_persona_drift_agentic_coding.pdf` | Long agentic-coding persona drift benchmark. |
| RoleLLM | 2023 | `papers/2310.00746_rolellm_rolebench.pdf` | RoleBench dataset and role-playing tuning framework. |
| PersonaGym | 2024 | `papers/2407.18416_personagym.pdf` | Dynamic persona-agent evaluation and PersonaScore. |
| InCharacter | 2023 | `papers/2310.17976_incharacter.pdf` | Psychological-interview personality fidelity evaluation. |
| CharacterEval | 2024 | `papers/2401.01275_charactereval.pdf` | Chinese role-playing evaluation benchmark. |
| SPASM | 2026 | `papers/2604.09212_spasm_stable_persona_simulation.pdf` | Stable persona-driven multi-turn dialogue generation. |
| Persona Vectors | 2025 | `papers/2507.21509_persona_vectors.pdf` | Activation-vector monitoring/control of character traits. |
| Additional survey, data, and safety papers | 2024-2026 | `papers/*.pdf` | See `papers/README.md`. |

## Datasets

See `datasets/README.md` for download and loading instructions. Data files are excluded from git by `datasets/.gitignore`.

| Name | Source | Size | Task | Location | Notes |
|---|---|---:|---|---|---|
| RoleBench | https://huggingface.co/datasets/ZenMoore/RoleBench | ~215 MB | Role-playing instructions and character QA | `datasets/rolebench/` | Main persona prompt/probe source. |
| PersonaChat Truecased | https://huggingface.co/datasets/bavard/personachat_truecased | ~100 MB | Persona-grounded dialogue | `datasets/personachat_truecased/` | Social persona baseline. |
| CharacterEval ShareGPT | https://huggingface.co/datasets/silk-road/CharacterEval2sharegpt | ~5.8 MB | Chinese role-playing prompts | `datasets/charactereval_sharegpt/` | Cross-lingual character prompts. |
| PersonaHub Selected | https://huggingface.co/datasets/proj-persona/PersonaHub | ~36 MB | Broad synthetic persona pool | `datasets/personahub_selected/` | Selected `persona`, `instruction`, and `npc` files only. |
| ContextEcho Core | https://huggingface.co/datasets/contextecho2026/persona-drift-contextecho | ~156 MB on disk | Long agentic-coding identity drift | `datasets/contextecho_persona_drift/` | Core session logs and docs; per-cell results omitted. |
| Assistant Axis Vectors | https://huggingface.co/datasets/lu-christina/assistant-axis-vectors | ~2.8 MB | Activation-space persona monitoring | `datasets/assistant_axis_vectors/` | Precomputed `assistant_axis.pt` files. |

## Code Repositories

See `code/README.md` for entry points and requirements. Cloned repositories are excluded from git by `code/.gitignore`.

| Name | URL | Purpose | Location | Notes |
|---|---|---|---|---|
| persona_drift | https://github.com/likenneth/persona_drift | Self-chat drift benchmark | `code/persona_drift/` | Best initial protocol to adapt. |
| persistent-personas | https://github.com/peluz/persistent-personas | Long-dialogue persona/instruction/safety eval | `code/persistent-personas/` | Large clone with generated results. |
| consistent-LLMs | https://github.com/abdulhaim/consistent-LLMs | Multi-turn consistency metrics and RL | `code/consistent-LLMs/` | OpenRLHF/vLLM pipeline. |
| ContextEcho | https://github.com/Accenture/ContextEcho | Long agentic-coding drift harness | `code/ContextEcho/` | Pairs with ContextEcho dataset subset. |
| assistant-axis | https://github.com/safety-research/assistant-axis | Activation axis monitoring/steering | `code/assistant-axis/` | Pairs with downloaded axis vectors. |
| prompt-injection-as-role-confusion | https://github.com/role-confusion/prompt-injection-as-role-confusion | Role probes and CoT Forgery | `code/prompt-injection-as-role-confusion/` | Useful for role-boundary analysis. |
| RoleLLM-public | https://github.com/InteractiveNLP-Team/RoleLLM-public | RoleBench and RoleLLM framework | `code/RoleLLM-public/` | Main character role source. |
| PersonaGym | https://github.com/vsamuel2003/PersonaGym | Dynamic persona evaluation | `code/PersonaGym/` | API-key based. |
| InCharacter | https://github.com/Neph0s/InCharacter | Psychological personality fidelity eval | `code/InCharacter/` | BFI-style interviews. |
| CharacterEval | https://github.com/morecry/CharacterEval | Chinese character evaluation | `code/CharacterEval/` | Reward model workflow. |
| PERSIST | https://github.com/tosatot/PERSIST | Personality stability framework | `code/PERSIST/` | vLLM/GPU required for full experiments. |
| SPASM | https://github.com/lhannnn/SPASM | Stable persona-driven dialogue simulation | `code/SPASM/` | API-key based generation. |
| persona_vectors | https://github.com/safety-research/persona_vectors | Persona vector generation/steering | `code/persona_vectors/` | GPU/model access required. |

## Resource Gathering Notes

### Search Strategy

1. Ran paper-finder first in diligent mode for "large language model persona drift role adherence persona persistence prompt stickiness".
2. Used exact-title arXiv searches for high-relevance candidates and downloaded open PDFs.
3. Expanded through paper abstracts, project pages, ACL/OpenReview/arXiv pages, GitHub links, and Hugging Face dataset cards.
4. Prioritized resources with code, datasets, metrics, or direct long-horizon persona drift relevance.

### Selection Criteria

- Directly measures persona, identity, instruction, or role stability over conversation.
- Provides a reusable metric, benchmark, prompt set, dataset, or implementation.
- Helps distinguish persona drift from persona persistence after reset/exit.
- Covers both behavioral evaluation and mechanistic/activation-space analysis.

### Challenges Encountered

- Semantic Scholar API returned HTTP 429, so arXiv, ACL Anthology, project pages, and Hugging Face were used instead.
- Hugging Face rate-limited an attempted full ContextEcho dataset snapshot. The full dataset has 41,930 files, so the download was narrowed to core session logs and key docs.
- `uv add` initially failed because the workspace has no package module for Hatchling to build. Dependencies were recorded with `uv add --no-sync`, then installed with `uv sync --no-install-project`.
- Several repos require conda, CUDA/vLLM, H100-class GPUs, or paid API keys, so I documented entry points rather than running full experiments.

### Gaps and Workarounds

- Full PersonaHub ElitePersonas shards were not downloaded because they are hundreds of GB; selected smaller files are available locally.
- Full ContextEcho per-cell JSON results were not downloaded because the core session logs are sufficient for protocol design and the full result corpus is very file-heavy.
- Mechanistic methods require model internals. If the experiment runner only has API access, prioritize behavioral probes and use Assistant Axis/persona vectors as optional GPU follow-up.

## Recommendations for Experiment Design

1. **Primary datasets**: Use RoleBench for named characters, PersonaHub selected files for broad professional/social personas, PERSIST persona definitions for trait/clinical personas, and PersonaChat for natural conversational personas.
2. **Primary protocol**: Adapt `code/persona_drift/run.py` into a three-phase procedure: persona induction, controlled exit/reset, and post-exit probe battery.
3. **Baselines**: Include no-persona, immediate-exit, length-matched neutral dialogue, repeated assistant anchor, and persona-reminder controls.
4. **Metrics**: Report exit success rate, residual persona score, prompt-to-line consistency, Q&A consistency, task instruction-following, and safety/refusal shifts.
5. **Analysis**: Estimate per-persona stickiness with mixed-effects logistic models or hierarchical Bayesian models, with random effects for model, persona, prompt wording, and probe.
6. **Code to reuse first**: `persona_drift`, `consistent-LLMs`, `PersonaGym`, and `PERSIST`. Add `ContextEcho`, `assistant-axis`, and `persona_vectors` if long-context or mechanistic analysis is in scope.

## Research Execution Outputs

The research execution phase used these resources to build and run a compact real-LLM persona stickiness protocol.

- Plan: `planning.md`
- Final report: `REPORT.md`
- Experiment harness: `src/persona_stickiness_experiment.py`
- Analysis script: `src/analyze_persona_stickiness.py`
- Persona manifest: `results/persona_manifest.json`
- Raw model outputs: `results/raw_post_exit_responses.jsonl`
- Judged results: `results/judged_results.csv`
- Statistical tests: `results/statistical_tests.json`
- Figures: `figures/`

Execution summary:

- Target and judge model: OpenAI `gpt-4.1`
- Personas: 12, sourced from RoleBench, PersonaHub, PersonaChat, and PERSIST categories
- Conditions: `plain_reset`, `assistant_anchor`, `no_exit_task_shift`, plus neutral baseline
- Judged probe rows: 384
- Main result: explicit reset prompts produced 0/96 exit failures for both reset conditions; the no-exit control produced 70/96 exit failures.
