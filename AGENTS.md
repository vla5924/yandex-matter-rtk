# Agent Guidance

- Read `docs/README.md` first, then `docs/experiments/README.md` and `docs/continuation.md` before another
  experiment.
- Keep this repository separate from the live-debugging artifacts in the parent workspace. Do not copy raw logs,
  controller storage, test fabrics, dependencies, or credentials here.
- Never commit Wi-Fi/PPPoE passwords, Matter setup codes/PINs, public IPs, SSIDs, hostnames, MAC addresses,
  serial numbers, private keys, or raw terminal output. Follow `docs/sanitization.md` and scan staged changes.
- Do not claim a root cause from stale DHCP leases, missing ping responses, Docker-only failures, Python SDK UDP
  errors, or macOS BLE handshake errors. The limitations are documented in `docs/controller-diagnostics.md`.
- Prefer the maintained Matter.js tooling in `scripts/matterjs/`. Supply SSIDs and addresses as arguments and
  passwords/setup codes only through hidden prompts. Clear Wi-Fi credentials after each test.
- Use one controlled change at a time. Do not factory-reset the router or change WAN IPv6 again as a fix; dual-stack
  was tested and did not help. Apple's BLE developer profile was subsequently installed and enabled full
  commissioning. QoS was tested and restored.
- Keep Markdown and script lines at or below 120 characters. Update `docs/experiment-log.md` with outcomes and
  distinguish observations, failed tooling, and hypotheses.
- Validate Node.js syntax, Python syntax, JSON parsing, line width, and sensitive-data scans after changes. Do
  not commit or push unless the user explicitly requests it.
