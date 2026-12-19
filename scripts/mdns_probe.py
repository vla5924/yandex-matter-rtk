import argparse
import asyncio
from zeroconf import ServiceBrowser, ServiceListener, Zeroconf


class DiscoveryListener(ServiceListener):
    def add_service(self, zeroconf: Zeroconf, service_type: str, name: str) -> None:
        print(f"Discovered: {name} ({service_type})", flush=True)

    def update_service(self, zeroconf: Zeroconf, service_type: str, name: str) -> None:
        pass

    def remove_service(self, zeroconf: Zeroconf, service_type: str, name: str) -> None:
        pass


async def main(service_type: str) -> None:
    zeroconf = Zeroconf()
    listener = DiscoveryListener()
    browser = ServiceBrowser(zeroconf, service_type, listener)
    await asyncio.sleep(10)
    browser.cancel()
    zeroconf.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("service_type", help="For example _matterc._udp.local. or _yandexio._tcp.local.")
    arguments = parser.parse_args()
    asyncio.run(main(arguments.service_type))
