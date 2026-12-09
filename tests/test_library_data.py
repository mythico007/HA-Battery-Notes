"""Tests for the bundled device library data."""

import json
from collections import defaultdict
from pathlib import Path

LIBRARY_FILE = Path("library/library.json")


def test_no_conflicting_devices() -> None:
    """Test no two entries match the same device with different battery details.

    Matching treats such entries as ambiguous, so the device is never matched.
    Devices with variants using different batteries should use a MANUAL battery type.
    """
    device_details: defaultdict[tuple, set[tuple[str, int, int, int]]] = defaultdict(
        set
    )
    for device in json.loads(LIBRARY_FILE.read_text())["devices"]:
        key = (
            device["manufacturer"].casefold(),
            device["model"].casefold(),
            (device.get("model_id") or "").casefold(),
            (device.get("hw_version") or "").casefold(),
            device.get("model_match_method"),
        )
        device_details[key].add(
            (
                device["battery_type"],
                device.get("battery_quantity", 1),
                device.get("battery_low_threshold", 0),
                device.get("battery_increase_threshold", 0),
            )
        )

    conflicts = {key: found for key, found in device_details.items() if len(found) > 1}
    assert conflicts == {}
