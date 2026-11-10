# Alchemy for Agents

![Alchemy for Agents — independent AI skills based on Rory Sutherland's Alchemy](assets/github-banner.jpg)

Six practical AI skills based on ideas from *Alchemy* by Rory Sutherland. Use them to reframe a problem, review an offer or experience, question a decision, and design a useful experiment.

Alchemy for Agents is an independent project by Juan Suero. It is not affiliated with or endorsed by Rory Sutherland or his publishers.

## Why this exists

After reading *Alchemy*, I wanted a practical way to bring its ideas into everyday work. My reading notes became six workflows for AI agents: each turns a different kind of decision into questions, possible explanations, and next steps. The book is the project's conceptual source; the workflows, safeguards, and examples are my own applications.

The skills make room for less obvious explanations while distinguishing what the book argues from what is known about your situation and what still needs testing.

## What the skills do

| Skill | Use it when you want to… |
| --- | --- |
| `reframe-brief` | Separate the requested solution from the underlying problem. |
| `audit-automation` | Examine what a process does before automating or removing a step. |
| `review-offer` | Review an offer's scope, value, pricing explanation, and buyer risk. |
| `review-experience` | Find friction and gaps in understanding across a user experience. |
| `design-experiment` | Turn an idea into a bounded test with alternatives and decision rules. |
| `review-decisions` | Examine metrics, incentives, priorities, and lessons from outcomes. |

Start with one relevant skill. For example, attach a proposal and ask:

```text
Use review-offer to review this proposal. Separate facts from hypotheses,
preserve the price and scope, and suggest material improvements. Do not send
or change anything.
```

The instructions are in English; ask for the response in any language. The skills advise and draft; your agent's permissions still govern its actions. The skills need no server, credentials, or MCP connection.

## Installation

The package contains six **skill folders**. Installing them makes the workflows available to compatible agents; it does not create a native plugin listing in every agent. Each complete folder contains a `SKILL.md` and supporting references. Use one copy of each skill per agent to avoid duplicate discovery.

### 1. Get the files

Clone the repository or download and extract its workspace archive. A private repository requires permission and authentication.

```bash
git clone https://github.com/juansuero/alchemy-for-agents.git
cd alchemy-for-agents
```

You need Python 3.10 or later for the installer. On Windows, replace `python3` with `py`. The installer previews changes by default, copies supporting files, and refuses to overwrite a different existing skill.

### 2. Choose your agent

Run these commands **from the cloned repository**. Replace `/path/to/your-project` with the absolute path to an existing project. The first command previews; the second installs. Use only the pair for your agent.

**Codex — project skills** ([official documentation](https://developers.openai.com/codex/skills)):

```bash
python3 tools/install_codex_skills.py --project "/path/to/your-project"
python3 tools/install_codex_skills.py --project "/path/to/your-project" --apply
```

For a user-wide install, omit `--project` to use `~/.agents/skills`. A separate local Codex plugin marketplace route is described in [the installation guide](docs/INSTALL.md).

**Claude Code — project skills** ([official documentation](https://code.claude.com/docs/en/skills)):

```bash
python3 tools/install_codex_skills.py --target "/path/to/your-project/.claude/skills"
python3 tools/install_codex_skills.py --target "/path/to/your-project/.claude/skills" --apply
```

For user-wide Claude Code skills, use `--target "~/.claude/skills"` instead.

**OpenCode — project skills** ([official documentation](https://opencode.ai/docs/skills/)):

```bash
python3 tools/install_codex_skills.py --target "/path/to/your-project/.opencode/skills"
python3 tools/install_codex_skills.py --target "/path/to/your-project/.opencode/skills" --apply
```

For user-wide OpenCode skills, use `--target "~/.config/opencode/skills"` instead. OpenCode also discovers compatible `.agents/skills` and `.claude/skills` locations.

**Cursor — project skills** ([official documentation](https://cursor.com/help/customization/skills)):

```bash
python3 tools/install_codex_skills.py --target "/path/to/your-project/.cursor/skills"
python3 tools/install_codex_skills.py --target "/path/to/your-project/.cursor/skills" --apply
```

For user-wide Cursor skills, use `--target "~/.cursor/skills"` instead. Cursor also discovers `.agents/skills` and compatible Claude skill directories.

### 3. Start a session

Open your project in the agent and start a fresh session. Explicitly select or ask for `review-offer`, then try the example above. Claude Code and Cursor support `/review-offer`; Codex supports selecting the skill or using `$review-offer`. In OpenCode, ask the agent to use `review-offer`. Confirm that the agent actually loads the skill and its references; a plausible answer alone does not prove it did.

**Cloud and remote agents:** files installed on your computer do not automatically appear in a remote environment. Make the skill folders available there using the host's supported mechanism. For example, Cursor can sync personal skills from `~/.cursor/skills` when skill sync for Cloud Agents is enabled; its `~/.agents/skills` folder is not synced that way. See [Cursor's cloud skill guidance](https://cursor.com/help/customization/skills) and the documentation for your host. Claude Code cloud sessions have their own [skill availability rules](https://code.claude.com/docs/en/skills#use-skills-in-cowork-and-cloud-sessions).

These platforms document the standalone skill format, but this project has not been behaviorally tested in Claude Code, OpenCode, Cursor, or every cloud environment. See [validation status](VALIDATION.md).

## How it is built

- `plugins/alchemy-for-agents/skills/` contains the six self-contained skill folders.
- `library/` holds canonical notes copied into the relevant skills at build time.
- `examples/` contains fictional worked examples, currently in Spanish.
- `evals/` contains 30 evaluation inputs that have not yet been run.
- `tools/` and `tests/` contain the build, validator, packaging, and local installer.

To modify the package, read [AGENTS.md](AGENTS.md), then run:

```bash
python3 tools/build.py
python3 tools/validate.py
python3 -m unittest discover -s tests -v
python3 tools/build.py --zip
```

See [installation and updates](docs/INSTALL.md), [design](docs/DESIGN.md), and [evaluation](docs/EVALUATION.md).

## Attribution and license

This project includes brief attributed notes and original applications, not the book, its cover, or its illustrations. It is not a substitute for reading *Alchemy* or an independent review of its research.

Original project material is available under the [MIT license](LICENSE). That license does not grant rights to the book or other third-party material. See [NOTICE.md](NOTICE.md) and the [source index](library/source-index.md).
