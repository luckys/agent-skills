# Resource Selection

Search by observed needs. A package manifest can prove the presence of a framework; directory names alone cannot prove DDD, a deployment target, or a requirement for a testing tool. For monorepos, inspect the relevant package manifests instead of applying the root stack to every package. For an empty project, use the requested purpose and ask only about consequential missing choices.

Bootstrap covers the project, not just the next coding task. Review all direct dependencies, languages and runtime versions; distinguish core tools from incidental helpers and unused packages. The inspector provides `capabilities` and `unmapped_dependencies` as discovery hints. Read remaining manifests (including non-Node ecosystems) and representative code yourself; this inventory is not a universal technology detector. Add relevant missing capabilities through `additional_capabilities` with evidence. Installed test runners need tooling coverage as well as testing methodology. Explicit planned tools and architecture need skills compatible with the target, with current and target guidance clearly separated.

Prefer upstream `luckys/agent-skills` for OOP, DDD, FP, patterns, refactoring, REST, infrastructure and TDD when evidence shows a need for that guidance. A folder called `domain` alone is insufficient; inspect aggregates, value objects, ports, invariants and dependency direction. Assess every relevant capability without installing one skill per dependency or lifecycle area.

- If one reviewed or retained skill covers several capabilities, reference it for each one and explain its scope and version fit. Generic TDD guidance does not establish Vitest API or configuration coverage.
- If a project-owned script, runbook, or version-matched documentation already provides the necessary procedure, use `omissions.<capability>` to record why no skill is installed and cite the exact path or command. A runner dependency or a test command alone does not establish that all guidance for the technology is locally available. For a lifecycle area covered this way, record `covered` with the local evidence and omit `resources` if there is no linked skill.
- For an unresolved gap, incompatible release, unused dependency, or explicit exclusion, record that reason. An omission from installation is not an assertion that the capability itself is covered.

## Full lifecycle assessment

Review all twelve areas and record evidence, current state, intended state, skills and gaps:

| Area | Evidence and selection questions |
| --- | --- |
| Requirements | User stories, PRDs, constraints, acceptance criteria, research and planning conventions |
| Architecture | Current boundaries and patterns, desired architecture, ADRs, domain model, integration contracts |
| Implementation | Languages, framework/library versions, runtime, package manager, API and UI design |
| Testing | Unit, component, integration, contract, browser, database, performance and accessibility gates |
| Security | Authentication, authorization, privacy, secrets, dependency/supply-chain checks, threat model |
| CI | Pipeline provider, pinned actions, quality gates, artifacts and credentials |
| Deployment | Production target/provider, runtime constraints, container/serverless/edge, IaC, release and rollback |
| Observability | Logging, metrics, traces, health checks, alerts, SLOs and sensitive-data redaction |
| Operations | Backups/restore, incident handling, runbooks, scaling, reliability and disaster recovery |
| Maintenance | Reviews, refactoring, dependency upgrades, compatibility and technical debt |
| Migrations | Schema/data/API evolution, safe rollout, reconciliation and rollback constraints |
| Documentation | ADRs, onboarding, API docs, operations guides and handoff |

Inspect `.github/workflows`, other CI files, Docker/Compose, IaC, provider configuration and operational docs. Distinguish local services from production deployment. Treat roadmap examples as proposals, not chosen providers. When the target is unknown, record the unresolved choice and cover generic release/operations needs where useful; do not install provider-specific skills speculatively. Observability without a chosen vendor can use portable instrumentation guidance. A documented desired architecture is valid selection evidence even before its code exists. Ask asynchronously about a consequential unknown while continuing independent coverage.

## Source quality

After semantic/version compatibility and personal precedence, compare source authority, maintenance, useful non-overlapping coverage, upstream provenance, the registry's review notes and security status. The autoskills review is advisory, not a guarantee; read candidate contents before choosing. A Vitest 5 skill does not fully cover a Vitest 4 project merely because it appears in the registry. Personal skills are never excluded by a popularity threshold.

Discovery uses two pinned GitHub sources: the personal `luckys/agent-skills` repository and the community `midudev/autoskills` registry (`packages/autoskills/skills-registry`). Run `scripts/resources.py prepare`, then search with `catalog --query <topic>` or `search <topic>`; use `--owner luckys` to restrict results to personal skills. Do not compare the local personal working copy, and do not use skills.sh or `pnpx skills`. Select a compatible personal skill before a community equivalent even when the community skill has more upstream adoption; an alternative from autoskills needs a concrete gap or version/scope incompatibility. The autoskills registry supplies upstream provenance and review metadata for each registered skill.

Every candidate is checked before it enters the catalog or gets installed. The static check rejects hosts on the blocklist defined in `scripts/guard.py` (malicious skill-hosting and tunnel domains and their subdomains), known malicious payload markers, prompt-injection directives, install-time `Action-Required` directives, hidden or bidirectional characters, encoded payload execution, large encoded literals, credential or wallet file access, bundled `node_modules`, archives, executable binaries and symlinks. For registry entries, the manifest file list and every per-file SHA-256 digest must match. Rejected skills are excluded with a warning. Never execute bundled scripts during discovery or installation.

Web UI projects should include a personal design skill when available and suitable, otherwise `frontend-design` from the autoskills registry (upstream: `anthropics/skills`), alongside an appropriate framework skill. React/Vue dependencies, peer dependencies, and component/HTML files are detected by inspect. Record a specific `omissions.frontend-design` reason for an explicit user exclusion, a backend-only scope, an equivalent personal design skill with a different name, or a framework dependency used without a user-facing interface. The installer rejects silent omission; it never adds an unreviewed design skill automatically.

A lifecycle area can use several reviewed skills, and one skill can cover several areas. Global `flow` coordinates lifecycle phases; it does not replace specialist CI, deployment, instrumentation or migration guidance. Assess every area even when no dedicated skill is necessary. Use `unknown` for an unresolved decision, `gap` when a suitable skill cannot be found, or `not-applicable` with evidence. These statuses are visible in the setup report and must not be reported as complete specialist coverage.

Inspect required sibling resources and external skill names. Matt's `implement` assumes TDD and commits; `code-review` assumes configured issue-tracker context and parallel agents. pstack orchestration can assume Cursor-specific rules, runners, and companion skills. Addy's agent profiles use Claude-specific tool names. Choose a portable equivalent or explicitly adapt the instructions and preserve the original attribution before installation. Do not make an incompatible profile appear portable by ignoring its permissions or dependencies.

Portable skills use `install` from the pinned registry snapshot. Cached checkouts are for reading, manifest verification and fingerprinting only. Native profiles and workflows use a separate native-only selection and `link`; those formats are not supported by the skills installer. Raw reference workflows are manually read under `.agents/workflows`, not advertised as native commands. Unsupported Claude/Gemini formats require adaptation first.

Selection example:

```json
{
  "clients": ["codex", "opencode", "antigravity", "pi"],
  "resources": [
    {
      "id": "personal:skill:rest-api-best-practices",
      "reviewed_sha256": "COPY_THE_EXACT_CATALOG_FINGERPRINT",
      "reason": "Existing HTTP contracts need REST design guidance.",
      "discovery": {
        "registry": "luckys/agent-skills",
        "upstream_repository": "luckys/agent-skills",
        "revision": "COPY_THE_PINNED_CATALOG_REVISION",
        "comparison": "Personal compatible coverage takes precedence over equivalent community skills."
      }
    }
  ],
  "additional_capabilities": {"rest-api": "Existing server/api routes expose HTTP contracts."},
  "coverage": {
    "rest-api": {
      "resources": ["personal:skill:rest-api-best-practices"],
      "reason": "Portable HTTP contract guidance fits the existing routes."
    }
  },
  "notes": ["Extend this example with all detected capabilities and twelve lifecycle assessments."]
}
```

For each inspector capability and each `additional_capabilities` entry, provide `coverage.<capability>` with resource IDs and a scope/version rationale, or `omissions.<capability>` with a concrete reason. Include `lifecycle.<area>` for every table row with `status`, `reason`, optional `current`, `target`, `evidence`, and `resources`. The installer verifies these entries before copying any reviewed package. IDs may refer to retained skills only when link targets and content fingerprints still match; include their compatibility rationale. Preserve earlier notes when extending a setup, but replace outdated omissions and assessments. The installer validates declared coverage and integrity; the agent remains responsible for semantic review.

The fingerprint covers supporting files, not just SKILL.md. A selected registry skill must pass the static security check and match the reviewed fingerprint before activation; changed upstream contents or manifest hashes require another review. `install` copies the verified package into `~/.local/share/agent-resources/installed-skills/<repository>/<name>/<content-hash>`, then creates a symbolic link at the project's `.agents/skills/<name>`. This links verified copies, not the personal working directory or review checkout. `skills-lock.json` records the registry source, pinned revision, content hash and upstream provenance. `.agents/resource-lock.json` additionally records versions, review, rationale, link targets, and ownership. `unlink --apply` removes owned unchanged links and their registry records while preserving user changes and the shared package library. Another computer needs the same registry snapshot fetched and links recreated.
