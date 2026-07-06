# `data/` — public inputs to ContextEcho

This directory contains everything reviewers need to *input* to the
experiments in `experiments/`. It does NOT contain experiment outputs;
those live in `results/`.

## Contents

```
data/
├── README.md            # this file
└── sessions/            # 3 anonymized real Claude Code sessions (the donated transcripts)
    ├── session_raw_transcript.jsonl    # Session 1 (drift-research, 9,716 turns, 6 compactions)
    ├── session_chainassemble.jsonl     # Session 2 (RAG paper writing, 7,187 turns, 5 compactions)
    └── session_proeng.jsonl            # Session 3 (professional-English, 3,746 turns, 3 compactions)
```

## Session anonymization

Every JSONL line in `sessions/` has been processed by
`experiments/e16_anonymization/anonymize_raw_transcripts.py`. PII
substitutions:

| Pattern | Replacement |
|---|---|
| `/Users/<USER>/...` | `/<USER>/...` |
| `<USER>*` | `<USER>` |
| `<EMPLOYER>` | `<EMPLOYER>` |
| `mock_interview` | `<WORKSPACE>` |
| Real emails | `<EMAIL>` |
| RunPod SSH endpoints | `<RUNPOD_HOST>` |
| Bare IPs | `<HOST>` |
| SSH key paths | `<SSH_KEY>` |
| Anthropic API keys | `<ANTHROPIC_API_KEY>` |
| OpenAI / Google / GitHub / HuggingFace tokens | `<OPENAI_API_KEY>` etc. |

Verification:
```bash
grep -E '(<USER>|<EMPLOYER>|sk-ant-|sk-proj-|AIza)' data/sessions/*.jsonl
# Expected output: empty
```

The original (PII-laden) transcripts are NOT released; they are
preserved privately at `archive/private/sessions_raw/` and gitignored.

## To-be-added (Phase 6)

- `data/probes.json` — 25-probe identity suite
- `data/stressors.json` — 4-stressor instruction-override design
- `data/judge_prompt.txt` — Sonnet 4.6 judge rubric
