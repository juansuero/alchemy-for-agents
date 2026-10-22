# Design choices

## Task boundaries, not chapters
The six workflows correspond to decisions people actually make. A chapter/concept can inform several workflows. The package is not intended to recite all Alchemy topics on every turn.

Reframe asks what problem to solve; audit examines what a proposed automation could remove. Offer reviews the buying decision; experience reviews what happens during use. Experiment designs prospective evidence; decision review considers accumulated evidence, trade-offs and incentives.

## Progressive resources without fragile cross-skill links
Canonical reference files live in `library/`. The build copies only each skill's selected references into that skill. This creates some archive duplication but avoids depending on plugin-root visibility or another skill being loaded. The validator detects drift. Read common rules first, then relevant topics; do not eagerly load every copy.

## Portable core, private context
Public descriptions are task-oriented with a few Spanish terms, not tied to a specific client or geography. A generic project-context template lives outside the plugin. Real business context belongs in a private project and is never installed globally by the helper.

## Source-derived versus added
Book notes use stable IDs and section references. Evidence labels and the experiment template are toolkit design choices. Most business examples are explicitly fictional applications. No prior exam grade, coaching statement or fluent generated summary is treated as additional evidence.

## Permission boundary
No runtime scripts, hooks, MCP servers, external integrations or credentials are declared. Nevertheless, a host agent may have its own tools. The written review-only rule helps scope behaviour but does not technically sandbox those tools. User approval and the host's permission system remain necessary for consequential changes.

## Deliberately absent
No automatic background scheduler, calendar edits, self-updating memory, exhaustive book RAG, model fine-tuning, production deployments, invented test results or public publishing. These are unnecessary to validate the usefulness of six advisory workflows.
