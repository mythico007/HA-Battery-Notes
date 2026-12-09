<!-- ha-marketplace:exclude-start -->
# Battery Notes Plus for Home Assistant

[![GitHub Activity][commits-shield]][commits]
[![Downloads][download-latest-shield]]()
[![License][license-shield]](LICENSE)

<!-- ha-marketplace:exclude-end -->
**Battery Notes Plus** is an independently maintained fork of [HA-Battery-Notes](https://github.com/andrew-codechimp/HA-Battery-Notes). It uses the same Home Assistant integration domain, `battery_notes`, and has its own update channel.

**Important:** Plus and upstream use the same domain and cannot run as separate
integrations at the same time. Existing `battery_notes_plus` installations,
storage, services, events, and templates are not migrated automatically; back up
your configuration and update affected references before switching.

## Acknowledging the upstream project

Battery Notes Plus is built on the excellent [Battery Notes](https://github.com/andrew-codechimp/HA-Battery-Notes) integration by Andrew CodeChimp. The upstream project provides the solid foundation for tracking batteries in Home Assistant, and its extensive work and community contributions are greatly appreciated. Battery Notes Plus continues that work as an independent fork and adds optional features on top.

## Feature comparison

The first group is the upstream foundation carried forward into Battery Notes
Plus. The second group lists additions maintained specifically in Plus.

| Feature | Battery Notes (upstream) | Battery Notes Plus |
| --- | :---: | :---: |
| Add battery notes to devices or entities, manually or through library discovery | Included | Inherited |
| Battery+ sensor, battery type details, and low-battery detection | Included | Inherited |
| Battery percentage and low-state templates | Included | Inherited |
| Replacement date, replace button, and replacement actions | Included | Inherited |
| Low-battery, last-reported, and last-replaced automations, events, and triggers | Included | Inherited |
| Global and per-device low/increase thresholds | Included | Inherited |
| Model-specific low and increase threshold defaults from the library | — | Plus-only |
| Threshold groups and bulk threshold updates | — | Plus-only |
| Estimated remaining battery life and confidence attribute | — | Plus-only |
| Replacement history with optional notes (up to 100 entries per battery) | — | Plus-only |
| Built-in shopping-list response grouped by battery type with quantities summed (upstream community automations are available) | — | Plus-only |

The comparison reflects the upstream project's currently documented features;
upstream may add or change features independently.

The integration adds battery notes to a device or entity, with automatic discovery via a growing [battery library](library.md) for devices.

Track the battery type, when the battery was replaced, when a battery is low based on device or global thresholds and also when a battery hasn't been reported for a while.

The library makes adding battery notes easy, identifying the type of battery when known, but you can also add your own manually.

Battery Notes Plus also estimates remaining battery life from reported battery
levels, keeps a replacement timeline for each battery, and provides an action
response with a shopping list of batteries that are currently low. See the
[entity](docs/entities.md) and [action](docs/actions.md) guides for details and
limitations of the estimate.

## Model-specific battery thresholds

Battery Notes Plus supports model-specific low-battery and battery-increase
thresholds in the device library. When a matching device is discovered, its
library entry can provide initial thresholds tailored to that model instead of
relying on the global defaults. You can adjust them for an individual battery
note or use a [threshold group](docs/configuration.md#battery-threshold-groups-and-bulk-updates).
See the [library guide](docs/library.md) for how to define model thresholds.

**Dashboard cards usage**

A battery+ sensor provides useful attributes for easy use in dashboards, the standard battery can optionally be hidden.

**Notifications and automations**

Battery low, replaced and not reported are all exposed via triggers, events and actions, using these you can create your own automations to generate notifications or other actions, there are some predefined ones in [community](https://mythico007.github.io/HA-Battery-Notes-Plus/community).

_Please ⭐ this repo on [GitHub][repository] if you find it useful_

![Battery Notes Plus](https://raw.githubusercontent.com/mythico007/ha-battery-notes-plus/main/docs/assets/screenshot-device.png "Battery Notes Plus")

![Aqara door discovery](https://raw.githubusercontent.com/mythico007/ha-battery-notes-plus/main/docs/assets/screenshot-discovery-door.png "Aqara door discovery")

![Aqara motion discovery](https://raw.githubusercontent.com/mythico007/ha-battery-notes-plus/main/docs/assets/screenshot-discovery-motion.png "Aqara motion discovery")

<!-- ha-marketplace:exclude-start -->
## Installation

Add this repository to HACS as a custom integration:

[![Open your Home Assistant instance and add this repository in HACS.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=mythico007&repository=HA-Battery-Notes-Plus&category=Integration)

**Restart Home Assistant if using HACS**

Add the Battery Notes Plus integration

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=battery_notes)

Or go to Settings -> Devices & Services click "+ Add integration" and search for "Battery Notes Plus"

This will create the main Battery Notes Plus integration service and discovery will start shortly afterwards, or you can add battery notes manually within the settings/integrations/Battery Notes Plus page by using the Add Battery Note button.
<!-- ha-marketplace:exclude-end -->

## Docs

To get full use of the integration, read the documentation. It contains community quick starts as well as details on all the actions, events and entities.

[!["Documentation"](https://raw.githubusercontent.com/mythico007/ha-battery-notes-plus/main/docs/assets/documentation.png)](https://mythico007.github.io/HA-Battery-Notes-Plus/)

## Contributing to the Battery Library

[!["New Device Request"](https://raw.githubusercontent.com/mythico007/ha-battery-notes-plus/main/docs/assets/new-device-request.png)](https://github.com/mythico007/HA-Battery-Notes-Plus/issues/new?template=new_device_request.yaml&title=[Device]%3A+)

To add a device definition to the battery library so that it will be automatically configured fill out the above form or see the [docs](https://mythico007.github.io/HA-Battery-Notes-Plus/library) for adding via pull request.

## Track non-smart batteries

Using the companion integration [Fake Devices](https://github.com/andrew-codechimp/HA-Fake-Devices) you can create a device placeholder and attach battery notes to it, allowing you to record the battery type required and the date it was replaced. Just ensure you have enabled `show all devices` within Battery Notes Plus settings for them to be visible.

## Translations

To add a new language translation to Battery Notes Plus see [here](https://mythico007.github.io/HA-Battery-Notes-Plus/translations)

## Third party library usage

The library relies on community contributions, it is open source under the MIT license and available for anyone to use in their project.

Do not have your client access/download the library directly from this repository, please take a copy and distribute that by your own means.

Please credit the use of this library, it takes a lot of effort to maintain this.

## Acknowledgements

A large part of this project is based on the excellent upstream [HA-Battery-Notes](https://github.com/andrew-codechimp/HA-Battery-Notes) integration.

A lot of the inspiration for this integration came from the excellent [PowerCalc by bramstroker](https://github.com/bramstroker/homeassistant-powercalc), without adapting code from PowerCalc I'd never have worked out how to add additional sensors to a device.

Huge thanks to @bmos for creating the issue form & automations for adding new devices.

Thanks to everyone who has submitted devices to the library.

<!---->

[battery_notes]: https://github.com/mythico007/HA-Battery-Notes-Plus
[commits-shield]: https://img.shields.io/github/commit-activity/y/mythico007/HA-Battery-Notes-Plus.svg?style=for-the-badge
[commits]: https://github.com/mythico007/HA-Battery-Notes-Plus/commits/main
[exampleimg]: example.png
[license-shield]: https://img.shields.io/github/license/mythico007/HA-Battery-Notes-Plus.svg?style=for-the-badge
[download-latest-shield]: https://img.shields.io/github/downloads/mythico007/ha-battery-notes-plus/latest/total?style=for-the-badge
[repository]: https://github.com/mythico007/HA-Battery-Notes-Plus
[hacs-install]: https://my.home-assistant.io/redirect/hacs_repository/?owner=mythico007&repository=HA-Battery-Notes-Plus&category=Integration
