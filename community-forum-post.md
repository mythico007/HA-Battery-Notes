# Battery Notes Plus - battery tracking and automations for Home Assistant

**Forum:** Share your Projects! → Custom Integrations

Hi everyone! I'd like to share **Battery Notes Plus**, an independent fork of
the excellent [HA-Battery-Notes](https://github.com/andrew-codechimp/HA-Battery-Notes)
project. It helps you keep track of the batteries in your Home Assistant devices
and build automations around them.

**Compatibility:** Plus uses the same `battery_notes` domain as upstream and
cannot run alongside it as a separate integration. Existing `battery_notes_plus`
data and references are not migrated automatically; back up your configuration
before switching.

## Inherited from Battery Notes

Battery Notes Plus carries forward the core work from the excellent upstream
integration:

- Add battery notes to devices or entities, manually or through library-based discovery.
- Battery+ sensor, battery type details, and low-battery detection.
- Battery percentage and low-state templates, plus global and per-device thresholds.
- Replacement date and button, last-reported checks, and automation events and triggers.

## Additional features in Battery Notes Plus

- Model-specific low and increase threshold defaults from the device library.
- Threshold groups and bulk threshold updates.
- Estimate remaining battery life from reported levels.
- Replacement history with optional notes (up to 100 entries per battery).
- Built-in shopping-list response for currently low batteries, grouped by type and summed quantity.

The upstream project also has community automation examples for shopping lists;
the built-in grouped response is a Battery Notes Plus addition.

## Screenshots

![Battery Notes Plus device view](https://raw.githubusercontent.com/mythico007/ha-battery-notes-plus/main/docs/assets/screenshot-device.png)

![Battery Notes Plus Aqara door discovery](https://raw.githubusercontent.com/mythico007/ha-battery-notes-plus/main/docs/assets/screenshot-discovery-door.png)

![Battery Notes Plus Aqara motion discovery](https://raw.githubusercontent.com/mythico007/ha-battery-notes-plus/main/docs/assets/screenshot-discovery-motion.png)

**GitHub:** [mythico007/HA-Battery-Notes-Plus](https://github.com/mythico007/HA-Battery-Notes-Plus) · [Latest release](https://github.com/mythico007/HA-Battery-Notes-Plus/releases/latest)

**Documentation:** [Battery Notes Plus documentation](https://mythico007.github.io/HA-Battery-Notes-Plus/)

## Install through HACS as a custom repository

1. In Home Assistant, open **HACS → Integrations**.
2. Open the **⋮** menu and choose **Custom repositories**.
3. Add `https://github.com/mythico007/HA-Battery-Notes-Plus` and select **Integration** as the category.
4. Select **Add**, find **Battery Notes Plus** in HACS, and download it.
5. Restart Home Assistant, then add **Battery Notes Plus** from **Settings → Devices & services → Add integration**.

[Open the HACS custom-repository page](https://my.home-assistant.io/redirect/hacs_repository/?owner=mythico007&repository=HA-Battery-Notes-Plus&category=Integration)
