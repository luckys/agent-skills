# Verification Loop

Define the expected result and the check before trusting the output. Use the actual deliverable: a running feature, rendered document, original source, recalculated figure, or observed remote state. Reuse a project-owned runner, feature map, or runbook. For a recurring gap, add the smallest reusable check allowed by the task, with inputs, readiness or prerequisites, actions, expected results, evidence, and cleanup. Prove it against the real workflow before relying on it again.

## Independent verdict

Require independent verification if the user or project requires it or the change has consequential acceptance criteria: for example, money, migration or published contracts, public release, important calculations or claims, or a significant architecture boundary. If the client and task permit delegation, launch one fresh verifier and wait for its result. Use `flow_verifier` in Codex CLI, `flow-verifier` in Claude Code, OpenCode or Antigravity CLI, a fresh read-only child `pi` invocation (`--no-session --no-extensions --no-mcp --no-skills --tools read,grep,find,ls` with `flow-verifier.md`) in Pi, or the equivalent role configured for the current client. Routine, reversible changes can use direct checks by the author.

If the client cannot select the named profile, use a fresh generic subagent under the same verification brief below, provided the task permits the fallback and the available controls satisfy the check. Report that fallback and its controls; never present it as the named profile. In Codex, request a fresh context (`fork_turns: "none"` if the tool exposes it), and leave the agent type unset for the generic fallback. A full-history fork does not qualify.

1. **Freeze the candidate.** Identify the exact artifact and acceptance criteria. Use the Git SHA for a clean committed version, or digests of the relevant saved outputs and inputs for a working copy or non-code deliverable. Include validation inputs that can affect the verdict. Stop editing those inputs while the verifier works. Pass the original request, criteria, locations, baseline when relevant, and permitted ways to check. Treat the implementer's report as a lead rather than proof.
2. **Verify independently.** The verifier did not produce the candidate and must leave it untouched. Run checks with the client's actual isolation and permission controls; a role prompt alone does not enforce read-only access. Inspect sources or exercise the normal entry point, compare baseline and candidate when useful, and name the evidence for each verdict. Never change approval criteria, checks, product data, or delivery state to obtain a pass.
3. **Reconcile and repeat.** Confirm the artifact identity still matches after the check. The implementer fixes confirmed failures within scope and resubmits changed artifacts for affected checks. Discard a verdict when the checked artifact or its relevant inputs change. Stop if requirements conflict, a prerequisite is unavailable, or retries make no progress; report the evidence and exact blocker.

For each criterion report the artifact identity, check, observed result, status, and evidence location. Overall verdict status is `PASS`, `FAIL`, or `BLOCKED` (exit codes `0`, `1`, and `2`). Per-criterion status is `PASS`, `FAIL`, `BLOCKED`, or `NOT_RUN`: `PASS` means evidence establishes the criterion; `FAIL` means a counterexample contradicted it; `BLOCKED` means missing infrastructure, skipped/timed-out checks, or unparseable output prevented a verdict; `NOT_RUN` means no sufficient check was executed. Any required criterion in `BLOCKED` or `NOT_RUN` prevents overall `PASS` and forces `BLOCKED`. If the required independent lane is unavailable, report it separately as `NOT_RUN` even when author checks pass. Neither a favorable opinion nor green CI proves criteria the reviewer or CI did not check.

## Structured verdict contract

When a project exposes a deterministic runner (such as `./scripts/verify`), bind each acceptance criterion to an explicit check ID and command verdict rather than relying on the model's claim of success. Emit JSON matching `schemaVersion: 1`:

```json
{
  "schemaVersion": 1,
  "candidate": "tree:<sha256-prefix>",
  "policy": "sha256:<digest>",
  "status": "BLOCKED",
  "criteria": [
    {
      "id": "ARCH-01",
      "check": "architecture",
      "status": "PASS"
    },
    {
      "id": "FEAT-02",
      "check": "component-tests",
      "status": "BLOCKED",
      "reason": "fixture missing",
      "logPath": "/tmp/vde-verify/project/run/feat-02.log"
    }
  ],
  "artifacts": ["/tmp/vde-verify/project/run/verdict.json"]
}
```

- Exit code `0` corresponds to `PASS`, `1` to `FAIL`, and `2` to `BLOCKED`.
- `candidate` must identify the full working tree (HEAD plus staged, unstaged, and untracked non-ignored files) when uncommitted edits exist.
- `policy` identifies the version or digest of the policy and verifier scripts evaluated. A patch must not weaken its own policy to claim `PASS`.

## Maintain a verification recipe

When a project uses a local verification recipe, follow the layout in [verification recipes](verify-app.md) and check affected entries when routes, inputs, fixtures, or observable outcomes change. Run the recipe against the intended surface. Fix a stale recipe within scope; report a product regression separately rather than updating expected behavior to match the bug. Clean up only the resources started for verification and retain evidence.

Based on the workflow described in pstack's [Verify and ship guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/06-verify-and-ship.md) and [Shipping playbook](https://github.com/cursor/plugins/blob/main/pstack/skills/poteto-mode/playbooks/shipping.md).
