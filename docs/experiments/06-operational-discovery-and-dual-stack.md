# 06 — Operational Discovery And Dual-Stack

**Date:** 2026-12-21

## Goal

Determine whether the missing operational advertisement was caused by an IPv4-only network, DHCP changes, or a loss
of basic LAN reachability after Wi-Fi provisioning.

## Method

- Re-ran full BLE-assisted commissioning with continuous `_matterc._udp` and `_matter._tcp` capture.
- Inspected the router's DHCP table during operational reconnect, including the tab opened by **Show Client**.
- Compared the socket's live association, ARP entry, IP reachability, and mDNS advertisements over time.
- Changed only **WAN IP Protocol → IPv4/IPv6** with the default **Stateless DHCPv6 (SLAAC)** and DNS requests on.
- Verified that the Mac received a global IPv6 address while IPv4 internet remained available, then repeated full
  commissioning with dual-stack enabled.

## Observations

### Before Dual-Stack

The socket associated at 19:26:07 and received `192.168.0.21`. The controller's operational resolver had no address
and timed out at 19:30:23. The router logged repeated deassociation at the same time. The DHCP lease remained in the
lease table even after the socket disappeared from the live wireless-client table.

A later DHCP refresh confirmed the socket's address, so an earlier read that missed it was not proof of missing
DHCP. The other new lease in the table belonged to a different device and was not used as evidence about the socket.

### With Dual-Stack

Enabling dual-stack produced a global IPv6 address on the Mac and preserved IPv4 internet access. This proved that
the router could advertise an IPv6 prefix on the LAN; it was not merely an administrative toggle with no effect.

The next full attempt again passed BLE, attestation, and Wi-Fi setup. Nevertheless:

- No operational `_matter._tcp` advertisement from the socket appeared.
- The controller remained at `Resolving (no address known)`.
- The socket could answer IPv4 ping during part of the reconnect window, but its operational service was absent.
- The attempt failed after 4m15s with the same operational-reconnection error.
- The socket subsequently became unreachable.

## Result

Global IPv6 did not change the failure. Missing IPv6 is not the root cause, and a static DHCP reservation would not
address the observed problem. The remaining fault is specifically the socket's commissioning-to-operational
transition, possibly device firmware/state handling or a router–device incompatibility affecting that transition.

The evidence does not support another generic Wi-Fi restart, QoS change, or IPv6 change as a fix. A useful next
experiment is a second identical socket or a checked device firmware update path, compared against the same stock
controller and log sequence.
