# Experiment Index

These documents preserve the investigation in chronological order. Each records the purpose, method, observations,
and conclusion, including failed approaches and evidence that initially looked misleading.

1. [Router inspection and Yandex attempts](01-router-inspection-and-yandex-attempts.md)
2. [Multicast, QoS, and network diagnostics](02-multicast-qos-and-network-diagnostics.md)
3. [Docker and Python controller experiments](03-docker-and-python-controller.md)
4. [Native Matter.js and BLE limitations](04-native-matterjs-and-ble-limitations.md)
5. [Apple BLE profile and full commissioning](05-apple-profile-and-full-commissioning.md)
6. [Operational discovery and dual-stack](06-operational-discovery-and-dual-stack.md)

## Current Failure Boundary

The most recent valid attempts show that BLE pairing, PASE, attestation, `AddNoc`, Wi-Fi setup, and DHCP succeed.
The socket then fails to advertise its operational Matter identity, and the controller times out without a usable
operational address. Dual-stack IPv6 does not change this behavior.

Do not treat stale DHCP reads, Docker-only discovery failures, Python SDK UDP errors, or early macOS BLE failures as
proof of a router root cause. Those are documented tooling limitations, not demonstrations of the socket's fault.

## Next Evidence To Collect

- Whether another identical YNDX-00540 socket completes the same stock commissioning flow.
- The socket's current firmware version and any supported update path or release notes.
- If a second socket also fails, whether its failure is identical at the operational-discovery stage.
- If one succeeds, differences in router state or the original socket's provisioning history.
