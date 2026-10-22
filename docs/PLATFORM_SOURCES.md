# Platform sources

Checked on 22 October 2026. These sources support the packaging and installation mechanics, not the behavioural effectiveness of this toolkit. Public pages were accessed; no user account settings were inspected or modified.

1. OpenAI, **Package your plugin**: https://developers.openai.com/plugins/build/plugins
   Portable manifest; fixed skills directory; OpenAI extension; marketplace paths; local discovery and workspace distinction.
2. OpenAI, **Build skills**: https://developers.openai.com/plugins/build/skills
   SKILL.md metadata, concise workflows, reference resources and testing guidance.
3. OpenAI / ChatGPT Learn, **Build skills**: https://learn.chatgpt.com/docs/build-skills
   Local Codex skill discovery, `.agents/skills`, per-skill selection and plugin distribution.
4. OpenAI, **Upload and submit your plugin**: https://developers.openai.com/plugins/deploy/submission
   ZIP submission, identity/access checks, review and publication of updates.

The portable manifest's `$schema` URI is the schema identifier in OpenAI's documented example. The included validator checks this package's structure and invariants. It is not a downloaded official JSON Schema validator or a substitute for host/submission validation.

No API version, installation privilege, subscription entitlement or current client UI beyond these documented routes has been assumed. Do not assume a local package is automatically available on web/mobile.
