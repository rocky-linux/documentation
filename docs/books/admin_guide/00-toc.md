---
title: Learning Linux With Rocky
author: Steven Spencer
contributors: Antoine Le Morvan, Gerard Arthus, yangxuan74, Patrick Starrenburg, Serge Croisé, Krista Burdine
---
<!-- markdownlint-disable MD025 MD007 -->

# Learning Linux with Rocky

The Administrator's Guide is a collection of educational documents for system administrators. Future System Administrators can use it to get up to speed; current System Administrators can use it for a refresher; and any Linux user can use it to learn more about the Linux environment, commands, processes, and more. Like all documents of this type, it will evolve and update over time.

We start with an Introduction to Linux, which outlines Linux, distributions, and the ecosystem around the operating system.

To practice, you need a Rocky Linux system, ideally a virtual machine that you can break and reinstall. If you do not have one, follow the [installation guide](../../guides/installation.md).

Linux Commands covers essential commands to get up to speed with Linux. More experienced users should also consult the following chapter on Advanced Linux Commands.

The VI Text Editor deserves its own chapter. While Linux comes with many editors, VI is one of the most powerful. Other commands sometimes use identical syntax to VI (`sed` comes to mind). So, knowing something about VI, or at least demystifying its essential functions (how to open a file, save, quit, or quit without saving), is very important. As they use the editor, the user will become more comfortable with other VI functions. An alternative is `nano`, which Rocky Linux installs by default (except in a minimal installation). While not as versatile, it is simple to use, straightforward, and gets the job done.

We can then get into the deep functioning of Linux to discover how the system addresses:

* User Management
* File System
* Process Management

Backup and restoration are essential for the System Administrator. Linux offers many software solutions to enhance backups (rsnapshot, lsyncd, etc.). It is valuable to know the essential backup components within the operating system. In this chapter, we investigate two tools: `tar` and the less widespread `cpio`.

System Startup is also an important read because system management during the boot process has evolved significantly since `systemd` arrived.

Task Management, Implementing the Network, and Software Management (including installation) complete the daily work of an administrator.

You can then go further with the Special permissions, About `systemd`, and Log management chapters.

The Conclusions chapter gathers tips to make daily life on the command line more pleasant.
