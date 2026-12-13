# Control and grant policy

This is a physical energy system, not a purely digital application. The FTW gateway is the safety authority. Model decisions cannot override it.

## Grant discovery

Call `homes_list` before writing. Capture the home's granted operation list (`ops`), scopes, caps (`holdS`, `maxW`, `perMin`) and expiry. Do not confuse a tool being visible with the home owner having granted it. Current grants can be read-only.

If the user asks for full control, accurately describe the requested capability and the FTW owner-side approval that is still required. The skill itself cannot elevate privileges, change MCP OAuth scopes or approve physical commands.

## Short-lived actions

Use `chargers_list` to resolve a current exact charger `loadpoint` ID, not a guessed label. Inspect whether plugged in, charging and under an owner hold. `ev_charge_now` can set a bounded fixed-W charge for a short interval and may enforce lower box caps than the tool's absolute maximum. The home-specific `holdS` and `maxW` are decisive. Never choose a higher power than the charger/site ratings or granted maximum. Use `stop: true` only for this agent's own hold, not an owner hold.

Read the action result; separate requested, accepted, active and ended where the tool exposes them. `requestedHoldSeconds` is the requested charging interval. `leaseExpiresInSeconds` is a command lease and does not establish the hold duration or measured power. A stop result has no requested hold duration. Do not repeat writes on ambiguous errors.

## Battery, solar and devices

Read `homes_list` for the operations and caps, and `drivers_status` for the devices. There, `takes`
lists the operations that may name a device, and `controls` what can be set on it. Use those ids
only. An operation the grant does not list needs a new approval from the owner.

These act now and end by themselves. They need `ftw.dispatch.hold`, take at most the grant's
`maxW`, and last at most its `holdS`, never more than 30 minutes:

| Tool | What it does | Arguments |
|---|---|---|
| `battery_control` | Charges, discharges or pauses the home battery | `action`: `charge`, `discharge` or `pause`; `power_w` to charge or discharge; `minutes`; `device` for one battery |
| `solar_limit` | Keeps the solar at or under a power | `limit_w`, 0 or more; `minutes`; `device` for one inverter |
| `ev_boost` | Lets the home battery cover part of a car's charging | `loadpoint`; `keep_battery_percent`, at least 5: ask the user; `max_w`; `minutes`; `car_percent` to stop at |

- Without `minutes` a hold lasts 15 minutes, or less if the grant's `holdS` is less. Call again to
  renew it, at least 30 seconds after the last change.
- `stop: true` ends only this assistant's own hold. An owner's hold always wins.
- `solar_limit` can only lower the solar. A tighter limit from the plan stays.
- A discharge covers no more than the house uses until the owner has let the battery sell.
- `ev_boost` does not start the charging. `ev_charge_now` does.
- The box keeps its own limits for charge level, power and fuse. It may do less than asked. Read
  `status` before you say what a device does.

These last, so they wait for the owner's yes in FTW. They need `ftw.goals.request` and a `why` the
owner will read:

| Tool | What it asks for |
|---|---|
| `battery_request` | `kind: "goal"`: a charge level (`percent`) by a time (`by`, with time zone). `kind: "reserve"`: `percent` or `hours` of the house's use to keep. `kind: "test"`: a test of one battery (`device`), about three minutes. `clear` removes a goal or reserve |
| `limits_request` | `import_limit_w`: the most to buy, as an hour's average, 0 for no limit. `peak_limit_w`: the most in peak shaving. `grid_target_w`: grid power to aim for when no plan runs. None may pass the main fuse |
| `device_control_request` | One of a device's `controls`, with `value` and `minutes`, at most 24 hours. `release` hands the device back to itself |

Follow up with `requests_list`. Never approve for the owner.

## Settings

These need `ftw.setup.write` and change what the owner can change on the box's own page. Read first,
show the exact change, and send `confirmed: true` only after the user's yes to that change:

- `cars_edit`: the cars, the most each one charges at, and which car is on a charger.
- `alerts_edit`: the alerts the owner gets, or a test alert.
- `devices_edit`: restart a device, turn it on or off in FTW, install a signed driver version or go
  back to the one before.
- `plan_edit`: make a new plan, say whether the house battery may feed the car, choose the home-use
  forecast, or forget what FTW has learned about the home. Forgetting cannot be undone, so say so.
- `ftw_update`: install the newest FTW on the owner's channel, go back one version, change channel
  or restart. Control pauses while FTW restarts.

No tool changes who has access to the box.

## Long-lived changes

Use `goal_request` when a user asks to change energy operating mode, the battery export planning policy, surplus-only EV charging or car SoC correction. Resolve allowed mode keys from `status` and charger IDs from `chargers_list` first. Supply a concise, human-readable `why` in the user's own language. Explain that approval in FTW is required; a submission is not execution. Follow with `requests_list` to confirm the lifecycle.

For planning fields, do not make up battery export legality or permitted feed-in. 'unknown' is different from 'allowed'. Do not select new default safety factors without the user telling you what behavior they want.

## Out-of-scope operations

No direct register writes, bypassed overload/fuse limits, device firmware updates, arbitrary API calls, or token extraction. Reading secrets, exporting sensitive diagnostics or copying logs should be purpose-limited and minimized.

If a request cannot be executed with the installed tool and grant, report exactly what is missing, and offer a read-only diagnosis or an owner-side authorization step. Never imply control was exercised if it was not.

## Car schedules and setup

`car_goal_request` uses exactly one current opaque car or charger ID. Confirm the box time zone, local departure time, target and weekday mask before requesting a schedule. A new schedule replaces the prior one and still needs owner approval.

Setup tools use `ftw.setup.write` and diagnostic access; use the Setup Guide. Draft edits, validation, saving and restart are separate steps. A successful save does not prove fresh measurements or safe hardware control.
