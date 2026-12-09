# Orchestrator Skill (T3 Code Native)

A self-contained, role-based multi-agent coding skill for **T3 Code**: one model plans, tracks state, and verifies conformance; a cheaper/faster model implements tasks in the workspace; and a fresh, single-turn deep-review call audits only the risky slices at the end of a feature or milestone.

## Files in this skill

- [SKILL.md](SKILL.md): entry point and orchestrator state machine. Confirms model assignments via `orchestrator_capabilities`, runs brownfield discovery, maintains `.workflow/state.json`, delegates work via `delegate_task`, enforces retries/checkpoints, and delivers the final summary. Does not write production code.
- [worker.md](worker.md): stateless implementation worker instructions. Edits files directly with native tools, respects `do_not_touch`, runs `verify_cmd`, fails fast on repeated tool errors, and returns a compact YAML report.
- [conformance.md](conformance.md): **Default Reviewer** instructions — verifies `git diff` and `verify_cmd` against the plan and acceptance criteria only.
- [escalation.md](escalation.md): **Escalation Reviewer** instructions — independent, focused single-turn deep audit (security, concurrency, deserialisation, database migrations, flagged hot paths) on pre-bundled risky diff slices.

## Roles & model assignment

The skill is model-agnostic. Example setup:

| Role | Typical Model | Reference |
|---|---|---|
| Orchestrator + Default Reviewer | Strong planning model (e.g., Gemini 4 Neon `high`) | `SKILL.md`, `conformance.md` |
| Worker | Fast / low-cost coding model (e.g., Gemini 4 Hydrogen `medium`, `high` on complex/retry) | `worker.md` |
| Escalation Reviewer | Strong cross-provider model (e.g., Opus 5.5 `medium`, fresh single-turn call) | `escalation.md` |

### Mandatory role confirmation (Phase 0)

If you invoke `orchestrator` without naming which models play **Worker**, **Default Reviewer**, and **Escalation Reviewer**, it calls `orchestrator_capabilities` and **stops to confirm with you** before planning or delegating anything. Thinking levels do not need to be specified manually—quota-saving defaults (`medium` for routine Worker tasks and Escalation Review) are applied automatically via `target.options`.

## Workflow overview

```
Orchestrator (Phase 0)  ->  confirm roles (+ optional escalation_fallback) via orchestrator_capabilities
Orchestrator (Phase 1)  ->  discover repo -> plan -> write .workflow/state.json
Orchestrator (Phase 2)  ->  delegate_task (Worker) -> Default Review (conformance.md)
                              ├── pass      -> mark done -> schedule next
                              ├── flagged   -> retry Worker with issues (max 2 retries)
                              └── escalated -> queue in escalation_queue (or immediate if foundational)
Orchestrator (Phase 3)  ->  local integration check -> 1 batched pre-bundled Escalation Review (escalation.md)
                              ├── pass           -> final summary
                              ├── fail (major)   -> Worker fix -> Default Review verifies (no re-call)
                              └── fail (blocker) -> Worker fix -> targeted re-escalation -> final summary
```

1. **Role confirmation (Phase 0).** Queries `orchestrator_capabilities`, confirms `worker`, `default_reviewer` (`self` or separate model), `escalation_reviewer`, and optional `escalation_fallback`, and auto-applies quota-saving thinking levels (`medium` default for routine worker tasks and escalation review).
2. **Discovery & planning (Phase 1, once).** On existing (brownfield) repos, checks `git status`, locates repo rule files (`AGENTS.md` / `GEMINI.md`), reads real target files/interfaces/conventions, and records `baseline_notes` before decomposing the project into an acyclic task graph (`files`, `do_not_touch`, `effort`, `acceptance_criteria`, `verify_cmd`, strict `risk_tags`). Initializes `.workflow/state.json` (excluded via `.git/info/exclude`). Tactical adjustments to downstream `pending` tasks are logged in `plan_amendments`; material changes pause for human approval.
3. **Delegation & parallelism (Phase 2).** Dispatches `delegate_task` (`mode: "async"`) for ready tasks:
   - Single task: `isolation: "shared"`.
   - Parallel independent tasks (disjoint `files`, up to `parallelism_cap = 3`): `isolation: "worktree"` (commit prerequisites first, merge passing worktrees back, run `default_verify_cmd` after merging a batch) or sequential `shared` if no intermediate commits are desired.
4. **Worker (`worker.md`).** Reads repo rules (`AGENTS.md` if present), implements only its assigned task within `files` (respecting `do_not_touch`), runs `verify_cmd`, stops fast if the same tool/command fails twice, and returns a compact `worker_report`.
5. **Default Review (`conformance.md`).** Verifies `git diff` and `verify_cmd` against acceptance criteria. Fixes conformance failures before queuing escalation. Applies strict triggers so routine CRUD, standard JSON/Zod parsing, routine `async/await`, and attaching existing auth middleware do not burn escalation quota.
6. **Batched, Single-Turn Escalation Review (`escalation.md`).** Queues risky hunks into `escalation_queue` and audits them together in **one fresh `delegate_task`** at Phase 3, with diff hunks and triggered `lenses` pre-bundled inline so the reviewer responds in 1 turn without exploratory tool calls. `major` fixes are verified by Default Review; only `blocker` fixes trigger a targeted re-escalation.
7. **Retries & human checkpoints.** Max 2 retries per task (`flagged` or escalation `fail`). At `retry_count == 2` and still failing, the task pauses as `blocked` and asks you whether to retry with guidance, skip as `failed`, or amend the plan.
8. **Completion (Phase 3).** Runs a final local integration check (`default_verify_cmd`), runs the single batched Escalation Review (if queued), and writes a final summary in your language.

## Project state (`.workflow/state.json`)

```json
{
  "project": "name",
  "roles": {
    "worker": { "providerInstanceId": "...", "model": "...", "options": {} },
    "default_reviewer": "self",
    "escalation_reviewer": { "providerInstanceId": "...", "model": "...", "options": {} },
    "escalation_fallback": null
  },
  "parallelism_cap": 3,
  "repo_rules": ["AGENTS.md"],
  "default_verify_cmd": "npm test",
  "baseline_notes": null,
  "escalation_queue": [],
  "tasks": [
    {
      "id": 1,
      "title": "...",
      "spec": "...",
      "status": "pending | in_progress | awaiting_review | awaiting_escalation | blocked | failed | done",
      "depends_on": [],
      "files": ["src/example.ts"],
      "do_not_touch": [],
      "acceptance_criteria": ["..."],
      "verify_cmd": null,
      "effort": "medium",
      "risk_tags": [],
      "retry_count": 0,
      "feedback": null,
      "worker_summary": null,
      "review_result": null,
      "escalations": [],
      "branch": null
    }
  ],
  "plan_amendments": []
}
```
