# Alchemy for Agents

![Alchemy for Agents. Independent AI skills based on Rory Sutherland's book Alchemy. A personal project by Juan Suero.](assets/github-banner.jpg)

An independent agent toolkit based entirely on ideas in Rory Sutherland's *Alchemy* (2019).

The six workflows, safeguards, and examples are my applications of the book's ideas. They are not the book's text or an official product by Rory Sutherland.

Instructions are in English. Reviews follow your requested language. [Lee la presentación en español](README.es.md).

## Choose a skill

| Skill | Use it to |
|---|---|
| `reframe-brief` | Separate a requested solution from the problem and competing explanations. |
| `audit-automation` | Examine useful functions and accountability before removing work. |
| `review-offer` | Review scope, price explanation, positioning, and buyer risk. |
| `review-experience` | Inspect onboarding, status messages, friction, and actual task completion. |
| `design-experiment` | Turn an idea into a bounded test with alternatives and decision rules. |
| `review-decisions` | Review metrics, priorities, incentives, and lessons from results. |

Use the smallest relevant workflow. A conventional fix, keeping the current approach, or asking for missing evidence can be the right outcome.

## Try it

Follow [START_HERE.md](START_HERE.md) to preview a local installation, then select a skill in a fresh session. For example, attach a proposal and ask:

```text
Use review-offer to review this proposal. Separate facts from hypotheses,
preserve the actual price and scope, and suggest only material improvements.
Do not send or change anything.
```

The six skill folders can be installed locally in Codex. The portable plugin is in `plugins/alchemy-for-agents/`. See [installation and distribution](docs/INSTALL.md) for the separate plugin route. Enable one copy of each skill.

## How the project works

- `plugins/alchemy-for-agents/skills/` contains the six workflows.
- `library/` contains the canonical reference notes. The build copies selected notes into each skill so it is self-contained.
- `examples/` contains six fictional worked examples in Spanish.
- `evals/` contains 30 evaluation inputs with explicit `not_run` status.
- `tools/` and `tests/` contain dependency-free build, validation, packaging, and local installer tools.
- [The project-context template](config/project-context.example.md) helps you supply private context separately.

The plugin needs no server, MCP connection, credentials, or runtime executable. Your agent's own model, tools, and permission settings still apply. The skills provide advice and drafts, not permission to act.

## Develop and package

Use Python 3.10 or later. Run these commands from the repository root:

```bash
python tools/build.py
python tools/validate.py
python -m unittest discover -s tests -v
python tools/build.py --zip
```

On Windows, use `py` if that is your Python launcher. On macOS or Linux, use `python3` where needed. Archives are written to `dist/` and excluded from Git.

Read [AGENTS.md](AGENTS.md) before editing. Change canonical notes and examples, then rebuild their generated copies. See [design](docs/DESIGN.md), [evaluation](docs/EVALUATION.md), and [validation status](VALIDATION.md).

## Inspiration and license

The ideas in *Alchemy* are the sole conceptual source for this toolkit. The workflows, safeguards, and fictional applications are my own adaptations. They distinguish supplied facts, book claims, hypotheses, and observed results.

This is an independent personal project with no affiliation or endorsement from Rory Sutherland, his publishers, or OpenAI. The book itself, its cover, and its illustrations are not included. The notes are not a substitute for the book or an independent research review.

Original project material is available under the [MIT license](LICENSE). That license does not grant rights to the book or other third-party material. Read [NOTICE.md](NOTICE.md) for attribution and [the source index](library/source-index.md) for reference IDs.
