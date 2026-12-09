# Actions

## Set Battery Replaced

`battery_notes.set_battery_replaced`

For updating the [battery replaced date](./entities.md#battery-replaced). This allows you to change the date a battery was replaced.

See how to use this action in the [community contributions](./community.md)

| <div style="width:200px">Data attribute</div> | Optional | Description                                                                                                          |
| --------------------------------------------- | -------- | -------------------------------------------------------------------------------------------------------------------- |
| `device_id`                                   | `yes`    | The device id that you want to change the battery replaced date for.                                                 |
| `source_entity_id`                            | `yes`    | The entity id that you want to change the battery replaced date for (only used for entity associated battery notes). |
| `datetime_replaced`                           | `yes`    | The optional datetime that you want to set the battery replaced to, if omitted the current date/time will be used.   |
| `note`                                        | `yes`    | **Battery Notes Plus addition:** optional note recorded with this replacement in the battery's history.              |

You must specify either `device_id` or `source_entity_id`. If both are specified,
`source_entity_id` takes precedence; the action does not fall back to the device
if that entity has no Battery Notes Plus note. This supports notes associated
with a device or with an individual entity, whether or not the entity belongs to
a device.

## Get Battery Replacement History (Battery Notes Plus addition)

`battery_notes.get_battery_replacement_history`

Returns the replacement timeline for each configured battery note that has history.
Each item includes its device/entity IDs, device name, battery type and quantity, and
up to the latest 100 replacements with `replaced_at` timestamps and optional `note`
values. Replacements performed through this action, the replace button, or automatic
battery replacement are recorded; a date inferred from the Home Assistant registry
is only an initial estimate and is not added as a replacement event.

Call the action with response data enabled. The response is returned under
`battery_replacement_history`. Each item contains the battery note identifiers and
name, `battery_type_and_quantity`, and a `replacements` array. Each replacement has
a `replaced_at` ISO timestamp and includes `note` only when one was provided.

```yaml
battery_replacement_history:
  - device_id: "device-id"
    source_entity_id: ""
    device_name: "Door sensor"
    battery_type_and_quantity: "2× AA"
    replacements:
      - replaced_at: "2026-12-01T10:30:00+00:00"
        note: "Changed both cells"
```

## Get Battery Shopping List (Battery Notes Plus addition)

`battery_notes.get_battery_shopping_list`

Returns only battery notes currently marked low, grouped by battery type. Each item
includes the summed battery quantity and the contributing battery notes. The response
also includes the number of low battery notes and total batteries to purchase. The
response is returned under `battery_shopping_list`. Each item contains a
`battery_type`, summed `quantity`, and the contributing `battery_notes`.

```yaml
battery_shopping_list:
  items:
    - battery_type: "AA"
      quantity: 4
      battery_notes:
        - device_id: "device-id"
          source_entity_id: ""
          device_name: "Door sensor"
          quantity: 2
  battery_note_count: 2
  total_batteries: 4
```

## Check Battery Last Replaced

`battery_notes.check_battery_last_replaced`

For getting a response or raising events for devices that haven't replaced their battery.  

The action will raise a seperate [battery_not_replaced](./events.md#battery-not-replaced) event for each device where its last replaced date is older than the number of days specified.  

Use the [Battery Was Not Replaced trigger](./triggers.md#battery-was-not-replaced)
to react to those events with target selection. The trigger fires when this
action raises an event, so call or schedule the action with `raise_events: true`.

Automations using this trigger must use `mode: queued` because one action call
can raise events for multiple battery notes in quick succession.

If you do not want to include certain devices such as rechargeable then disable the battery_last_replaced sensor entity for that device.  

You can use this action to schedule checks on batteries that is convenient to you, e.g. once a week etc.  

See how to use this action in the [community contributions](./community.md)

| <div style="width:200px">Data attribute</div> | Optional | Description                                                                              |
| --------------------------------------------- | -------- | ---------------------------------------------------------------------------------------- |
| `days_last_replaced`                          | `no`     | The number of days since a device last had its battery replaced.                         |
| `raise_events`                                | `yes`    | Raise events for for each matching device for use in automation triggers (default true). |

## Check Battery Last Reported

`battery_notes.check_battery_last_reported`

For getting a response or raising events for devices that haven't reported their battery level.  

The action will raise a seperate [battery_not_reported](./events.md#battery-not-reported) event for each device where its last reported date is older than the number of days specified.  

Use the [Battery Was Not Reported trigger](./triggers.md#battery-was-not-reported)
to react to those events with target selection. The trigger fires when this
action raises an event, so call or schedule the action with `raise_events: true`.

Automations using this trigger must use `mode: queued` because one action call
can raise events for multiple battery notes in quick succession.

You can use this action to schedule checks on batteries that is convenient to you, e.g. when you wake up, once a week etc.  

See how to use this action in the [community contributions](./community.md)

| <div style="width:200px">Data attribute</div> | Optional | Description                                                                              |
| --------------------------------------------- | -------- | ---------------------------------------------------------------------------------------- |
| `days_last_reported`                          | `no`     | The number of days since a device last reported its battery level.                       |
| `raise_events`                                | `yes`    | Raise events for for each matching device for use in automation triggers (default true). |

## Check Battery Low

`battery_notes.check_battery_low`

For getting a response or raising events for devices that have a battery low status.  

The action will raise a seperate [battery_threshold](./events.md#battery-threshold) event for each device that have a battery low status.  

You can use this action as a reminder that is convenient to you, e.g. when you wake up, once a week etc.  The event has a boolean data item `reminder` to determine if the event was raised by this action or the device battery going to a low state.

See how to use this action in the [community contributions](./community.md)

| <div style="width:200px">Data attribute</div> | Optional | Description                                                                              |
| --------------------------------------------- | -------- | ---------------------------------------------------------------------------------------- |
| `raise_events`                                | `yes`    | Raise events for for each matching device for use in automation triggers (default true). |
