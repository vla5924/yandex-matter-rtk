# 04 — Native Matter.js And BLE Limitations

**Date:** 2026-12-19

## Goal

Use maintained Matter.js tooling on macOS to perform full commissioning with normal security and detailed logs.

## Method

Node.js 24, `matter-server`, `@matter-server/ws-client`, and `ws` were installed in an isolated project. The server
was bound to the physical Wi-Fi interface with a local-only WebSocket listener and debug logging. The client supplied
Wi-Fi credentials and setup codes through its supported commissioning API.

The controller was later restarted with native Bluetooth enabled so it could provision Wi-Fi itself after a factory
reset. The Mac was also moved to 2.4 GHz and the controller rebound to its new address.

## Observations

- The server successfully transmitted and received mDNS on the actual LAN interface.
- Early network-only attempts failed because the socket had no active pairing advertisement or current lease.
- Direct-IP attempts sometimes targeted stale leases and did not prove router packet loss.
- BLE discovery found the correct socket and its vendor/product, discriminator, and commissioning characteristics.
- The BTP handshake failed repeatedly with `The specified UUID is not allowed for this operation`.
- Running from Terminal did not change this error.

References identified the same Noble/macOS issue and Project CHIP's Darwin guidance. That guidance recommends the
Apple **Bluetooth Central Matter Client Developer Mode** profile and a Mac restart. It was not installed during this
stage, so full independent commissioning was not yet possible.

## Privacy Lesson

The first readline masking attempt failed and recorded credentials in a local client log. That log was deleted, the
credential-bearing test storage was removed, and the prompt was replaced with a genuinely hidden `getpass` helper.
The client now removes Wi-Fi credentials on exit. Raw client logs and controller storage are excluded from the repo.

## Result

The controller framework worked for network discovery and stock protocol execution, but the macOS BLE permission
problem blocked a complete commissioning attempt. The next required step was to enable Apple's BLE developer mode.
