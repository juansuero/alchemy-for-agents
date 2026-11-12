# Installation guide for AI agents

This file is for an AI agent asked to install Alchemy for Agents. The user-facing entry point is [README.md](README.md). The repository contains six standalone skills and marketplace catalogs for Codex, Claude Code and Cursor. A skill installation and a native plugin listing are different outcomes.

## What to do

1. Identify the host, operating system, working environment and the project the user means. If the host or destination cannot be determined, ask the user. Respect any scope the user specifies; otherwise choose a supported host default and report its scope. Marketplace registration and plugin installation may be user-wide. Do not assume a local installation is available in a cloud or remote environment.
2. Obtain this repository in an appropriate local working directory, using an existing checkout if available. Repository access may require authentication while it is private. If access is unavailable, tell the user what is needed; do not ask them to paste credentials into chat.
3. Determine which installation mechanism the host actually supports. Prefer the native marketplace route below when it is available and the user can access it. Otherwise, use the host's documented skills directory. The six complete directories are in `plugins/alchemy-for-agents/skills/`, each with `SKILL.md` and its references. Consult the host's current documentation if its environment or version differs from the mappings below. Do not present folder copying as a native plugin installation.
4. Inspect the destination for existing copies, including copies installed through a plugin. Avoid duplicate skills and preserve any local changes. The included Python installer uses a dry run by default and refuses to overwrite different existing directories. Read its preview before using `--apply`; resolve collisions with the user rather than overwriting them.
5. Install the plugin through the supported marketplace, or install all six complete skill directories into the chosen destination. Python 3.10+ is needed only for the provided standalone skills installer. If Python or filesystem access is unavailable, use the host's supported method or explain the specific limitation.
6. Report the host, scope, path and whether installation succeeded. Where the host permits it, start a fresh session and check discovery or explicit invocation of `review-offer`; otherwise give the user that next step. Distinguish file installation from confirmed discovery and from behavioral evaluation. Do not claim a host or cloud installation worked without observing it.

## Native marketplace routes

These Git-backed commands require access to the repository. Their default scope can be user-wide; if the user wants project-only installation, use a supported project scope or the standalone project skills route instead. Do not run both the marketplace and standalone routes for the same skills.

**Codex** — run in a terminal:

```bash
codex plugin marketplace add juansuero/alchemy-for-agents
codex plugin add alchemy-for-agents@alchemy-for-agents
```

Start a fresh session and confirm the installed plugin appears. If migrating from `alchemy-for-agents@useful-irrationality-local`, inspect the previous installation and disable or remove the old copy after installing the new one. See [OpenAI's marketplace instructions](https://developers.openai.com/plugins/build/plugins).

**Claude Code** — run in a terminal:

```bash
claude plugin marketplace add juansuero/alchemy-for-agents
claude plugin install alchemy-for-agents@alchemy-for-agents
```

In an interactive Claude Code session, the corresponding commands begin with `/plugin marketplace add` and `/plugin install`. Start a new session and check the plugin and skills. See [Anthropic's marketplace guide](https://code.claude.com/docs/en/plugin-marketplaces).

**Cursor:** where repository marketplace imports are available, import `https://github.com/juansuero/alchemy-for-agents` in Cursor's marketplace interface and install Alchemy for Agents. Account, team and administrator settings can affect availability. The repository includes a Cursor marketplace manifest; its import and installation have not yet been verified in a live Cursor environment. See [Cursor's plugin documentation](https://cursor.com/docs/plugins).

**OpenCode and other hosts:** use the standalone skill route below unless you have verified a compatible native package for that host. OpenCode's native plugin mechanism is distinct from this marketplace; this repository does not claim to provide an OpenCode native plugin.

## Standalone skill directories

Paths are directories *containing* the six skill folders. Project paths are relative to the user's project; `~` means the current environment's user home.

| Host | Project scope | User scope | Source |
| --- | --- | --- | --- |
| Codex | `.agents/skills/` | `~/.agents/skills/` | [OpenAI](https://developers.openai.com/codex/skills) |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | [Anthropic](https://code.claude.com/docs/en/skills) |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` | [OpenCode](https://opencode.ai/docs/skills/) |
| Cursor | `.cursor/skills/` | `~/.cursor/skills/` | [Cursor](https://cursor.com/help/customization/skills) |

Cursor and OpenCode also discover some compatible locations such as `.agents/skills`. Check for duplicates before choosing a location. For other hosts, look up their current skill or plugin documentation; do not invent a compatible directory or assume that every agent supports this format.

## Using the included installer

Run from the repository root. Replace the example with the actual absolute destination in the environment being configured. Use `py` on Windows if `python3` is unavailable.

```bash
python3 tools/install_codex_skills.py --target "/absolute/path/to/project/.claude/skills"
python3 tools/install_codex_skills.py --target "/absolute/path/to/project/.claude/skills" --apply
```

The first command is a preview; the second copies files. Despite the installer's name, `--target` accepts an explicit skills directory for other compatible hosts. For Codex project scope, `--project "/absolute/path/to/project"` targets that project's `.agents/skills`. With no target or project, the installer defaults to the current environment user's `~/.agents/skills`.

For the separate Codex local marketplace plugin route, see [docs/INSTALL.md](docs/INSTALL.md). The native plugin route and standalone skill route can expose the same skills twice.

## Cloud and remote environments

Local user folders do not automatically transfer into a cloud agent. Use the host's documented method to make the skills available in the actual execution environment. For example, Cursor can sync personal skills from `~/.cursor/skills` when the user enables cloud skill sync; `~/.agents/skills` is not synced by that mechanism. See [Cursor's guidance](https://cursor.com/help/customization/skills) and [Claude Code cloud skill rules](https://code.claude.com/docs/en/skills#use-skills-in-cowork-and-cloud-sessions). Do not claim support for another host without checking its documentation and the available environment.

## What to tell the user

Summarize what was installed, where, and how to invoke one skill. State whether discovery was actually observed. Mention any remaining user action, such as opening a new session or enabling a host's cloud sync. These workflows provide advice; they do not grant permission to take actions or guarantee a better decision.
