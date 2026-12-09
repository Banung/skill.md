# skill.md

Personal collection of reusable agent skills for AI coding harnesses (such as **T3 Code** and **Antigravity**).

## Skills

| Skill | Description | Docs |
|---|---|---|
| [`humanize`](humanize/SKILL.md) | Removes AI writing habits from Indonesian reports, technical docs, and answers while keeping established English technical terms intact, backed by a Python prose-metrics calculator (`scripts/metrik.py`). | [humanize/README.md](humanize/README.md) |
| [`orchestrator`](orchestrator/SKILL.md) | Multi-agent coding workflow for T3 Code with separate Orchestrator, Worker (`worker.md`), Default Reviewer (`conformance.md`), and batched single-turn Escalation Reviewer (`escalation.md`) roles. | [orchestrator/README.md](orchestrator/README.md) |

## Structure

Each skill lives in its own top-level folder containing a `SKILL.md` entry point plus any internal reference files it loads on demand (progressive disclosure):

```
skill.md/
├── README.md
├── humanize/
│   ├── SKILL.md
│   ├── README.md
│   ├── references/
│   │   └── pola-ai.md
│   └── scripts/
│       └── metrik.py
└── orchestrator/
    ├── SKILL.md
    ├── README.md
    ├── worker.md
    ├── conformance.md
    └── escalation.md
```

## Installation

Symlink any skill folder you want into `~/.agents/skills/` from the root of this repository (recommended so updates stay in sync):

```sh
mkdir -p ~/.agents/skills
ln -s "$(pwd)/humanize" ~/.agents/skills/humanize
ln -s "$(pwd)/orchestrator" ~/.agents/skills/orchestrator
```

Or copy it instead:

```sh
mkdir -p ~/.agents/skills
cp -r humanize ~/.agents/skills/
cp -r orchestrator ~/.agents/skills/
```
