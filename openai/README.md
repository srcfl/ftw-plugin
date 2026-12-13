# ChatGPT and Codex package

`package/` contains FTW 1.4.0 for [FTW in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ad607efca7881919ac6f370d834502f).
It replaces 1.3.2. Version 1.4.0 changed these items:

- the skills cover the battery, solar, car boost, owner request and settings tools that FTW Cloud
  added in December 2026;
- the skills are the shared ones, word for word, so there is one text to keep right;
- the long description and the release notes.

Its 14 files are listed in `SHA256SUMS`, and `scripts/check.py` fails if any file changes.

It differs from the shared plugin at the repository root in three ways: each skill has
`agents/openai.yaml`, `plugin.json` carries OpenAI's review cases and release notes, and `mcp.json`
names the server `ftw-cloud` with OpenAI's OAuth settings (dynamic client registration, four read
scopes).

Build the upload ZIP with:

    python3 scripts/build-chatgpt-package.py

Change a skill in `skills/` first, then copy it here. Change the package only for a new OpenAI
submission: raise the version and update `SHA256SUMS`. The submission steps are in
[../docs/SUBMISSION.md](../docs/SUBMISSION.md#chatgpt-openai-submission).
