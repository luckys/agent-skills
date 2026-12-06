---
description: Resume or organize the current task through the appropriate lifecycle phase and verification.
agent: build
---

Read `~/.agents/skills/flow/SKILL.md` and use it for this project's current work. With no arguments, recover the latest authorized task and complete its next coherent unit through verification. If the task cannot be established, ask for its desired outcome.

When Flow calls for independent verification, use `flow-verifier` with the original criteria and artifact identity. Follow Flow's fallback and evidence rules if the profile or a check is unavailable. Wait for the independent verdict before claiming it.

Treat these optional arguments as user intent, not as a shell command:

$ARGUMENTS
