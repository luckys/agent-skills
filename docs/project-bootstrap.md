# Boost: Analyze, Find, and Install Project Skills

Boost analyzes the project's stack, current and desired architecture, CI, deployment, observability and complete delivery lifecycle. It discovers community skills from the pinned [`midudev/autoskills`](https://github.com/midudev/autoskills) registry, prioritizes compatible personal skills, applies a host blocklist and static security checks, and installs complete relevant coverage as symbolic links. Run it from a fresh client session in the project directory:

| Client | Set up skills | Resume or organize work |
|---|---|---|
| Codex | `$boost` | `$flow` |
| OpenCode | `/boost` | `/flow` |
| Claude Code | — | `/flow` |
| Antigravity CLI | `/boost` | `/flow` |

A bare boost invocation authorizes the complete project setup. Optional text can refine it, for example `/boost preview only` or `/boost focus on frontend development`. Codex uses the `$` skill prefix rather than the deprecated custom slash-prompt mechanism. No additional product brief is required when the repository already exposes its stack.

## What Boost Does

1. Read project instructions, manifests, lockfiles, toolchain configuration, and representative source files. Distinguish declared version ranges from resolved versions and keep monorepo packages separate.
2. Fetch the pinned discovery sources with `prepare`: the personal `luckys/agent-skills` repository and the community `midudev/autoskills` registry. Search them with the local catalog (`catalog` or `search`); no local personal working copy is inspected and `skills.sh` is not used.
3. Read candidate instructions and select by actual stack/version compatibility, required dependencies, and overlap. A suitable personal skill takes precedence over an equivalent community skill. Community candidates come from the `midudev/autoskills` registry and include upstream provenance and advisory review metadata. Framework engineering and visual design are separate capabilities: prefer a suitable personal design skill, otherwise add `frontend-design` from the autoskills registry (upstream `anthropics/skills`) for user-facing web interfaces.
4. Every candidate must pass the static security gate before entering the catalog or being installed: blocked hosts (`surge.sh`, `trycloudflare.com`, `loca.lt`, `lhr.life`, `pinggy.net`, `m1xed.onl` and subdomains), malicious payload markers, prompt injection, hidden characters, encoded execution, credential or wallet file access, bundled `node_modules`, archives, binaries, and symlinks are rejected. Autoskills registry entries must also match the manifest file list and every per-file SHA-256 hash.
5. Install verified registry copies, preview, create, check, and report project symbolic links. The default command configures skills; application development continues through the regular agent or flow.

The wrapper uses staging to avoid partial project changes and verifies copied content against the reviewed package and static checks. It never installs a skill from the personal working directory as a fallback and never uses `pnpx`. Preview does not copy packages or change project resources.

## Global Resources and Storage

The manually managed global resources are `boost` and `flow`. The older global `find-skills` helper is preserved by the restore manifest but is no longer used by Boost discovery. Native system and plugin resources remain managed by their clients.

Existing managed installations can preview and apply the Flow verifier adapters without rerunning the initial cleanup:

```bash
python3 -B skills/boost/scripts/global_setup.py --refresh-links
python3 -B skills/boost/scripts/global_setup.py --refresh-links --apply
```

The refresh preserves foreign files and records the added links in the existing restore manifest. The Claude Code bridge exposes `flow` through its personal skill directory. For verifier profiles and permission differences, see [Client Compatibility](../skills/boost/references/clients.md#flow-verification).

Review checkouts and source catalogs live outside discovery in `~/.local/share/agent-resources/`, or `$XDG_DATA_HOME/agent-resources` when configured. `prepare` initializes `remote-sources.json` with the personal `luckys/agent-skills` source and the `midudev/autoskills` registry source (`packages/autoskills/skills-registry`). The original `~/.agents/resource-sources.json` preserves retired or native resources for explicit advanced use; it is not read by Boost skill discovery.

Verified registry packages are stored by repository, name, and fingerprint in `installed-skills/`. A project receives links such as:

```text
project/.agents/skills/frontend-design
  -> ~/.local/share/agent-resources/installed-skills/midudev--autoskills/frontend-design/<content-hash>
```

`skills-lock.json` records the registry source, pinned revision, content hash and upstream provenance. `.agents/resource-lock.json` records Boost's review, source revision, rationale, target paths, and ownership. The supported clients read the shared project directory. Links require this workstation's verified package library; reproduce the registry snapshot and links on another machine rather than assuming absolute paths work in CI.

## Advanced Commands

Python 3.10 or newer, PyYAML, Git are required. Project manifests for unsupported ecosystems are read directly by the agent; inspection output is an initial inventory, not a claim that every lockfile format is parsed.

```bash
python3 -B ~/.agents/skills/boost/scripts/resources.py inspect --project "$PWD"
python3 -B ~/.agents/skills/boost/scripts/resources.py prepare
python3 -B ~/.agents/skills/boost/scripts/resources.py catalog --query "vue"
python3 -B ~/.agents/skills/boost/scripts/resources.py search "oop" --owner luckys
python3 -B ~/.agents/skills/boost/scripts/resources.py search "vue best practices" --limit 10
```

Inspect requirements, ADRs, deployment/IaC, CI and operational evidence as well as the stack. Distinguish existing code from documented target architecture and unresolved decisions. Review every detected capability, remaining direct dependency and all twelve lifecycle areas in the [selection reference](../skills/boost/references/selection.md). Reuse skills across capabilities and cite existing project procedures when they make a separate installation unnecessary. A generic methodology skill does not replace missing runner or library guidance.

Prioritize compatible personal skills. For community alternatives from the autoskills registry, compare compatibility, scope, source authority, maintenance, upstream provenance and advisory review notes before selecting. Record the observed revision and selection rationale. A Dockerfile proves container packaging, not a cloud provider; missing deployment or telemetry choices remain visible in the report.

Read candidates and write the selection JSON with complete `coverage`, explicit `omissions`, and `lifecycle` assessments, then preview, apply, and verify:

```bash
python3 -B ~/.agents/skills/boost/scripts/resources.py install --project "$PWD" --selection /absolute/path/selection.json
python3 -B ~/.agents/skills/boost/scripts/resources.py install --project "$PWD" --selection /absolute/path/selection.json --apply
python3 -B ~/.agents/skills/boost/scripts/resources.py doctor --project "$PWD"
```

For manual removal:

```bash
python3 -B ~/.agents/skills/boost/scripts/resources.py unlink --project "$PWD"
python3 -B ~/.agents/skills/boost/scripts/resources.py unlink --project "$PWD" --apply
```

Removal affects only owned, unchanged project links and their corresponding registry records; it preserves unrelated skills and verified packages. User-modified links or packages stop removal. Native agents/reference workflows can still use a separate native-only selection and `link`; portable skills are rejected by that local-link entry point.

## Global Migration and Recovery

The earlier global cleanup archived the specialized resources outside automatic discovery. The short names and legacy find-skills helper preserve the original restoration path, recorded in `~/.agents/global-setup.json` under `backup`.

```bash
python3 -B skills/boost/scripts/global_setup.py --restore /absolute/path/to/restore.json
python3 -B skills/boost/scripts/global_setup.py --restore /absolute/path/to/restore.json --apply
```

Restoration refuses changed managed links/configuration, missing backups, and collisions. The archive remains a reusable library; deleting it removes the retired resources. Do not rerun the initial cleanup to refresh project skills.

Run behavior checks from the repository root with `python3 -B -m unittest discover -s tests`. Native discovery and real remote installations are checked separately from mock-backed filesystem behavior. The [review](global-resource-review.md) records compatibility and validation limits, and [client details](../skills/boost/references/clients.md) explain native paths.
