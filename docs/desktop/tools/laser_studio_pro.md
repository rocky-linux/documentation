---
title: Laser engraving with Laser Studio Pro
author: Antoine Le Morvan
contributors:
tested_with: 10.1
tags:
  - Desktop
  - Laser engraving
  - Maker
---

## Introduction

Laser engraving uses a focused beam of light to burn, darken or vaporize the surface of a material. A hobby laser engraver is a small CNC (Computer Numerical Control) machine: a laser module (often a blue diode of 5 to 40 W) moves over a bed along the X and Y axes, and switches on and off following a program written in G-code. Depending on the power, the speed and the number of passes, the same machine can **engrave** (photos, text, logos), **mark** (a fine line) or **cut** (plywood, MDF (Medium Density Fiberboard), acrylic, leather, or cardboard).

Most hobby engravers run the open source firmware [GRBL](https://github.com/gnea/grbl). The computer sends the G-code over USB, line by line, and GRBL drives the motors and the laser.

!!! warning "A laser engraver is a dangerous machine"

    The beam that engraves the material can also start a fire or injure your eyes in a fraction of a second.

    - **Never leave the machine unattended** while it runs. A flame can appear within seconds, especially when cutting.
    - **Wear safety glasses** made for the wavelength of your laser (often 445 to 455 nm for a blue diode). Sunglasses do not protect you. Everyone in the room needs them.
    - **Ventilate or extract the fumes** to the outside: engraving releases smoke and fine particles.
    - **Keep a fire extinguisher** (CO₂ or powder) within reach, and nothing flammable around the machine.
    - **Never engrave PVC, vinyl, polycarbonate, ABS, fiberglass or carbon fiber**: they release toxic and corrosive fumes (chlorine for PVC). If you do not know what a material is made of, do not engrave it.

## Prerequisites and assumptions

- A Rocky Linux 10 workstation with a desktop environment
- `sudo` privileges
- A GRBL laser engraver connected over USB

## Laser Studio Pro

[Laser Studio Pro](https://github.com/Jgood3d/laser-studio-pro) is a GRBL control software for laser engravers and cutters, written in Python with Qt 6. It covers the whole workflow, from the design to the engraving:

- engraving of images (photos, logos) with several dithering methods
- vector cutting, marking and engraving: SVG (Scalable Vector Graphics) and DXF (Drawing Exchange Format) import, or vectorization of an image
- a vector editor with generators: finger-jointed box, keychain, puzzle, Christmas ornament, coaster
- a layer system, with settings stored per machine and per material
- guided calibration: test matrix, forward and return offset
- G-code generation with a 2D preview, a job queue and framing
- machine profiles from a built-in catalog
- an interface in English, French, German and Spanish

The development of the project is by laser engraving enthusiasts, and the hosting of its source code is on GitHub: [https://github.com/Jgood3d/laser-studio-pro](https://github.com/Jgood3d/laser-studio-pro). Bug reports and contributions are welcome there.

Laser Studio Pro is free software, distributed under the [GNU General Public License version 3 or later](https://www.gnu.org/licenses/gpl-3.0.html) (GPL-3.0-or-later). You can use it for free, for all your projects, study and change its code, and share your changes, provided modified versions stay under the same license.

## Installing Laser Studio Pro

You can find Laser Studio Pro packaged in a [Copr repository](https://copr.fedorainfracloud.org/coprs/alemorvan/laser-studio-pro/), built for Fedora and for Enterprise Linux 10 (x86_64 and aarch64). The package uses the libraries of the system (PyQt6, OpenCV, NumPy), some of which come from EPEL.

Enable the EPEL repository and the CRB repository it depends on:

```bash
sudo dnf install epel-release
sudo crb enable
```

Enable the Copr repository, then install the package:

```bash
sudo dnf copr enable alemorvan/laser-studio-pro
sudo dnf install laser-studio-pro
```

Updates of Laser Studio Pro will then arrive with the usual system updates (`sudo dnf upgrade`).

### Access to the serial port

The engraver shows as a serial device (`/dev/ttyUSB0` or `/dev/ttyACM0`). Only members of the `dialout` group can use it. Add your user to this group:

```bash
sudo usermod -aG dialout $USER
```

Log out and back in for the change to take effect, then check with the `groups` command that `dialout` is in the list.

### Starting the application

Laser Studio Pro shows up in the applications menu. You can also start it from a terminal:

```bash
laser-studio-pro
```

The interface follows the language of your desktop. To change it, use **File › Settings… › Language and theme**.

## Your first engraving: a wooden keychain

This example engraves a "first name" on a "key chain" and cuts its outline, in 3 mm birch plywood. It goes through the three things to set once and for all: the engraver, the layers and the material.

### Setting up the engraver

At the first start, after the safety warning, the **First steps** window opens. Its four steps make sure that your first job lands in the right place on the bed. You can open it again later from **Help › First steps**.

![The First steps window](images/laser_studio_pro_first_steps.png)

#### 1. Choose your machine

Click **Open the catalog**. Find the brand and the model of your engraver (the search field helps), check the work area shown on the right, and click **Create the profile**. Laser Studio Pro now knows the size of your bed, and the power and the speed of your laser.

![The machine catalog](images/laser_studio_pro_machine_catalog.png)

Your engraver is not in the catalog? Select **File › Settings… › Engraver Settings**, click **+ New machine**, and type the **Bed Width (X)** and **Bed Depth (Y)** of the work area, and the **Spot Size** of your laser, given by the manufacturer (often 0.08 to 0.1 mm for a diode).

![The engraver settings](images/laser_studio_pro_engraver_settings.png)

#### 2. Connect

Switch the engraver on, plug it in over USB, and click **Connect**. The **Engraver** panel at the bottom of the window shows the connection. When connected, the state reads **Idle** and the position of the head shows on the right.

![The engraver connected and idle](images/laser_studio_pro_engraver_connected.png)

!!! tip

    The port does not appear? Check that your user belongs to the `dialout` group (see above), and try another USB cable: some cables only charge and carry no data.

#### 3. Home the machine

If your engraver has limit switches, click **Home**: the head moves to its origin to learn its exact position. Do it each time you switch the engraver on. Without limit switches, Laser Studio Pro detects it at the connection and never sends the homing command: move the head by hand to the front left corner before switching the engraver on.

#### 4. The GRBL configuration

The settings of the firmware are in **File › Settings… › GRBL Configuration**. With the engraver connected, use **Read config**: Laser Studio Pro reads the real settings of the machine, including the **Maximum S value ($30)** used to compute the power percentages.

![The GRBL configuration](images/laser_studio_pro_grbl_configuration.png)

Keep the default values to start with: the **M4 dynamic** laser command adapts the power to the real speed of the head, and the **Safe cutting order** engraves before cutting, and cuts the inside of a part before its outline, so that nothing moves during the job.

Before each job, also adjust the **focus** (the height of the laser above the material) with the method of your manufacturer, and do it again each time the thickness of the material changes. A blurry or wide engraving almost always comes from a forgotten focus.

### Creating the keychain

1. Open the **Engrave a Vector Image** tab. On the empty canvas, click **Keychain** (it is also in the generators at the top of the toolbar on the right of the canvas).

2. Type the first name in **Text or name(s)** (here, `Steven`), then select the **Font** and the **Text height**.

3. Choose the **Ring position** and the diameters of the ring and of its hole.

4. The preview on the right shows the result and its size: red is cut, blue is engraved.

   ![The keychain generator](images/laser_studio_pro_keychain_generator.png)

5. Click **Import**. The name goes on the **Engraving** layer, the outline and the ring on the **Cut** layer.

!!! tip

    Type one name per line to make several keychains at once.

### Setting up the layers and the material

Two notions work together in the **Layers** tab:

- the **layers** tell **what** the laser does: **Engraving** fills the surfaces line by line (blue), **Cut** follows the outlines at high power and low speed to go through the material (red), **Marking** follows the outlines at low power for a thin line (green). The layers run from top to bottom: engraving first, cutting last.
- the **material profile** tells **how hard**: you do not cut 3 mm plywood like 2 mm leather.

Each layer has its own settings:

- **Power (%)**: the higher, the darker and the deeper.
- **Speed (mm/min)**: the slower, the longer the laser stays on the same spot, and the more it burns.
- **Passes**: how many times the laser goes over the same path. To cut a thick material, two medium passes often work better than a single very slow one.

Create a profile for your material: click the **New Profile...** icon next to the **Material profile** list and name it, for example `Birch plywood 3 mm`. Then set the power, the speed and the passes of the **Engraving** and **Cut** layers. Laser Studio Pro saves them in this material automatically, machine by machine: the next time, choosing the material in the list is enough.

![The Layers tab with the new material profile](images/laser_studio_pro_layers.png)

The values of the screenshot are only a starting point: each laser is different. To find yours, engrave a **Tools › Test matrix** on an offcut of the same material: it engraves a grid of small squares, each with its own power and speed. Choose the best looking square for the engraving, and the fastest speed that cuts cleanly through for the cut.

### Generating and checking the G-code

Click **GENERATE G-CODE** (or press ++f5++). The **2D G-Code Preview** tab shows the path of the laser, layer by layer, with the number of lines and the estimated time of the job.

![The 2D preview of the keychain](images/laser_studio_pro_keychain_2d_preview.png)

### Framing and engraving

1. Lay the plywood on the bed and adjust the focus.

2. Press ++shift+f6++ to **frame the outline**: the head goes around the real outline of the keychain with the laser at 0.5 %, just enough to see the dot without marking the material. Move the material (or the job) if the keychain goes past its edge, and frame again.

3. Put on your safety glasses, and press ++ctrl+enter++ (**Send to laser**). Laser Studio Pro asks for a last confirmation, lists anything that looks wrong in the job, then counts down a few seconds before starting.

   ![The confirmation before engraving](images/laser_studio_pro_confirm_before_engraving.png)

4. **Stay next to the machine** until the end. To stop immediately, press ++f9++ or click the red **Emergency stop** button of the toolbar: the laser switches off immediately.

Once you have completion of the cut, wait a few seconds for the smoke to clear before you open the cover and take the keychain out.

## Conclusion

Laser Studio Pro brings a complete laser engraving workflow to Rocky Linux, from the design to the G-code, with packages that follow the system updates. You set the engraver, the layers and the material profiles, one time. The next keychain only takes: a name, a click of **Import**, and a select of a framing. The **Tools** menu offers other generators built on the same principle, and the **Engrave an Image** tab engraves your photos.
