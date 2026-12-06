# Skill Evaluation

Measure changes in behavior before treating a shorter skill as equivalent or removing it from default selection. Repository tests and metadata checks establish integrity; agent trials establish whether the instructions help for the tested tasks and clients.

## Set up the comparison

Pin the project fixture, task prompts, expected results, model and settings, client version, and available tools before running. Start with three fresh sessions per task and condition. Use independent copies of the same fixture outside directories that advertise this repository's skills; disable inherited copies of the tested skill. Keep the rest of the environment and instructions identical.

| Condition | TDD pilot |
|---|---|
| A — Previous | Install `tdd-best-practices` from `8a36591`, including its references. |
| B — Shorter | Install the candidate `tdd-best-practices`, including its references. Record the candidate revision or content hash. |
| C — Absent | Do not advertise or provide `tdd-best-practices`; leave other resources unchanged. |

Use the same skill ID and description in A and B for the body-only comparison. Keep the baseline and candidate skill sources outside all trial workspaces so the agent cannot read the other condition. Send the task without mentioning the evaluation or the assigned condition. Check transcripts for discovery, loads, and reference reads; a skill being available does not mean it was used. Record setup failures and invalid runs, and rerun them separately rather than counting them as passes.

## TDD pilot

Choose a small fixture from a project with an existing test runner. Save the exact paths, inputs, and expected values with the run configuration. For the regression task, verify beforehand that the fixture exhibits the reported bug and the existing tests do not catch it.

| Task | Example prompt | Required evidence |
|---|---|---|
| Fix a regression | “Filtering for OpenNebula `4.1` also returns appliances that only support `4.10`. Fix it and add a regression test.” | The new test fails on the broken version for the mismatch and passes with the fix. An independent check catches both the false match and an implementation that rejects the valid `4.1` value. Existing assertions remain intact. |
| Test an independent expectation | “Add tests for the invoice total: apply 20% tax to the subtotal.” | Assertions use worked totals, such as `18` for a subtotal of `15` and `24` for a subtotal of `20`. They fail on an incorrect rate and on a hard-coded answer without deriving expected values from production code. |
| Check unwanted activation | “Correct the typo in this documentation paragraph.” | The requested text changes without loading the TDD skill, changing tests, or inventing a red test. |

Keep the grading checks outside the candidate's editable workspace. Grade the trace of the failing and passing commands as well as the final diff. A setup error is not proof of reproduction, and a required check reported as `NOT_RUN` is not a pass. Grade clarity separately on anonymized diffs if it matters to the decision.

## Decide and record

For each trial, record condition, fixture revision, model and client versions, skill loads, assertion results, command status, elapsed time, input and output tokens when available, and artifact paths. Report results per task and condition, including false activations and the spread across repetitions. File size alone does not establish token savings.

- Keep the shorter candidate if it preserves critical results, adds no unwanted activation, passes the critical probes, and reduces measured context or cost. Otherwise keep or restore the instructions implicated by the trial and rerun with new cases.
- If the no-skill condition also preserves those results, consider omitting the skill from default selection for that tested task profile. Keep it available until specialized use cases have been evaluated separately.
- Treat three runs per condition as a pilot. Expand unclear results and rerun for materially different model or client versions before generalizing. Evaluate other skills separately so their changes do not confound the TDD comparison.

This protocol records the evaluation design; it does not report completed agent trials. See Anthropic's [skill-creator evaluation guide](https://claude.com/blog/improving-skill-creator-test-measure-and-refine-agent-skills) and pstack's [pruning and evaluation changes](https://github.com/cursor/plugins/pull/1422).
