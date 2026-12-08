# ChatGPT and Codex package

`package/` contains the [published FTW 1.3.2 plugin](https://chatgpt.com/plugins/plugin_asdk_app_6ad607efca7881919ac6f370d834502f).
It replaced the 1.3.0 package sent on 3 November 2026. Version 1.3.2 changed these items:

- the icons: FTW's mark, Planbandet, square and full bleed (see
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
`SHA256SUMS`. The 1.3.2 submission record is in
[../docs/SUBMISSION.md](../docs/SUBMISSION.md#chatgpt-openai-132-submission-record).
