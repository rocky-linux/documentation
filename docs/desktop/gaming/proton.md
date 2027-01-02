---
title: Gaming on Linux with Proton
author: Joseph Brinkman
contributors: Steven Spencer, Ganna Zhyrnova
ai-contributors: Claude (claude-opus-5-6)
---

## Introduction

Proton is a project by Valve to bring gaming to the Linux desktop within their Steam client. Proton is a fork of [Wine](https://www.winehq.org/), a compatibility layer used to run Windows applications on Linux (and on other POSIX-compliant operating systems).

Since Proton's conception in August 2018, 802 reviews have been posted to the [Proton Compatible Steam Group](https://store.steampowered.com/curator/33483305-Proton-Compatible/about/)! This is tremendous progress by Valve and the Proton community, as only 27 games were originally tested and certified at their original release date.

Unlike Wine, Proton typically requires no configuration and is intended for the complete beginner. Just install Steam!

## Assumptions

* A Rocky Linux Workstation with a desktop environment
* Flatpak
* Steam account

## Install Steam

Install Steam with Flatpak:

```bash
flatpak install steam 
```

Enter option `20` to choose `app/com.valvesoftware.Steam/x86_64/stable` and press ++enter++ to install Steam.

![Installing Steam option 20](images/Timeline_1_01_00_22_00.jpg)

After installing Steam, it will automatically start updating.

![Steam updates](images/Timeline_1_01_04_16_00.jpg)

After updating, you must sign into your Steam account. You should sign up for an account if you do not have one.

![Steam](images/Timeline_1_01_06_09_04.jpg)

## Enable Proton compatibility

Steam enables Proton by default for games that do not have a native Linux build, so you do not need to change a setting first. Older guides mention an "Enable Steam Play for all other titles" switch. [Valve made that behavior the default in June 2025](https://store.steampowered.com/news/app/593110/view/500577186633220571).

Some unverified titles work flawlessly with Proton but need controller mappings or something relatively minor. For this reason, the author recommends testing them yourself!

To use a different Proton version for one game, right-click the game in your library, select ++"Properties"++, then ++"Compatibility"++, and choose a version from the "Select compatibility tool" list. "Default" is the option that Steam recommends for that game.

If a game also has a Linux version, back up your saves before you switch, because the two versions can keep them in different folders. This guide explains [how to choose between a game's Linux version and Proton](https://steamvaults.org/blog/steam-linux-native-vs-proton-build).

!!! warning "Compatibility is not always universal"

    Many people report issues with ProtonDB-compatible games, while Linux-compatible games work fine. This is often due to SELinux policies protecting the filesystem.

    First, check the system's SELinux status with:

    ```
    sestatus
    ```
    
    This will return one of three results:

    * SELinux status:                 disabled (if SELinux protection is switched off completely)
    * SELinux status:                 permissive (if SELinux is in permissive mode)
    * SELinux status:                 enforcing (if SELinux is fully protecting your system)

    If SELinux is disabled, it will not be what is causing your issues with the game. If it is in enforcing mode, then it could be the culprit. Try temporarily setting SELinux to permissive mode before gameplay with:

    ```
    sudo setenforce 0
    ```

    After gameplay is completed, remember to set your SELinux policy back to enforcing with:

    ```
    sudo setenforce 1
    ```

    For a more permanent solution that keeps SELinux policies in place, you must research what rule is blocking your game, which requires a more thorough understanding of SELinux and the underlying tools. Look at [our guide on SELinux Security](../../guides/security/learning_selinux.md) for a more thorough look at SELinux.

## Conclusion

Download your favorite Windows title and try it out! No further configuration is necessary. Happy gaming!
