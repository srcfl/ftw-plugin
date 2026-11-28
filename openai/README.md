# ChatGPT and Codex package

`package/` is FTW 1.3.2, waiting for the owner to send it to OpenAI's plugin directory. It replaces
the 1.3.0 package sent on 3 November 2026 and the unsent 1.3.1. Since 1.3.0 it changes:

- the icons: FTW's mark, the FTW app's bolt, square and full bleed (see
  [../docs/SUBMISSION.md](../docs/SUBMISSION.md#the-mark));
- the links: all on ftw.energy, and the terms at https://ftw.energy/plugin-terms, which cover every
  assistant (the old `/chatgpt-terms` page stays online);
- one sentence in the long description and the setup guide on what FTW Cloud keeps;
- the setup guide's install steps (from 1.3.1), the repository link and the release notes.

Its 14 files are listed in `SHA256SUMS`, and `scripts/check.py` fails if any file changes.

It differs from the shared plugin at the repository root in four ways: the skills address ChatGPT,
each skill has `agents/openai.yaml`, `plugin.json` carries OpenAI's review cases and release notes,
and `mcp.json` names the server `ftw-cloud` with OpenAI's OAuth settings (dynamic client
registration, four read scopes).

Build the upload ZIP with:

    python3 scripts/build-chatgpt-package.py

Change `package/` only for a new OpenAI submission. Then raise the version and update
`SHA256SUMS`. The field-by-field answers for the portal are in
[../docs/SUBMISSION.md](../docs/SUBMISSION.md#chatgpt-openai-send-132).
