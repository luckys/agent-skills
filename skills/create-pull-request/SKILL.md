---
name: create-pull-request
description: Use when drafting an evidence-backed pull request description, verification summary, and review checklist, or publishing a PR after explicit approval.
license: MIT
disable-model-invocation: true
metadata:
  author: luckys
  version: "1.0.0"
---

# Create Pull Request

Produce a concise, evidence-backed pull request description grounded in observed diffs and actual verification output.

## Phase 1: Draft (Default)

Always start in draft mode. Inspect the branch diff, commits, and recorded verification artifacts (`verdict.json`, logs, or test outputs). Never invent test runs, omit failed checks, or present `BLOCKED` checks as `PASS`.

Include these sections in the draft:

1. **Problem and behavioral change:** What changed and why, in plain terms focused on observable behavior.
2. **Verification level achieved:** State which levels actually ran (for example: contract/spec, example tests, property-based tests, mutation testing, integration/E2E, or formal check). Do not imply a stronger guarantee than was executed.
3. **Verification evidence:** Exact commands run, their `PASS | FAIL | BLOCKED` verdict, and artifact or log paths. Explicitly list any `BLOCKED` or `NOT_RUN` checks with the reason.
4. **Risk, migration, and rollback notes:** Compatibility impacts, schema or config changes, and how to revert safely.
5. **Open questions for reviewers:** Ambiguous trade-offs, unverified assumptions, or areas requiring human judgment.

## Phase 2: Publish (Explicit Authorization Required)

Drafting a PR description does **not** authorize publishing. Do not run `git push`, `gh pr create`, or any remote mutation unless the user explicitly approves publishing after reviewing the draft.

Before publishing:

- Confirm the target branch, remote, and draft/ready status.
- Ensure no secrets, credentials, or unrelated local edits are included.
- After creating the PR, report the returned URL and any checks still pending in CI.

## Conceptual Inspiration

Adapted conceptually from [CodelyTV/agent-harness](https://github.com/CodelyTV/agent-harness) (`create-pull-request`), separating PR drafting from publishing for safe agent workflows.
