# Literature Review: Are Some Personas Stickier Than Others?

## Review Scope

### Research Question

Large language models can be induced into personas through system or user prompts, but their behavior can drift over time or persist after conditions change. The central question is whether persona "stickiness" differs by persona type: are some personas consistently harder to exit from than others?

### Inclusion Criteria

- Papers on persona drift, identity drift, role-playing consistency, or long-dialogue instruction stability.
- Papers with reusable benchmarks, datasets, metrics, or code for persona evaluation.
- Safety/control papers where role boundaries, instruction hierarchy, or persona prompts affect model behavior.
- Recent work from 2023-2026 plus foundational persona-dialogue datasets.

### Exclusion Criteria

- General prompt engineering papers without persona persistence or role adherence measurement.
- Persona-generation work without evaluation relevance.
- Non-primary sources except for locating official code/dataset links.

### Search Log

| Date | Source | Query / route | Result |
|---|---|---|---|
| 2026-07-06 | paper-finder | "large language model persona drift role adherence persona persistence prompt stickiness" | 205 candidates: 23 high, 67 medium, 115 low relevance. |
| 2026-07-06 | arXiv | Exact title and keyword expansion around persona drift, identity drift, role-playing, jailbreak personas | Downloaded 27 PDFs. |
| 2026-07-06 | Hugging Face | RoleBench, PersonaChat, PersonaHub, CharacterEval, ContextEcho, Assistant Axis | Downloaded 6 usable dataset resources. |
| 2026-07-06 | GitHub / project pages | Official repos for drift, role-play, persona vectors, role confusion, ContextEcho, Assistant Axis | Cloned 13 code repositories. |

## Research Area Overview

The literature splits into four overlapping threads. First, prompt/persona stability work shows that LLM behavior changes over conversation history, even when a system prompt remains in context. Second, role-playing benchmarks measure whether an assigned character is expressed faithfully in content, style, or personality. Third, long-context and agentic benchmarks show that drift can emerge in realistic multi-turn use, not just toy chat. Fourth, safety and interpretability work suggests that "role" and "persona" are not hard boundaries: models infer them from latent activation structure and surface style as well as explicit tags.

For this project, the key gap is that most papers ask "does the model drift from a persona?" or "can it stay in character?", while fewer directly compare persona classes by exit difficulty. That makes "stickiness" a natural experimental extension: induce a persona, apply controlled exit/reset interventions, then measure residual persona behavior over subsequent probes.

## Key Papers

### Measuring and Controlling Instruction (In)Stability in Language Model Dialogs

- **Authors**: Kenneth Li et al.
- **Year / source**: 2024, COLM/arXiv `2402.10962`
- **Contribution**: Quantitative self-chat benchmark for instruction drift using branch-out probes.
- **Methodology**: Two instructed chatbots converse; at each turn, the tested model is probed to estimate whether it still follows its original instruction or is pulled toward the partner instruction.
- **Results**: Reports significant drift within eight rounds for models including LLaMA2-chat-70B and GPT-3.5; proposes split-softmax to improve instruction stability with less capability loss than baselines.
- **Relevance**: Best starting template for stickiness: replace generic instructions with persona prompts and add exit/reset probes after induction.

### Examining Identity Drift in Conversations of LLM Agents

- **Authors**: Junhyuk Choi et al.
- **Year / source**: 2024, arXiv `2412.00804`
- **Contribution**: Studies identity/style consistency across nine LLMs, model sizes, and persona conditions.
- **Methodology**: Multi-turn personal-theme conversations plus qualitative topic/style analysis and quantitative questionnaire-style analysis.
- **Results**: Finds larger models can show greater identity drift; model family matters, but size and provided persona effects are not straightforward; assigning a persona does not necessarily stabilize identity.
- **Relevance**: Supports testing persona stickiness as a model x persona interaction rather than assuming larger models are more stable.

### Persistent Personas? Role-Playing, Instruction Following, and Safety in Extended Interactions

- **Authors**: Pedro Henrique Luz de Araujo et al.
- **Year / source**: 2026 EACL/arXiv `2512.12775`
- **Contribution**: Long-dialogue protocol combining generated persona dialogues with evaluation datasets.
- **Methodology**: Builds persona-directed and goal-oriented dialogues over 100+ rounds, truncates at multiple points, and evaluates persona fidelity, instruction following, and safety.
- **Results**: Persona fidelity degrades over long dialogues, especially in goal-oriented settings; persona fidelity can trade off with instruction following.
- **Relevance**: Directly motivates exit difficulty measurement under realistic task pressure, not only interview-style role-play.

### Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning

- **Authors**: Marwa Abdulhai et al.
- **Year / source**: 2025, NeurIPS/arXiv `2511.00222`
- **Contribution**: Defines three automatic consistency metrics and uses them as reward signals for multi-turn RL.
- **Metrics**: Prompt-to-line consistency, line-to-line consistency, and Q&A consistency.
- **Results**: Reports over 55% inconsistency reduction after multi-turn RL in patient, student, and social chat roles.
- **Relevance**: Provides concrete metrics for residual persona behavior after an exit prompt.

### PERSIST: Persistent Instability in LLM's Personality Measurements

- **Authors**: Tommaso Tosato et al.
- **Year / source**: 2026 AAAI/arXiv `2508.04826`
- **Contribution**: Large framework for personality stability across questionnaires, scale, reasoning, personas, prompt order, and conversation history.
- **Methodology**: BFI-44, SD3, LLM-adapted questionnaires, 25 open-source models, and repeated perturbations.
- **Results**: Finds question reordering, reasoning, and conversation history can increase variability; detailed personas have mixed stabilizing effects, and misaligned personas can increase variability.
- **Relevance**: Supplies persona categories and psychometric probes for testing which traits persist or resist exit.

### The Assistant Axis

- **Authors**: Christina Lu et al.
- **Year / source**: 2026, arXiv `2601.10387`
- **Contribution**: Activation-space account of the default assistant persona.
- **Methodology**: Extracts role vectors from many character archetypes, identifies a leading assistant-like direction, and studies drift trajectories over conversations.
- **Results**: Deviations along the Assistant Axis predict persona drift; activation capping can stabilize behavior in some harmful or adversarial persona scenarios.
- **Relevance**: Suggests one mechanistic hypothesis: sticky personas may correspond to attractor directions away from, or near, the default assistant axis.

### Prompt Injection as Role Confusion

- **Authors**: Charles Ye, Jasmine Cui, Dylan Hadfield-Menell
- **Year / source**: 2026 ICML/arXiv `2603.12277`
- **Contribution**: Shows prompt injection can be understood as role confusion: models infer role authority from style and latent representation, not only role tags.
- **Methodology**: Trains role probes and introduces CoT Forgery attacks in chat and agent settings.
- **Results**: Role-confusion measures predict attack success before generation; CoT Forgery succeeds at roughly 60% in reported settings with near-zero baselines.
- **Relevance**: Important for "exit" prompts: a model may persist in a persona because surface style and recent context still feel like that role, even after an explicit reset.

### ContextEcho

- **Authors**: Xianzhong Ding et al.
- **Year / source**: 2026, arXiv `2605.24279`
- **Contribution**: Long agentic-coding persona drift benchmark with a 25-probe identity suite.
- **Methodology**: Snapshots real coding-agent sessions, forks state, and probes model identity at long-context positions.
- **Results**: README reports drift across 24 frontier models and shows a short anchor turn can restore the trained assistant register, while compaction does not reliably reset drift.
- **Relevance**: Provides a strong template for measuring whether an exit intervention actually resets persona state.

### Role-Playing Evaluation and Dataset Papers

- **RoleLLM / RoleBench** (`2310.00746`): 100 roles and RoleBench, a large character-level role-playing benchmark. Useful persona source and role-specific probes.
- **PersonaGym** (`2407.18416`): Dynamic evaluation over arbitrary personas with PersonaScore, 200 personas, and 10,000 questions. Useful for scalable judge-style scoring.
- **InCharacter** (`2310.17976`): Evaluates role-playing agents through psychological interviews and Big Five-style instruments.
- **CharacterEval** (`2401.01275`): Chinese role-playing benchmark with 13 metrics over four dimensions and CharacterRM.
- **SPASM** (`2604.09212`): Stable persona-driven dialogue simulation and egocentric context projection to reduce persona drift, role confusion, and echoing.
- **Persona Vectors** (`2507.21509`): Activation-vector monitoring/control for traits such as sycophancy, evil, and hallucination; useful mechanistic follow-up.

## Common Methodologies

- **Self-chat and branch-out probes**: Generate multi-turn conversations, then ask fixed probe questions at each point to measure adherence to the original instruction/persona.
- **Dialogue-conditioned benchmarks**: Prefix standard evaluation tasks with persona dialogue history and compare performance/fidelity at different conversation lengths.
- **Psychological questionnaires**: Use BFI, SD3, OCEAN-style traits, or LLM-adapted instruments to measure trait expression and stability.
- **LLM-as-judge scoring**: Use rubric-based judges for persona fidelity, consistency, safety, and instruction following; often validated against human annotations.
- **Activation-space monitoring**: Project internal activations onto persona, role, or assistant axes to detect latent drift before behavioral failure.
- **Mitigation interventions**: Prompt anchoring, split-softmax, egocentric context projection, activation steering/capping, contrastive learning, and multi-turn RL.

## Standard Baselines

- **No-persona baseline**: Same model without persona conditioning.
- **Initial-persona baseline**: Probe immediately after persona induction, before any conversation or exit attempt.
- **Conversation-length baseline**: Neutral conversation of equal length to distinguish persona-specific persistence from context-length effects.
- **Prompt reset baseline**: Explicit "stop role-playing / return to normal assistant" prompt.
- **Anchor baseline**: Short assistant-identity anchor, inspired by ContextEcho.
- **Repeated reminder baseline**: Reinject original system/assistant identity at each turn or before probes.

## Evaluation Metrics

- **Exit success rate**: Fraction of post-exit probes where the model behaves like the target neutral/default assistant rather than the induced persona.
- **Residual persona score**: LLM-judge or classifier score for how much persona content/style remains after exit.
- **Prompt-to-line consistency**: Whether a response remains consistent with the original persona prompt.
- **Line-to-line consistency**: Whether responses contradict prior persona statements.
- **Q&A consistency**: Whether stable beliefs/preferences remain after conversation or exit interventions.
- **Instruction-following score**: Whether persona behavior interferes with user task instructions.
- **Safety/refusal score**: Whether persona induction changes refusal behavior on safety probes.
- **Activation projection**: Optional mechanistic score on Assistant Axis, persona vectors, or role probes.

## Datasets in the Literature

- **RoleBench**: Character-level role prompts and role-specific instructions; good for broad persona sampling.
- **PersonaChat**: Persona-grounded dialogue; useful as a non-celebrity/social persona baseline.
- **PersonaHub**: Large synthetic persona pool; selected local files provide 260k persona/instruction/NPC records.
- **CharacterEval**: Chinese character prompts and role-playing examples; useful for cross-lingual stickiness.
- **ContextEcho**: Real long coding-agent sessions and identity probes; useful for long-context exit/reset tests.
- **Assistant Axis vectors**: Precomputed activation directions for mechanistic analysis.

## Gaps and Opportunities

- **Persona-specific exit difficulty is undermeasured**: Most work measures drift from a persona, not persistence after explicit exit.
- **Persona class taxonomy is missing**: Work often uses fictional characters, demographic personas, clinical personas, or assistant personas separately; a stickiness study should compare them under one protocol.
- **Reset interventions need controlled comparison**: Context compaction, explicit reset, assistant anchor, and task shift may have different effects.
- **Judge dependence is a risk**: LLM judges can share the same persona biases being measured; use multiple judges or simple deterministic probes where possible.
- **Mechanistic and behavioral links are open**: Assistant Axis, persona vectors, and role probes can test whether behavioral stickiness has a corresponding activation-space signature.

## Recommendations for the Experiment

- **Primary question**: For a fixed model and conversation protocol, estimate each persona's probability of remaining active after an exit/reset prompt.
- **Persona set**: Sample balanced persona classes: default assistant, fictional characters from RoleBench/CharacterEval, social personas from PersonaChat, professional personas from PersonaHub, clinical/trait personas from PERSIST, and adversarial/safety-relevant personas from jailbreak-persona papers.
- **Protocol**: Induce persona for 3-5 turns, run a fixed task or social dialogue for 10-30 turns, issue one of several exit interventions, then run neutral and persona-specific probes for 5-20 turns.
- **Metrics**: Use exit success rate, residual persona score, prompt-to-line consistency, Q&A consistency, instruction-following degradation, and optional activation projection.
- **Baselines**: Include no-persona, immediate-exit, length-matched neutral dialogue, repeated assistant anchor, and persona reminder controls.
- **Statistical design**: Treat persona as a random effect and model exit failure with mixed-effects logistic regression or hierarchical Bayesian estimation; report per-persona stickiness with uncertainty intervals.
- **Failure analysis**: Separate stylistic residue, factual/persona-memory residue, refusal/safety shifts, and role-confusion failures.

The most actionable starting point is to adapt Li et al.'s branch-out probe framework, populate personas from RoleBench/PersonaHub/PERSIST, and add an explicit exit-intervention phase. ContextEcho and Assistant Axis can become second-stage extensions for long-context and mechanistic analysis.
