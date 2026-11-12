# Alchemy for Agents

![Alchemy for Agents — independent AI skills based on Rory Sutherland's Alchemy](assets/github-banner.jpg)

*Alchemy* is a book written by **Rory Sutherland**. Alchemy for Agents is a separate project created by **Juan Suero**: six practical AI skills based on ideas from the book. Use them to reframe a problem, review an offer or experience, question a decision, and design a useful experiment.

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

## Install with your agent

Copy this message into your AI agent:

```text
Read https://github.com/juansuero/alchemy-for-agents/blob/main/INSTALL_FOR_AGENTS.md
and install Alchemy for Agents in my current environment. Identify the
native marketplace installation method if available, or a supported skills
installation otherwise. Tell me what you installed and whether you could
verify that the skills are available.
```

The [agent installation guide](INSTALL_FOR_AGENTS.md) covers Codex, Claude Code, OpenCode and Cursor, plus how to approach other hosts and cloud environments. Your agent will choose a supported method for its environment and ask when the destination or host is unclear.

Codex and Claude Code can add this repository as a plugin marketplace. These examples use the hosts' default scope, which may be user-wide. For example, in a terminal:

```bash
# Codex
codex plugin marketplace add juansuero/alchemy-for-agents
codex plugin add alchemy-for-agents@alchemy-for-agents

# Claude Code
claude plugin marketplace add juansuero/alchemy-for-agents
claude plugin install alchemy-for-agents@alchemy-for-agents
```

Cursor can import a repository marketplace where the feature is available. OpenCode uses a different plugin system; the guide explains the standalone skill route. Native installation depends on access to this repository and the host's current capabilities.

A private repository is accessible only to people or agents with permission. If your agent cannot open the link, give it access through your usual GitHub setup or provide the repository files.

The package provides six standalone skill folders. A skill installation does not necessarily create a native plugin listing. Installation and discovery have not yet been behaviorally verified on every host; see [validation status](VALIDATION.md).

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

This project includes brief attributed notes and original applications, not the book or its original cover artwork. Its generated icon and banner are visually inspired by the supplied book cover. It is not a substitute for reading *Alchemy* or an independent review of its research.

Original project material is available under the [MIT license](LICENSE). That license does not grant rights to the book or other third-party material. See [NOTICE.md](NOTICE.md) and the [source index](library/source-index.md).
