# Client Compatibility

Initial compatibility verified on 2026-10-11 against Codex 0.162.1, OpenCode 1.19.0, and Antigravity CLI (agy) 1.2.14. Short names were installed and OpenCode 2.0.27's interactive command menu was checked on 2026-10-13. Pi 1.11.0 (`@earendil-works/pi-coding-agent`) was verified on 2026-12-25. Recheck native documentation after CLI upgrades.

| Resource | Codex | OpenCode | Antigravity CLI | Pi |
|---|---|---|---|---|
| Project skills | `.agents/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md` or `.pi/skills/<name>/SKILL.md` |
| Personal global skills | `~/.agents/skills` | `~/.agents/skills` | `~/.gemini/antigravity-cli/skills` | `~/.agents/skills` or `~/.pi/agent/skills` |
| Project agents | `.codex/agents/*.toml` | `.opencode/agents/*.md` | `.agents/agents/*.md` | None built in (extensions or child `pi` CLI) |
| Personal global agents | `~/.codex/agents` | `~/.config/opencode/agents` | `~/.gemini/config/agents` | `~/.pi/agent/extensions` (TypeScript extensions) |
| Project workflow entry | A skill or explicit reference | A skill or `.opencode/commands/*.md` | A skill; legacy workflow indexing is being retired | `/skill:<name>` or an extension command (`/verify`) |

The global Antigravity skill and agent directories differ. Its IDE global skills use `~/.gemini/config/skills`, which is not the CLI path. Centralize source material under `.agents` and bridge only paths the installed tools actually discover. There is no common native agent format across all four clients.

Invocation from a project:

- Codex: `$boost` for setup and `$flow` for the current task. Custom slash prompts are deprecated and use `/prompts:<name>`; do not claim bare `/boost` or `/flow` is registered in Codex.
- OpenCode: `/boost` for setup and `/flow` for the current task. The command wrappers use the `boost` primary agent and the regular `build` agent respectively, so flow does not remain constrained to setup.
- Antigravity CLI: `/boost` and `/flow` are exposed from the two globally linked skills through its automatic slash-command conversion.
- Pi: `/skill:boost` for setup and `/skill:flow` for the current task. `boost` sets `disable-model-invocation: true` so Pi reserves setup for explicit manual invocation while advertising `flow` and project skills on demand.

OpenCode's two command files are thin wrappers; maintained behavior lives in the shared skills. Existing project context files keep their client-specific precedence; bootstrap does not replace them.

OpenCode 2 keeps the same Markdown command directories and portable skill compatibility paths. Its root CLI no longer accepts `--agent` or `--pure`; select an agent through `/agents`, and use `opencode debug agents` for profile discovery. Before selecting a legacy OpenCode profile, review its V2 migration requirements, especially `permission` versus `permissions` and renamed actions. A supported file location does not prove that every profile field is compatible.

## Flow verification

| Client | Entry | Independent verifier | Execution controls |
|---|---|---|---|---|
| Codex CLI | `$flow` | `flow_verifier` in `~/.codex/agents/` | Inherits the parent sandbox and permission mode; the profile instructs it to avoid writes. |
| Claude Code | `/flow` | `flow-verifier` in `~/.claude/agents/` | Allows inspection and Bash checks under the session's permissions; editing and delegation tools are not listed. |
| OpenCode | `/flow` | `flow-verifier` in `~/.config/opencode/agents/` | Denies editing and delegation tools and asks before shell execution. |
| Antigravity CLI | `/flow` | `flow-verifier` via `~/.gemini/config/agents/` | Limited tool list with sandboxed command execution policy; inherits workspace restrictions. |
| Pi | `/skill:flow` | Fresh child `pi` (`--no-session --no-extensions --no-mcp --no-skills --tools read,grep,find,ls`) or `/verify independent` | Enforces read-only built-in tools without write, edit, or bash access; report `NOT_RUN` if no isolated verifier is configured. |

Use the native subagent or isolated read-only child invocation to verify the exact artifact when the task calls for independent evidence. For an executable check, use a disposable candidate or an authorized test environment under the client's actual controls. An unavailable verifier or blocked check is `NOT_RUN`, not an independent pass. The same [learning loop](../../flow/references/learning.md) applies in each client.

Codex CLI 0.173.0 advertised the installed named profile but rejected its launch in a local smoke test. Flow can fall back to a fresh generic subagent if the task and session controls permit it. The fallback uses the [same verification brief](../../flow/references/verification.md) and reports the actual role used.

Claude Code sources: [subagents](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills).

Pi sources: [CLI](https://docs.earendil.com/pi/latest/cli), [skills](https://docs.earendil.com/pi/latest/skills), [extensions](https://docs.earendil.com/pi/latest/extensions).

Sources: [Codex agents](https://developers.openai.com/codex/subagents/), [Codex app-server](https://developers.openai.com/codex/app-server/), [Codex custom prompts](https://developers.openai.com/codex/custom-prompts/), [OpenCode skills](https://opencode.ai/docs/skills/), [OpenCode agents](https://opencode.ai/docs/agents/), [OpenCode commands](https://opencode.ai/docs/commands/), [Antigravity skills](https://www.antigravity.google/docs/skills), [Antigravity agents](https://www.antigravity.google/docs/subagents), [workflow migration](https://www.antigravity.google/docs/migration/workflows-to-skills/).

Current OpenCode 2 sources: [commands](https://dev.opencode.ai/v2/docs/commands/), [skills](https://dev.opencode.ai/v2/docs/skills/), [migration](https://dev.opencode.ai/v2/docs/migrate-v1/).
