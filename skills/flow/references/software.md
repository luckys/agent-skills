# Software Workflow

## Implement a story or task

1. **Scope the change.** Locate the normal entry point, affected packages and consumers, project instructions, architecture decisions, and CI commands.
2. **Choose software guidance.** Match the affected code, architecture, and stack versions. Use project contracts, ADRs, and nearby working examples to establish boundaries, names, dependency direction, and file placement.

   | If the change involves… | Look for… |
   |---|---|
   | New behavior or a defect | `tdd-best-practices` and guidance for the project's test runner |
   | Domain ownership, invariants, or a context boundary | `ddd-best-practices` |
   | HTTP contracts, persistence guarantees, or data cutovers | `rest-api-best-practices`, `infrastructure-design`, or `data-migration-best-practices` for the relevant decision |
   | Changes to an existing design or a new abstraction | `refactoring-best-practices`, `oop-best-practices`, `fp-best-practices`, or `design-patterns-best-practices` according to the actual change |
   | A framework-specific feature or a real UI/CLI/service journey | Matching stack guidance and the project's `verify-*` skill or runbook, if available |

   Apply guidance to the existing design. Introduce a new architecture or pattern only when the task and evidence justify it.

3. **Use TDD for behavior changes.** For fixes, first reproduce the defect and confirm the failing assertion detects it. Implement the smallest complete change, make the test pass, then refactor while green. If test-first is blocked, use the strongest check available and report the gap. For mechanical changes and behavior-preserving refactors, use the existing suite or characterization where needed.
4. **Verify the change.** Run affected project checks and required gates, including architecture checks where supplied. Exercise materially changed behavior through its real entry point. Keep assertions and gates intact unless changing them is part of the authorized contract. For recurring mistakes in scope, prefer a design constraint, type, lint rule, or regression test over another reminder.
5. **Record software evidence.** Compare the diff with the architecture and contracts. Include the commands, revision or working-tree state tested, and relevant logs or artifacts. A reviewer cannot replace a required executable check.

## Verify a real behavior

Use the starting state, user action, and expected result from the local feature map or acceptance criteria. Prefer a versioned check shared with CI. To close a specific gap, reuse the project's browser, HTTP, CLI, or other runtime tools and add a focused check when needed to prevent recurrence. Use the real adapter when the claim concerns persistence, isolation, or transport.

1. **Launch and check readiness.** Start the project with its documented command and local fixtures. Confirm that the instance is ready and corresponds to the revision under test.
2. **Drive and observe.** Perform the real operation and assert the resulting state, including durable side effects when relevant. Take expected values from the requirement or a worked example. For a fix, run the same check before and after if possible. For a consequential new check without a failing baseline, confirm that it rejects a plausible wrong result in a disposable copy.
3. **Capture and clean up.** Keep the command, exit result, and relevant assertion output, trace, or other artifact. Stop only processes started for the check and clean up its temporary state while retaining evidence. When setup or the route is hard to discover, keep those details in a project-local verification skill or runbook rather than copying them into `flow`.

## Other software tasks

- **Read-only review:** establish the comparison range and acceptance source, and inspect correctness, regressions, contracts, and relevant security or operational effects without editing source files.
- **Delivery:** check rollout and recovery for the actual target environment. Consider compatibility, configuration, migrations, release metadata, and meaningful failure signals. Do not turn a review into deployment or automatically commit because an upstream workflow does so.
- **Operation and incidents:** define what working means and gather logs, metrics, traces, or user-visible evidence that answer the actual failure question. Keep sensitive values out of diagnostics. Separate incident containment from a broader redesign.
- **Migration and retirement:** coordinated internal callers can migrate together; independently deployed consumers require compatible stages. For persisted data, use an appropriate expansion/backfill/contraction sequence with restart and recovery evidence. A code revert is not a data rollback.
- **Handoff:** persist accepted scope, decisions, next task, changes, verification commands/results, and unresolved issues using existing project artifacts. State whether work is committed. A fresh session must check actual repository state before continuing.

Selectively adapted from the reviewed Matt Pocock, Addy Osmani, and pstack workflows. Source revisions and MIT notices are in [third-party-notices.md](third-party-notices.md). See also pstack's [Verify and ship guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md) for project-local runtime verification.
