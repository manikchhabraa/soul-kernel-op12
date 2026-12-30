# SoulKernel Builder — OnePlus 12 (`waffle` / `sm8650`)

Cloud-compiled, KMI-compatible Linux `6.1.182` custom kernel for **OnePlus 12 (`waffle`)** running **crDroid 13.1 (`17.0`, `6.1.182-g4091cd2fbe73`)**.

- **Zero local disk/RAM usage:** Built on GitHub Actions (`ubuntu-24.04`) with AOSP Prebuilt Clang (`r487747c`) + `ccache`.
- **Magisk-compatible:** Packages an **AnyKernel3** zip that updates only `Image` inside `boot_a`/`boot_b` — preserving your original `waffle` DTB and leaving `init_boot` (Magisk 31.1) untouched.
- **KMI-safe optimizations:**
  - C-level kernel wakelock blocker (`/sys/module/wakeup/parameters/wl_blocklist`) targeting Qualcomm `qcom_rx_wakelock`, `IPA_WS`, `IPA_CLIENT_APPS_WAN_COAL_CONS`, `IPA_CLIENT_APPS_LAN_CONS`, `rmnet_ipa`, and `cne_wifi_qos_wl`.
  - TCP BBR congestion control (`CONFIG_DEFAULT_BBR=y`).
