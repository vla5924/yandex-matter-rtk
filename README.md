# Matter-over-Wi-Fi Commissioning Investigation

**Status:** paused on 2026-12-19. This repository records evidence and reusable diagnostics; commissioning is not
fixed and a router root cause has not been proved.

The YNDX-00540 socket can join the router, receive DHCP, and advertise Matter, but Yandex commissioning repeatedly
fails after 71–72 seconds. Basic router requirements and restarts were tested without success. A native Matter.js
controller discovered the correct device over BLE, but macOS blocked its BTP handshake before full commissioning.

Start with the [documentation index](docs/README.md). See the [continuation guide](docs/continuation.md) for the
next experiment and [scripts](scripts/README.md) for reusable tooling.

Do not commit credentials, pairing codes, raw logs, controller storage, or local identifiers. Read the
[sanitization notes](docs/sanitization.md) before adding evidence. Original live-debugging artifacts remain in the
parent workspace at the user's request and are not sanitized by implication.
