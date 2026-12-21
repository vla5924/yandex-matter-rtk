# Controller Diagnostics

## Recommended Controller: Matter.js

The maintained implementation is [matter-js/matterjs-server](https://github.com/matter-js/matterjs-server). The
experiment used `matter-server` 1.6.2 with Matter.js 0.18.2 and Node.js 24.

The useful server options are:

```bash
matter-server \
  --storage-path ./data \
  --primary-interface en0 \
  --listen-address 127.0.0.1 \
  --log-level debug
```

Add `--bluetooth-adapter` for full BLE-assisted commissioning. The server reports whether BLE is enabled and
whether the adapter has reached `poweredOn`. A local-only WebSocket listener avoids exposing the controller to the
LAN. The dashboard was available at `http://127.0.0.1:5580`, but the test used the client API directly.

The client API supports:

- `setWifiCredentials(ssid, password)` to supply Wi-Fi settings for commissioning.
- `commissionWithCode(code, networkOnly, { timeout })` for QR/manual-code commissioning.
- `parseOnboardingPayload(code)` to decode a setup PIN locally for direct-IP diagnostics.
- `commissionOnNetwork(setupPinCode, { ipAddr, timeout })` for a device already on the network.
- `removeWifiCredentials()` to clear the credential after the test.

The full commissioning flow after a factory reset should use `networkOnly=false` and a working Bluetooth adapter.
`networkOnly=true` cannot supply initial Wi-Fi credentials to a device that is not already network-connected.

## Python SDK Experiment

The older native Python path used these matching packages:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install \
  home-assistant-chip-core==2025.7.0 \
  home-assistant-chip-clusters==2025.7.0
```

The `chip` package, not the newer `matter` namespace, is required by these wheels. The cluster package is needed
for `chip.tlv` and generated cluster objects. `ChipDeviceCtrl.DiscoveryType.DISCOVERY_NETWORK_ONLY` was used for
network discovery; `CommissionIP` was used to test direct IP.

The controller initialized with a test fabric, but macOS UDP transmission failed with `No route to host` even
though normal UDP sockets and system routing worked. This is a platform/SDK issue, not evidence against the
router. Use Matter.js for continuation unless there is a specific reason to revisit the Python controller.

## Production Attestation

Production PAA roots were fetched from the official DCL using the reference implementation in
`matter_server.server.helpers.paa_certificates`. No test-net DCL was intentionally enabled for the native
Matter.js server; its bundled production seed and current DCL certificates were used.

Do not bypass attestation to make commissioning appear successful. If certificate validation fails in a later
attempt, preserve the exact failure and verify the device's production chain and DCL information.

## Docker Limitations Observed

- The official Linux image was accessible and supported detailed SDK logging.
- `--network host` on Docker Desktop exposed a virtual `192.168.65.x` network rather than the physical LAN.
- The container received no Yandex mDNS advertisements in the direct probe.
- Docker Desktop's **Enable host networking** setting only connects host/container localhost services. It did not
  change the container's subnet or physical multicast visibility.
- `macvlan` creation with `--opt parent=en0` failed on macOS.
- No Bluetooth adapter was exposed to the container.

These are reasons not to trust a commissioning failure produced only by that Docker setup. A native Linux host
with LAN access and BLE remains a valid alternative.

## macOS BLE Limitation

The native controller successfully discovered the correct socket, its service, and its commissioning
characteristics. It failed during the BTP handshake with `The specified UUID is not allowed for this operation`.
Running from Terminal did not fix it.

References:

- [Noble issue #27](https://github.com/stoprocent/noble/issues/27) reports the same error with Matter.js on macOS.
- [ESP Matter issue #637](https://github.com/espressif/esp-matter/issues/637) links to the Darwin workaround.
- [Project CHIP Darwin guide](https://github.com/project-chip/connectedhomeip/blob/master/docs/guides/darwin.md)
  documents Apple's **Bluetooth Central Matter Client Developer Mode** profile and the required Mac restart.

The profile download requires an Apple ID. It was not installed during the initial experiment, so the early BLE
handshake failure was not evidence of a socket/router defect. The user subsequently installed it and restarted the
Mac, which allowed BTP and full commissioning to proceed. See `experiments/05-apple-profile-and-full-commissioning.md`.

## Operational Discovery Result

With the BLE issue resolved, the controller completed PASE, attestation, `AddNoc`, and Wi-Fi setup. It then failed
at operational discovery with `Resolving (no address known)` and `Operative reconnection with device failed` after
approximately 4m15s. The socket did not advertise a usable operational service, and dual-stack did not change it.

This is the current failure boundary; no custom controller implementation is needed. The relevant stock controller
logs and protocol stages are summarized in `experiments/05-apple-profile-and-full-commissioning.md` and
`experiments/06-operational-discovery-and-dual-stack.md`.

## Browser Automation Notes

The router UI is an older framed web interface. Useful techniques discovered during the session:

- Use the visible DOM snapshot before constructing locators.
- `#contentIframe` identifies the embedded content frame; a generic `iframe` locator did not work reliably.
- A top-level menu label such as `Status` can be ambiguous with a nested WLAN Status link.
- Buttons can be present but covered by the browser overlay. When normal clicks fail, an explicit DOM `.click()`
  on the already-verified control was used for QoS, after checking its state.
- Read the actual radio/checkbox state, not just row text.
- Wait for asynchronous frame loading and take a new snapshot before judging that log entries are absent.

No router factory reset was performed. The only network configuration change was the temporary QoS test, which
was reverted and verified.
