# FTW plugin

[FTW](https://ftw.energy) is Sourceful's open-source home energy software. You run it yourself,
in Home Assistant or on a 64-bit Linux computer such as a Raspberry Pi. It reads your meter,
solar, battery and EV charger, keeps the history and plans when to charge and discharge. The
source is at [srcfl/ftw](https://github.com/srcfl/ftw).

This plugin connects an AI assistant to FTW: ChatGPT, Codex, Claude, Claude Code, Grok, Grok Bot
and Cursor. It helps you install and set up FTW, explains your home's energy flow, plans, history and
equipment health. Only with your approval in FTW it changes settings, runs the battery, the solar and
the car charger for a few minutes, and asks you for lasting changes.

## What it holds

- One remote MCP server at `https://cloud.ftw.energy/mcp?profile=public` (FTW Cloud). Sign-in uses
  OAuth 2.1 with PKCE. The assistant registers itself through a client metadata document or
  dynamic client registration. No keys or secrets live in this plugin.
- Two skills:
  - `ftw-setup-guide`: install, migrate, commission and connect FTW, even before any home is
    connected.
  - `ftw-energy-assistant`: read live energy, plans, history and health; diagnose problems;
    short control of battery, solar and charging; settings; requests the owner approves; and the
    safety limits that apply.
- FTW's mark, Planbandet (the word FTW over a band of the next twelve hours), in `assets/`.

## How access works

Nothing reaches the assistant until the home's owner approves it in FTW, on the box's own page or in
the FTW app. Default access is four read scopes (live, plan, history, health). Control, setup and
diagnostics are separate grants with their own limits and expiry. Lasting control, such as a new
charging goal or power limit, waits for the owner to confirm in FTW. The owner can end access in FTW at any time.
The public connection has no arbitrary API reader, backup export or SSH access, and cannot return
tokens or signing keys. Core on the box keeps final control and its safety checks.

## Install

The MCP address is the same everywhere: `https://cloud.ftw.energy/mcp?profile=public`. Each
assistant opens FTW Cloud's sign-in page; you then approve the assistant in FTW.

| Assistant | How |
|---|---|
| Grok Bot | Ask Grok Bot to connect FTW at the address above, then approve the connect card. Once FTW is in the marketplace, install it from there. |
| Grok (grok.com and the apps) | grok.com/connectors → New Connector → Custom, with the address above. |
| Cursor | From the Cursor Marketplace once listed. Until then, copy this repository to `~/.cursor/plugins/local/ftw` and reload the window, or add the address as an MCP server. |
| Claude Code | `/plugin marketplace add srcfl/ftw-plugin`, then `/plugin install ftw@ftw`. Or `claude mcp add --transport http -s user ftw "https://cloud.ftw.energy/mcp?profile=public"` for the server alone. |
| Claude (web, desktop, mobile) | Install FTW from the directory once Anthropic has listed it. Until then, Customize → Connectors → Add custom connector, with the address above and no client ID. |
| ChatGPT | Follow [Connect ChatGPT to FTW](docs/chatgpt-home-assistant.md#connect-chatgpt-to-ftw) for the plugin, a custom connection, and missing tools. |
| Codex | `codex plugin marketplace add srcfl/ftw-plugin`, then `codex plugin add ftw@ftw` (or `/plugins` inside Codex). Or `codex mcp add ftw --url "https://cloud.ftw.energy/mcp?profile=public"`, then `codex mcp login ftw`. |

## Troubleshoot a Home Assistant charger

If you use FTW in Home Assistant and the charger is missing or shows no readings, start with
the assistant. [Connect ChatGPT and check a Home Assistant charger](docs/chatgpt-home-assistant.md)
covers the owner approval, driver settings and how the assistant tests and keeps a driver fix.

## Network and data

The plugin talks only to `https://cloud.ftw.energy`. The assistant's requests and your box's
answers pass through FTW Cloud, which keeps none of them. Assistant access needs FTW Cloud on the
box; while it is on, FTW Cloud keeps a readable copy of your home's recent readings in memory (up
to 48 hours of history, dropped within a day after the box goes quiet), and its terms include
anonymous project statistics. The [privacy notice](https://ftw.energy/privacy#assistants)
has the details, and the [plugin terms](https://ftw.energy/plugin-terms) apply. What you let the
assistant read goes to the company that runs the assistant, under its own privacy policy.

Support: support@sourceful.energy or [ftw.energy/support](https://ftw.energy/support).

## Files

| File | Read by |
|---|---|
| `plugin.json`, `mcp.json` | Agent Plugins format: Cursor, Grok Bot, Codex, VS Code and others |
| `.cursor-plugin/plugin.json` | Cursor Plugins format: Cursor Marketplace, Grok Bot |
| `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.mcp.json` | Claude Code, Grok Build |
| `.agents/plugins/marketplace.json` | Codex marketplace |
| `skills/` | all of the above |
| `assets/` | the mark: `mark.svg` (source), `logo.png` (512 px) and `icon.png` (96 px) |
| `openai/` | the ChatGPT package exactly as sent to OpenAI, see [openai/README.md](openai/README.md) |
| `docs/` | the directory submissions for ChatGPT, Claude and Grok ([SUBMISSION.md](docs/SUBMISSION.md)) and the reviewer guide ([REVIEW.md](docs/REVIEW.md)) |
| `scripts/check.py` | checks every manifest and image; CI runs it on each pull request |
| `scripts/build-chatgpt-package.py` | builds the ChatGPT upload ZIP |
| `scripts/render-mark.py` | draws the PNGs from `assets/mark.svg` with headless Chrome; run by hand |

## License

MIT, see [LICENSE](LICENSE). FTW itself and FTW Cloud keep their own licenses; this repository holds
only the plugin files, no FTW code.
