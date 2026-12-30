### AnyKernel3 Ramdisk Mod Script
## osm0sis @ xda-developers
## Configured for OnePlus 12 (waffle / sm8650) - crDroid 17.0 (Magisk-compatible)

properties() { '
kernel.string=SoulKernel for OnePlus 12 (waffle / sm8650)
do.devicecheck=1
do.modules=0
do.systemless=1
do.cleanup=1
do.cleanuponabort=0
device.name1=waffle
device.name2=OP5929L1
device.name3=OP595DL1
supported.versions=14-17
supported.patchlevels=
'; }

### AnyKernel setup
block=/dev/block/by-name/boot;
is_slot_device=1;
ramdisk_compression=auto;
patch_vbmeta_flag=auto;
no_block_display=1;

### AnyKernel methods (DO NOT CHANGE)
. tools/ak3-core.sh;

### AnyKernel boot install
# Only replaces Image inside boot_a/boot_b; preserves exact original waffle DTB
# and leaves init_boot (Magisk 31.1 root) completely untouched.
split_boot;
flash_boot;
