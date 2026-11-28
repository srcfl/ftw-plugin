# Installation and migration runbook — FTW

Authoritative sources (recheck before giving commands):

- https://ftw.sourceful.energy/
- https://github.com/srcfl/ftw/blob/master/docs/install.md
- https://github.com/srcfl/ftw/blob/master/docs/home-assistant-app.md
- https://github.com/srcfl/ftw/blob/master/docs/before.md
- https://github.com/srcfl/ftw/blob/master/docs/ha-integration.md

## First decision: new install, or FTW has run before

Ask whether FTW, of any version, has run in this home before, here or on another computer. If it has, follow [Have you run FTW before?](https://github.com/srcfl/ftw/blob/master/docs/before.md) instead: an FTW that runs is updated, not installed again, and an old FTW 2.x/3.x or 0.130 and older is replaced on a second SD card or another computer, keeping the old one and its backup. Only one FTW may control a home. Docker is for owners who ask for it ([Docker](https://github.com/srcfl/ftw/blob/master/docs/native-beta.md#docker)).

For a new install there are two supported paths. Pick the one that fits and give only its steps.

## Path 1: Home Assistant

For Home Assistant OS, on amd64 or aarch64, for example a Home Assistant Green. Home Assistant Container and Core have no apps; use path 2 on another computer.

1. Open this link to add the FTW repository to Home Assistant: https://my.home-assistant.io/redirect/supervisor_add_addon_repository/?repository_url=https%3A%2F%2Fgithub.com%2Fsrcfl%2Fhome-assistant-addons
   By hand: **Settings → Apps → Install app → ⋮ → Repositories**, add `https://github.com/srcfl/home-assistant-addons`.
2. Install **FTW (beta)**. Its version starts with `0.`. Home Assistant builds it on the device; the first build can take several minutes.
3. Turn on **Watchdog**, then choose **Start**. **Start on boot** is on already.
4. Choose **Open Web UI**. FTW opens inside Home Assistant.

FTW on another computer can still send its values to Home Assistant over MQTT ([ha-integration.md](https://github.com/srcfl/ftw/blob/master/docs/ha-integration.md)).

## Path 2: a 64-bit Linux computer

A Raspberry Pi 3 or newer with Raspberry Pi OS Lite (64-bit), or Debian or Ubuntu on a mini PC or an old laptop. The computer must start with systemd and have port 8080 free. For a new Pi, the [Pi guide](https://github.com/srcfl/ftw/blob/master/docs/setup-guide/en.md) shows each step: flash a new card with Raspberry Pi Imager, turn on SSH, set the network, and choose a Linux user other than `ftw`.

1. Explain that the line changes the computer, uses `sudo` and starts the `ftw` service, so the owner reads it before running it. Then the owner logs in to the computer, over SSH or at its keyboard, and runs:

   ```bash
   curl -fsSL https://ftw.energy/install.sh | bash -s -- --fresh-host
   ```

   The installer picks the release and checks the download itself. Do not look up a release tag or build another command.
2. At the end it prints the addresses to open, for example `http://<host-ip>:8080/setup`. Open one in a browser on the same home network, not over the internet. Reserve the computer's address in the router (a DHCP reservation).
3. If the installer stops with an error, stop there. Do not suggest another install method. Look the message up in the [error table](https://github.com/srcfl/ftw/blob/master/docs/native-beta.md#if-you-already-got-an-error). If the install was cut short, the installer says to run the same line with `--resume`.

## On the box's first page

- To set up through the assistant: under **Get started**, choose the link to set up with an AI assistant instead, then **Start assistant setup**. Then follow the guided setup steps in the skill.
- Or choose **Get started**, finish the guide on the page, and connect the assistant later under **Settings → Access**.

## Step-by-step dialogue behavior

- Ask for the environment/status at each critical branch, not all details at once.
- Explain one action, expected indication, and what to do on failure. Use the next command only after the previous result is known, for high-risk operations.
- If the user supplies an error, identify the failing step and likely causes. Do not chain another installer, delete a working installation, bypass checks, turn off firewalls or change ownership of private files just to get past a refusal.
- Ask the user to redact passwords, API tokens, QR codes, home IDs, full street addresses and serials from copied logs.
