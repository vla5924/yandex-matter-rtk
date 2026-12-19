# Experiment Log

All timestamps below are local time on 2026-12-19. This log separates actual observations from hypotheses and
records failed approaches so they are not repeated blindly.

## 1. Initial Router Inspection

The router's local admin interface was accessible through the agent browser. The initial device-status page showed
DHCP enabled and a 2.4 GHz network on channel 6, 20 MHz, WPA2, and 802.11b/g/n. The user had not observed the
socket in the client list during previous commissioning attempts, but that alone did not distinguish a failed join
from a short-lived join.

Wireless basic, security, access-control, and advanced settings were read without changes. They showed a visible
SSID, WPA2-Personal/AES, disabled MAC filtering, disabled client isolation, disabled multicast-to-unicast, and
disabled band steering.

## 2. First Controlled Yandex Attempt — Around 20:48–20:52

The Station discovered the socket and the app waited for Wi-Fi. Router logs subsequently showed association and a
DHCP lease at 20:50:51, followed by disassociation at 20:52:02. This disproved the initial assumption that the
socket could never join the network. The app had not reached a useful error message; it continued waiting.

At this point, local reachability checks were performed after the socket had disconnected. They could not explain
why commissioning failed while it was online.

## 3. Settings And Restart Tests

- The phone was connected to 2.4 GHz and the Yandex app was restarted.
- A second controlled attempt associated at 21:21:15 and disconnected at 21:22:26.
- The Station was power-cycled. The following attempt associated at 21:39:01 and disconnected at 21:40:13.
- The router was power-cycled. The following attempt associated at 21:50:07 and disconnected at 21:51:19.
- WAN QoS was disabled as a single targeted configuration change. The following attempt associated at 22:03:19
  and disconnected at 22:04:30–22:04:31.
- Internet connectivity was verified after the QoS change. QoS was then restored to its original enabled state.

**Outcome:** none of these actions fixed commissioning. Further untargeted restarts were stopped.

## 4. Multicast And Matter Evidence Collection

Native `dns-sd` browsing captured valid `_matterc._udp` advertisements from the socket during pairing. A lookup
resolved a valid host, port 5540, and both IPv4 and IPv6 link-local addresses. An operational `_matter._tcp`
service briefly appeared once, then disappeared.

Yandex's `_yandexio._tcp` services were also discoverable, including the Station Midi. Local ping to the Station
succeeded over IPv4 and IPv6 link-local. This established that the LAN was carrying some local discovery traffic;
it did not prove that the Station could complete the secure commissioning exchange.

The provider documentation supplied by the user was consulted:

- Network setup: <https://alice.yandex.ru/support/ru/smart-home/network-setup>
- Connection troubleshooting:
  <https://alice.yandex.ru/support/ru/smart-home/third-party/troubleshooting/no-connection.md>
- Matter troubleshooting:
  <https://alice.yandex.ru/support/ru/smart-home/third-party/troubleshooting/matter.md>
- Tested devices: <https://alice.yandex.ru/support/ru/smart-home/supported-matter-devices.md>

The tested-device list explicitly includes YNDX-00540 and Station Midi.

## 5. Docker Controller Path

Docker Desktop was started to run a Linux Matter controller. The official image
`ghcr.io/matter-js/python-matter-server:stable` downloaded successfully and exposed detailed logging options.

Docker's host network was nevertheless a virtual `192.168.65.0/24` environment. A native mDNS probe inside the
container found no Yandex services. Enabling Docker Desktop's **Enable host networking** option did not change
this: that option connects host and container localhost services; it does not provide physical-LAN multicast.

A macvlan network was attempted but Docker on macOS rejected `en0` as a parent interface. Docker exposed no
Bluetooth adapter. These limitations made Docker unsuitable for a reliable commissioning test on this Mac.

## 6. Native Python SDK Path

`home-assistant-chip-core==2025.7.0` was installed into an isolated Python virtual environment. The first import
failed because `chip.tlv` was missing. Installing the matching `home-assistant-chip-clusters==2025.7.0` supplied
the generated cluster/TLV modules and fixed the import.

A temporary controller fabric initialized successfully. Production PAA certificates were fetched from the
official DCL using the reference server's certificate-fetching implementation. The first commissioning attempt
failed at mDNS transmission on macOS with `No route to host` on inactive interfaces.

A direct-IP variant reached the point of constructing `PBKDFParamRequest`, but the Python SDK failed to send UDP
to the socket with the same error. Normal Python UDP sockets and the Mac's routing table worked, so this was an
SDK/platform issue rather than proof of a missing LAN route.

The Python path was abandoned in favor of maintained Matter.js tooling; the scripts are retained for comparison,
not as the recommended next controller.

## 7. Native Matter.js Controller

Node.js 24 was installed. `matter-server`, `@matter-server/ws-client`, and `ws` were installed in an isolated
project. The server was started with `--primary-interface en0`, detailed logs, and a local-only WebSocket listener.
The log confirmed multicast binding to the Mac's actual Wi-Fi address and successful mDNS transmit/receive.

The client used `setWifiCredentials`, setup-code decoding, `commissionWithCode`, and `commissionOnNetwork`. Early
network-only attempts could not discover the device because the pairing window or lease had expired. Direct-IP
attempts sent PASE requests without acknowledgement, but later log inspection showed no new socket association or
DHCP event at those times. Those results must not be interpreted as proof that the router drops PASE traffic.

After moving the Mac to 2.4 GHz, the controller was restarted and rebound to the new address. The router confirmed
the Mac, phone, and Station on 2.4 GHz, and client isolation was confirmed off. Later reset attempts still did not
necessarily create a fresh association.

## 8. Full BLE Commissioning Attempt

The controller was restarted with `--bluetooth-adapter`, and the client used `networkOnly=false` so the Mac could
supply Wi-Fi credentials itself. Native macOS Bluetooth bindings were present in the installed Noble package.

The controller:

1. Reported Bluetooth powered on.
2. Discovered a peripheral advertising Matter service `fff6`.
3. Matched the expected setup discriminator and vendor/product `5130+540`.
4. Discovered the expected C1, C2, and C3 characteristics.
5. Read additional commissioning data and attempted a BTP handshake.
6. Failed with `The specified UUID is not allowed for this operation` on each connection attempt.

Running the controller from Terminal did not change the result. The matching issue
[stoprocent/noble#27](https://github.com/stoprocent/noble/issues/27) describes the same failure on macOS. The
linked [espressif/esp-matter#637](https://github.com/espressif/esp-matter/issues/637) points to Project CHIP's
Darwin documentation. That documentation calls for Apple's **Bluetooth Central Matter Client Developer Mode**
profile and a Mac restart.

The profile was not installed and no Mac restart was performed. Full socket-to-router commissioning therefore
remains untested with the independent controller.

## 9. Security And Privacy Incident

The first Node client used a readline override intended to hide input, but terminal echo recorded the Wi-Fi
password and setup code in its local client log. The server redacted credentials correctly. The client was changed
to use a genuinely hidden `getpass` subprocess, the exposed log was deleted, and the credential-bearing test
storage was removed. A later client cleanup step removes Wi-Fi credentials on exit.

Do not reproduce the old input override. Raw client logs and controller storage are excluded from this repository.
Changing the Wi-Fi password is a reasonable precaution; no password change was performed by the agent.
