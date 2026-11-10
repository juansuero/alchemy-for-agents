# Installation, updates and distribution

For standalone skills in Codex, Claude Code, OpenCode and Cursor, see the platform-specific steps in the [README](../README.md#installation). These are skill-folder installations; the marketplace plugin route below applies to Codex.

Documentation checked against OpenAI's official pages on **22 October 2026**; account policies, permissions and surfaces can differ. References: [platform sources](PLATFORM_SOURCES.md). The package is a skills-only portable plugin, not a legacy ChatGPT HTTP plugin and not an MCP server.

## 1. Understand the two ZIPs
- Workspace ZIP: edit, test and install locally. It includes `.agents/plugins/marketplace.json` and `plugins/alchemy-for-agents/`.
- Plugin ZIP: the runtime payload; `plugin.json` and `skills/` are at the archive root. It excludes development scripts, evaluation fixtures and project-context templates.

The manifest uses the portable Agent Plugins format documented by OpenAI. Only one manifest is maintained. The OpenAI extension contains display metadata, not tools or authentication. The marketplace's `ON_INSTALL` policy comes from the documented catalog format; it does not add an OAuth requirement to this skills-only package.

## 2. Local standalone skills for Codex
Use the preview-first installer in [START_HERE.md](../START_HERE.md). Python 3.10+ is needed for the helper, not for executing the instruction-only skills. It needs no Python packages and makes no network requests.

Manual alternative: copy each complete directory from `plugins/alchemy-for-agents/skills/` into your user's `.agents/skills/`, or into a project's `.agents/skills/`. Copy the folder, not just SKILL.md, because references must travel with it. Check for existing names first; do not overwrite blindly. Restart or use a fresh session if discovery has not refreshed.

This route does not create a plugin listing. It makes six local skills available to Codex. Invoke one explicitly first, then test indirect Spanish activation. Avoid simultaneous plugin and standalone copies.

## 3. Local plugin marketplace
From this workspace root, the documented authoring command is:
```bash
codex plugin marketplace add .
```
The supplied catalog resolves `./plugins/alchemy-for-agents` relative to the workspace root, not the `.agents/plugins` folder.

Use the local source in the ChatGPT desktop app's Plugins Directory to install/test the package. Refresh/restart the app after changes and verify the installed version. Local-marketplace availability can vary by surface. An installed public plugin and a locally authored package have different distribution paths.

For a trusted project, the documented project-enabled setting is the following. Merge it only into the appropriate existing `.codex/config.toml`; do not replace your configuration:
```toml
[plugins."alchemy-for-agents@useful-irrationality-local"]
enabled = true
```
This is optional configuration guidance, not an action taken by this package. Do not use it to bypass workspace installation policy.

## 4. ChatGPT web/mobile and shared availability
Do not assume that installing local skills or adding a local marketplace uploads them to your ChatGPT account.

OpenAI documents a workspace publishing route for workspace admins: Plugins → Personal → plugin menu → Publish → choose workspace access. That is distinct from public-directory publication. Whether your account exposes it must be checked in the account; a personal subscription does not establish workspace-admin access.

Public directory distribution uses the platform's plugin ZIP submission/review flow and publishing identity checks. The plugin ZIP is a starting payload, not evidence that a submission is approved or that all public listing fields are complete. Review publisher identity, listing metadata, policy URLs if required, examples and applicable guidelines before publishing. Original project material is licensed under MIT, with Juan Suero identified as its author. Book rights remain separate.

Plugin Creator can assist with packaging/import in supported environments, but this workspace does not require it or claim it is connected. Do not add a needless MCP service solely to transport these instructions.

## 5. Updating
The installed local plugin uses a cached copy. Editing this repository or pushing to GitHub does not update that installed copy.

1. Edit the source SKILL.md files and canonical `library/` references or `examples/`.
2. Set a higher `version` in `plugins/alchemy-for-agents/plugin.json`. Use `0.3.0` for this identity change, then increase it for later releases. Preserve the marketplace name `useful-irrationality-local`.
3. From the repository root, rebuild and run the tests. On Windows, use `py` instead of `python` if needed.

```bash
python tools/build.py --zip
python -m unittest discover -s tests -v
```

4. Re-run the affected behavioural evaluation cases in fresh sessions. Structural tests do not establish review quality.
5. Refresh the local installation and inspect the installed version.

```bash
codex plugin add alchemy-for-agents@useful-irrationality-local --json
codex plugin list --marketplace useful-irrationality-local --json
```

6. Restart Codex if the new version has not appeared, then test the affected skill in a new conversation.

Commit and push the reviewed source when you want to share it on GitHub. This is separate from refreshing your local installation. If changes were made on another computer, first pull them into this checkout with `git pull --ff-only` and resolve any local changes before proceeding.

The current marketplace source is a local directory. `codex plugin marketplace upgrade` refreshes Git-backed marketplace snapshots; it does not pull this local checkout. If you later register this marketplace directly from Git, refresh that source before reinstalling.

The build copies `assets/logo.png` into the runtime plugin for its listing and composer icon. Changing the logo requires a plugin version bump, rebuild, and installation refresh. Editing only the GitHub banner does not require a plugin version bump or reinstallation. See [artwork files](../assets/README.md).

For standalone skills, the safe installer deliberately refuses to overwrite changed existing directories. Preserve any edits, move only the six relevant existing directories out of the discovered skill location, and then run the preview and `--apply` again. Do not wipe `.agents/skills`, which can contain unrelated skills. The installer is idempotent for byte-identical copies.

## 6. Troubleshooting
**No skill appears:** confirm the full directory and name, use the correct user/project environment (including Windows vs WSL home paths), refresh discovery and check the host's current documentation.

**Two copies appear:** disable/remove the duplicate installation route, not unrelated skills.

**Spanish request does not activate:** try explicit selection. Then inspect the concise description and run the routing tests before adding more translated keywords.

**References cannot be found:** the complete skill directory must travel together. Run build.py and validate.py; paths are internal to each skill.

**Wrong language:** inspect the explicit task and private project instructions. An English discussion does not authorise translating a Spanish deliverable.

**Agent claims to have executed a review recommendation:** these are advisory instructions, not security controls. Check host permissions, actual tool logs and project policies. Do not mistake suggested copy for an email that has been sent.
