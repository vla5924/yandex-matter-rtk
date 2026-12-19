import { MatterClient } from "@matter-server/ws-client";
import WebSocket from "ws";
import { spawnSync } from "node:child_process";

function readSecret(prompt) {
    console.error(prompt);
    const result = spawnSync(
        "/usr/bin/python3",
        ["-I", "-c", "import getpass; print(getpass.getpass(''), end='')"],
        { stdio: ["inherit", "pipe", "inherit"], encoding: "utf8" },
    );
    if (result.status !== 0) throw new Error("Could not read hidden input");
    return result.stdout.trim();
}

function usage() {
    console.error(
        "Usage: node commission.mjs --ssid <SSID> [--server <URL>] [--network-only | --ip <address>]",
    );
}

const options = {
    server: "ws://localhost:5580/ws",
    networkOnly: false,
};
const arguments_ = process.argv.slice(2);
for (let index = 0; index < arguments_.length; index += 1) {
    const argument = arguments_[index];
    if (argument === "--ssid") options.ssid = arguments_[++index];
    else if (argument === "--server") options.server = arguments_[++index];
    else if (argument === "--network-only") options.networkOnly = true;
    else if (argument === "--ip") options.ipAddress = arguments_[++index];
    else if (argument === "--help" || argument === "-h") {
        usage();
        process.exit(0);
    } else {
        usage();
        throw new Error(`Unknown argument: ${argument}`);
    }
}
if (!options.ssid) {
    usage();
    process.exit(2);
}
if (options.ipAddress && !options.networkOnly) {
    console.error("--ip is a network-only diagnostic; omitting BLE by design.");
}

const client = new MatterClient(options.server, (url) => new WebSocket(url));
let credentialsSet = false;

try {
    await client.startListening();
    console.log("Connected to the local Matter controller.");
    const password = readSecret("Wi-Fi password: ");
    await client.setWifiCredentials(options.ssid, password);
    credentialsSet = true;
    const setupCode = readSecret("Matter setup code: ");
    let node;
    if (options.ipAddress) {
        const payload = await client.parseOnboardingPayload(setupCode);
        console.log("Starting direct-IP commissioning; watch the controller log.");
        node = await client.commissionOnNetwork(payload.setup_pin_code, {
            ipAddr: options.ipAddress,
            timeout: 180_000,
        });
    } else {
        console.log("Starting commissioning; watch the controller log.");
        node = await client.commissionWithCode(setupCode, options.networkOnly, {
            timeout: 180_000,
        });
    }
    console.log(`Commissioning succeeded for node ${node.node_id}.`);
} catch (error) {
    console.error("Commissioning failed:", error);
    process.exitCode = 1;
} finally {
    if (credentialsSet) await client.removeWifiCredentials().catch(() => {});
    client.disconnect();
}
