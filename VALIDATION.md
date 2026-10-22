# Validation status for version 0.1.0

Executed locally on 22 October 2026 with Python 3.13.1 on Windows. This report covers local checks. Account installation remains unverified.

## Executed checks

- Offline structural validator passes for 6 skills, 30 evaluation inputs, and 52 runtime files.
- All 17 Python unit tests pass.
- Generated references match their canonical notes and examples byte for byte.
- Local Markdown links and marketplace resolution are checked.
- Manifest subtitle validation rejects blank, nonstring, and overlength values. A 30-character subtitle is accepted.
- The local installer dry run lists six skills without writing the destination.
- Installer tests use temporary folders. They cover installation, repeat installation, and aborting on conflicting files before other writes.
- Plugin and workspace ZIP roots and integrity pass. The plugin archive includes its LICENSE and excludes development tools and test fixtures.
- The six SKILL.md instruction files match the original candidate byte for byte. The identity and references change, not the workflows.

The test code is in `tests/test_package.py`. Machine-readable results are in `docs/validation-results.json`.

## Content review boundary

The public candidate replaces the company-specific context with a generic template and uses fictional examples. The detailed source table of contents, working-copy line numbers, hashes, and size inventory are removed. Concise attributed reference notes remain.

No source-book files, artwork, credentials, or identifiable client records were found in the candidate. This is a review of the available project files. The complete source book was not available for a word-for-word comparison, so this review does not establish exhaustive originality or legal clearance.

MIT covers original project material. The license grants no rights to the book or other third-party material. Attribution and independence are stated in `NOTICE.md`.

## Not established

- Automatic skill activation in English or Spanish has not been tested in a fresh host session.
- The 30 behavioural evaluation inputs remain `not_run`. No improvement in decision quality is claimed.
- Installation in Codex or a ChatGPT account has not been verified.
- Official importer or schema-service validation has not run.
- macOS and Linux execution has not been tested for this candidate.
- Public directory eligibility, approval, and listing metadata have not been verified.

Use `docs/EVALUATION.md` for fresh-session behavioural checks after installation.
