# Agent Skills

[![skills.sh](https://skills.sh/b/luckys/agent-skills)](https://skills.sh/luckys/agent-skills)

A curated collection of reusable agent skills for software design, refactoring, verification, and implementation work. Compatible clients advertise skill descriptions and load full instructions on demand, or invoke them explicitly (such as `/skill:flow` in Pi).

## Installation

For a minimal global setup with project-specific symlinks, use the [project bootstrap guide](docs/project-bootstrap.md). Boost analyzes the stack and versions, current and desired architecture, CI, deployment, observability and the complete delivery lifecycle. It prioritizes compatible personal skills, discovers community coverage from the pinned [`midudev/autoskills`](https://github.com/midudev/autoskills) registry, enforces a host blocklist and static security checks, and links verified packages into the project. Coverage and unresolved decisions are recorded and verified.

Install all skills into your project using the [skills CLI](https://www.skills.sh):

```bash
npx skills add luckys/agent-skills
```

Install a single skill:

```bash
npx skills add luckys/agent-skills --skill oop-best-practices
npx skills add luckys/agent-skills --skill refactoring-best-practices
npx skills add luckys/agent-skills --skill design-patterns-best-practices
npx skills add luckys/agent-skills --skill ddd-best-practices
npx skills add luckys/agent-skills --skill infrastructure-design
npx skills add luckys/agent-skills --skill tdd-best-practices
npx skills add luckys/agent-skills --skill fp-best-practices
npx skills add luckys/agent-skills --skill rest-api-best-practices
npx skills add luckys/agent-skills --skill data-migration-best-practices
npx skills add luckys/agent-skills --skill create-rule
npx skills add luckys/agent-skills --skill deterministify
npx skills add luckys/agent-skills --skill create-pull-request
```

Run the command from your project root. Compatible clients pick up `SKILL.md` files from `.agents/skills/` on the next session (or `/reload` in Pi).

> Supported agents: Pi, OpenCode, Codex, Claude Code, Antigravity CLI, Cursor, GitHub Copilot, Windsurf, Gemini, Cline, and [more](https://www.skills.sh).

## Available Skills

### boost

Select and install project resources based on repository evidence and the requested work.

Run `/skill:boost` in Pi, `$boost` in Codex, or `/boost` in OpenCode and Antigravity CLI, from a fresh session in the project directory.

- Analyze languages, frameworks, libraries, declared/resolved versions, toolchains, current/desired architecture and the complete delivery lifecycle
- Discover community skills from the pinned `midudev/autoskills` registry, prioritizing compatible personal skills from `luckys/agent-skills`
- Review content, native client compatibility, manifest hashes, and upstream provenance before installation
- Reject blocked hosts (`surge.sh`, `trycloudflare.com`, `loca.lt`, `lhr.life`, `pinggy.net`, `m1xed.onl`), malicious payload markers, prompt injection, hidden characters, encoded execution, credential or wallet file access, bundled `node_modules`, archives, binaries, and symlinks
- Install verified registry copies, then preview, create, verify, and remove owned project symlinks
- Preserve existing project files, foreign links, and client permissions

### flow

Coordinate software and other deliverables through proportionate discovery, definition, planning, execution, verification, review, delivery, operations, migration, and handoff. Load detailed guidance only for the current kind of work.

Run `/skill:flow` in Pi, `$flow` in Codex CLI, or `/flow` in OpenCode, Claude Code, and Antigravity CLI. With no additional instructions, resume the current authorized task through its next coherent unit and verification.

For example:

- `/flow Prepare an expense summary and reconcile the totals against the source invoices.`
- `/flow Implement the checkout story. A successful retry must return the original order.`

In both cases, Flow loads relevant skills and verifies the actual result against the acceptance criteria. It uses [deliverable-specific checks](skills/flow/references/other-work.md) for research, documents, analysis, design, and operations. It uses the [software workflow](skills/flow/references/software.md), including test-first development where feasible, for changes to software behavior.

For consequential work or when requested, Flow delegates a fresh [independent verification](skills/flow/references/verification.md) using the installed [client profile](skills/boost/references/clients.md#flow-verification). When a material failure exposes a reusable lesson, the [learning loop](skills/flow/references/learning.md) favors a check that catches the original error before adding guidance.

### oop-best-practices

Day-to-day OOP guidance for writing and reviewing clean, maintainable code.

- Naming, object boundaries, and encapsulation
- Tell Don't Ask, Law of Demeter, Object Calisthenics
- Value objects, first-class collections, and primitive obsession
- Value equality/hashing, deep immutability, parsing/normalization, optionality, and persistence mapping
- Message-based design and role-oriented objects
- SOLID principles in practice
- Interface depth, caller knowledge, and the cost of indirection
- Examples in TypeScript, Java, Python, C#, Ruby, PHP, Go, and Rust

### refactoring-best-practices

Safe change guidance for legacy and existing codebases.

- Characterization tests and seam discovery
- Incremental refactoring without breaking behavior
- Splitting large classes and methods
- Sprout, Wrap, and Extract-and-Override techniques
- Decision rules: refactor now vs wait
- Consumer compatibility, caller migration, and restartable data migrations

### design-patterns-best-practices

Pattern selection and application guidance for OO systems.

- All 23 GoF patterns (behavioral, creational, structural)
- All 51 PoEAA enterprise patterns (Transaction Script, Data Mapper, Unit of Work, Repository, Gateway, DTO, Money, Special Case, and more)
- Criteria pattern (composable filters, ordering, pagination)
- Typed Criteria ASTs, backend capability mappings, safe SQL conversion, joins, and stable cursors
- Clean Architecture layers and the Dependency Rule
- Kent Beck's Implementation Patterns
- Evidence for pattern fit and comparison with a direct solution
- Examples in TypeScript, Java, Python, C#, Ruby, PHP, Go, and Rust

### ddd-best-practices

Domain-Driven Design guidance for modeling complex domains.

- Bounded Contexts, Subdomains (Core/Supporting/Generic), Ubiquitous Language
- Aggregates, Entities, Value Objects, Domain Services, Factories
- Aggregate discovery from invariants, lifecycle, cardinality, contention, and transaction boundaries
- Cross-Aggregate consistency, optimistic concurrency, creation vs. reconstitution
- Repository contracts, Repository vs DAO/query service/gateway, mapping, absence, and adapter testing
- Domain Event semantics, granularity, payloads, lifecycle recording, and Integration Event translation
- Typed domain failure ownership, Option vs Result/Either vs exceptions, and exhaustive handling
- Context Mapping (ACL, Open Host Service, Partnership, Shared Kernel, and more)
- CQRS, Event Sourcing, Event Storming, Saga, Outbox/Inbox
- Hexagonal Architecture (Ports & Adapters)
- TypeScript DDD skeleton with base classes and use case structure
- Model evidence, explicit lifecycle transitions, and proportionate decision records

### infrastructure-design

Infrastructure pattern guidance for DDD and hexagonal architecture applications.

- Event bus: in-memory, DB-backed, RabbitMQ with dead-letter exchanges
- Outbox and Inbox patterns for reliable event delivery
- Ordering/versioning, retries, dead-letter replay, idempotency, and Change Data Capture
- Transactions: TransactionalDecorator, placement at use case boundary
- Aggregate optimistic versioning and stale-write conflict handling
- Cache-aside with Redis, cache key strategies
- Database views, materialized views, and MySQL trigger patterns
- Stable operation identity, crash recovery, and coordination of shared invariants

### tdd-best-practices

Test-Driven Development guidance for driving implementation from tests.

- Red-Green-Refactor cycle, the 3 Laws of TDD, FIRST properties
- Test doubles: Dummy, Fake, Stub, Spy, Mock (Meszaros taxonomy)
- London (outside-in) vs Chicago (inside-out) schools
- BDD (Given/When/Then) and ATDD
- James Carr's 15 anti-patterns + Ian Cooper's "TDD, Where Did It All Go Wrong"
- Invariant-first Aggregate tests, atomic failure assertions, deterministic Mothers, concurrency tests
- Value Object contract tests: equality laws, defensive copies, normalization, and round trips
- Domain Event, subscriber, Event Bus, Outbox/Inbox, and CDC contract tests
- Typed error/Result composition, exhaustive mapping, redaction, and unknown-failure tests
- Criteria parser/AST, backend semantics, injection, joins, and pagination traversal tests
- Independent test oracles, defect reproduction, and repository-specific feedback loops
- Examples in TypeScript, Java, Python, C#, Ruby, PHP, Go, and Rust

### fp-best-practices

Functional Programming guidance for writing clean, composable, and predictable code.

- Pure functions, immutability, and referential transparency
- Function composition with `pipe`/`compose`, currying, and partial application
- Algebraic data types: Maybe/Option, Either/Result, sum types (tagged unions)
- Making illegal states unrepresentable with branded types
- Separating pure core from impure shell; dependency injection via function parameters
- Higher-order functions: map, filter, reduce, flatMap, transducers, functors, monads
- Typed trust boundaries, actual partiality, and observably pure local accumulators
- Examples in JavaScript, TypeScript, Python, Haskell, Elm, Clojure, F#, Elixir, Go, and Rust

### rest-api-best-practices

REST API design guidance for building clean, consistent, and consumer-friendly APIs.

- URL naming conventions, resource nesting, and versioning strategy
- HTTP method semantics (safe, idempotent, cacheable) and status code selection
- Request and response design: filtering, sorting, cursor and offset pagination, content negotiation
- Error response formats: RFC 9457 Problem Details and consistent custom envelopes
- Security: JWT, API keys, OAuth 2.0, rate limiting, CORS, and HTTPS enforcement
- CRUD anti-pattern: why task-based APIs (`POST /orders/{id}/cancel`) are more expressive than raw CRUD
- HATEOAS, REST architectural constraints, and API-as-a-product thinking
- Atomic idempotency claims, unknown outcomes, replay authorization, and compatibility
- Examples in TypeScript (Express, NestJS), Python (FastAPI, DRF), Go (Chi), PHP (Laravel), and Java (Spring Boot)

### data-migration-best-practices

Operational data migration guidance for evolving schemas, storage engines, and persisted domain models safely.

- Snapshot watermarks combined with live Outbox, CDC, or event delta capture
- Expand-and-contract online schema changes with rolling-deployment compatibility
- Bounded, idempotent, resumable keyset/range batches and quarantine handling
- Multi-dimensional reconciliation (availability, counts, identities, checksums, and domain invariants)
- Cutover gates, observation windows, and forward-repair versus rollback decisions

### create-rule

Turn a concrete bug, review correction, or recurring mistake into an enforceable check verified against positive and negative controls.

- Select the strongest practical layer: type/schema constraint, static/lint/architecture check, or regression test
- Avoid fragile regular expressions for semantic design judgments
- Require at least one negative (failing) fixture and one positive (passing) control fixture before closing
- Keep mandatory checks runnable outside the agent (CLI, `./scripts/verify`, or CI)

### deterministify

Audit repository docs or a targeted directory to convert written conventions and recurring patterns into deterministic checks with a shrinking baseline.

Run `/skill:deterministify docs` in Pi, `$deterministify` in Codex, or `/deterministify` in OpenCode and Antigravity CLI (`disable-model-invocation: true`).

- Start with a narrow scope and separate explicit conventions from inferred patterns
- Confirm with the maintainer when competing patterns coexist
- Apply a ratchet baseline for legacy debt so new violations fail immediately
- Delegate rule validation to `create-rule`

### create-pull-request

Draft an evidence-backed pull request description, verification summary, and review checklist, separating drafting from publishing.

Run `/skill:create-pull-request` in Pi, `$create-pull-request` in Codex, or `/create-pull-request` in OpenCode and Antigravity CLI (`disable-model-invocation: true`).

- Default to draft mode grounded in actual diffs and observed `PASS | FAIL | BLOCKED` verification output
- Report the verification level achieved (contract, example, property-based, mutation, integration/E2E, or formal check)
- Require explicit separate authorization before running `git push` or `gh pr create`

## Usage

Compatible clients load matching skills on demand from their description, or through explicit commands such as `/skill:flow` in Pi (`boost`, `deterministify`, and `create-pull-request` set `disable-model-invocation: true` so they run only when explicitly invoked).

Example prompts that trigger these skills:

```text
Improve this class design without overengineering it
Refactor this legacy service safely
Should this use Strategy or State?
Replace this type switch with a better object collaboration
Design the Bounded Contexts for this e-commerce domain
How should I structure my Aggregates?
Write tests first for this feature using TDD
What test double should I use here — mock or stub?
Should the event bus use in-memory or DB-backed delivery?
How do I replace this null check with a Maybe type?
Should I use Either or throw an exception here?
Refactor this loop to use map/filter/reduce
Design a REST API for this e-commerce domain
What status code should I return when a business rule fails?
Should I use PATCH or a task-based endpoint here?
```

## Skill Structure

```
skills/<skill-name>/
  SKILL.md          # Main operating instructions and activation trigger (YAML frontmatter)
  references/       # Detailed guidance loaded on demand by the skill
  scripts/          # Optional deterministic automation
```

Each `SKILL.md` has a `description` field in its YAML frontmatter that acts as the activation trigger. The agent reads it to decide whether to load the full skill.

Reference pointers describe when to read each document. Load the relevant references for the current decision rather than the entire reference directory. The instructions preserve the project's language, tools, conventions, and existing contracts.

Use the [skill evaluation protocol](docs/skill-evaluation.md) to compare a shorter skill against the current version and a baseline without it.

## Source Influences

Skills are synthesized from:

- *Domain-Driven Design* — Eric Evans
- *Implementing Domain-Driven Design* — Vaughn Vernon
- *Hexagonal Architecture Explained* — Cockburn & Garrido de Paz
- *Patterns of Enterprise Application Architecture* — Martin Fowler
- *Test Driven Development: By Example* — Kent Beck
- *Growing Object-Oriented Software, Guided by Tests* — Freeman & Pryce
- *Working Effectively with Legacy Code* — Michael Feathers
- *Practical Object-Oriented Design in Ruby* — Sandi Metz
- *Implementation Patterns* — Kent Beck
- CodelyTV repositories (TypeScript DDD skeleton, hexagonal architecture examples, Aggregates, Value Objects, and Repository Pattern courses)
- *Mostly Adequate Guide to Functional Programming* — Brian Lonsdorf (Professor Frisby)
- *Domain Modeling Made Functional* — Scott Wlaschin
- *Grokking Simplicity* — Eric Normand
- *Structure and Interpretation of Computer Programs* — Abelson & Sussman
- fp-ts, Effect-TS, and Ramda library documentation
- *REST API Design Rulebook* — Mark Masse
- *RESTful Web APIs* — Leonard Richardson & Mike Amundsen
- RFC 9457 (Problem Details), RFC 9110 (HTTP Semantics)
- Fran Iglesias — API REST series (franiglesias.github.io)
- Derek Comartin — "CRUD APIs are Poor Design" (codeopinion.com)

Selected operational guidance was also adapted from [Matt Pocock's skills](https://github.com/mattpocock/skills), [Addy Osmani's agent-skills](https://github.com/addyosmani/agent-skills), and [Cursor's pstack skills](https://github.com/cursor/plugins/tree/main/pstack/skills). Each affected skill includes its source links and MIT notices in `references/third-party-notices.md`.

Rule creation, deterministify, and PR drafting workflows were inspired conceptually by [CodelyTV/agent-harness](https://github.com/CodelyTV/agent-harness), adapted for portable Agent Skills clients without client-specific hooks.

The [comparative review](docs/upstream-skill-review.md) explains the overlap, retained and rejected approaches, and validation limits. The [source manifest](docs/upstream-review-sources.json) pins the reviewed revisions and file hashes.
