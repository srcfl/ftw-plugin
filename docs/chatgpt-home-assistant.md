# Connect ChatGPT and check a Home Assistant charger

Open **FTW** from the Home Assistant sidebar. Use **Settings → Access**
to check that FTW Cloud is on and to approve the assistant. The FTW
screen inside Home Assistant uses your Home Assistant sign-in.

## Connect ChatGPT to FTW

Open [FTW in the ChatGPT plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6ad607efca7881919ac6f370d834502f).
Try this question in a chat with **@FTW**.

> Can you reach my FTW box and see my charger? Check why it stopped.
> Tell me what you can read and what I can do next. Leave my settings alone.

The assistant should tell you whether the box answered, when it last
heard from the charger and which checks it could run. It may see the
current power but lack access to settings. **Settings → Access** shows
what you have allowed. You can also check the charger in FTW yourself.

If you already see live readings, skip the custom connection steps.
Go straight to [the charger settings](#check-the-zappi-mqtt-settings).

## If ChatGPT cannot find FTW

If a tool is missing, try a new chat with **@FTW**. ChatGPT's plugin
directory updates tool lists through review.
[OpenAI's plugin update guide](https://developers.openai.com/plugins/deploy/submission#update-to-your-mcp-server)

A workspace that allows custom MCP writes can scan the current public
FTW tools directly. OpenAI documents full access on ChatGPT web for
Business, Enterprise and Edu. Your workspace may require an admin or
owner to add the connection. Pro custom connections use read and fetch
permissions. [OpenAI's custom connection guide](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)

1. In ChatGPT on the web, open **Plugins → + → Add custom MCP server**.
   Name it **FTW**, enter `https://cloud.ftw.energy/mcp?profile=public` and
   select **OAuth**. Select **Create as a plugin** and review the tools it
   discovers. In the older settings screen, choose **Apps → Create → Scan
   Tools**. For an existing custom connection, open it in **Plugins** and
   select **Refresh**. If your workspace shares a fixed tool list, ask the
   workspace admin to refresh and enable the new tools. [OpenAI's test and refresh guide](https://developers.openai.com/plugins/deploy/connect-chatgpt)
2. Follow the sign-in page and approve the connection in FTW. When you
   ask the assistant to change or diagnose setup, the assistant can ask
   for separate access. Review that request in **Settings → Access** in
   FTW. Keep passwords, approval codes and API keys out of the chat.
3. Start a new chat, select **@FTW**, and write “My Zappi is in Home
   Assistant. Check the MQTT settings and show what is missing before
   making changes.” The assistant can check access. It needs your permission
   to read diagnostics to verify which device the charger uses. If you see
   `driver_lab` in the tool list, the assistant can also test a driver fix
   after asking you.

## Check the Zappi MQTT settings

1. Confirm that Home Assistant's myenergi integration shows the charger.
   In FTW, open **Settings → Devices**, find **Charger (Home Assistant
   MQTT)** under **Add from catalog**, and choose **Add selected**. If it
   is missing, choose **Look for more drivers** to refresh the signed
   catalogue. [Published driver catalogue](https://github.com/srcfl/device-drivers/releases/tag/drivers-stable)
2. Open the added driver's settings. Enter the MQTT broker used by Home
   Assistant and give FTW the same two topics as the automations. Use
   **MQTT state topic** for readings (for example
   `ftw/charger/zappi/state`) and **MQTT command topic** for commands
   (for example `ftw/charger/zappi/command`). Use different topics.
   **Home Assistant automation examples** in the driver settings links to
   the two automations. [Zappi automation examples](https://github.com/srcfl/device-drivers/blob/main/docs/home-assistant-charger.md)
3. Enter **Max current per phase (A)** using the limit set on your Zappi.
   Set **Charging phases** for your installation. Enable **Start and
   stop only** if the integration uses **Fast** and **Stopped**. FTW logs
   the two topic fields and max current as `state_topic`, `command_topic`
   and `max_a`. If your FTW screen lacks these fields, update **FTW (beta)**
   in Home Assistant and open the driver again. Keep the broker login
   in the FTW settings. [Driver and loadpoint settings](https://github.com/srcfl/device-drivers/blob/main/docs/home-assistant-charger.md#ftw)
4. Check that the charging point uses the name of the driver you added,
   then look for fresh readings from the state automation. A broker
   connection alone does not establish that the driver receives charger
   readings. In **Settings → Chargers**, check that FTW has selected the
   right device before you add it. Keep the device if you see an error.

## Why the charger can wait at 0 W

If your automation only starts and stops the charger, FTW needs room for
the full step on every charging phase. Other loads can keep it waiting.
A start request alone cannot tell you that the car is drawing power.

On versions that offer **Check charging**, open **Settings → Chargers**
and choose it under your charger. Compare what you asked for, what FTW
sent and what the charger measured. You can review and copy the summary
without sending it. If you ask your assistant for help, the live and
health permissions let it explain common stops on supported boxes.

If FTW proposes more power than its own limit when you add the charger,
that is a setup error. Keep your site limits and driver in place.
You can report the two values and the FTW version without sharing logs.

## Test a driver draft or report a problem

With `driver_lab` the assistant reads the Lua your device runs, writes a
fix and works through it with you in the chat. It asks before each step:

1. A read-only test reads the device once, for example one fresh message on
   the driver's MQTT state topic, and shows the readings, any Lua error and
   the draft's log lines.
2. A trial runs the fix on the device for up to an hour, and the assistant
   gets 3 hours of trials per device in any 24. FTW puts the old driver
   back when the time runs out or the box restarts.
3. Once the trial shows fresh readings, the assistant can keep the fix as
   the device's own driver. A kept driver can write to the device, so if
   the old driver could only read, you decide in FTW instead.

The assistant can end a trial without asking. FTW cannot tell your yes from
text a web page put in the chat, so check what the assistant does. A trial
runs with the device's real settings, and setup access also lets the
assistant read backups that can hold passwords, so give it only to an
assistant you trust.
**Settings → Devices → Assistant driver drafts** shows each draft and any
running trial with the time left; open a draft to read its source. Use
**Revert now**, **Keep** or **Discard** there at any time. Fresh readings show that the
driver reads; check actual charging separately.

Before sharing a report, check who will see it. Some versions of
`community_case` create a **public GitHub issue**. Ask to see the full draft.
Leave out names, addresses, raw logs and secrets. If you need a private
report, stop unless the destination explicitly confirms it is private.
