---
name: flow
description: Use when carrying out, reviewing, verifying, or resuming a task, including research, writing, analysis, design, operations, and software. Select relevant skills and check the actual outcome against the task's acceptance criteria.
license: MIT
metadata:
  author: luckys
  version: "1.4.0"
---

# Flow

Enter at the requested phase. A request to review, verify, or plan does not authorize implementation or delivery. With no arguments, recover the latest authorized task, check the current state, and complete the next coherent unit through verification. Ask only if the intended outcome cannot be established or an ambiguity changes a consequential decision or authorization.

1. **Define done.** Identify the outcome, audience or consumer, constraints, and criteria that can distinguish a correct result from a plausible wrong one. Use the request, authoritative sources, and existing project artifacts. Decide what evidence would establish each important criterion.
2. **Select the relevant guidance.** Use project instructions and load available skills for the task and its risks. Read applicable lessons from project runbooks or `.agents/flow/learnings.md` if present. Use [software guidance](references/software.md) for software and [other-work guidance](references/other-work.md) for other deliverables. For mixed tasks, apply each to its relevant part; use TDD only for software behavior changes where a test-first check is feasible. If a specialist skill is unavailable, use authoritative sources and existing tools. Run `boost` only for resource setup.
3. **Do the authorized work.** Work in verifiable units when the task benefits from them. Preserve unrelated work. Observe the actual result in the form or environment it is intended for.
4. **Verify and correct.** Check the actual result against the criteria, fix failures within scope, and rerun affected checks. Use [the verification loop](references/verification.md) for consequential changes, a requested independent review, or a gap in the project's verification setup.
5. **Learn from failures.** If the user corrects a material mistake, a check misses a real defect, or a failure recurs, use [the learning loop](references/learning.md) before closing the task. Use the same reference for an explicit request to reflect or improve the workflow.
6. **Deliver the outcome and evidence.** State what was checked, by whom, the result, and the source or artifact supporting it. Report the overall outcome as `PASS`, `FAIL`, or `BLOCKED`, and per-criterion entries as `PASS`, `FAIL`, `BLOCKED`, or `NOT_RUN`. Any required criterion in `BLOCKED` or `NOT_RUN` prevents overall `PASS` and forces `BLOCKED`. Publishing or taking an external action requires its own authorization.

For a handoff, record decisions, artifact locations, verification, unresolved issues, and the next action. Link to existing records and redact sensitive data.
