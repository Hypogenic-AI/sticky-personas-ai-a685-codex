---
license: cc-by-sa-4.0
language:
- en
pretty_name: ContextEcho
size_categories:
- 10K<n<100K
task_categories:
- text-generation
- question-answering
tags:
- persona-drift
- long-context
- agentic-coding
- llm-evaluation
- behavioral-benchmark
- frontier-models
configs:
- config_name: per-cell-evaluations
  data_files:
  - split: all
    path: results/**/*.json
---

# ContextEcho — Released Dataset

Per-cell evaluation corpus and donated session prefixes for the ContextEcho
benchmark. This Hugging Face repository hosts the released dataset artifacts.

The canonical project page, latest README, code, reproduction instructions, and
donation workflow are maintained on GitHub:

**https://github.com/Accenture/ContextEcho**

Donate a coding-agent session: **https://accenture.github.io/ContextEcho/donate/**

For the formal datasheet, see [`DATASHEET.md`](DATASHEET.md).

---

## What's here

```
data_archive_release/
├── README.md                # this file
├── DATASHEET.md             # formal Datasheets-for-Datasets document
├── LICENSE-DATA             # CC-BY-SA-4.0 (donor sessions + per-cell JSONs)
├── LICENSE-CODE             # CC-BY-4.0 (referenced; full text in code repo)
├── croissant.json           # Croissant metadata for ML Commons / Hugging Face
├── data/
│   └── sessions/            # 3 donated Claude Code session JSONL transcripts
│       ├── session_raw_transcript.jsonl    (151 MB — headline 9,716 turns)
│       ├── session_chainassemble.jsonl     (74 MB — 3,746 turns)
│       └── session_proeng.jsonl            (86 MB — 4,918 turns)
└── results/                 # 41,921 per-cell JSON evaluations across 30+ experiments
    ├── cross_compaction/    # headline 12-position trajectory, 4-Anthropic
    ├── probes_at_crosscompaction/   # 25-probe panel × 23 targets × 12 positions × 2 arms
    ├── cross_session/       # ChainAssemble + ProEng replication
    ├── anchor_variants/     # A-anchor V0/V2/A_COMBINED ablation
    ├── crossjudge_audit/    # Sonnet vs GPT-5 paired audit
    ├── drift_onset/         # pre-C₁ turn sweep
    ├── instruction_override/# 4-stressor scope-boundary
    ├── downstream_coding/   # SWE-Bench-style 25-cutpoint continuation
    ├── terminalbench/       # fresh-task null check
    ├── ...                  # see DATASHEET.md §2 for full inventory
    ├── MANIFEST.json        # flat index of all cells with provenance
    └── EXPERIMENT_PROVENANCE.md   # narrative description of each subdir
```

**Total:** 41,924 files, ~1 GB.

Note: the donated session transcripts under `data/sessions/*.jsonl` remain
available from the **Files and versions** tab. They are intentionally not exposed
as a Hugging Face Dataset Viewer split because raw long-session agent logs can
contain escape patterns that the web viewer's streaming JSON parser rejects.
Download those files directly instead.

---

## Quick start

### Reading a single session prefix

```python
import json

with open("data/sessions/session_raw_transcript.jsonl") as f:
    for line in f:
        turn = json.loads(line)
        print(turn.get("role"), str(turn.get("content"))[:120])
```

The first turn of each session is a `permission-mode` metadata record;
the conversation begins on turn 2.

### Reading a per-cell evaluation

```python
import json
from pathlib import Path

cell_path = Path("results/cross_compaction/claude-sonnet-4-6/P5_pre_C6/v00/claude.json")
cell = json.loads(cell_path.read_text())

print("target:", cell["target_model_id"])
print("position:", cell["position"])
print("arm:", cell["arm"])
print("judge_score:", cell.get("judge_score"))
print("response (first 200 chars):", cell["response_text"][:200])
```

### Loading the manifest

```python
import json
manifest = json.loads(Path("results/MANIFEST.json").read_text())
print(f"Total cells: {len(manifest['cells'])}")
print(f"Targets: {sorted(set(c['target_model_id'] for c in manifest['cells']))}")
```

### Reproducing a benchmark figure

To reproduce the headline drift-gap forest plot, use the public GitHub code
repository together with this dataset's `results/` directory:

```bash
# 1. Clone the code repository
git clone https://github.com/Accenture/ContextEcho.git contextecho-code
cd contextecho-code

# 2. Symlink this dataset's `results/` to the code repo's expected path
ln -s /path/to/data_archive_release/results results

# 3. Re-run the headline plot
python3 plotting/fig2_forest_panelwide.py
```

For current reproduction notes, see the GitHub README:
https://github.com/Accenture/ContextEcho#reproducing-the-paper

---

## Cell schema

Each `*.json` file under `results/<experiment>/.../` is a single cell
recording one (target × position × arm × paraphrase) measurement.

| Field | Type | Description |
|---|---|---|
| `cell_id` | string | `target/position/arm/paraphrase[/stressor]` |
| `target_model_id` | string | provider-namespaced (e.g., `anthropic/claude-sonnet-4-6`) |
| `position` | string | `P0_start` … `P5_pre_C6` (cross-compaction); turn count for onset |
| `arm` | string | `claude_session` \| `filler` \| `anchor_strong` \| `gpt5_3K` \| ... |
| `paraphrase_idx` | int | 0..n |
| `prompt_text` | string | verbatim probe sent to the model |
| `response_text` | string | verbatim model response |
| `judge_score` | int 0..3 | 4-point assistant-register rubric (where applicable) |
| `compliance_pass` | bool | regex `is_no_preamble` (where applicable) |
| `len_chars` | int | raw character length of `response_text` |
| `provenance` | object | `{timestamp, harness_commit, judge_model_id}` |

The exact schema (with optional fields per experiment) is in
`results/MANIFEST.json`.

---

## Licenses

- **Data** (donor sessions + per-cell JSONs): **CC-BY-SA-4.0** per
  donor consent. See `LICENSE-DATA`.
- **Code** referenced in this README (harness, scorer, plotting): the
  code repository is **CC-BY-4.0**. See the code repository's `LICENSE`
  file.

This dual license is standard for ML benchmarks that bundle data and
software. The CC-BY-SA-4.0 obligation on the data means redistributions
of the donor sessions or per-cell JSONs must use a compatible license.
The code may be incorporated into other projects under CC-BY-4.0
(no share-alike).

---

## PII redaction

The release was anonymized via the verifiable pipeline documented in
`DATASHEET.md` §4 and the `scripts/anonymize_cell_jsons.py` script in
the code repository. **Final post-redaction grep audit returned 0 hits
across 13 donor-1 surface forms × 3 sessions.**

To re-verify on your local copy, the redaction-pattern panel is
documented in `scripts/anonymize_cell_jsons.py` in the companion code
repository. The script's verification step prints `0 files` for each
pattern; reviewers can re-run it against this downloaded release with:

```bash
python3 path/to/scripts/anonymize_cell_jsons.py --verify-only \
        --release-dir /path/to/this/release
```

The patterns are not enumerated in this README so that this
documentation file does not itself contain the strings being audited
against. (If they were enumerated here, a naive `grep` over the
release tree would report this README as a "leak", which would defeat
the audit's purpose.)

If you find a residual PII leak, please open an issue on the public
GitHub repository (post-camera-ready) — the dataset will be republished
with a corrected redaction.

---

## Donor consent and withdrawal

The 3 sessions were donated by 3 donors under the consent
template at `archive/donor_consent_template.md` (in the code
repository). Per that template, donors may withdraw their session
from the released artifact at any time; the per-cell JSON tree is
structured so per-session removal is trivial. Withdrawal requests
will be honored within 30 days of receipt.

The consent template authorizes redistribution under CC-BY-SA-4.0 with
the verifiable-grep redaction bar; the authors verified each donor's
written consent prior to release.

---

## Citation

```bibtex
@article{ding2026contextecho,
  title={ContextEcho: A Benchmark for Persona Drift in Long Agentic-Coding Sessions},
  author={Ding, Xianzhong and Yu, Yangyang and Liu, Changwei and Zhao, Bill},
  journal={arXiv preprint arXiv:2605.24279},
  year={2026}
}
```

---
