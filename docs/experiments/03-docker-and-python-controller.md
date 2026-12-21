# 03 — Docker And Python Controller Experiments

**Date:** 2026-12-19

## Goal

Run an independent Matter controller to reproduce the Yandex failure and expose a precise protocol error rather than
rely on the app's indefinite waiting message.

## Docker Attempt

The official Linux `python-matter-server` image was downloaded and started with detailed SDK logging. Docker Desktop
nevertheless used a virtual `192.168.65.0/24` network. A native mDNS probe inside the container received no Yandex
advertisements. Enabling Docker Desktop's host-networking option did not change this; it only connects host and
container localhost services. A macvlan attempt failed on macOS, and no Bluetooth adapter was exposed to Docker.

**Conclusion:** Docker could not provide a trustworthy LAN commissioning test on this Mac.

## Python SDK Attempt

The isolated environment installed `home-assistant-chip-core==2025.7.0` and the matching
`home-assistant-chip-clusters==2025.7.0`. The second package supplied the missing `chip.tlv` and generated cluster
modules. A temporary controller initialized successfully with production PAA certificates fetched from the DCL.

Network-only commissioning failed during mDNS transmission on macOS with `No route to host` on inactive interfaces.
Direct-IP commissioning constructed `PBKDFParamRequest`, but the SDK failed to send it with the same error. Normal
Python UDP sockets and the system route to the socket worked, so this was an SDK/platform problem, not proof of a
router fault.

**Conclusion:** the native Python SDK was unsuitable for a valid independent test. Maintained Matter.js tooling was
used next instead of modifying the controller protocol.

## Artifacts

The reusable scripts are retained in `scripts/matter_commission.py` and `scripts/mdns_probe.py`. Their limitations
are documented in `docs/controller-diagnostics.md`; they are not the recommended next controller.
