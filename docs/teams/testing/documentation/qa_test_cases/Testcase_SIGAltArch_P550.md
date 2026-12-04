---
title: QA:Testcase SIG/AltArch P550
author: Chris Stackpole
contributors: 
tags:
  - testing
  - qa
revision_date: 2026-10-09
rc:
  prod: Rocky Linux
  level: Final
render_macros: true
---

## Description

This is to ensure that the SiFive HiFive P550 has been tested.

All items in this category are considered ⬇️ - Low priority. It would be good to have this tested, but if it isn't or if it fails then it is inconsequential. 

## Releases, Architectures, and ISO's

| Distro         | aarch64 | ppc64le | riscv64 | s390x | x86_64 |
| -------------- | ------- | ------- | ------ | ----- | ------ |
| Rocky Linux  9 | N/A     | N/A     | N/A    | N/A   | N/A    |
| Rocky Linux 10 | N/A     | N/A     | ⬇️      | N/A   | N/A    |

## Setup

1. A P550
2. A 16G+ sized USB thumbdrive formated EXT4

## How to test

### Installation

!!! info "NOTE"
    Before you begin, it really helps at least looking at and getting familiar with the official documentation. Even though it's not the most clear at times. Especially the [update guide](https://www.sifive.com/document-file/hifive-premier-p550-image-update-procedure).

!!! info "NOTE"
    When plugging in the USBA-USBC serial connection, there are MULTIPLE tty serial consoles!! That is NOT obvious from their docs. So pay very close attention to dmesg when plugging in the cable. For the testing below, /dev/ttyUSB3 is the serial connection of the chip while /dev/ttyUSB5 was the serial connection to the BMC board. Both can be connected to via `screen /dev/ttyUSBX 115200`.

!!! warn "Careful!"
    When the docs say to format the USB ext4... they mean it... Don't waste time with a FAT32 USB drive!

1. Grab the latest firmware from [the upstream Github repo](https://github.com/sifiveinc/freedom-u-sdk/releases). You MUST use the $(date)-HFP550 firmware. At the 10.3 release, the firmware used is 2026.08.00-HFP550.
2. Download the latest Risc-V image. The latest version as of this writing is [Rocky-10-SBC-Generic-10.3-20261112.0.riscv64](https://rocky.deadbatteries.work/10.3/images/riscv64/Rocky-10-SBC-Generic-10.3-20261112.0.riscv64.raw.xz).
3. Put the bootloader_ddr5_secboot.bin from #1 onto the USB drive. Put the uncompressed Rocky image onto the drive. You will need a 16GB+ sized USB drive!
4. When the docs tell you to "Hit any key to stop autoboot" to interrupt the boot process, they mean that first serial connection to the chip (ttyUSB3 on the test system), NOT the serial connection to the BMC (ttyUSB5 on the test system).
5. Once you have the shell `=> `, follow these steps:-

```bash
usb reset
ls usb 0    # useful to verify files; also allows copy/paste in serial
ext4load usb 0 0x90000000 bootloader_ddr5_secboot.bin
es_burn write 0x90000000 flash
# There have been noted issues moving forward without this:-
env default -f -a
env save
# The next step is to write the image:-
es_fs write usb 0 Rocky-10-SBC-Generic-${version-date-string}.raw mmc 0
reset cold
```

!!! info "NOTE"
    These notes are still in flux. Follow [this issue](https://git.resf.org/testing/meta/issues/33) for more information tracking P550 instructions.

### Is there a display output?

Description:- Please verify that any external display outputs work.

### Does the device boot?

Description:- Device should boot to prompt without error.

### Can you log-in?

Description:- User should be able to log in with the following credentials.

User:rocky / password:rockylinux

### Does sudo work?

Description:- `sudo ls` is sufficient for this test.

### Is the README there and correct for this device?

Description:- `cat ~/README` and verify content and that the correct device is listed.

### Does the expand filesystem script work?

Description:-  See README for details for each device. In most cases `sudo rootfs-expand` .

### Can the device connect to a wireless network?

Description:- Verify the wifi works. Generic directions below.

```
sudo nmcli radio wifi = enabled
sudo nmcli dev wifi list
sudo nmcli dev wifi connect network-ssid password "network-password"
```

### Can the device connect to ethernet RJ45 network?

Description:- Not valid for every device. Verify with an ethernet cable that an ip is given when running `ip a`.

### Can the device get package updates?

Description:- Update to latest packages. `sudo dnf clean all && sudo dnf update`

Note: depending on when this test is run, you may have to switch to the testing repos first. See channel for details.

### Do all USB ports work on the device?

Description:- Please check every USB port. Using a keyboard is the quick/easy test.

### Can you upgrade from previous version to latest?

Description:- This requires starting with a fresh install of a previous version then manually updating to the latest. Primary concern is kernel installs and boots after upgrade.

Note:- depending on when this test is run, you may have to switch to the testing repos first. See channel for details.
