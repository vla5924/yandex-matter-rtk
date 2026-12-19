# Diagnostic Scripts

These tools are intentionally separate from the original live-debugging artifacts in the parent workspace. They
contain no stored SSIDs, passwords, setup codes, or local IP addresses. Supply current values at runtime.

## Matter.js Controller — Recommended

Requires Node.js 22.13+; Node.js 24 was tested. From this directory:

```bash
npm install
npm run server -- --primary-interface en0
```

The server listens only on `127.0.0.1:5580` by default and stores runtime state in the ignored `data/` directory.
Use a separate terminal for the client.

### Full Commissioning After A Factory Reset

Start the server with BLE enabled:

```bash
npm run server:ble -- --primary-interface en0 --listen-address 127.0.0.1
```

Then run:

```bash
node commission.mjs --ssid 'YOUR_2_4_GHZ_SSID'
```

The client defaults to `networkOnly=false`, allowing BLE-assisted Wi-Fi provisioning. Enter the password and setup
code through the hidden prompts. It removes Wi-Fi credentials on exit. On macOS, a working BTP connection may
require Apple's Bluetooth Central Matter Client Developer Mode profile and a restart; see the controller notes.

### Network-Only Commissioning

Use this only when the device is already connected and advertising a commissioning window:

```bash
npm run server -- --primary-interface en0
node commission.mjs --ssid 'YOUR_2_4_GHZ_SSID' --network-only
```

A factory-reset device that has not received Wi-Fi credentials will not become connected merely because this mode
is selected.

### Direct-IP Diagnostic

First confirm the current DHCP lease and that the device is actively in commissioning mode:

```bash
npm run server -- --primary-interface en0
node commission.mjs --ssid 'YOUR_2_4_GHZ_SSID' --ip 192.0.2.10
```

`192.0.2.10` is documentation-only placeholder text; substitute the live private address. Direct IP bypasses
mDNS discovery, not Matter security or attestation. An unreachable result is meaningful only while the device has
a valid current lease.

### Local Controller URL

The default is `ws://localhost:5580/ws`. Override it without embedding any credentials:

```bash
node commission.mjs --ssid 'YOUR_2_4_GHZ_SSID' --server ws://127.0.0.1:5580/ws
```

## Python SDK Controller — Historical Reference

Create an isolated virtual environment outside the repository or in an ignored `*-venv/` directory:

```bash
python3 -m venv ../matter-controller-venv
../matter-controller-venv/bin/python -m pip install \
  home-assistant-chip-core==2025.7.0 \
  home-assistant-chip-clusters==2025.7.0
```

Check initialization without entering credentials:

```bash
../matter-controller-venv/bin/python -I matter_commission.py --initialize-only
```

The script accepts `--storage`, `--trust-store`, `--ssid`, `--ip-address`, `--node-id`, and `--timeout`. Its
prompted values are not stored by the script. A test fabric is generated in the storage path and should be treated
as sensitive runtime data. The macOS UDP failures encountered with this SDK are documented in
`../docs/controller-diagnostics.md`; prefer Matter.js for new experiments.

## mDNS Probe

Install `zeroconf` in an isolated environment and run:

```bash
python3 -I mdns_probe.py _matterc._udp.local.
```

Use `_yandexio._tcp.local.` to verify Yandex hub discovery. The probe listens for ten seconds and prints newly
discovered services. It is useful for checking native LAN visibility versus Docker's isolated network. Do not save
unredacted output if it contains device identifiers.
