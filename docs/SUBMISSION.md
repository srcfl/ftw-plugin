# Directory listings: ChatGPT, Claude and Grok

FTW goes into each assistant's official directory the same way: one MCP server, the same two
skills, the same texts and the same mark. Fredrik decides and signs each submission.
Portal rules were checked on 28 November 2026. The ChatGPT publication status was checked on
8 December 2026.

| Assistant | Official path | What to send | State |
|---|---|---|---|
| ChatGPT and Codex | OpenAI plugin directory, https://platform.openai.com/plugins | `dist/ftw-chatgpt-1.4.0.zip` as a new version of the FTW plugin | [1.3.2 published](https://chatgpt.com/plugins/plugin_asdk_app_6ad607efca7881919ac6f370d834502f) |
| Claude (web, desktop, mobile, Cowork, Claude Code) | Anthropic directory, https://claude.ai/directory/manage | the MCP server as an **MCP connector**, then this repository as a **Plugin bundle**, paired | ready, not sent |
| Grok Bot and Cursor | xAI's form, https://x.ai/bot/marketplace/submit-a-plugin | this repository | ready, not sent |
| Grok (grok.com and the Grok apps) | no listing path yet; the xAI form offers "Grok (coming soon)" | tick it on the same form | waits on xAI |
| Grok Build (terminal) | pull request to https://github.com/xai-org/plugin-marketplace | one catalog entry, below | ready, not sent |

## Shared answers

Use these words in every portal, so FTW reads the same everywhere.

| Item | Answer |
|---|---|
| Name | FTW |
| Plugin id and slug | `ftw` |
| Publisher | Sourceful Labs AB (reg. no. 559382-0458), Kalmar, Sweden |
| One line (Claude, Codex) | Set up FTW, explain home energy and plans, and check equipment health with owner-approved access. (97 characters) |
| Subtitle (ChatGPT, 30 at most) | Home energy setup and insights |
| MCP server | `https://cloud.ftw.energy/mcp?profile=public` (FTW Cloud, Streamable HTTP, OAuth 2.1 with PKCE) |
| Website | https://ftw.energy |
| Documentation | https://github.com/srcfl/ftw-plugin#readme |
| Privacy | https://ftw.energy/privacy (the assistant part: https://ftw.energy/privacy#assistants) |
| Terms | https://ftw.energy/plugin-terms |
| Support | support@sourceful.energy, https://ftw.energy/support |
| License | MIT (this repository); FTW Core keeps its own license |
| Price | free; no purchases or payments |
| Reviewer home | https://review.ftw.energy, see [REVIEW.md](REVIEW.md) |
| Never in git | the reviewer login and the owner's work email; Fredrik types both into the portals at submit |

Example prompts, the same everywhere (ChatGPT takes the first three from the package):

1. Help me install FTW on a fresh Raspberry Pi at home.
2. Explain my current energy flow and the next 24 hours of FTW planning.
3. Diagnose why my FTW battery or inverter is not responding.
4. Show battery history for the last week.
5. Is any equipment unhealthy?

What FTW Cloud keeps, in words every listing may use: assistant access needs FTW Cloud on the box,
and its terms include anonymous project statistics. FTW Cloud keeps a readable copy in memory while
it is on (up to 48 h of history, dropped within a day after the box goes quiet), and none of the
assistant's requests or answers. The company that runs the assistant handles what the tools return
under its own policy. The [privacy notice](https://ftw.energy/privacy) is the full text.

## The mark

One mark everywhere: Planbandet, the word FTW over a band of the next twelve hours. Gold pills
show where the battery gives and blue where it stores. It sits on the app's ground (`#05080F`). The
source is the brand kit's `svg/ftw-icon-bleed.svg`: the square icon, with no rounded corners.
[`assets/mark.svg`](../assets/mark.svg) is our copy. `python3 scripts/render-mark.py` draws it with
headless Chrome and writes:

| File | Size | Used by |
|---|---|---|
| `assets/logo.png` | 512 × 512 | Cursor and Grok Bot logo, Claude plugin `icon`, Claude connector icon upload, Codex `logo` |
| `assets/icon.png` | 96 × 96 | Codex `composerIcon` |
| `openai/package/assets/ftw-icon-512.png` | 512 × 512 | ChatGPT `logo` (same bytes as `assets/logo.png`) |
| `openai/package/assets/ftw-icon-96.png` | 96 × 96 | ChatGPT `composerIcon` (same bytes as `assets/icon.png`) |

What each directory asks for, and why the images look the way they do:

- **OpenAI**: PNG, JPEG, WebP or SVG; square; at least 48 × 48 and at most 4096 px; at most 5 MiB.
  `logo` is required, `composerIcon` is required for Codex, `logoDark` and `composerIconDark` are
  optional. OpenAI sets no rule for background or corners
  ([submission](https://developers.openai.com/plugins/deploy/submission),
  [errors](https://developers.openai.com/plugins/deploy/submission-errors)). The 1.3.x logo was
  wrong because it drew its own rounded tile with black corners inside the square, so ChatGPT's
  round mask showed a tile inside a tile. The new images fill the square edge to edge and let each
  app round the corners. The dark ground reads on ChatGPT's light and dark themes, so the package
  needs no dark variants.
- **Anthropic**: the connector form asks for an icon and gives no size; the plugin takes `icon`
  from `.claude-plugin/plugin.json` and allows PNG
  ([submission](https://claude.com/docs/connectors/building/submission),
  [manifest](https://code.claude.com/docs/en/plugins/manifest-reference#directory-listing-fields)).
- **xAI**: "1:1 SVG or PNG with a background plate" ([form](https://x.ai/bot/marketplace/submit-a-plugin)).
  The ground is the plate.

`scripts/check.py` fails if an image is not a square, opaque PNG from 48 to 4096 px, or if the
package's images differ from the shared ones.

## ChatGPT (OpenAI) submission

Version 1.4.0 replaces 1.3.2, which has been public since 2 December 2026. It changes the skills,
the long description and the release notes. The server has added tools since 1.3.2, and their hints
come from the live server, not the ZIP. For a change to the server alone, open **MCPs** in the
existing listing and check the latest scan. OpenAI scans daily, and the owner can select **Rescan**.
[OpenAI's server update guide](https://developers.openai.com/plugins/deploy/submission#update-to-your-mcp-server)

Sources: [Upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission),
[Plugin submission errors](https://developers.openai.com/plugins/deploy/submission-errors),
[Plugin guidelines](https://developers.openai.com/apps-sdk/app-guidelines).

### Steps

1. Build the ZIP from `main` after this change merges: `python3 scripts/build-chatgpt-package.py`.
   It prints the ZIP's sha256; keep it for the private note.
2. Sign in at https://platform.openai.com/plugins with the OpenAI account that sent 1.3.2, in the
   organization Sourceful Labs AB. Only an owner, or a member with **Apps Management Write**, can
   submit.
3. Open FTW and look at **Review status**. Only one review can run per plugin: if one
   is still in review, cancel it first (or wait for its answer).
4. Select **Upload plugin to make changes**, choose the verified identity Sourceful Labs AB and
   upload `dist/ftw-chatgpt-1.4.0.zip`.
5. **Metadata & Skills**: compare with the table below. Both skill scans must pass.
6. **MCP**: the server and its settings carry over. Select **Reconnect**. FTW Cloud's consent page
   opens; choose **I have an invitation code**, then in another tab sign in at
   https://review.ftw.energy, select **Create read-only invitation** and paste the code. Then
   select **Rescan**. Expect the tools and hints in ftw-cloud's `docs/public-plugin.md`.
7. **Review details**: fill in the reviewer access below. Check that the imported test cases,
   demo recording and release notes are there.
8. Select **Submit for review**, read and tick the attestations, and paste the private note.
9. After approval, open version 1.4.0 and select **Publish plugin**.

### Field by field

| Step | Field | Answer |
|---|---|---|
| Upload | Developer identity | Sourceful Labs AB |
| Upload | Package | `dist/ftw-chatgpt-1.4.0.zip` (14 files, listed in `openai/SHA256SUMS`) |
| Metadata | `name` / version | `ftw` / 1.4.0 |
| Metadata | Display name | FTW |
| Metadata | Short description | Home energy setup and insights (30 of 30) |
| Metadata | Long description | from `openai/package/plugin.json` (at most 4,000 characters) |
| Metadata | Developer name | Sourceful Labs AB |
| Metadata | Category | Other (as reviewed for 1.3.0) |
| Metadata | Example prompts | prompts 1 to 3 above |
| Metadata | Website URL | https://ftw.energy/chatgpt |
| Metadata | Support URL | https://ftw.energy/chatgpt#support |
| Metadata | Privacy policy URL | https://ftw.energy/privacy |
| Metadata | Terms of service URL | https://ftw.energy/plugin-terms |
| Metadata | Logo / composer icon | `./assets/ftw-icon-512.png` / `./assets/ftw-icon-96.png` |
| Skills | Skills | `ftw-setup-guide`, `ftw-energy-assistant` |
| MCP | Server URL | `https://cloud.ftw.energy/mcp?profile=public` (changing it needs OpenAI support) |
| MCP | Authentication | OAuth, client registration DCR (from `mcp.json`) |
| MCP | Default scopes | `ftw.live.read ftw.plan.read ftw.history.read ftw.health.read` |
| MCP | Domain verification | in place: https://ftw.energy/.well-known/openai-apps-challenge answers. Keep it answering when ftw.energy becomes the main site |
| Review | Test cases | 5 positive, 3 negative, imported from the ZIP (OpenAI wants exactly these counts) |
| Review | Demo recording | https://review.ftw.energy/demo/ftw-1.3.0-review.html (from 1.3.0: it shows the old icon and none of the tools added since) |
| Review | Release notes | imported from the ZIP |
| Review | Commerce | No. "The plugin does not offer purchases or process payments." |
| Publication | Countries | none listed, so every country |

### Reviewer access (Review details)

| Field | Answer |
|---|---|
| Login URL | https://review.ftw.energy |
| Username, password | Fredrik types them; never in git, chat or the ZIP |
| Workspace | one simulated home; no household equipment or data |
| Sign-in steps | the text below |

```text
FTW runs on the owner's own computer, so review uses a simulated home at https://review.ftw.energy. It has no household equipment or data.
1. Start the FTW connection in ChatGPT. FTW Cloud's consent page opens.
2. In another tab, sign in at https://review.ftw.energy with the login above.
3. On the consent page choose "I have an invitation code". In the portal, create the invitation that fits the test case and paste its code: "Create read-only invitation" for the read cases, "Allow the simulated charging test" for the charging case, "Create isolated setup invitation" for the setup case. Each code works once, for ten minutes.
4. The connection opens with the rights of that invitation; the grant ends 90 days after the code was made. No email or SMS codes, no MFA, no private network.
Please do not reseed, reset or reconfigure the simulated homes; other reviewers use them.
Guide: https://github.com/srcfl/ftw-plugin/blob/main/docs/REVIEW.md
```

The button names and the 90-day grant come from the review portal's source (`reviewGrant` and
`invitation` in its `owner.go`: `ExpiresAtMs` is now + 90 days, `ClaimUntilMs` now + 10 minutes).
Open the portal once before you paste, to check the live page matches. Its footer still links
`/chatgpt-terms` on ftw.sourceful.energy; point it at https://ftw.energy/plugin-terms.

### Private note on submit

```text
1.4.0 replaces 1.3.2. The MCP server has new tools since the last review: short control of the battery, the solar and a car's battery boost (battery_control, solar_limit, ev_boost), requests that wait for the owner (battery_request, limits_request, device_control_request), settings (cars_edit, alerts_edit, devices_edit, plan_edit, ftw_update), box_add and phone_link, and driver and fault help (driver_lab, community_case, core_fix). Every tool states all three hints; https://cloud.ftw.energy/mcp?profile=public lists them. Control needs its own grant from the home's owner, with a power and time cap, and the box checks every command. The skills and the long description cover the new tools. Reviewer access is unchanged. ZIP sha256: <paste from step 1>.
```

## Claude (Anthropic): connector and plugin

Anthropic lists two things, and asks for both when a plugin points at a server you run: the MCP
server as an **MCP connector**, and this repository as a **Plugin bundle**. Submit the connector
first, then the plugin, from the same Claude organization, then pair them. A listing reaches
claude.ai, Desktop, mobile, Cowork and Claude Code.

Sources, read 28 November 2026:

- [S1] Submit a connector: https://claude.com/docs/connectors/building/submission
- [S2] Connector pre-submission checklist: https://claude.com/docs/connectors/building/review-criteria
- [S3] Authentication for connectors: https://claude.com/docs/connectors/building/authentication
- [S4] Test your connector: https://claude.com/docs/connectors/building/testing
- [S5] Publish to the directory: https://claude.com/docs/directory/publish
- [S6] Submit your plugin: https://claude.com/docs/plugins/submit
- [S7] Plugin pre-submission checklist: https://claude.com/docs/plugins/pre-submission-checklist
- [S8] Plugin manifest reference: https://code.claude.com/docs/en/plugins/manifest-reference
- [S9] Software Directory Policy: https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy
  and Terms: https://support.claude.com/en/articles/13145338-anthropic-software-directory-terms

How review works now [S1][S5]: Anthropic scans each connector and lists it as **Community** by
default. It may move a useful one to **Verified** review, where a person tests each tool; that
reviewer asks for test access by email. Never put a login in the portal [S4]. Each plugin version
gets validation and a security scan, and a person reads a new listing before it goes live [S5].
Escalations: mcp-review@anthropic.com (connectors), directory@anthropic.com (plugins).

### Who submits

- A Claude account on Pro, Max, Ultra, Team or Enterprise; on Team or Enterprise, an Owner. The
  listing belongs to the organization it is sent from, so pick the one Sourceful keeps [S5].
- For the plugin: GitHub connected on claude.ai in that organization, with push rights to
  `srcfl/ftw-plugin`; admin rights too, for the push webhook [S6].

### 1. Test in Claude first

The portal's **Test & launch** step asks you to confirm that you ran every tool [S1][S4].

1. In that Claude account open https://claude.ai/customize/connectors, choose **Add custom
   connector**, name it FTW, paste `https://cloud.ftw.energy/mcp?profile=public` and leave the
   client ID and secret empty.
2. Connect. FTW Cloud's consent page names Claude as "A client FTW Cloud knows, from claude.ai".
   Choose **I have an invitation code**, create a read-only invitation at
   https://review.ftw.energy and paste the code.
3. On the connector's page, **Tool permissions** should list the tools in ftw-cloud's `docs/public-plugin.md`.
4. In a chat, turn FTW on (**+ → Connectors**) and run the example prompts. Then connect again
   with the charging invitation for `ev_charge_now`, `battery_control`, `solar_limit`, `ev_boost`, the
   tools that ask the owner and
   `requests_list`, and with the setup home for the `setup_*` tools.
5. Write the date and results under [Testing](#testing).

### 2. MCP connector, field by field

https://claude.ai/directory/manage → **Submit new** → **MCP connector** [S1].

| Step | Field | Answer |
|---|---|---|
| 1 Connection | Server | choose the FTW custom connector from the test, or paste `https://cloud.ftw.energy/mcp?profile=public`; **Universal URL** |
| 2 Tools | Tools | sync from the server; every tool has `title`, `readOnlyHint` and `destructiveHint`. Nothing should be flagged |
| 3 Listing | Server name (100) | FTW |
| 3 Listing | One-liner (200) | the one line above |
| 3 Listing | Description (2,000) | the text below (1,476 characters) |
| 3 Listing | Categories (1 to 5) | a home or energy category if the list has one, and Productivity |
| 3 Listing | Documentation URL | https://github.com/srcfl/ftw-plugin#readme |
| 3 Listing | Privacy policy URL | https://ftw.energy/privacy |
| 3 Listing | Support contact | support@sourceful.energy |
| 3 Listing | Icon | upload `assets/logo.png` |
| 3 Listing | URL slug (permanent) | `ftw`; if taken, `ftw-energy` (Fredrik decides) |
| 4 Use cases | Primary use cases | see below |
| 4 Use cases | What users need first | see below |
| 4 Use cases | Reads or writes | both |
| 5 Company | Name, website | Sourceful Labs AB, https://ftw.energy |
| 5 Company | Primary contact | [owner's work email, typed at submit] |
| 6 Authentication | Authentication requirement | Always required |
| 6 Authentication | Method | OAuth sign-in. Do not enter a client ID or secret: Claude identifies itself with its client ID metadata document, which FTW Cloud supports, and falls back to dynamic registration |
| 7 Data handling | Underlying API | our own: FTW Cloud and the FTW software on the owner's box, both by Sourceful |
| 7 Data handling | Personal health data | no |
| 7 Data handling | Sponsored content | no |
| 8 Test & launch | Ran every tool | tick only after step 1 above |
| 9 Compliance | Seven acknowledgments | see below; Fredrik reads and ticks |
| 10 Review | Warnings | read them, then submit |

Description:

```text
FTW helps compatible solar, batteries, meters and EV chargers work together through a local controller that the owner runs at home. The Setup Guide helps you install a box, choose supported equipment and commission it. After you start assistant setup on the box and approve separate setup and diagnostic access, Claude can guide the draft, validation, reviewed save and restart through named tools. With the same access and your yes to each change, it can change your cars, alerts, devices and their drivers, what the plan uses and the FTW version. With owner-approved access, the Energy Assistant explains power, battery and car state, history, plans and equipment health. Extra grants enable redacted logs, settings and bounded measurement evidence. Past power trends alone do not prove exact energy or savings. Short control of the battery, the solar and a car's charging needs a matching grant and your request, stays within the power and time you allow, and ends by itself within 30 minutes. Lasting goals, limits, reserves and car schedules wait for owner approval in FTW. The connection provides named tools and no arbitrary API reader, backup export or SSH access. Core keeps final control and safety checks on the box. Assistant access needs FTW Cloud on the box. While it is on, FTW Cloud keeps a readable copy of the home's recent readings, and its terms include anonymous project statistics. Sourceful Labs AB publishes and maintains FTW. No purchases or payments.
```

Primary use cases:

```text
1. Explain a home's live energy: grid, solar, battery, home load and car, with how fresh each reading is.
2. Explain FTW's plan for the next hours and why it charges or discharges the battery.
3. Show past power readings and equipment health, and help find why a device or reading is wrong.
4. Guide setup of a new FTW box: read the draft, ask for missing facts, validate, and save and restart only after the owner confirms.
5. With a separate grant, run the battery, the solar or a car's charging for a few minutes within a cap, or ask for a lasting goal that the owner approves in FTW.
```

What users need first:

```text
An FTW box at home (Home Assistant, or a 64-bit Linux computer such as a Raspberry Pi; install from https://ftw.energy/start) with FTW Cloud turned on. When Claude connects, the home's owner approves it in the FTW app or on the box's own page and picks the rights and how long they last. Reading is the default; control, lasting requests, setup and diagnostics each need their own grant.
```

The seven acknowledgments [S1] and FTW's facts behind each:

| Acknowledgment | Fact |
|---|---|
| Directory guidelines | read [S9] |
| First-party API | FTW Cloud and FTW are Sourceful's own; cloud.ftw.energy and ftw.energy are Sourceful's domains |
| Financial transactions | none; FTW moves no money and takes no payments |
| AI media generation | none |
| Prompt injection | tool descriptions say what each tool does; read tools mark the box's answer as data, not instructions |
| Conversation data | FTW Cloud keeps a readable copy in memory while it is on (up to 48 h of history, dropped within a day after the box goes quiet), and none of the assistant's requests or answers. It reads no chat history, memory or files |
| Public documentation | the README here, https://ftw.energy/start#assistant and the privacy and terms pages |

### 3. Plugin bundle, field by field

https://claude.ai/directory/manage → **Submit new** → **Plugin bundle** [S6]. Run
`claude plugin validate .` first; the portal's **Validate** runs more checks [S7].

| Step | Field | Answer |
|---|---|---|
| Source | Repository | `srcfl/ftw-plugin` |
| Source | Plugin path | empty (the plugin is at the root) |
| Source | Branch or tag | empty, so it follows `main` |
| Listing details | from `.claude-plugin/plugin.json` and README | name `ftw`, display name FTW, version 1.4.0, the one line, icon `./assets/logo.png`, documentation, support, privacy and terms URLs |
| Data handling | Reads or stores personal data | reads the home's energy readings through the FTW connector after the owner approves. The plugin stores nothing. FTW Cloud keeps a readable copy in memory while it is on (up to 48 h of history, dropped within a day after the box goes quiet), and none of the assistant's requests or answers. Anthropic handles tool output under its own policy. |
| Data handling | Sends data elsewhere | no; only the declared connector, `cloud.ftw.energy` |
| Data handling | How long it keeps data | the plugin keeps none; FTW Cloud's copy as above, gone when FTW Cloud is turned off |
| Data handling | Meant for people under 18 | no |
| Compliance | Contact email | support@sourceful.energy |
| Compliance | Four acknowledgements | Fredrik reads and ticks |
| Review and submit | New versions | GitHub push webhook (needs repository admin), or scheduled check |

Then pair the plugin with the FTW connector in the portal. Both point at the same URL, so people
with both see one set of tools.

What validation looks at, checked against this repository [S7][S8]:

| Check | This repository |
|---|---|
| `.claude-plugin/plugin.json` with `name`, `description`, `author`, `version` | yes |
| Name: lowercase, digits, hyphens, not reserved, not taken | `ftw`; whether a short name is free shows only in the portal |
| README of 40 words or more; license | README.md; MIT in `LICENSE` and `plugin.json` |
| No `.DS_Store`, symlinks, submodules or LFS | none committed (`.gitignore` holds `.DS_Store`) |
| Files: text and PNG/SVG only, under 256 KiB, 512 files at most | yes |
| `.mcp.json`: remote server with `type` `http` and an `https://` URL | yes |
| No secrets, launchers, lockfiles or hooks | none |
| README names everything the plugin sends or fetches | "Network and data": only `https://cloud.ftw.energy` |
| `claude plugin validate .` and `--strict` | pass (Claude Code 2.1.330, 28 Nov 2026) |

Other folders ship with the plugin: `openai/` (the ChatGPT package), `.cursor-plugin/`,
`.agents/`, `docs/` and `scripts/` (maintainer scripts no hook or server runs). The checks allow
them.

### Server checks against Anthropic's rules

Checked against the live server on 28 November 2026 and ftw-cloud `main` (2d205cf).

| Rule | FTW Cloud |
|---|---|
| Remote, `https://`, Streamable HTTP [S1] | yes |
| `401` with `WWW-Authenticate: Bearer resource_metadata=…` [S3] | yes, with `scope` set to the four read scopes |
| First `authorization_servers` entry is the issuer [S3] | `https://cloud.ftw.energy` |
| PKCE S256 advertised [S3] | yes |
| CIMD: `client_id_metadata_document_supported` and `none` among token auth methods [S3] | yes; DCR too (`/oauth/register`) |
| Callbacks: `https://claude.ai/api/mcp/auth_callback` and loopback on any port for Claude Code [S3] | accepted (`internal/oauth/clients.go`, `redirectMatches`) |
| Consent page shows the redirect's host [S3] | yes |
| Refresh: `invalid_grant` for a bad token, rotation for public clients [S3] | yes (`internal/oauth/token.go`) |
| Every tool has `title` and `readOnlyHint` or `destructiveHint` [S2] | yes, plus `openWorldHint` (`internal/mcp/tools.go`, `listing`) |
| Read and write split into separate tools [S2] | yes; no catch-all request tool in this profile |
| Tool names at most 64 characters [S2] | longest is `measurement_diagnostics` (23) |
| Errors say what to do next [S2] | most do (`internal/mcp/agent.go`); three short ones do not, see below |
| `resource` equals the URL users enter [S3] | `https://cloud.ftw.energy/mcp`; users enter it with `?profile=public`. ChatGPT and Grok Bot connect with it; confirm in the Claude test |

## Grok (xAI)

What xAI offers on 28 November 2026:

- **Grok Bot and Cursor**: a public form, https://x.ai/bot/marketplace/submit-a-plugin, that lists
  a plugin or MCP server in Grok Bot and Cursor, with "Grok (coming soon)" as a third choice.
  Sending it accepts the [Cursor Marketplace Publisher Terms](https://cursor.com/marketplace-publisher-terms).
- **Grok on grok.com and in the apps**: a catalog of connectors that xAI sets up, and custom
  connectors that each person adds at grok.com/connectors → **New Connector** → **Custom** with a
  server URL ([Connectors](https://docs.x.ai/grok/connectors)). xAI publishes no way for a third
  party to join that catalog. The form's "Grok (coming soon)" box is the only official sign of
  one, so tick it.
- **Grok Build** (xAI's terminal agent): an open plugin catalog. A pull request adds one entry to
  `.grok-plugin/marketplace.json` in https://github.com/xai-org/plugin-marketplace, pinned to a
  commit of our repository ([announcement](https://x.ai/news/grok-plugin-marketplace),
  [contributing](https://github.com/xai-org/plugin-marketplace/blob/main/CONTRIBUTING.md)).
  Grok Build reads `.claude-plugin/plugin.json` and `.mcp.json`.

Until the Grok listing opens, people use FTW in Grok by adding the MCP URL as a custom connector.
FTW Cloud accepts any `https` callback, so Grok's sign-in needs no change on our side.

### Grok Bot and Cursor form, field by field

The form has no sign-in. Character limits: not stated on the page. The numbers in brackets are the
field limits seen in October; keep the answers within them.

| # | Field (limit) | Answer |
|---|---|---|
| 1 | First Name * (40) | Fredrik |
| 2 | Last Name * (40) | Ahlgren |
| 3 | Work Email * (254) | [owner's work email, typed at submit] |
| 4 | Organization Name * (100) | Sourceful Labs AB |
| 5 | Organization Handle * (40, lowercase, no spaces) | `sourceful` (Fredrik's choice; `srcfl` matches GitHub) |
| 6 | Website URL (200) | https://ftw.energy |
| 7 | Logotype URL * (200, "1:1 SVG or PNG with a background plate") | https://raw.githubusercontent.com/srcfl/ftw-plugin/main/assets/logo.png |
| 8 | Where to be listed * | Grok Bot, Cursor and Grok (coming soon) |
| 9 | MCP Server URL or Public GitHub Repository * (200) | https://github.com/srcfl/ftw-plugin |
| 10 | Brief Description * (600) | below |
| 11 | Testing Instructions * (600) | below; Fredrik fills in the login |
| 12 | "I've tested this plugin locally and in-app" * | Grok Bot passed on 30 Oct 2026; tick only after Cursor desktop passes too (see Testing) |

The repository is the better answer to field 9: it carries the MCP address, both skills, the mark,
the terms and privacy links and the license.

Field 10, Brief Description (642 characters):

```text
FTW is Sourceful's open-source home energy software. It runs on the owner's computer at home and reads the meter, solar, battery and EV charger. This plugin connects the assistant to FTW through one remote MCP server (FTW Cloud, OAuth 2.1 with PKCE, named tools) and two skills. It helps install and set up FTW, explains live energy, plans, history and equipment health, and, only with the owner's approval, changes settings and runs the battery, solar and car charging for a few minutes. Reads are the default; control, setup and diagnostics are separate grants. While FTW Cloud is on, it keeps a readable copy of the home's recent readings.
```

Field 11, Testing Instructions (559 characters with the placeholders; keep the username and
password together at 60 characters or fewer):

```text
Simulated home, no real equipment: https://review.ftw.energy
Login: [USERNAME] / [PASSWORD]
1. Add MCP https://cloud.ftw.energy/mcp?profile=public and sign in.
2. On FTW Cloud's consent page pick "I have an invitation code". In the portal click "Create read-only invitation" and paste the code (one use, 10 min).
3. Ask: "How is my home's energy right now?", "Show today's plan", "Battery history last week".
Optional: the charging invitation allows a simulated hold up to 3.7 kW for 15 min.
Steps: https://github.com/srcfl/ftw-plugin/blob/main/docs/REVIEW.md
```

Cursor's publisher terms, checked: free to users (yes), permissive license only (MIT), terms and
privacy shown to users (the pages above), the publisher gives support (support@sourceful.energy),
no training on user data (the plugin terms say FTW Cloud keeps no assistant traffic and Sourceful
does not use it to train AI models), security incidents go to legal@cursor.com.

### Grok Build catalog entry

A pull request from a Sourceful GitHub account to `xai-org/plugin-marketplace` adds this entry,
pinned to the full commit on `main` that carries 1.4.0 (`git ls-remote
https://github.com/srcfl/ftw-plugin.git main`). Then run the repository's
`scripts/generate-plugin-index.py` and `scripts/validate-catalog.py`, as its CONTRIBUTING.md says.
Each later release bumps the `sha`.

```json
{
  "name": "ftw",
  "description": "FTW home energy: install and set up FTW, explain live energy, plans, history and equipment health, and, only with the owner's approval, change settings and run the battery, solar and car charging for a few minutes. One remote MCP server (FTW Cloud) and two skills.",
  "category": "productivity",
  "source": {
    "source": "url",
    "url": "https://github.com/srcfl/ftw-plugin.git",
    "sha": "<full 40-character commit on main>"
  },
  "homepage": "https://ftw.energy",
  "keywords": ["ftw", "ftw energy", "ftw box", "ftw cloud"],
  "domains": ["ftw.energy", "cloud.ftw.energy"]
}
```

## Sign-in for each assistant

FTW Cloud accepts redirect URIs that use https, or http to localhost, 127.0.0.1 or ::1 on any
port, plus exactly one custom-scheme URI: Cursor's `cursor://anysphere.cursor-mcp/oauth/callback`
(byte for byte, since srcfl/ftw-cloud#53). It refuses every other custom scheme. PKCE S256 is
required for all of them.

- Claude (web, desktop, mobile, Cowork): `https://claude.ai/api/mcp/auth_callback`. Accepted.
  FTW Cloud knows Claude's client metadata document and says so on the consent page.
- Claude Code and Codex CLI: a loopback address. Accepted.
- ChatGPT: `https://chatgpt.com/connector_platform_oauth_redirect`. Accepted; the 1.3.0 review
  used it. ChatGPT registers itself. FTW Cloud knows a registration that returns only to that
  address (srcfl/ftw-cloud#77), so the consent page and the app show it as ChatGPT, verified.
- Grok on grok.com: accepted, as long as its callback uses https.
- Grok Bot and Cursor's cloud agents: `https://www.cursor.com/agents/mcp/oauth/callback`. Accepted
  if that is the URI they register.
- Cursor desktop: `cursor://anysphere.cursor-mcp/oauth/callback`. Accepted. The consent page shows
  it as a program on this computer and asks the owner to approve only if they started it.

## Testing

What was really run, and what is still open. Times are Europe/Stockholm.

### Grok Bot: tested, 30 Oct 2026, 14:45–14:55 CET

Run from a Grok Bot session that already had FTW connected through FTW Cloud's OAuth sign-in, as
two connections to a real home (not the reviewer home): the public profile
(`https://cloud.ftw.energy/mcp?profile=public`), and a connection with the owner's diagnostic grant.

| Check | Result |
|---|---|
| List tools, public profile | 27 tools |
| List tools, diagnostic connection | 29 tools: the same 27 plus `api_catalog` and `api_read` |
| `health_get` (public) | OK: version v0.157.3-beta.1, drivers 2 ok / 0 degraded / 0 faulted / 0 offline, meter live, no control block |
| `homes_list` (public) | OK: scopes `ftw.live.read`, `ftw.plan.read`, `ftw.history.read`, `ftw.health.read`; no operations; caps 0 W; grant expiry shown |
| `status` (diagnostic connection) | OK: live grid, solar, battery, car and load readings with sources and ages |
| `plan_get` hours=3 (diagnostic connection) | OK: 15-minute slots with battery and grid power, price and reason codes |
| `api_catalog` (diagnostic connection) | OK: route list, running version and source links |
| Errors | none |

Only read tools were called. No control, goal or setup tool was called. Readings from the home are
not copied here. Not covered: a fresh sign-in from zero, the invitation path on
https://review.ftw.energy, and the two skills' wording in Grok Bot.

### Static checks: passed, 28 Nov 2026

- `python3 scripts/check.py` (with `jsonschema`): "All manifests check out."
- `python3 scripts/build-chatgpt-package.py`: `dist/ftw-chatgpt-1.4.0.zip`, 14 files.
- `claude plugin validate .` and `claude plugin validate . --strict` (Claude Code 2.1.330): passed.
- An unsigned `initialize` to the MCP URL returns 401 with `resource_metadata` and the four read
  scopes; both well-known documents answer with PKCE S256, DCR and CIMD.

### Claude: not yet tested

Run [Test in Claude first](#1-test-in-claude-first) and write the date, the Claude surface and the
result for each tool group here: reads, charging, goal requests, setup.

### Cursor desktop: not yet tested

Fredrik runs this before ticking field 12 of the xAI form:

1. In Cursor desktop, add the plugin from this repository (or add the MCP server
   `https://cloud.ftw.energy/mcp?profile=public` under Settings → MCP).
2. Start sign-in. The browser opens FTW Cloud's consent page. It should name the program as one on
   this computer (`cursor://anysphere.cursor-mcp/oauth/callback`).
3. Pick "I have an invitation code", create a read-only invitation at https://review.ftw.energy
   (or approve your own box), and paste the code.
4. Check that Cursor returns to the app and shows FTW as connected with its tools.
5. In chat, ask "How is my home's energy right now?" and "Show today's plan". Check that `status`
   and `plan_get` answer without errors.
6. Write the date, the Cursor version and the result here.
