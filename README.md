# Matter-over-Wi-Fi Commissioning Investigation

**Status:** updated on 2026-12-21. This repository records evidence and reusable diagnostics; commissioning is not
fixed and a router root cause has not been proved.

The YNDX-00540 socket can join the router, receive DHCP, and advertise Matter. Full commissioning now passes BLE,
attestation, and Wi-Fi setup, but the socket does not advertise its operational identity. The controller times out
after 4m15s, and the socket deassociates. Dual-stack IPv6 did not change this result.

Start with the [documentation index](docs/README.md) and the
[chronological experiment series](docs/experiments/README.md).
See the [continuation guide](docs/continuation.md) for the next experiment and [scripts](scripts/README.md) for
reusable tooling.

Do not commit credentials, pairing codes, raw logs, controller storage, or local identifiers. Read the
[sanitization notes](docs/sanitization.md) before adding evidence. Original live-debugging artifacts remain in the
parent workspace at the user's request and are not sanitized by implication.
