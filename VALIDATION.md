# Validation status for version 0.4.1

On 12 November 2026, the structural validator and all 19 unit tests passed for version 0.4.1. Claude Code validated the 0.4.1 marketplace and plugin manifests, and previously installed version 0.4.0 from the local marketplace using an isolated configuration. Codex CLI installed and enabled 0.4.1 locally. These checks do not verify installation from GitHub, visual display, behavior in a model session, or Cursor marketplace import.

## Historical checks for version 0.1.1

The following checks were executed on 22 October 2026 against version 0.1.1 with Python 3.13.1 on Windows. They are historical results.

- Offline structural validator passes for 6 skills, 30 evaluation inputs, and 53 runtime files.
- All 18 Python unit tests pass.
- Generated references match their canonical notes and examples byte for byte.
- Local Markdown links and marketplace resolution are checked.
- Manifest subtitle validation rejects blank, nonstring, and overlength values. A 30-character subtitle is accepted.
- Both manifest icon paths reference the bundled logo, which matches `assets/logo.png` byte for byte. Tests reject missing or stale copies, incorrect paths, and extra PNG files. The build repairs missing or stale copies.
- Codex CLI reports version 0.1.1 installed and enabled. Both icon paths and the PNG bytes in its installed cache match the source package.
- The local installer dry run lists six skills without writing the destination.
- Installer tests use temporary folders. They cover installation, repeat installation, and aborting on conflicting files before other writes.
- Plugin and workspace ZIP roots and integrity pass. The plugin archive includes its LICENSE and logo, resolves both manifest icon paths, and excludes development tools and test fixtures.
- The six SKILL.md instruction files and their references match version 0.1.0 byte for byte. This update changes plugin metadata and artwork.

The test code is in `tests/test_package.py`. Machine-readable results are in `docs/validation-results.json`.

## Content review boundary

The public candidate replaces the company-specific context with a generic template and uses fictional examples. The detailed source table of contents, working-copy line numbers, hashes, and size inventory are removed. Concise attributed reference notes remain.

No source-book files, original cover image, credentials, or identifiable client records were found in the candidate. Generated artwork visually inspired by the book cover is included; its distribution rights have not been cleared. This is a review of the available project files. The complete source book was not available for a word-for-word comparison, so this review does not establish exhaustive originality or legal clearance.

MIT covers original project material. The license grants no rights to the book or other third-party material. Attribution and independence are stated in `NOTICE.md`.

## Not established

- Automatic skill activation in English or Spanish has not been tested in a fresh host session.
- The 30 behavioural evaluation inputs remain `not_run`. No improvement in decision quality is claimed.
- Upload or installation through a ChatGPT account has not been verified.
- Icon display in Codex has not been visually checked.
- Official importer or schema-service validation has not run.
- macOS and Linux execution has not been tested for this candidate.
- Public directory eligibility, approval, and listing metadata have not been verified.

Use `docs/EVALUATION.md` for fresh-session behavioural checks after installation.
