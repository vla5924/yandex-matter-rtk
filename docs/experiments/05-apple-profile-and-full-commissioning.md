# 05 — Apple BLE Profile And Full Commissioning

**Date:** 2026-12-21

## Goal

Remove the macOS BLE blocker and observe the first genuine failure after the socket received Wi-Fi credentials.

## Method

The user installed Apple's **Bluetooth Central Matter Client Developer Mode** profile and restarted the Mac. The
existing Matter.js controller was restarted with BLE enabled, and the stock full-commissioning client was used with
the socket in pairing mode. No custom Matter protocol or modified controller implementation was introduced.

## Observations

- The BTP handshake now succeeded; the previous UUID error disappeared.
- `PBKDFParamRequest` and `PBKDFParamResponse` completed, and a secure PASE session was created.
- Device attestation was accepted. A PAA time-mismatch informational finding was logged, but not a rejection.
- `AddNoc` succeeded and the socket received an operational certificate.
- `NetworkCommissioning.Wifi` returned success, and the socket joined the 2.4 GHz network and obtained a DHCP lease.
- The controller then entered step `18.1: Reconnect` and remained at `Resolving (no address known)` until it failed
  with `Operative reconnection with device failed` after approximately 4m15s.
- Router logs subsequently showed repeated deassociation of the socket.

This established a much more precise failure boundary: **BLE pairing, attestation, certificate issuance, Wi-Fi
setup, and DHCP all succeeded; operational discovery and CASE never completed.**

Some subsequent attempts failed earlier at a BLE connection timeout. Restarting the controller's BLE state restored
the useful full-commissioning path; those earlier BLE failures were not treated as evidence against the router.

## Result

The failure is not simply that the socket cannot connect to Wi-Fi. After it receives its operational certificate,
it does not provide an operational address/advertisement that the controller can use to finish commissioning.

See `06-operational-discovery-and-dual-stack.md` for the follow-up IPv6 and live network tests.
