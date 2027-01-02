---
title: QA:Testcase RDP Graphics Mode
author: Trevor Cooper
contributors: Chris Stackpole
tested_with: 10.2
tags:
  - testing
  - qa
revision_date: 2026-05-08
rc:
  prod: Rocky Linux
  ver: 10
  level: Final
render_macros: true
---

!!! info "Associated release criterion"
    This test case is associated with the [Release_Criteria#rdp-graphics-mode-behaviors](../../guidelines/release_criteria/r10/10_release_criteria.md#rdp-graphics-mode-behaviors) release criterion. If you are doing release validation testing, a failure of this test case may be a breach of that release criterion.

## Description

This test case will verify that release-blocking installers function as intended using the RDP installation method (via gnome-remote-desktop) on supported systems and classes of hardware.

* All items in this category are considered ⬇️ - Low priority. It would be good to have this tested, but if it isn't or if it fails then it is inconsequential.

## Releases, Architectures, and ISO's

| Distro         | aarch64 | ppc64le | riscv64 | s390x | x86_64 |
| -------------- | ------- | -------- | ------ | ----- | ------ |
| Rocky Linux  9 | N/A     | N/A      | N/A    | N/A   | N/A    |
| Rocky Linux 10 | ⬇️       | ⬇️        | ⬇️      | ⬇️     | ⬇️      |

## Setup

1. Obtain access to supported system and hardware class to be installed.
2. Prepare appropriate media for the selected ISO to be tested.
   - Example: [QA:Testcase Media USB dd](Testcase_Media_USB_dd.md)
3. Obtain access to remote system with an RDP client installed to use for RDP connection.

!!! info "Suggested RDP Clients"
    [`freerdp`](https://freerdp.com) is an RDP client provided in Rocky Linux but any RDP client may be used.

## How to test

1. Boot the system from the prepared optical, USB media or virtual device attachment.
   - Examples: [QA:Testcase Custom Boot Methods Boot ISO](Testcase_Custom_Boot_Methods_Boot_Iso.md)
2. At the GRUB prompt, interrupt the kernel boot by pressing the letter `e` and specify the following options on the line that starts with 'linux':
   `inst.rdp inst.rdp.username=user inst.rdp.password=password`
3. Proceed with installation on the test system by pressing Ctrl+x. **Depending on installer choices this MAY destroy all the data on the test system.** If you are watching the screen, it should boot to the text installer screen for anaconda reading "Starting GNOME remote desktop in RDP mode..." followed by "GNOME remote desktop is now running." Take node of the IP listed.
4. From the client system, use the IP, user, and password to connect to the installer. You may need to accept the self-signed installer certificate to continue.

!!! error "DATA LOSS"
    If you choose to complete the installation of the test system any/all data on the system may be lost. Please do not install on a system whose contents you need to keep.

!!! info "NOTE"
    The s390x installer is different. There isn't a graphical installer option. Instead, it will boot into a choice for either RDP or text install. Select RDP and enter the user/password at the prompt.

## Expected Results

1. Connection to (with direct mode) or from (in connect mode) to the Anaconda installer using RDP is possible.
2. Anaconda installer presents a usable graphical installation environment.
3. System under test can be installed normally.
4. After reboot system boots correctly.
5. User is able to log in after boot.

{% include 'teams/testing/qa_testcase_bottom.md' %}
