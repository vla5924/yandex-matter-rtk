# 02 — Multicast, QoS, And Network Diagnostics

**Date:** 2026-12-19

## Goal

Test whether multicast handling, WAN QoS, interface grouping, client bands, or IP assignment prevented local Matter
commissioning after the socket had joined Wi-Fi.

## Method

- Captured `_matterc._udp` and `_matter._tcp` using native `dns-sd` on the Mac.
- Checked the socket's advertised host, IPv4/IPv6 addresses, UDP port, vendor/product, and commissioning mode.
- Inspected LAN bridging, IGMP snooping/proxy, multicast-to-unicast, filtering, and client isolation.
- Temporarily disabled WAN QoS as a single configuration change, then restored it after testing.
- Later moved the Mac, phone, and Station to the same 2.4 GHz network and verified client state directly.

## Observations

- The socket advertised valid commissioning information, including IPv4 and IPv6 link-local addresses and UDP 5540.
- The Station's Yandex service was also discoverable, and the Station responded over IPv4 and IPv6 link-local.
- The socket accepted its address and could respond to local network probes while it remained online.
- At 22:03:19, with QoS disabled, the socket associated and received an address, then disconnected at 22:04:30.
- Internet access worked after the QoS change. QoS was restored and verified enabled again.
- Both radios and LAN ports belonged to the same enabled bridge; no wired-to-wireless blocking was enabled.
- Later checks confirmed that the Station, phone, and Mac were all on 2.4 GHz and client isolation was disabled.

## Result

No evidence identified a basic multicast, QoS, band, or isolation misconfiguration as the root cause. Local mDNS
worked during commissioning, but that did not prove that operational discovery would work after `AddNoc`.

A DHCP reservation was considered as a way to make later tests easier to read, but it was not used: changing the
address could not by itself repair an absent operational advertisement.
