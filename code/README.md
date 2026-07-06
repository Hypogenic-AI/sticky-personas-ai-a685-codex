# Cloned Repositories

Total repositories cloned: 13. Repositories are local resources for experimentation and are ignored by `code/.gitignore` to avoid committing third-party code and large result artifacts.

| Repository | URL | Commit | Purpose | Local path | Notes |
|---|---|---:|---|---|---|
| persona_drift | https://github.com/likenneth/persona_drift | `e5b57b0` | Original instruction/persona drift self-chat benchmark and plotting code. | `code/persona_drift/` | Uses conda env; `run.py` can generate self-chats and probes. |
| persistent-personas | https://github.com/peluz/persistent-personas | `31bb90bf` | Long-dialogue persona fidelity, instruction-following, and safety protocol. | `code/persistent-personas/` | Large clone (~4.4 GB) because it ships generated results. Requires miniforge/vLLM for reproduction. |
| consistent-LLMs | https://github.com/abdulhaim/consistent-LLMs | `beee60f` | Multi-turn RL framework and consistency metrics for persona simulation. | `code/consistent-LLMs/` | Uses OpenRLHF/vLLM; notebooks cover chit-chat, teaching, and therapy settings. |
| ContextEcho | https://github.com/Accenture/ContextEcho | `76fb056` | 25-probe long agentic-coding persona drift benchmark and harness. | `code/ContextEcho/` | Python 3.10+; core HF dataset subset is in `datasets/contextecho_persona_drift/`. |
| assistant-axis | https://github.com/safety-research/assistant-axis | `a989619` | Activation-space assistant-persona monitoring, steering, and capping. | `code/assistant-axis/` | Uses `uv sync`; precomputed vectors downloaded to `datasets/assistant_axis_vectors/`. |
| prompt-injection-as-role-confusion | https://github.com/role-confusion/prompt-injection-as-role-confusion | `ec333c4` | Role probes and CoT Forgery experiments for role-confusion/prompt-injection analysis. | `code/prompt-injection-as-role-confusion/` | Full experiments need CUDA, Python 3.12+, optional R, and provider API keys; demos are the lightest entry point. |
| RoleLLM-public | https://github.com/InteractiveNLP-Team/RoleLLM-public | `131a157` | RoleLLM/RoleBench framework for role-playing data construction and evaluation. | `code/RoleLLM-public/` | RoleBench data downloaded to `datasets/rolebench/`. |
| PersonaGym | https://github.com/vsamuel2003/PersonaGym | `536f705` | Dynamic arbitrary-persona evaluation and PersonaScore benchmark runner. | `code/PersonaGym/` | Requires OpenAI/Anthropic/Together API keys for full evaluation. |
| InCharacter | https://github.com/Neph0s/InCharacter | `f554202` | Psychological-interview evaluation of personality fidelity in role-playing agents. | `code/InCharacter/` | Uses BFI/personality questionnaire scripts; requires API keys for original setup. |
| CharacterEval | https://github.com/morecry/CharacterEval | `c3d44a6` | Chinese role-playing evaluation benchmark and CharacterRM workflow. | `code/CharacterEval/` | Full reward-model evaluation requires model checkpoint and GPU. |
| PERSIST | https://github.com/tosatot/PERSIST | `cee3b5f` | Personality stability framework over questionnaires, personas, scale, reasoning, and history. | `code/PERSIST/` | Python 3.11+, vLLM/GPU for model evaluations; includes random baseline mode. |
| SPASM | https://github.com/lhannnn/SPASM | `9ceb0ca` | Stable persona-driven multi-turn dialogue generation framework. | `code/SPASM/` | API-key based runner with GPT/DeepSeek/Qwen clients; useful for synthetic long-horizon dialogues. |
| persona_vectors | https://github.com/safety-research/persona_vectors | `b8e0f04` | Persona vector extraction, projection, steering, and training-time mitigation. | `code/persona_vectors/` | Largest non-result clone (~117 MB); needs GPU and model/API access for full pipeline. |

## Recommended Reuse

- **Primary drift protocol**: start from `code/persona_drift/run.py` and adapt branch-out probes to compare persona exit prompts across persona classes.
- **Long-context protocol**: adapt `code/persistent-personas/` and `code/ContextEcho/` for long-session conditioning and snapshot-then-probe evaluation.
- **Persona pools**: use RoleBench, PersonaHub selected files, PERSIST personas, and PersonaGym personas to sample diverse persona prompts.
- **Metrics**: combine Li et al.'s instruction-stability score, Abdulhai et al.'s prompt-to-line/line-to-line/Q&A consistency, PersonaGym's PersonaScore-style judges, and simple exit-success probes.
- **Mechanistic follow-up**: if GPU access is available, use `assistant-axis`, `persona_vectors`, or role-confusion probes to test whether sticky personas correspond to activation-space directions or role-confusion states.

## Validation Notes

I did not install every cloned repository's dependency stack because several require conda, CUDA/vLLM, H100-class hardware, or paid provider API keys. I inspected READMEs and entry points, downloaded companion datasets where feasible, and documented blockers above.
