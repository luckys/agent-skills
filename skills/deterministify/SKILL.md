---
name: deterministify
description: Use when auditing repository docs or a targeted directory to convert written conventions and recurring patterns into deterministic checks with a shrinking baseline.
license: MIT
disable-model-invocation: true
metadata:
  author: luckys
  version: "1.0.0"
---

# Deterministify

Audit a narrow slice of a repository and turn durable conventions into automated checks without disrupting ongoing work.

## Workflow

1. **Start small.** Pick a focused scope such as `docs` or a single directory/module. Do not audit the entire repository in one pass.
2. **Separate explicit rules from inferred patterns.**
   - **Written conventions:** stated in `AGENTS.md`, `README.md`, architecture docs, or ADRs.
   - **Inferred patterns:** observed in existing code or tests, not formally documented.
3. **Resolve competing patterns with the maintainer.** If two styles or structures coexist in the same scope, stop and confirm which one is authoritative before encoding a check.
4. **Apply a shrinking (ratchet) baseline for legacy debt.**
   - Record existing violations in a small baseline allowlist or count.
   - Fail immediately on any new violation outside the baseline.
   - Shrink the baseline as legacy files are fixed; never grow it silently to hide regressions.
5. **Implement and verify each rule.** Follow [`create-rule`](../create-rule/SKILL.md) to pick the strongest enforcement layer, avoid fragile regexes for semantic judgments, and verify every new check against at least one negative (failing) and one positive (passing) control example.
6. **Keep enforcement portable.** Ensure every mandatory check runs from the project CLI, `./scripts/verify`, or CI so enforcement works independently of the coding agent.

## Output

Report:

- Scope audited and sources inspected.
- Candidate conventions classified as `enforced`, `ratcheted` (with baseline count), `needs-decision`, or `prose-only`.
- Negative and positive control evidence for each check added.

## Conceptual Inspiration

Adapted conceptually from [CodelyTV/agent-harness](https://github.com/CodelyTV/agent-harness) (`deterministify`), generalized for portable Agent Skills clients without client-specific hooks.
