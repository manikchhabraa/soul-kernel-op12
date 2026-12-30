#!/usr/bin/env python3
"""
Applies KMI-safe SoulKernel optimizations to crDroid sm8650 (6.1.182) kernel source:
  1. C-level kernel wakelock blocker in drivers/base/power/wakeup.c
     - Zero changes to struct wakeup_source or exported symbol ABIs (100% GKI KMI-safe)
     - Configurable live at /sys/module/wakeup/parameters/wl_blocklist
     - Pre-seeded with verified OnePlus 12 Qualcomm Wi-Fi/modem wakelock offenders
"""
import pathlib
import sys

WAKEUP_HELPER = r'''
/* SoulKernel KMI-safe wakelock blocker (live tunable via /sys/module/wakeup/parameters/wl_blocklist) */
#include <linux/moduleparam.h>
static char soul_wl_blocklist[512] =
	"qcom_rx_wakelock;IPA_WS;IPA_CLIENT_APPS_WAN_COAL_CONS;IPA_CLIENT_APPS_LAN_CONS;rmnet_ipa;cne_wifi_qos_wl";
module_param_string(wl_blocklist, soul_wl_blocklist, sizeof(soul_wl_blocklist), 0644);

static bool soul_wl_is_blocked(const char *name)
{
	const char *p = soul_wl_blocklist;
	size_t nlen;

	if (!name || !*name || !*p)
		return false;

	nlen = strlen(name);
	while (*p) {
		const char *sep = strchr(p, ';');
		size_t tok_len = sep ? (size_t)(sep - p) : strlen(p);

		if (tok_len > 0 && nlen >= tok_len && strncmp(name, p, tok_len) == 0) {
			if (nlen == tok_len || name[tok_len] == '%' || (name[tok_len] >= '0' && name[tok_len] <= '9'))
				return true;
		}
		if (!sep)
			break;
		p = sep + 1;
	}
	return false;
}
'''

TARGET_SIG = "static void wakeup_source_activate(struct wakeup_source *ws)\n{"
TARGET_GUARD = (
    "\tif (WARN_ONCE(wakeup_source_not_registered(ws),\n"
    '\t\t\t"unregistered wakeup source\\n"))\n'
    "\t\treturn;\n"
)
INJECTED_GUARD = TARGET_GUARD + "\n\tif (soul_wl_is_blocked(ws->name))\n\t\treturn;\n"


def patch_wakeup(kernel_root: pathlib.Path) -> None:
    wakeup_c = kernel_root / "drivers/base/power/wakeup.c"
    src = wakeup_c.read_text(encoding="utf-8")
    if "soul_wl_is_blocked" in src:
        print("wakeup.c already patched, skipping.")
        return

    if TARGET_SIG not in src:
        sys.exit(f"ERROR: Could not find wakeup_source_activate signature in {wakeup_c}")
    if TARGET_GUARD not in src:
        sys.exit(f"ERROR: Could not find wakeup_source_not_registered guard in {wakeup_c}")

    src = src.replace(TARGET_SIG, WAKEUP_HELPER + "\n" + TARGET_SIG, 1)
    src = src.replace(TARGET_GUARD, INJECTED_GUARD, 1)
    wakeup_c.write_text(src, encoding="utf-8")
    print(f"Successfully patched {wakeup_c} with SoulKernel KMI-safe wakelock blocker.")


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit("Usage: apply_soul_patches.py <kernel_source_dir>")
    kernel_root = pathlib.Path(sys.argv[1]).resolve()
    patch_wakeup(kernel_root)


if __name__ == "__main__":
    main()
