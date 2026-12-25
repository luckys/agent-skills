# Verification Recipes (`verify-app`)

Project-local verification recipes live alongside the product so agents can drive critical journeys on demand without bloating `AGENTS.md` or duplicating `flow`'s coordination role.

## Project layout

```text
.agents/skills/verify-app/
  SKILL.md                 # Index of critical journeys and how to invoke them
  features/
    <feature-name>.md      # One recipe per critical journey or invariant
```

Keep `SKILL.md` short: state when to load it, list the available feature names, and point to `./scripts/verify feature <name>`.

## Required fields per feature recipe

Each `features/<feature-name>.md` file documents:

1. **Surface and entry point**: the route, CLI command, queue consumer, or UI screen being exercised.
2. **Prerequisites and readiness**: required fixtures, environment variables, in-memory adapters, or running services (and how to tell they are ready).
3. **Action sequence**: the exact steps or inputs used to drive the journey.
4. **Observable assertions**: concrete state, HTTP response, database record, or event assertions that prove the behavior worked (a screenshot or mock call count alone is not enough when durable state matters).
5. **Cleanup**: temporary state or processes to stop while keeping logs/artifacts.
6. **Linked command**: the deterministic command (for example `./scripts/verify feature <feature-name>`) that executes the checks and emits the `schemaVersion: 1` JSON verdict.

## Maintenance rules

- When a route, contract, fixture, or invariant changes, check the affected recipe entries and run them against the real surface.
- Update stale recipes within task scope. If an assertion fails because of a product regression, report the regression instead of weakening the recipe or expected output.
- Adapted selectively from pstack's [`create-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/create-verification-skill/SKILL.md), [`maintain-verification-skill`](https://github.com/cursor/plugins/blob/main/pstack/skills/maintain-verification-skill/SKILL.md), and [`principle-prove-it-works`](https://github.com/cursor/plugins/blob/main/pstack/skills/principle-prove-it-works/SKILL.md).
