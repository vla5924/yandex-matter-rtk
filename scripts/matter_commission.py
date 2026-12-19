import argparse
import asyncio
import getpass
import logging
from pathlib import Path

from chip import CertificateAuthority, ChipDeviceCtrl, ChipStack, logging as chip_logging, native
from chip.setup_payload import SetupPayload


async def commission(arguments: argparse.Namespace) -> None:
    chip_logging.RedirectToPythonLogging()
    chip_logging.SetLogFilter(chip_logging.LOG_CATEGORY_DETAIL)
    native.Init()
    storage_path = Path(arguments.storage).resolve()
    storage_path.parent.mkdir(parents=True, exist_ok=True)
    stack = ChipStack.ChipStack(str(storage_path), enableServerInteractions=False)
    authority_manager = CertificateAuthority.CertificateAuthorityManager(
        stack, stack.GetStorageManager()
    )
    authority_manager.LoadAuthoritiesFromStorage()
    if not authority_manager.activeCaList:
        authority = authority_manager.NewCertificateAuthority()
        authority.NewFabricAdmin(vendorId=0xFFF1, fabricId=1)
    elif not authority_manager.activeCaList[0].adminList:
        authority_manager.activeCaList[0].NewFabricAdmin(vendorId=0xFFF1, fabricId=1)
    authority = authority_manager.activeCaList[0]
    controller = authority.adminList[0].NewController(paaTrustStorePath=arguments.trust_store)
    try:
        print("Matter controller initialized on the local network.", flush=True)
        if arguments.initialize_only:
            print("Controller initialization verified.", flush=True)
            return
        if arguments.ssid:
            password = getpass.getpass("Wi-Fi password (not displayed): ")
            controller.SetWiFiCredentials(arguments.ssid, password)
            del password
        setup_code = getpass.getpass("Matter setup code (not displayed): ").strip()
        if arguments.ip_address:
            setup_passcode = SetupPayload().ParseManualPairingCode(setup_code).setup_passcode
            commissioning_call = controller.CommissionIP(
                arguments.ip_address, setup_passcode, arguments.node_id
            )
        else:
            commissioning_call = controller.CommissionWithCode(
                setup_code,
                arguments.node_id,
                discoveryType=ChipDeviceCtrl.DiscoveryType.DISCOVERY_NETWORK_ONLY,
            )
        result = await asyncio.wait_for(commissioning_call, timeout=arguments.timeout)
        print(f"Commissioning succeeded for node {result}.", flush=True)
    except Exception as error:
        print(f"Commissioning failed: {type(error).__name__}: {error}", flush=True)
        raise
    finally:
        authority_manager.Shutdown()
        stack.Shutdown()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--storage", default="./matter-test-fabric.json")
    parser.add_argument("--trust-store", default="")
    parser.add_argument("--node-id", type=int, default=1234)
    parser.add_argument("--timeout", type=int, default=180)
    parser.add_argument("--ssid")
    parser.add_argument("--ip-address")
    parser.add_argument("--initialize-only", action="store_true")
    arguments = parser.parse_args()
    logging.basicConfig(level=logging.DEBUG, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    asyncio.run(commission(arguments))
