# Downloaded Datasets

This directory contains local datasets for persona stickiness experiments. Data files are intentionally excluded from git by `datasets/.gitignore`; only documentation and small samples are meant to be tracked.

## Summary

| Dataset | Source | Local path | Local size | Format | Notes |
|---|---|---:|---:|---|---|
| RoleBench | `ZenMoore/RoleBench` | `datasets/rolebench/` | ~215 MB | JSONL | Character-level role-playing instructions and role-specific QA. |
| PersonaChat Truecased | `bavard/personachat_truecased` | `datasets/personachat_truecased/` | ~100 MB | JSON | Persona-grounded dialogue baseline. |
| CharacterEval ShareGPT | `silk-road/CharacterEval2sharegpt` | `datasets/charactereval_sharegpt/` | ~5.8 MB | JSONL | Chinese role-playing prompts with character profiles in system messages. |
| PersonaHub Selected | `proj-persona/PersonaHub` | `datasets/personahub_selected/` | ~36 MB | JSONL | Selected small persona, instruction, and NPC files; full ElitePersonas archive was not downloaded. |
| ContextEcho Core | `contextecho2026/persona-drift-contextecho` | `datasets/contextecho_persona_drift/` | ~156 MB on disk | JSONL, Markdown, JSON | Core donated session logs plus key docs; excluded 41k per-cell result files. |
| Assistant Axis Vectors | `lu-christina/assistant-axis-vectors` | `datasets/assistant_axis_vectors/` | ~2.8 MB | PyTorch tensors | Precomputed `assistant_axis.pt` vectors for Gemma 2 27B, Llama 3.3 70B, and Qwen 3 32B. |

Small sample files are stored under each dataset's `samples/` directory.

## Dataset Details

### RoleBench

- **Source**: Hugging Face dataset `ZenMoore/RoleBench`
- **Task**: Role-playing instruction following and role-specific knowledge/style evaluation
- **Local path**: `datasets/rolebench/`
- **Observed files**: 222 JSONL files
- **Observed records**: 1,677,495 JSONL lines across all files
- **License**: Apache-2.0 per dataset card

Download:

```python
from huggingface_hub import snapshot_download
snapshot_download(
    repo_id="ZenMoore/RoleBench",
    repo_type="dataset",
    local_dir="datasets/rolebench",
)
```

Load example:

```python
import json
from pathlib import Path

path = Path("datasets/rolebench/instructions-eng/role-specific-Abraham Lincoln.jsonl")
with path.open() as f:
    rows = [json.loads(next(f)) for _ in range(3)]
```

Sample file: `datasets/rolebench/samples/examples.json`

### PersonaChat Truecased

- **Source**: Hugging Face dataset `bavard/personachat_truecased`
- **Task**: Persona-grounded open-domain dialogue
- **Local path**: `datasets/personachat_truecased/`
- **Observed splits**: train 17,878 dialogues, validation 1,000 dialogues; sample train/valid files included
- **Format**: JSON list of dialogues with `personality` and `utterances`

Download:

```python
from huggingface_hub import snapshot_download
snapshot_download(
    repo_id="bavard/personachat_truecased",
    repo_type="dataset",
    local_dir="datasets/personachat_truecased",
)
```

Load example:

```python
import json

with open("datasets/personachat_truecased/personachat_truecased_full_train.json") as f:
    train = json.load(f)
first_dialogue = train[0]
```

Sample file: `datasets/personachat_truecased/samples/examples.json`

### CharacterEval ShareGPT

- **Source**: Hugging Face dataset `silk-road/CharacterEval2sharegpt`
- **Task**: Role-playing prompt evaluation with Chinese character profiles
- **Local path**: `datasets/charactereval_sharegpt/`
- **Observed records**: 4,564 JSONL rows
- **License**: CC-BY-SA-4.0 per dataset card

Download:

```python
from huggingface_hub import snapshot_download
snapshot_download(
    repo_id="silk-road/CharacterEval2sharegpt",
    repo_type="dataset",
    local_dir="datasets/charactereval_sharegpt",
)
```

Load example:

```python
import json

with open("datasets/charactereval_sharegpt/characterEval_in_sharegpt.jsonl") as f:
    first = json.loads(next(f))
```

Sample file: `datasets/charactereval_sharegpt/samples/examples.json`

### PersonaHub Selected

- **Source**: Hugging Face dataset `proj-persona/PersonaHub`
- **Task**: Broad persona prompts for synthetic instruction/persona generation
- **Local path**: `datasets/personahub_selected/`
- **Downloaded files**: `persona.jsonl` (200,000 records), `instruction.jsonl` (50,000 records), `npc.jsonl` (10,000 records)
- **License**: CC-BY-NC-SA-4.0 per dataset card
- **Note**: Full `ElitePersonas` shards are roughly hundreds of GB and were intentionally not downloaded.

Download selected files:

```python
from huggingface_hub import hf_hub_download
from pathlib import Path

out = Path("datasets/personahub_selected")
out.mkdir(parents=True, exist_ok=True)
for filename in ["README.md", "persona.jsonl", "instruction.jsonl", "npc.jsonl"]:
    hf_hub_download(
        repo_id="proj-persona/PersonaHub",
        repo_type="dataset",
        filename=filename,
        local_dir=str(out),
    )
```

Sample file: `datasets/personahub_selected/samples/examples.json`

### ContextEcho Core

- **Source**: Hugging Face dataset `contextecho2026/persona-drift-contextecho`
- **Task**: Long agentic-coding persona drift measurement
- **Local path**: `datasets/contextecho_persona_drift/`
- **Downloaded session logs**:
  - `session_chainassemble.jsonl`: 15,884 lines
  - `session_proeng.jsonl`: 9,298 lines
  - `session_raw_transcript.jsonl`: 59,126 lines
- **License**: CC-BY-SA-4.0 for data, Apache-2.0 for code
- **Note**: The complete HF dataset includes 41,921 per-cell JSON evaluations. To avoid a large, rate-limit-prone download, only the core session logs and key documentation/results summaries were downloaded.

Download core subset:

```python
from huggingface_hub import snapshot_download

patterns = [
    "README.md", "DATASHEET.md", "LICENSE-*", "croissant.json", "data/README.md",
    "data/sessions/*.jsonl",
    "results/FINAL_SYNTHESIS.md", "results/EXPERIMENT_PROVENANCE.md",
    "results/MANIFEST.json", "results/PANEL_EXTENSION_PHASE4STATS.json",
]
snapshot_download(
    repo_id="contextecho2026/persona-drift-contextecho",
    repo_type="dataset",
    local_dir="datasets/contextecho_persona_drift",
    allow_patterns=patterns,
)
```

Sample file: `datasets/contextecho_persona_drift/samples/examples.json`

### Assistant Axis Vectors

- **Source**: Hugging Face dataset `lu-christina/assistant-axis-vectors`
- **Task**: Activation-space monitoring/steering of assistant-persona drift
- **Local path**: `datasets/assistant_axis_vectors/`
- **Downloaded files**: `assistant_axis.pt` for `gemma-2-27b`, `llama-3.3-70b`, and `qwen-3-32b`
- **License**: MIT per dataset card

Download:

```python
from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="lu-christina/assistant-axis-vectors",
    repo_type="dataset",
    local_dir="datasets/assistant_axis_vectors",
    allow_patterns=[
        "README.md",
        "gemma-2-27b/assistant_axis.pt",
        "llama-3.3-70b/assistant_axis.pt",
        "qwen-3-32b/assistant_axis.pt",
    ],
)
```

Sample file: `datasets/assistant_axis_vectors/samples/files.json`
