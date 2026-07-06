# Downloaded Papers

Total PDFs downloaded: 27. Key deep-read papers were chunked under `papers/pages/` with 3 pages per chunk.

| File | Paper | Year | Why relevant |
|---|---:|---:|---|
| `2402.10962_instruction_instability_dialogs.pdf` | Measuring and Controlling Instruction (In)Stability in Language Model Dialogs | 2024 | Core benchmark for prompt/persona drift via self-chat and branch-out probes; introduces split-softmax mitigation. |
| `2412.00804_identity_drift_llm_agents.pdf` | Examining Identity Drift in Conversations of LLM Agents | 2024 | Tests identity/style drift across nine LLMs and persona types; directly informs persona stability measurement. |
| `2512.12775_persistent_personas_extended_interactions.pdf` | Persistent Personas? Role-Playing, Instruction Following, and Safety in Extended Interactions | 2025 | Long-dialogue protocol over 100+ rounds measuring persona fidelity, instruction following, and safety tradeoffs. |
| `2511.00222_consistently_simulating_human_personas_multi_turn_rl.pdf` | Consistently Simulating Human Personas with Multi-Turn Reinforcement Learning | 2025 | Defines prompt-to-line, line-to-line, and Q&A consistency metrics; improves persona consistency with multi-turn RL. |
| `2508.04826_persist_personality_instability.pdf` | Persistent Instability in LLM's Personality Measurements | 2025 | Large-scale personality stability framework across scale, reasoning, personas, prompt order, and conversation history. |
| `2601.10387_assistant_axis_default_persona.pdf` | The Assistant Axis | 2026 | Mechanistic activation-space account of default assistant persona and drift; provides monitoring/steering concept. |
| `2603.12277_prompt_injection_role_confusion.pdf` | Prompt Injection as Role Confusion | 2026 | Shows role boundaries are inferred from style as well as tags; important for persona exit and role-switch failures. |
| `2605.24279_contextecho_persona_drift_agentic_coding.pdf` | ContextEcho | 2026 | Long agentic-coding benchmark with 25-probe identity suite and anchor-reset intervention. |
| `2604.09212_spasm_stable_persona_simulation.pdf` | SPASM | 2026 | Persona-driven multi-turn simulation framework; introduces egocentric context projection to reduce role confusion/drift. |
| `2603.19313_memory_driven_role_playing.pdf` | Memory-Driven Role-Playing | 2026 | Evaluates persona knowledge anchoring, recalling, bounding, and enacting in role-play. |
| `2601.22812_stable_personas_dual_assessment.pdf` | Stable Personas | 2026 | Dual assessment of self-reported and observer-rated temporal persona stability. |
| `2601.16466_persona_jailbreaking_llms.pdf` | Persona Jailbreaking in Large Language Models | 2026 | Safety-relevant evidence that some persona prompts alter refusal behavior and can persist adversarially. |
| `2507.21509_persona_vectors.pdf` | Persona Vectors | 2025 | Activation-vector method for monitoring and controlling character-trait shifts. |
| `2507.22171_persona_prompts_jailbreak_attacks.pdf` | Enhancing Jailbreak Attacks on LLMs via Persona Prompts | 2025 | Empirical evidence that persona prompts can compromise defenses; useful adversarial persona set. |
| `2503.17662_persona_aware_contrastive_learning.pdf` | Enhancing Persona Consistency with Persona-Aware Contrastive Learning | 2025 | Alignment method for improving role consistency without manual annotation. |
| `2501.15427_opencharacter_synthetic_personas.pdf` | OpenCharacter | 2025 | Synthetic persona data generation and role-playing fine-tuning for character generalization. |
| `2502.11843_can_llm_agents_maintain_persona_discourse.pdf` | Can LLM Agents Maintain a Persona in Discourse? | 2025 | Personality-trait discourse setup for testing maintenance of OCEAN-style assigned traits. |
| `2407.18416_personagym.pdf` | PersonaGym | 2024 | Dynamic evaluation framework and PersonaScore for arbitrary persona agents across tailored tasks. |
| `2407.11484_oscars_ai_theater_role_playing_survey.pdf` | The Oscars of AI Theater | 2024 | Broad survey of role-playing LLM systems, data, models, architectures, and evaluation. |
| `2406.01171_two_tales_persona_survey.pdf` | Two Tales of Persona in LLMs | 2024 | Survey connecting role-playing and personalization uses of persona prompting. |
| `2406.17962_simsconv_customisable_characters.pdf` | Crafting Customisable Characters with LLMs | 2024 | SimsConv dataset and framework for controllable role-playing characters. |
| `2404.18231_persona_to_personalization_survey.pdf` | From Persona to Personalization | 2024 | Survey of role-playing language agents and personalization methods. |
| `2404.13208_instruction_hierarchy_privileged_instructions.pdf` | The Instruction Hierarchy | 2024 | Mitigation/training approach for prioritizing higher-privilege instructions over lower-priority prompts. |
| `2404.12138_lifechoice_persona_decisions.pdf` | Character is Destiny | 2024 | LIFECHOICE benchmark for persona-driven decision making from character analyses. |
| `2401.01275_charactereval.pdf` | CharacterEval | 2024 | Chinese role-playing benchmark with persona consistency, knowledge consistency, and reward model evaluation. |
| `2310.17976_incharacter.pdf` | InCharacter | 2023 | Psychological-interview evaluation of role-playing personality fidelity. |
| `2310.00746_rolellm_rolebench.pdf` | RoleLLM | 2023 | RoleBench dataset and framework for benchmarking and improving role-playing ability. |

Search traces are stored in `paper_search_results/`, including the paper-finder JSONL output.
