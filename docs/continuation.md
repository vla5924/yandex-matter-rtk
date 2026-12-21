# Continuation Guide

## Current Position

The failure is now localized to **operational discovery**, not initial Wi-Fi setup. With Apple's BLE developer
profile installed, full stock commissioning reaches `AddNoc` and successful Wi-Fi provisioning. The socket then
fails to advertise a usable operational address, and the controller times out after approximately 4m15s before the
socket deassociates.

Dual-stack was tested: the Mac obtained a global IPv6 address and IPv4 internet remained available. The operational
failure did not change, so missing IPv6 is not the root cause. QoS, restarts, client isolation, band selection, and
basic DHCP checks also did not fix the problem.

See [the experiment index](experiments/README.md) for the full chronological evidence and the limitations of each
approach.

## Recommended Next Path

1. **Check the socket's firmware version and supported update path.** Look for a manufacturer-approved update and
   release notes covering Matter commissioning or operational discovery. Do not flash an unverified image.
2. **Repeat the same stock commissioning flow with a second identical YNDX-00540 socket**, if available. Keep the
   router, Station, controller, and setup procedure unchanged so the comparison isolates device-specific behavior.
3. If another socket succeeds, compare its firmware and provisioning history with the original. If it fails at the
   same stage, preserve that as evidence of a model/router compatibility issue rather than a one-off hardware fault.
4. If the independent controller succeeds where Yandex fails, focus on Station/app compatibility and provide the
   exact timestamps and operational-discovery logs to Yandex support.

A native Linux controller with BLE is an optional cross-check, but is not required to understand the current
failure. The existing Apple profile and native Matter.js controller already provide a valid full-commissioning path.

## What Not To Repeat

- Generic Station/router restarts or QoS changes without a new hypothesis.
- Network-only commissioning after a factory reset when the socket has no Wi-Fi credentials yet.
- Direct-IP tests against an old DHCP lease or after the socket has left the network.
- Treating Docker-only discovery failures, Python SDK UDP errors, or early macOS BLE UUID errors as router evidence.
- Changing WAN IPv6 again as a fix; dual-stack was enabled and did not help.
- A static DHCP reservation as a fix. It may make a future direct test easier to read, but cannot create an absent
  operational advertisement.

## Evidence To Capture Next Time

For each attempt, record the start time, fresh DHCP lease, controller stage, operational advertisement or its
absence, and the exact final error. Correlate the controller's reconnect timeout with the router's association log.
Do not infer the root cause from a missing ping alone; the socket sometimes answers ping while its operational
service is still missing.

Keep secrets and local identifiers out of the repository. Use the live workspace for raw logs and update the
sanitized experiment documents only with relevant evidence.

## Useful References

- Yandex network setup: <https://alice.yandex.ru/support/ru/smart-home/network-setup>
- Yandex Matter troubleshooting:
  <https://alice.yandex.ru/support/ru/smart-home/third-party/troubleshooting/matter.md>
- Tested devices: <https://alice.yandex.ru/support/ru/smart-home/supported-matter-devices.md>
- Matter.js server: <https://github.com/matter-js/matterjs-server>
- Project CHIP Darwin guide:
  <https://github.com/project-chip/connectedhomeip/blob/master/docs/guides/darwin.md>
- Noble macOS issue: <https://github.com/stoprocent/noble/issues/27>
- ESP Matter BLE issue: <https://github.com/espressif/esp-matter/issues/637>
