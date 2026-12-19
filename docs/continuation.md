# Continuation Guide

## Current Position

The investigation is paused before a valid full independent commissioning attempt. Router prerequisites have been
checked, several failed Yandex attempts have been characterized, and the native Matter.js controller can discover
the correct socket over BLE. macOS blocks the BLE BTP handshake before the controller can provision Wi-Fi.

The next session should **not** repeat generic reboots, network-only commissioning after a factory reset, or
stale-IP direct commissioning. Those paths have already been tested or were shown to be invalid for the device's
state.

## Recommended Next Path

1. Enable a controller that can complete BLE BTP on the same LAN:
   - Preferred on this Mac: install Apple's **Bluetooth Central Matter Client Developer Mode** profile using the
     official Project CHIP Darwin guide, restart the Mac, and confirm Bluetooth access for the controller.
   - Alternative: use a native Linux machine or Raspberry Pi with a supported Bluetooth adapter and direct LAN/mDNS
     access. Docker Desktop on this Mac did not provide those prerequisites.
2. Put the YNDX-00540 socket into pairing mode using the manufacturer's reset procedure and note the start time.
3. Start the native Matter.js controller with `--bluetooth-adapter --primary-interface en0 --log-level debug`.
4. Run the client with `networkOnly=false`, entering the 2.4 GHz SSID/password and setup code only through the
   hidden prompt. Do not put them in command arguments, files, shell history, or chat.
5. Capture the exact failure stage: BLE connection, PASE, Wi-Fi provisioning, device association, DHCP, mDNS,
   operational discovery, attestation, network commissioning, or operational certificate/session setup.
6. Correlate the controller timestamp with the router's association/DHCP log and the current client list.

## Decision Rules

- **BLE handshake still fails:** the problem remains controller/platform-side. Do not change the router based on
  this result. Verify the Apple profile and macOS version, or switch to Linux BLE.
- **Socket associates and gets DHCP but PASE has no response:** confirm the current lease, capture UDP behavior if
  authorized, and test local unicast reachability while it remains associated. Do not infer packet loss from an
  expired lease or a missing ICMP response alone.
- **Socket is discovered but attestation fails:** preserve the exact certificate/DCL error. Check production PAA
  trust and device certification; do not disable attestation checks to force success.
- **Wi-Fi credentials are rejected:** compare the current SSID/security settings with a known-good client and
  capture the Network Commissioning response. Avoid changing multiple wireless settings at once.
- **Commissioning succeeds with Matter.js but fails with Yandex:** the router can support the required traffic;
  focus on Station/app firmware, Yandex compatibility, and Yandex support diagnostics.
- **Matter.js fails identically to Yandex after a fresh lease:** investigate router forwarding and device firmware
  using the precise failing protocol stage, not generic Matter advice.

## Optional Router Experiments After A Valid Baseline

These are not established fixes and should be tried one at a time only after the independent controller reaches a
real network commissioning stage:

- Dual-stack WAN/LAN if the ISP supports IPv6. The current router is IPv4-only on PPPoE, while Yandex recommends
  IPv6 on WAN/LAN. Changing this can disrupt connectivity and may require ISP configuration.
- A temporary alternate 2.4 GHz channel among 1, 6, and 11 if signal/interference evidence supports it.
- Router firmware review/update using an ISP- or manufacturer-approved image. Do not flash an unverified image.
- A controlled second SSID with otherwise identical settings to isolate retained per-SSID state.

## Evidence To Preserve

For each new attempt, record timestamps, the current socket DHCP lease, controller discovery/PASE results, router
association events, and the exact final error. Redact credentials and identifiers before adding raw evidence here.
The current sanitized timeline and findings are sufficient to reconstruct the tests without retaining raw logs.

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
