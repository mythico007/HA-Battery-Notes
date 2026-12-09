# Battery Notes Plus for Home Assistant

!!! warning "Integration domain"

    Battery Notes Plus uses the upstream `battery_notes` domain and cannot run
    alongside upstream Battery Notes as a separate integration. Existing
    `battery_notes_plus` configurations, storage, services, events, and templates
    are not migrated automatically. Back up your configuration and update affected
    references before switching.

Integration to add battery notes to a device or entity, with automatic discovery via a growing [battery library](library.md) for devices.  
Track the battery type, when the battery was replaced, when a battery is low based on device or global thresholds and also when a battery hasn't been reported for a while.

Battery Notes Plus can estimate remaining battery life from reported levels,
record replacement history, and return a grouped shopping list of batteries
that are currently low. Model-specific low and increase thresholds can be
provided by the device library; threshold groups and per-note settings can
override the defaults.

## What comes from Battery Notes and what Plus adds

Battery Notes Plus is built on the core features of the upstream
[Battery Notes](https://github.com/andrew-codechimp/HA-Battery-Notes)
integration. These inherited features are available in both projects; the
Plus-only additions are maintained in this fork.

| Feature | Battery Notes (upstream) | Battery Notes Plus |
| --- | :---: | :---: |
| Device/entity battery notes and library discovery | Included | Inherited |
| Battery+ and battery-low entities, templates, and thresholds | Included | Inherited |
| Replacement dates, buttons, and automation events/triggers | Included | Inherited |
| Last-reported and low-battery checks | Included | Inherited |
| Model-specific threshold defaults from the library | — | Plus-only |
| Threshold groups and bulk updates | — | Plus-only |
| Estimated remaining battery life | — | Plus-only |
| Replacement history with optional notes | — | Plus-only |
| Built-in shopping-list response grouped by battery type | — (community automations are available) | Plus-only |

The upstream project also has community automation examples for shopping lists;
the built-in grouped response is a Battery Notes Plus addition. See
[configuration](./configuration.md), [library](./library.md),
[entities](./entities.md), and [actions](./actions.md) for details.

**Dashboard cards usage**

A battery+ sensor provides useful attributes for easy use in dashboards, the standard battery can optionally be hidden.

**Notifications and automations**

Battery low, replaced and not reported are all exposed via events and actions, using these you can create your own automations to generate notifications or other actions, there are some predefined ones in [community](https://mythico007.github.io/HA-Battery-Notes-Plus/community).

_Please ⭐ this repo on [GitHub](https://github.com/mythico007/HA-Battery-Notes-Plus) if you find it useful_

_If you want to show your support please_

[!["Buy Me A Coffee"](https://www.buymeacoffee.com/assets/img/custom_images/yellow_img.png)](https://www.buymeacoffee.com/codechimp)

## Features

The integration will add additional diagnostic entities to your device.

![device example](./assets/screenshot-device.png)

- [Entities](./entities.md)
- [Actions](./actions.md)
- [Events](./events.md)

## How to use Battery Notes Plus

Once you have [installed the integration](https://github.com/mythico007/HA-Battery-Notes-Plus#installation) you will hopefully have some devices discovered and you can follow the Notification to confirm their details and add them, if you don't have devices discovered you can add them manually.

![Aqara door discovery](./assets/screenshot-discovery-door.png)

![Aqara motion discovery](./assets/screenshot-discovery-motion.png)

## To add a battery note manually

- Go to Settings/Integrations/Battery Notes Plus and click Add Battery Note.
- Choose Device or Entity and click next. Device will automatically detect a battery and will work for most common devices, you should use entity if your device has multiple batteries or when an entity does not have a device.
- Choose your device or entity from the drop down and click next.
- Enter the battery type and quantity and optionally a battery low threshold and click submit.

!!! info

    The library is updated automatically with new devices approximately every 24 hours from starting Home Assistant, if you have added a device to the library using [this form](https://github.com/mythico007/HA-Battery-Notes-Plus/issues/new?template=new_device_request.yaml&title=[Device]%3A+) then this will take about a day to be discovered once it's approved and added.

## Battery Percentage Template

This is for where a device does not have a typical battery percentage (or it is innacurate) but still provides an indication of the level, such as a string, boolean or voltage.  
Specifying a template for devices without a typical battery percentage will create a battery+ sensor.  
You can specify a template that must return a percentage (0-100).

Use `battery_notes_source_entity()` to create reusable templates you can copy/paste between battery notes without editing entity IDs.

See [templates](./templates.md) for examples.

## Battery Low Template

This is for where a device does not have a typical battery percentage or battery low boolean (or it is innacurate) but still provides an indication of the level, such as a string, boolean or voltage.  
The battery percentage template above will also trigger low battery events/states so the battery low template is for legacy use.  
You can specify a template that must return true when the battery is deemed low.

Use `battery_notes_source_entity()` to create reusable templates you can copy/paste between battery notes without editing entity IDs.

See [templates](./templates.md) for examples.

## Retain State

This is for when a device goes to sleep and reports an unavailable battery level, but you want to retain the last known good state until the device wakes up and gives a new reading.  
If you switch this on both Battery+ and Battery Low will not go unavailable when the source battery does.

## Filter Outliers

This is for when a device occasionally erroneously reports a very low battery level before going back to its true value, which causes battery low events to be raised.  
If you switch this on for a device then that devices battery low events will be delayed until it has three consistently low states.

## Community Contributions

A collection of community contributions can be found on the [community contributions](./community.md) page.

## FAQ

Before raising anything, please read through the [faq](./faq.md). If you have questions, then you can raise a [discussion](https://github.com/mythico007/HA-Battery-Notes-Plus/discussions). If you have found a bug or have a feature request please [raise it](https://github.com/mythico007/HA-Battery-Notes-Plus/issues) using the appropriate report template.
