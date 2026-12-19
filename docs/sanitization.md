# Sanitization Notes

## What This Repository Excludes

The repository intentionally does not contain:

- Wi-Fi or PPPoE passwords, Matter setup codes, PINs, or raw onboarding payloads.
- Public IP addresses, PPPoE usernames, router serial numbers, or provider-internal addresses.
- SSIDs, hostnames, MAC addresses, fabric identifiers, service instance identifiers, or node-specific logs.
- Controller storage, generated certificates, private keys, test fabrics, downloaded PAA bundles, or runtime data.
- Raw client/server logs, dependency directories, virtual environments, or shell history.

The only retained technical identifiers are the product model, vendor/product numbers needed to recognize the
correct Matter device, firmware version, generic protocol port, and timestamps useful for correlating events.

## Previous Exposure And Cleanup

An early readline masking attempt failed and terminal echo wrote the Wi-Fi password and setup code to a local
client log. That log was deleted. The credential-bearing controller storage was removed. Subsequent input used a
hidden `getpass` subprocess, and the client removes its Wi-Fi credential when exiting.

No secrets are copied into this repository. Changing the Wi-Fi password remains a reasonable precaution; the
agent did not change it.

## Before Adding New Material

1. Read the complete candidate file, including JSON, compressed logs, shell commands, and process arguments.
2. Remove secrets and local identifiers rather than relying only on a filename-based ignore rule.
3. Do not add raw terminal output without redaction. Controller logs may include decoded setup PINs even when the
   original setup code is redacted.
4. Treat `script`, `script -q`, Terminal transcripts, `ps` output, and shell history as potential secret sources.
5. Keep runtime controller storage outside version control. `.gitignore` excludes `data*/`, `*.log`, and common
   generated artifacts, but exclusions are not a substitute for review.
6. Scan both the working tree and staged diff before committing. A secret deleted from a later file revision may
   still exist in Git history.

## Live Debugging Artifacts

At the user's request, original live-debugging scripts, environments, and temporary files remain in the parent
workspace for possible reuse. They are **outside** this repository and are not sanitized by implication. Do not
copy them wholesale into `matter-debugging/` or publish the parent workspace.
