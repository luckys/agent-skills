---
name: create-rule
description: Use when turning a concrete bug, review correction, or recurring mistake into an enforceable type, lint rule, architecture check, or regression test.
license: MIT
metadata:
  author: luckys
  version: "1.0.0"
---

# Create Rule

Convert a concrete failure or review correction into the strongest practical deterministic check. Avoid prose-only reminders when the invariant can be enforced automatically.

## Workflow

1. **Ground the failure.** Record the concrete invalid case, why it is wrong, and the valid alternative. Do not build rules from hypothetical concerns without a reproduced example.
2. **Select the strongest enforcement layer.**
   - **Type, schema, or API constraint:** make the invalid state or call unrepresentable when practical.
   - **Static, lint, or architecture rule:** enforce structural boundaries, imports, or forbidden APIs with a clear remediation message.
   - **Automated regression test:** verify runtime behavior, state transitions, or edge cases.
   - **Documented review example:** keep prose only when the rule depends on semantic judgment that cannot be checked reliably.
3. **Avoid fragile semantic regexes.** Do not encode conceptual design judgments (such as "good aggregate", "clean abstraction", or "proper boundary") as regular expressions. Keep those as short documented examples for human or reviewer inspection.
4. **Verify discrimination before closing.**
   - Run the new check against at least one **negative** fixture (invalid case that must fail with a clear diagnostic).
   - Run the new check against at least one **positive** fixture (valid control case that must pass).
   - If the check fails to separate the two, revise it before marking the rule enforced.
5. **Keep mandatory checks outside the agent.** Wire enforced checks into the repository CLI, `./scripts/verify`, or CI so they fail regardless of which client produced the change. Treat agent-side hooks and warnings as advisory only.

## Conceptual Inspiration

Adapted conceptually from [CodelyTV/agent-harness](https://github.com/CodelyTV/agent-harness) (`create-rule`), generalized for portable Agent Skills clients without client-specific hooks.
