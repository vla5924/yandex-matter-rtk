# 01 — Router Inspection And Yandex Attempts

**Date:** 2026-12-19

## Goal

Determine whether the ST-704N's basic wireless configuration prevented the YNDX-00540 socket from joining the
network and whether the Station or router needed a restart.

## Method

- Inspected the router's device, wireless, security, access-control, LAN, multicast, and DHCP settings.
- Ran controlled commissioning attempts through the Yandex app with the phone on 2.4 GHz.
- Compared router association and DHCP logs with the app's waiting screen.
- Restarted the Station and then the router, repeating commissioning after each restart.

## Observations

- The 2.4 GHz network used WPA2-Personal/AES, 802.11b/g/n, channel 6, and 20 MHz width.
- SSID broadcast was enabled; client isolation, MAC filtering, multicast-to-unicast, and band steering were disabled.
- DHCP was enabled and provided normal private address assignments.
- At 20:50:51, the socket associated and received an IP address, then disconnected at 20:52:02.
- At 21:21:15, it associated again and disconnected at 21:22:26.
- After a Station restart, it associated at 21:39:01 and disconnected at 21:40:13.
- After a router restart, it associated at 21:50:07 and disconnected at 21:51:19.

The initial assumption that the socket could never join the router was therefore wrong. It repeatedly joined and
obtained an address, but did not stay connected long enough for commissioning to finish.

## Result

No basic setting or restart fixed the failure. Further untargeted restarts were stopped. The next useful evidence
was to observe Matter discovery and packet/protocol stages while the socket was still online.
