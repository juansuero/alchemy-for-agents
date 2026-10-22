# Maintaining this repository
This repository builds a skills-only review plugin. Do not apply its business reviews to every code maintenance task.
- Edit the six SKILL.md files under plugins/useful-irrationality/skills/.
- Shared references are authored in library/; per-skill references are generated. Edit the canonical file, then run python tools/build.py.
- Worked examples are authored in examples/ and copied by build.py.
- Run python tools/validate.py and python -m unittest discover -s tests -v after changes.
- No raw book chapters, client data, secrets, network services, hooks or runtime scripts belong in the distributable plugin.
- Keep English instructions, multilingual execution and explicit separation between book arguments, hypotheses and project evidence.
- No installation, publishing, licence selection, account changes or pushes are authorised merely by opening this repository.
