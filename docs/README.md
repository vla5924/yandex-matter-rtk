# Investigation Guide

## Problem

A Yandex Station Midi discovers a YNDX-00540 Matter-over-Wi-Fi smart socket and appears to send Wi-Fi settings,
but the Yandex app waits indefinitely for the socket to join Wi-Fi. The same Station and socket previously worked
with a different router. The current router is an ST-704N with firmware V4.0.0-250121.

## Important Conclusions

- The socket can associate to 2.4 GHz Wi-Fi, receive a DHCP lease, and advertise `_matterc._udp` with a valid
  IPv4 address, IPv6 link-local address, and UDP port 5540.
- During several Yandex commissioning attempts, the socket disconnected from Wi-Fi after 71–72 seconds.
- Basic router requirements in Yandex's documentation were checked and match: WPA2-Personal/AES, 802.11b/g/n,
  channel 6 at 20 MHz, DHCP enabled, SSID broadcast enabled, client isolation disabled, multicast-to-unicast
  disabled, band steering disabled, IGMP snooping enabled, and LAN/WLAN bridging intact.
- Restarting the Station and router did not change the failure. Disabling WAN QoS did not help; QoS was restored.
- The Station, phone, and Mac were verified on the same 2.4 GHz network in later tests. Client isolation was
  confirmed disabled in the live configuration.
- Apple's **Bluetooth Central Matter Client Developer Mode** profile was subsequently installed and the Mac was
  restarted. BLE pairing, PASE, attestation, certificate issuance, Wi-Fi setup, and DHCP then succeeded.
- The failure is specifically **operational discovery**: the socket does not advertise a usable operational address,
  and the controller times out after approximately 4m15s before the socket deassociates.
- Enabling dual-stack gave the Mac a global IPv6 address and preserved IPv4 connectivity, but did not change the
  operational-discovery failure. Missing IPv6 is therefore not the root cause.

The remaining hypothesis is device firmware/state handling or a router–device incompatibility during the
commissioning-to-operational transition. A second identical socket or a verified firmware update path is the most
useful next comparison; generic Wi-Fi changes have not addressed the failure.

## Documents

- [Experiment index](experiments/README.md): all experiments in chronological order, with outcomes and caveats.
- [Network findings](network-findings.md): verified settings, evidence, and interpretation limits.
- [Experiment log](experiment-log.md): chronological tests, outcomes, and misleading observations.
- [Controller diagnostics](controller-diagnostics.md): Matter.js, Python SDK, Docker, BLE, and macOS results.
- [Continuation guide](continuation.md): recommended next experiments and evidence to collect.
- [Sanitization notes](sanitization.md): exclusions and secret-handling requirements.
- [Scripts](../scripts/README.md): reusable diagnostics and setup commands.

## Reusable Tooling

`scripts/matterjs/` contains the maintained Matter.js server/client flow. It supports full BLE commissioning,
network-only commissioning, direct-IP diagnostics, hidden input, and Wi-Fi credential cleanup.

`scripts/matter_commission.py` preserves the older Python SDK experiment for reference. Its macOS UDP errors are
documented in the controller notes; it is not the recommended next path.

`scripts/mdns_probe.py` checks mDNS reception natively or inside Docker, using the Python `zeroconf` package.

## Safety And Privacy

Do not commit Wi-Fi passwords, Matter setup codes/PINs, PPPoE credentials, public IP addresses, router serial
numbers, MAC addresses, hostnames, controller fabrics, raw logs, or runtime storage. Runtime state and logs are
ignored by `.gitignore`, but every new artifact still needs manual review.
