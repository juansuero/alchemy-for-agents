# Start here — Useful Irrationality 0.1.1

The workspace ZIP contains the editable toolkit, local marketplace, tests and installer. The plugin-only ZIP contains the runtime package with `plugin.json` at its root. You normally need **the workspace ZIP** to get started.

Nothing in this download has been installed in your account or computer. Choose **one** of the following routes.

## Route A — start using the six skills in Codex locally
This is standalone skill installation, not a ChatGPT account plugin. It is the simplest local route and does not depend on a local marketplace appearing in your interface.

1. Extract `useful-irrationality-workspace-v0.1.1.zip` into a working folder.
2. Open a terminal inside its `useful-irrationality` folder.
3. Run the validator and preview the copy operation.

**Windows PowerShell (Python launcher):**
```powershell
py .\tools\validate.py
py .\tools\install_codex_skills.py
```

**macOS/Linux:**
```bash
python3 tools/validate.py
python3 tools/install_codex_skills.py
```

4. Read the displayed destination. The default is your user's `.agents/skills` directory. The preview changes nothing. To install, run the same installer with `--apply`:

```powershell
py .\tools\install_codex_skills.py --apply
```
```bash
python3 tools/install_codex_skills.py --apply
```

The installer refuses differing existing directories and does not edit `config.toml`. It copies all references with each skill. To restrict the install to one existing project, use `--project "path/to/project"` before adding `--apply`.

5. Start a fresh Codex session. Explicitly select the skill using the skill selector or `$review-offer` in the Codex composer, then try a Spanish proposal. Verify that the selected instructions are actually loaded; generating a plausible response is not proof of activation.
6. Try an indirect Spanish request and a routine debugging request. The latter should not trigger this toolkit.

**Do not simultaneously enable the plugin copy of these same six skills.** Duplicate names can cause ambiguous discovery. To switch routes, remove only these installed skill copies after keeping any local edits, then enable the plugin.

## Route B — install the local plugin
Open this workspace in Codex/Work in the ChatGPT desktop app. The repo marketplace already points at `plugins/useful-irrationality`.

Where the documented CLI marketplace command is available, run from the workspace root:
```bash
codex plugin marketplace add .
```

Restart/refresh the desktop app, select the local source in the Plugins Directory, and install **Useful Irrationality**. Adding a marketplace is discovery, not verification that the plugin is enabled. Start a fresh conversation and test a skill. Do not assume `/plugins` in every CLI version exposes the same local-install interface.

If the local source is not available in your installed surface, use Route A for Codex, or the workspace/public publishing routes described in [INSTALL.md](docs/INSTALL.md). Local files do not automatically sync into a cloud ChatGPT chat or a phone.

## One first request
```text
Usa review-offer para revisar el presupuesto adjunto. Responde en español de España. Señala solo problemas materiales, conserva los importes y el alcance, distingue evidencia de hipótesis y no cambies ni envíes nada.
```

If no proposal is attached, the correct result is to ask for it—not invent a review. A harmless example is in `evals/fixtures/offer-es.md`.

## Make it yours
Use `config/project-context.example.md` as a generic template and add your own context only to private project instructions. Do not overwrite an existing AGENTS.md. Public reusable skills should not contain client names, prices from live agreements or secrets.

## What has and has not been tested
See [VALIDATION.md](VALIDATION.md). Structural and installer tests do not establish actual routing, model quality or availability in your account. Run the fresh-session cases in [EVALUATION.md](docs/EVALUATION.md) before relying on the toolkit broadly.
