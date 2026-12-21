# Network Findings

## Environment

| Component | Verified detail |
| --- | --- |
| Router | ST-704N, hardware v2.0, firmware V4.0.0-250121 |
| Matter hub | Yandex Station Midi |
| Device | Yandex YNDX-00540 smart socket, Matter over Wi-Fi |
| Phone | Samsung Galaxy S26 Ultra, Android 17, no VPN reported |
| Initial controller network | Separate 2.4 GHz and 5 GHz SSIDs, WPA2-Personal |

The socket is listed by Yandex as a tested Matter device, and Station Midi is listed as a compatible Matter hub.
The user reports that this Station/device combination previously worked behind another router, which is no longer
available. The user also initially reported smart-bulb failures; the controlled experiments in this repository used
the smart socket.

## Router Settings Verified

The following were read through the local administrative interface. They should be rechecked before another test,
because this record describes the state at the time of inspection, not a guarantee for the future.

| Setting | Observed state | Relevance |
| --- | --- | --- |
| 2.4 GHz mode | 802.11b/g/n | Matches Yandex guidance |
| Channel and width | Channel 6, 20 MHz | Matches Yandex guidance |
| Encryption | WPA2-Personal, AES only | Matches Yandex guidance |
| IEEE 802.11w | Capable | Not required |
| SHA256 authentication | Disabled | Avoids an unnecessary compatibility change |
| SSID broadcast | Enabled | Matter devices can discover the network |
| Client isolation | Disabled | Checked again in the live configuration |
| Multicast-to-unicast | Disabled | Matches Yandex guidance |
| Band steering | Disabled | Separate SSIDs remain in use |
| MAC access control | Disabled | No MAC allow/deny block |
| Client limit | Disabled | No artificial connection cap |
| DHCP server | Enabled, normal private pool and gateway | Socket obtained leases |
| Ethernet-to-wireless blocking | Disabled | Wired/wireless traffic not intentionally blocked |
| IGMP snooping | Enabled | Matches Yandex guidance |
| WAN IGMP proxy | Enabled | LAN/WAN multicast service present |
| Interface grouping | LAN ports and both radios in the same enabled bridge | No observed group-based isolation |
| IPv4 IP/port filtering | Disabled | No custom local traffic filter found |
| IPv6 ACL | Disabled | No explicit IPv6 access-control block |
| WAN protocol | Initially IPv4-only PPPoE; later enabled IPv4/IPv6 with SLAAC | Dual-stack tested; no improvement |
| MLD proxy | Disabled | Recorded but not changed during the final experiment |
| WAN QoS | Initially enabled | Tested and restored after no improvement |

## Association And DHCP Evidence

During successful Wi-Fi joins, router logs showed this sequence for the socket:

1. `Associated STA ... on wlan0` (2.4 GHz).
2. DHCP `OFFER` and `ACK` assigning a private LAN IPv4 address.
3. A `_matterc._udp` service advertisement visible to a Mac on the LAN.
4. `Deassociated STA ... on wlan0` about 71–72 seconds after association when commissioning did not complete.

Observed joins occurred at 20:50:51, 21:21:15, 21:39:01, 21:50:07, and 22:03:19 local time on 2026-12-19.
Addresses changed after the router restart, so future tests must use the current DHCP lease rather than a stored IP.

## Matter Discovery Evidence

`dns-sd` on macOS repeatedly discovered the socket's commissioning service. A representative service lookup showed:

- Service type: `_matterc._udp.local.`.
- Vendor/product: `VP=5130+540`.
- Commissioning mode: `CM=1`.
- UDP port: `5540`.
- Both IPv4 and IPv6 link-local addresses advertised.
- An 11-digit manual pairing code could be decoded locally by controller tooling.

The socket's hostname and service instance changed between attempts and are intentionally omitted here. A separate
`_matter._tcp` operational service briefly appeared during one attempt but disappeared again; this is not enough
to claim successful commissioning.

## Operational-Discovery Evidence

After Apple's BLE developer profile was installed, the stock controller completed PASE, attestation, `AddNoc`, and
Wi-Fi provisioning. The socket then failed to advertise a usable operational `_matter._tcp` service. The controller
stayed at `Resolving (no address known)` for approximately 4m15s and reported `Operative reconnection with device
failed`. Router logs showed deassociation immediately after this timeout, while the DHCP lease could remain listed
until its normal expiry.

Enabling dual-stack later gave the Mac a global IPv6 address and preserved IPv4 internet access. The same missing
operational advertisement and timeout occurred with global IPv6 present. This rules out missing IPv6 as the root
cause and leaves device firmware/state handling or a router–device incompatibility during the operational transition
as the main remaining hypotheses.

## Interpretation Limits

- Association and DHCP prove that the socket **can** join this router; they do not prove that it remains joined
  throughout every test.
- An active `_matterc._udp` advertisement proves discovery worked at that moment, not that PASE or commissioning
  completed.
- ICMP ping responses were inconsistent. A timeout alone is not proof that the Matter endpoint is broken; UDP
  reachability, mDNS, ARP, association state, and protocol logs must be evaluated together.
- The first direct-IP tests sometimes targeted an expired lease. Their `EHOSTUNREACH` and missing PASE
  acknowledgements are not valid evidence of a router transport failure unless the socket was freshly associated.
- IPv6 link-local addresses worked for mDNS and local ping tests. Dual-stack was subsequently enabled and did not
  fix the operational-discovery failure, so missing IPv6 is not the root cause.

## Client-Band And Isolation Checks

The router client table subsequently confirmed the Station Midi, Samsung phone, and Mac on 2.4 GHz. This removed
cross-band forwarding as the explanation for those particular tests. Client isolation was explicitly confirmed to
be disabled using the actual radio-button state, not just the displayed row text.

A power-cycle and reset did not always create a new association. A factory-reset device generally needs a
commissioner to supply Wi-Fi credentials over BLE; network-only commissioning cannot bootstrap that device merely
because a previous lease existed.
