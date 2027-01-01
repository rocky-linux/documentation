---
title: Introduction to Linux
---
<!-- markdownlint-disable MD025 MD007 -->

# Introduction to the Linux Operating System

In this chapter, you will learn about GNU/Linux distributions.

****

**Objectives**: In this chapter, you will learn how to:

:heavy_check_mark: Describe the features and possible architectures of an operating system.  
:heavy_check_mark: Recount the history of UNIX and GNU/Linux.  
:heavy_check_mark: Choose the right Linux distribution for your needs.  
:heavy_check_mark: Explain the philosophy of Free and Open-source Software.  
:heavy_check_mark: Discover the usefulness of the shell.  

:checkered_flag: **generalities**, **linux**, **distributions**

**Knowledge**: :star:  
**Complexity**: :star:  

**Reading time**: 10 minutes

****

## What is an operating system?

Linux, UNIX, BSD, Windows, and macOS are all **operating systems**.

!!! abstract

    An operating system is a **set of programs that manages the available resources of a computer**.

As part of this management of resources, the operating system has to:

* Manage the **physical** or **virtual** memory.

    * **Physical memory** consists of RAM modules and the processor cache, which are used for program execution.

    * **Virtual memory**   * Virtual memory is a location on the hard disk (the **swap** partition) that allows the unloading of physical memory and the saving of the system's current state during a power-off shutdown.

* Intercept **access to peripherals**.
  Software can rarely access hardware directly (except for graphics cards for specific needs).

* Provide applications with proper **task management**.
  The operating system is responsible for scheduling processes to occupy the processor

* **Protect files** from unauthorized access.

* **Collect information** about programs in use or in progress.

![Operation of an operating system](images/operating_system.png)

## Generalities UNIX - GNU/Linux

### History

#### UNIX

* **1964 — 1968**:
  MULTICS (MULTiplexed Information and Computing Service) was developed for MIT, Bell Labs (AT&T) and General Electric.

* **1969 — 1971**: After the withdrawal of Bell (1969) and then General Electric from the project, two developers, Ken Thompson and Dennis Ritchie (joined later by Brian Kernighan), judging MULTICS to be too complex, began development of UNIX (UNiplexed Information and Computing Service). Although it was created in Assembly language, the creators of UNIX eventually developed the B language and then C (1971) and completely rewrote UNIX. Because it was developed in 1970, the reference (epoch) date for the start of time for UNIX/Linux systems is January 01, 1970.

C remains one of the most popular programming languages today. A low-level language close to the hardware, it allows the operating system to be adapted to any machine architecture having a C compiler.

UNIX is an open and evolving operating system that has played a major role in the history of computing. It forms the basis for many other systems, such as Linux, BSD, macOS, etc.

UNIX remains relevant today (HP-UX, AIX, Solaris, etc.).

#### GNU Project

* **1984**: Richard Matthew Stallman launched the GNU (GNU's Not Unix) Project, which aims to establish a **free** and **open** Unix system, in which the more important tools are the GCC compiler, Bash shell, Emacs editor, and so on. GNU is a Unix-like operating system. The development of GNU, started in January 1984, is known as the GNU Project. Many GNU programs are released under the auspices of the GNU Project; these are what we call GNU packages.

* **1990**: GNU's own kernel, the GNU Hurd, was started in 1990 (before Linux was started).

#### MINIX

* **1987**: Andrew S. Tanenbaum develops MINIX, a simplified UNIX, to teach operating systems in a simple way. Mr. Tanenbaum makes the source code available.

#### Linux

* **1991**: A Finnish student, **Linus Torvalds**, creates an operating system that runs on his personal computer and names it Linux. He publishes the first version, called 0.02, on the Usenet discussion forum, and other developers help improve the system. The term Linux is a play on words between the founder's first name, Linus, and UNIX.

* **1993**: The Debian distribution is created. Debian is a non-commercial, community-based distribution. Originally developed for servers, it is well-suited for that role; however, it is a universal system that can also be used on a personal computer. Debian forms the basis for many other distributions, such as Mint or Ubuntu.

* **1994**: The commercial distribution Red Hat is created by the company Red Hat, which is today the leading distributor of the GNU/Linux operating system. Red Hat supports the community version Fedora and, until recently, the free distribution CentOS.

* **1997**: The KDE desktop environment is created. It is based on the Qt component library and the C++ development language.

* **1999**: The GNOME desktop environment is created. It is based on the GTK+ component library.

* **2002**: The Arch distribution is created. Its distinctive feature is its rolling release (continuous updates).

* **2004**: Ubuntu is created by the Canonical company (Mark Shuttleworth). It is based on Debian but includes free and proprietary software.

* **2021**: Rocky Linux is created, based on the Red Hat distribution.

!!! info

    Dispute over the name: although people are accustomed to calling the Linux operating system Linux, Linux is strictly a kernel. We must not forget the GNU project's development and contribution to the open-source cause! I prefer to call it the GNU/Linux operating system.

### Market share

<!--
TODO: graphics with market share for servers and pc.
-->

Despite its prevalence, Linux remains relatively unknown to the general public. Linux is hidden within **smartphones**, **televisions**, **internet boxes**, etc. Almost **70% of the websites** in the world are hosted on a Linux or UNIX server!

Linux equips about **3% of personal computers** but more than **82% of smartphones**. The **Android** operating system, for example, uses a Linux kernel.

<!-- TODO: review those stats -->

Linux has equipped 100% of the top 500 supercomputers since 2018. A supercomputer is designed to achieve the highest possible performance with the techniques known at the time of its design, especially in computing speed.

### Architectural design

* The **kernel** is the first software component.

    * It is the heart of the Linux system.
    * It manages the system's hardware resources.
    * The other software components must go through it to access the hardware.

* The **shell** is a utility that interprets user commands and ensures they are executed.

    * Main shells: Bourne shell, C shell, Korn shell, and Bourne-Again shell (bash).

* **Applications** are user programs including but not limited to:

    * Internet browsers
    * Word processors
    * Spreadsheets

#### Multi-task

Linux belongs to the family of time-sharing operating systems. It divides processing time between several programs, transparently switching between them for the user. This implies:

* Simultaneous execution of several programs.
* The scheduler distributes CPU time.
* Reduction of problems caused by a failed application.
* Reduced performance when too many programs are running.

#### Multi-user

MULTICS's purpose was to allow users to work from several terminals (screen and keyboard) on a single computer (which was very expensive at the time). Inspired by this operating system, Linux supports multiple users working simultaneously and independently, each with its own user account, memory space, and access rights to files and software.

#### Multi-processor

Linux can run on multi-processor computers or multi-core processors.

#### Multi-platform

Linux is written in a high-level language that can be adapted to different platforms during compilation. This allows it to run on:

* Home computers (PC and laptop)
* Servers (data and applications)
* Portable computers (smartphones and tablets)
* Embedded systems (car computers)
* Active network elements (routers and switches)
* Household appliances (TVs and refrigerators)

#### Open

Linux is based on recognized standards such as [POSIX](http://en.wikipedia.org/wiki/POSIX), [TCP/IP](https://en.wikipedia.org/wiki/Internet_protocol_suite), [NFS](https://en.wikipedia.org/wiki/Network_File_System), and [Samba](https://en.wikipedia.org/wiki/Samba_(software)), allowing it to share data and services with other systems.

### The UNIX/Linux Philosophy

* Treat everything as a file.
* Value portability.
* Do one thing and do it well.
* KISS: Keep It Simple Stupid.
* "UNIX is a simple operating system, but you have to be a genius to understand the simplicity." (**Dennis Ritchie**)
* "Unix is user-friendly. It just isn't promiscuous about which users it's friendly with." (**Steven King**)

## The GNU/Linux distributions

A Linux distribution is a **consistent set of software** built around the Linux kernel, ready to install and manage itself (installation, removal, configuration). There are **associative** or **community** distributions (Debian, Rocky) and **commercial** distributions (Red Hat, Ubuntu).

Each distribution offers one or more **desktop environments** and provides a set of pre-installed software and a library of additional software. Configuration options (kernel or service options, for example) vary by distribution.

This principle allows distributions to be geared toward **beginners** (Ubuntu, Linux Mint...) or fully customizable for **advanced users** (Gentoo, Arch); distributions can also be better suited for **servers** (Debian, Red Hat) or **workstations** (Fedora).

### Desktop environments

There are many graphical environments such as **GNOME**, **KDE**, **LXDE**, **XFCE**, etc. There is something for everyone, and their **ergonomics** hold their own against Microsoft or Apple systems.

So why is there so little enthusiasm for Linux when this system is practically **virus-free**? Could it be because so many editors (Adobe) and manufacturers (Nvidia) don't play the free game and don't provide versions of their software or **drivers** for GNU/Linux? Perhaps it's fear of change, or the difficulty of finding where to buy a Linux computer, or too few games distributed under Linux. That last excuse, at least, shouldn't hold up for long, with the advent of Steam for Linux.

![GNOME Desktop](images/01-presentation-gnome.png)

The **GNOME 3** desktop environment no longer uses the concept of a desktop but that of GNOME Shell (not to be confused with the command-line shell). It serves as a desktop, dashboard, notification area, and window selector. The GNOME desktop environment is based on the **GTK+** component library.

![KDE Desktop](images/01-presentation-kde.png)

The **KDE** desktop environment is based on the **Qt** component library. It is traditionally recommended for users familiar with Windows.

![Tux - The Linux mascot](images/tux.png)

### Free / Open Source

Users of a Microsoft or Mac operating system must purchase a license to use the system. This license costs money, although it is usually transparent (the license price is included in the computer's price).

The Free Software movement provides mostly free distributions in the **GNU/Linux** world.

**Free** does not mean free!

**Open Source**: the source code is available so that you can consult and modify it under certain conditions.

Free software is necessarily open source, but not vice versa, since open-source software is distinct from the freedom offered by the GPL license.

#### GNU GPL (GNU General Public License)

The **GPL** grants the software author intellectual property rights but allows third parties to modify, redistribute, or resell the software, provided they include the source code with the software. The GPL is a license created by the **GNU** (GNU is Not UNIX) project, which was instrumental in creating Linux.

It implies:

* The freedom to run the program for any purpose.
* The freedom to study how the program works and adapt it to your needs.
* The freedom to redistribute copies.
* The freedom to improve the program and publish those improvements for the benefit of the whole communi, ty.

On the other hand, even products licensed under the GPL can cost money. This isn't for the product itself, but for the **guarantee that a team of developers will keep working on it, evolve it, troubleshoot errors, and even support users**.

## Areas of use

A Linux distribution excels for:

* **Servers**: HTTP, email, groupware, file sharing, etc.
* **Security**: Gateway, firewall, router, proxy, etc.
* **Central computers**: Banks, insurance, industry, etc.
* **Embedded systems**: Routers, Internet boxes, Smart TVs, etc.

Linux is a suitable choice for hosting databases or websites, or for use as a mail server, DNS server, or firewall. In short, Linux can do just about anything, which explains the many specialized distributions.

## Shell

### Generalities

The **shell**, also known as a _command interface_, lets users send commands to the operating system. It is less visible today since the introduction of graphical interfaces. Still, it remains a privileged means on Linux systems that don't all have graphical interfaces, and whose services don't always have one.

It offers a real programming language, including classical structures (loops, alternatives) and common components (variables, passing parameters, and subprograms). It lets you create scripts to automate tasks (backups, user creation, system monitoring, etc.).

Several shell types are available and can be configured based on the platform or the user's preference. A few examples include:

* sh, the POSIX standard shell
* csh, command-oriented shell in C
* bash, Bourne-Again Shell, Linux shell

### Functionalities

* Command execution (checks the command given and executes it).
* Input/Output redirection (returns data to a file instead of writing it on the screen).
* Connection process (manages the user's connection).
* Interpreted programming language (allowing the creation of scripts).
* Environment variables (access to information specific to the system during operation).

### Principle

![Operating principle of the SHELL](images/shell-principle.png)

## Check your Knowledge

:heavy_check_mark: An operating system is a set of programs for managing the available resources of a computer:

* [ ] True  
* [ ] False

:heavy_check_mark: The operating system is necessary to:

* [ ] Manage physical and virtual memory  
* [ ] Allow direct access to peripherals  
* [ ] Subcontract the management of tasks to the processor  
* [ ] Collect information about the programs used or in use  

:heavy_check_mark: Among these personalities, which ones participated in the development of UNIX:

* [ ] Linus Torvalds  
* [ ] Ken Thompson  
* [ ] Lionel Richie  
* [ ] Brian Kernighan  
* [ ] Andrew Stuart Tanenbaum  

:heavy_check_mark: The original nationality of Linus Torvalds, creator of the Linux kernel, is:

* [ ] Swedish  
* [ ] Finnish  
* [ ] Norwegian  
* [ ] Flemish  
* [ ] French  

:heavy_check_mark: Which of the following distributions is the oldest:

* [ ] Debian  
* [ ] Slackware  
* [ ] Red Hat  
* [ ] Arch

:heavy_check_mark: Is the Linux kernel:

* [ ] Multi-tasking  
* [ ] Multi-user  
* [ ] Multi-processor  
* [ ] Multi-core  
* [ ] Cross-platform  
* [ ] Open  

:heavy_check_mark: Is free software necessarily open-source?

* [ ] True  
* [ ] False  

:heavy_check_mark: Is open-source software necessarily free?

* [ ] True  
* [ ] False  

:heavy_check_mark: Which of the following is not a shell:

* [ ] Jason  
* [ ] Jason-Bourne shell (jbsh)  
* [ ] Bourne-Again shell (bash)  
* [ ] C shell (csh)  
* [ ] Korn shell (ksh)  
