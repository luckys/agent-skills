---
name: design-patterns-best-practices
description: Use when selecting or reviewing GoF, enterprise, Criteria, or Clean Architecture patterns. Compare the current change pressure with a direct solution and assess coupling, interface cost, and fit; use the OOP skill for routine object design.
license: MIT
metadata:
  author: luckys
  version: "1.1.1"
---

# Design Patterns Best Practices

## Pattern Selection Workflow

1. Name the concrete change pressure and show where it appears in the current code.
2. Compare the smallest fitting pattern with a direct implementation or a small extraction. Use a representative caller and a likely change to assess coupling, caller knowledge, and coordination cost.
3. Keep the design that makes the change local without increasing the public surface or making the domain harder to read. Verify the affected behavior from the caller's entry point.

## Warning Signs

- The pattern vocabulary dominates the domain language.
- A simple extraction would solve the problem just as well.
- The pattern creates many classes but leaves the coupling intact.
- Inheritance is used where composition would isolate variation better.
- The team has to understand the pattern before it can understand the business rule.

## References

- Read `references/pattern-fit-evidence.md` when comparing a pattern with a direct solution or checking whether a new seam earns its cost.

- Read `references/pattern-selection-guide.md` for pattern-to-problem mapping.
- Read `references/composition-vs-inheritance.md` for structural trade-offs.
- Read `references/language-examples.md` for an index of language-specific example files (TypeScript, Java, Python, C#, Ruby, PHP, Go, Rust).
- Read `references/go-examples.md` for Go examples (Strategy/State via interfaces, functional options as Builder, channels as Observer, Result via `(value, error)`).
- Read `references/rust-examples.md` for Rust examples (traits as Strategy, enums as State/Visitor, trait objects for DI, Result<T,E>).
- Read `references/behavioral-patterns.md` for Observer, Command, Template Method, Chain of Responsibility, Iterator, Mediator, Visitor, and Memento.
- Read `references/creational-patterns.md` for Builder, Abstract Factory, Factory Method, Singleton, and Prototype trade-offs.
- Read `references/structural-patterns.md` for Proxy, Facade, Bridge, Flyweight, and Adapter — including the Facade vs Adapter distinction.
- Read `references/enterprise-patterns.md` for all 51 PoEAA patterns grouped by category: Domain Logic, Data Source, ORM Behavioral/Structural, Web Presentation, Distribution, Concurrency, Session State, and Base Patterns.
- Read `references/patterns-in-practice.md` for practical heuristics on refactoring toward patterns, Observer lessons, Command Bus, Result pattern, and DI container internals.
- Read `references/implementation-patterns.md` for Kent Beck's micro-level code patterns: naming, composed methods, guard clauses, value objects, lazy/eager initialization, collection accessors, and method objects.
- Read `references/clean-architecture.md` for Clean Architecture layers (Entities, Use Cases, Interface Adapters, Frameworks), the Dependency Rule, Ports & Adapters, Skinny Controllers, and SOLID as architecture enablers.
- Read `references/criteria-pattern.md` for Criteria/query-object decisions, typed predicate ASTs, logical field mappings, backend capabilities, SQL parameterization, joins, pagination, boundary translation, and adapter testing.

## Related Skills

- Use `oop-best-practices` for everyday code quality choices.
- Use `refactoring-best-practices` when applying a pattern inside risky existing code.
- Use `rest-api-best-practices` when applying patterns at the HTTP API boundary (Adapter, DTO, Result, Repository).
- Use `ddd-best-practices` for Aggregate-oriented repository contracts and persistence boundaries.

## Source Influences

This skill is synthesized from ideas emphasized in:

- `Head First Design Patterns`
- `Drive Into Design Patterns`
- `Practical Object-Oriented Design in Ruby` by Sandi Metz
- `Implementation Patterns` by Kent Beck
- [CodelyTV Criteria Pattern course](https://github.com/CodelyTV/design_patterns-criteria-course) (including multi-backend and security counterexamples)
