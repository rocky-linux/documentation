---
title: Introduction to Linux
author: Antoine Le Morvan
contributors: Steven Spencer, tianci li, Aditya Putta, Patrick Starrenburg, Serge Croisé, Krista Burdine, Srinivas Nishant Viswanadha, Ganna Zhyrnova
---
<!-- markdownlint-disable MD025 -->

# Introduction to the Linux Operating System

In this chapter, you will learn about GNU/Linux distributions.

****

**Objectives**: In this chapter, you will learn how to:

:heavy_check_mark: Describe the features and possible architectures of an operating system.  
:heavy_check_mark: Recount the history of UNIX and GNU/Linux.  
:heavy_check_mark: Explain what the RHEL family is and where Rocky Linux fits in it.  
:heavy_check_mark: Choose the right Linux distribution for your needs.  
:heavy_check_mark: Explain the philosophy of Free and Open-source Software.  
:heavy_check_mark: Discover the usefulness of the shell.  

:checkered_flag: **generalities**, **linux**, **distributions**, **RHEL**

| Knowledge | Complexity | Reading time |
| --------- | ---------- | ------------ |
| :star:    | :star:     | 40 minutes   |

****

## What is an operating system?

Linux, UNIX, BSD, Windows, and macOS are all **operating systems**.

!!! abstract

    An operating system is a **set of programs that manages the available resources of a computer**.

As part of this management of resources, the operating system has to:

* Manage the **physical** or **virtual** memory.

    * The **physical memory** is made up of the RAM modules and the processor cache memory, which are used for program execution.

    * The **virtual memory** is the memory space that the system presents to programs. It combines the physical memory with a location on the disk (the **swap** space), which allows the unloading of the physical memory when it is full.

* Intercept **access to peripherals**.
  Software can rarely access hardware directly (except for graphics cards for specific needs).

* Provide applications with proper **task management**.
  The operating system is responsible for scheduling processes to occupy the processor.

* **Protect files** from unauthorized access.

* **Collect information** about programs in use or in progress.

![Operation of an operating system](images/operating_system.png)

## Generalities UNIX - GNU/Linux

### History

#### UNIX

* **1964 — 1968**:
  MULTICS (MULTiplexed Information and Computing Service) is developed by MIT, Bell Labs (AT&T) and General Electric.

* **1969 — 1971**: After the withdrawal of Bell Labs from the project (1969), two developers, Ken Thompson and Dennis Ritchie (joined later by Brian Kernighan), judging MULTICS to be too complex, begin development of UNIX (UNiplexed Information and Computing Service). While it was created in Assembly language, the creators of UNIX eventually developed the B language and then the C language (1972), and rewrote the UNIX kernel in C (1973). As it was developed in 1970, the reference (epoch) date for the start of time of UNIX/Linux systems is set at January 01, 1970.

C remains one of the most popular programming languages today. A low-level language close to the hardware, it allows the operating system to be adapted to any machine architecture having a C compiler.

UNIX is an open and evolving operating system that has played a major role in the history of computing. It forms the basis for many other systems, such as Linux, BSD, macOS, etc.

UNIX remains relevant today (HP-UX, AIX, Solaris, etc.).

#### GNU Project

* **1984**: Richard Matthew Stallman launched the GNU (GNU's Not Unix) Project, which aims to establish a **free** and **open** Unix system, in which the more important tools are: gcc compiler, bash shell, Emacs editor and so on. GNU is a Unix-like operating system. The development of GNU, started in January 1984, is known as the GNU Project. Many of the programs in GNU are released under the auspices of the GNU Project; those we call GNU packages.

* **1990**: GNU's own kernel, the GNU Hurd, was started in 1990 (before Linux was started).

#### MINIX

* **1987**: Andrew S. Tanenbaum develops MINIX, a simplified UNIX, to teach operating systems in a simple way. Mr. Tanenbaum makes the source code of his operating system available.

#### Linux

* **1991**: A Finnish student, **Linus Torvalds**, creates an operating system kernel that runs on his personal computer, which becomes known as Linux. He announces version 0.02 on the Usenet discussion forum, and other developers help him improve his system. The term Linux is a play on words between the founder's first name, Linus, and UNIX.

* **1993**: Patrick Volkerding creates the Slackware distribution. It is the oldest distribution that still receives updates.

* **1993**: The Debian distribution is created. Debian is a non-commercial, community-based distribution. Originally developed for use on servers, it is  well-suited for this role; however it is a universal system, usable on a personal computer as well. Debian forms the basis for many other distributions, such as Mint or Ubuntu.

* **1994**: The commercial distribution Red Hat is created by the company Red Hat, which is today the leading distributor of the GNU/Linux operating system. Red Hat also sponsors the community distributions Fedora and CentOS Stream (see "The Red Hat Enterprise Linux family" later in this chapter).

* **1996**: The KDE desktop environment project is launched (version 1.0 in 1998). It is based on the Qt component library and the C++ development language.

* **1997**: The GNOME desktop environment project is launched (version 1.0 in 1999). It is based on the GTK component library.

* **2002**: The Arch distribution is created. Its distinctive is that it offers rolling release (continuous update).

* **2004**: Ubuntu is created by the Canonical company (Mark Shuttleworth). It is based on Debian but includes free and proprietary software.

* **2021**: Rocky Linux is created, based on Red Hat distribution.

!!! info

    Linux or GNU/Linux? Strictly speaking, Linux is only the kernel. In the 1990s, the GNU project provided most of the tools needed to build a complete system around it: the compiler, the C library, the shell, and the basic commands. This is where the name GNU/Linux comes from.

    GNU remains important: Rocky Linux still uses bash, the GNU C library (glibc), and the GNU basic commands (coreutils). However, its relative share is shrinking, because a modern distribution also includes many components from other projects, such as systemd, Wayland, or Podman. Some distributions even replace the GNU tools: Alpine Linux uses musl and BusyBox, and Ubuntu is adopting basic commands rewritten in Rust.

### Market share

<!--
TODO: graphics with market share for servers and pc.
-->

Despite its prevalence, Linux remains relatively unknown to the general public. Linux is hidden within **smartphones**, **televisions**, **internet boxes**, etc. Most of the **websites** in the world are hosted on a Linux or UNIX server: more than 90% according to [W3Techs](https://w3techs.com/technologies/overview/operating_system) (December 2026).

Linux equips only a small share of **personal computers**, but most **smartphones**: the **Android** operating system uses a Linux kernel.

Since November 2017, Linux runs on all the supercomputers of the [TOP500](https://www.top500.org/) list, which ranks the 500 most powerful supercomputers in the world. Some of them run RHEL, such as JUPITER in Germany. A supercomputer is a computer designed to reach the highest possible computing speed.

### Architectural design

* The **kernel** is the first software component.

    * It is the heart of the Linux system.
    * It manages the hardware resources of the system.
    * The other software components must go through it to access the hardware.

* The **shell** is a utility that interprets user commands and ensures their execution.

    * Main shells: Bourne shell, C shell, Korn shell, and Bourne-Again shell (bash).

* **Applications** are user programs including but not limited to:

    * Internet browsers
    * Word processors
    * Spreadsheets

#### Multi-task

Linux belongs to the family of time-sharing operating systems. It divides processing time between several programs, transparently switching from one to another for the user. This implies:

* Simultaneous execution of several programs.
* Distribution of CPU time by the scheduler.
* Reduction of problems caused by a failed application.
* Reduced performance in the event of too many programs running.

#### Multi-user

MULTICS's purpose was to allow users to work from several terminals (screen and keyboard) on a single computer (which was very expensive at the time). Inspired by this operating system, Linux kept this ability to work with several users simultaneously and independently, each with its user account with memory space and access rights to files and software.

#### Multi-processor

Linux can work with multi-processor computers or with multi-core processors.

#### Multi-platform

Linux is written in a high-level language that can be adapted to different platforms during compilation. This allows it to run on:

* Home computers (PC and laptop)
* Servers (data and applications)
* Portable computers (smartphones and tablets)
* Embedded systems (car computers)
* Active network elements (routers and switches)
* Household appliances (TVs and refrigerators)

#### Open

Linux is based on recognized standards such as [POSIX](https://en.wikipedia.org/wiki/POSIX), [TCP/IP](https://en.wikipedia.org/wiki/Internet_protocol_suite), [NFS](https://en.wikipedia.org/wiki/Network_File_System), and SMB (implemented by [Samba](https://en.wikipedia.org/wiki/Samba_(software))), which allow it to share data and services with other application systems.

### The UNIX/Linux Philosophy

* Treat everything as a file.
* Value portability.
* Do one thing and do it well.
* KISS: Keep It Simple Stupid.
* "UNIX is a simple operating system, but you have to be a genius to understand the simplicity." (**Dennis Ritchie**)
* "Unix is user-friendly. It just isn't promiscuous about which users it's friendly with." (**Steven King**)

## The GNU/Linux distributions

A Linux distribution is a **consistent set of software** assembled around the Linux kernel, ready to be installed along with the necessary components to manage itself (installation, removal, configuration). There are **associative** or **community** distributions (Debian, Rocky) and **commercial** distributions (Red Hat, Ubuntu).

Each distribution offers one or more **desktop environments**, and provides a set of pre-installed software and a library of additional software. Configuration options (kernel or services options for example) are specific to each distribution.

This principle allows distributions to be geared to **beginners** (Ubuntu, Linux Mint...) or fully customizable for **advanced users** (Gentoo, Arch);  distributions can also be more adept with **servers** (Debian, Red Hat) or **workstations** (Fedora).

### Desktop environments

There are many graphic environments such as **GNOME**, **KDE**, **LXDE**, **XFCE**, etc. There is something for everyone, and their **ergonomics** hold their own against Microsoft or Apple systems.

So why is Linux not more common on personal computers? Some software editors (Adobe, for example) do not provide a version of their software for GNU/Linux. It may also be fear of change, or the difficulty of finding a computer sold with Linux. Two former obstacles are less of a problem today: manufacturers such as Nvidia provide **drivers** for Linux, and many Windows games run on Linux with Steam.

![GNOME Desktop](images/01-presentation-gnome.png)

The **GNOME** desktop environment has used, since version 3, GNOME Shell instead of the traditional desktop (not to be confused with the command line shell). It serves as a desktop, a dashboard, a notification area and a window selector. The GNOME desktop environment is based on the **GTK** component library. It is the default desktop environment of Rocky Linux (version 40 on Rocky Linux 9, version 49 on Rocky Linux 10).

![KDE Desktop](images/01-presentation-kde.png)

The **KDE** desktop environment is based on the **Qt** component library. It is traditionally recommended for users familiar with a Windows environment. On Rocky Linux, it is available from the EPEL repository.

![Tux - The Linux mascot](images/tux.png)

### Free / Open Source

A Microsoft or Mac operating system user must purchase a license to use the system. This license has a cost, although it is usually transparent (the price of the license is included in the price of the computer).

The Free Software movement provides mostly free distributions in the **GNU/Linux** world.

**Free** means free as in freedom, not as in price!

**Open Source**: the source code is available, so consulting and modifying it under certain conditions is possible.

A free software is necessarily open-source, but the opposite is not true since open-source software is distinct from the freedom offered by the GPL license.

#### GNU GPL (GNU General Public License)

The **GPL** guarantees the author of a software its intellectual property, but allows modification, redistribution or resale of software by third parties, provided that the source code is included with the software. The GPL is the license that came out of the **GNU** (GNU is Not UNIX) project, which was instrumental in creating Linux.

It implies:

* The freedom to run the program, for any purpose.
* The freedom to study how the program works and adapt it to your needs.
* The freedom to redistribute copies.
* The freedom to improve the program, and publish those improvements for the benefit of the whole community.

On the other hand, even products licensed under the GPL can have a cost. This is not for the product itself, but the **guarantee that a team of developers will continue to work on it to make it evolve and troubleshoot errors, or even provide support to users**.

## The Red Hat Enterprise Linux family

Rocky Linux belongs to the **Red Hat Enterprise Linux** (RHEL) family, also called **Enterprise Linux** (EL). The skills you learn on one distribution of this family apply to all the others.

### What is RHEL?

RHEL is the commercial distribution of the company **Red Hat**. It targets organizations that run the same systems for years:

* **Stability**: each major version (8, 9, 10) has a life cycle of 10 years.
* **Predictability**: software versions change little during the life of a major version. Red Hat usually **backports** security fixes: it applies them to the existing version instead of moving to a new one.
* **Certification**: hardware manufacturers and software editors certify their products for RHEL.
* **Support**: customers pay for a **subscription** (updates, support, certifications), not for the software itself, which is mostly open source.

Typical uses are servers, databases, virtualization, cloud, and scientific computing. On the other hand, if you want the latest version of every application, Fedora is a better choice.

!!! tip

    Because of backports, a package that looks old is not necessarily vulnerable. Do not rely on the version number alone.

### From CentOS to Rocky Linux

* **2002 — 2003**: Red Hat releases Red Hat Linux Advanced Server, renamed Red Hat Enterprise Linux in 2003. The community continues with **Fedora**.
* **2004**: First release of **CentOS** (Community Enterprise Operating System). RHEL consists mostly of open source software. The community rebuilds it from the source code, removes the Red Hat trademarks, and distributes it free of charge.
* **2014**: The CentOS project joins Red Hat, which sponsors it and employs several of its developers.
* **2019**: Release of CentOS 8 and of a new distribution, **CentOS Stream**.
* **December 2020**: The CentOS project announces that it will focus on CentOS Stream. Support for CentOS Linux 8 will stop at the end of 2021, instead of 2029.
* **2021**: **AlmaLinux** and **Rocky Linux** replace CentOS Linux. Gregory Kurtzer, a CentOS co-founder, launches Rocky Linux. The name honors Rocky McGaugh, another CentOS co-founder.
* **2023**: Red Hat stops publishing the RHEL source code on the public CentOS repository. Only the CentOS Stream source code remains public. Red Hat reserves the RHEL source code for its customers and partners. Each rebuild has to adapt.
* **June 2024**: End of life of CentOS Linux 7, the last version of CentOS Linux.

### CentOS Linux and CentOS Stream

The names are similar, but the position in the development chain is different:

```text
Before: Fedora -> RHEL -> CentOS Linux
Now:    Fedora -> CentOS Stream -> RHEL -> Rocky Linux and other compatible distributions
```

* **CentOS Linux** was **downstream** of RHEL: a copy of a version already released.
* **CentOS Stream** is **upstream** of RHEL: it contains what Red Hat plans for the next minor version.

As a consequence, CentOS Stream has no minor versions (no 9.1, 9.2, etc.). Its life cycle is also shorter than that of RHEL. Use it to prepare for the next version of RHEL or to contribute to it. It does not replace an identical copy of RHEL.

!!! warning

    Do not confuse **CentOS Stream**, a distribution, with **AppStream** (Application Stream), a software repository introduced with version 8. You will discover AppStream in the [Software Management](13-softwares.md) chapter.

### The distributions of the family today

| Distribution      | Maintained by                               | Particularity                                                              |
| ----------------- | ------------------------------------------- | -------------------------------------------------------------------------- |
| **Fedora**        | Community, sponsored by Red Hat             | Innovation: new technologies arrive here first.                            |
| **CentOS Stream** | CentOS project, sponsored by Red Hat        | Preview of the next minor version of RHEL.                                 |
| **RHEL**          | Red Hat                                     | The commercial reference, with support and certifications.                 |
| **Rocky Linux**   | Rocky Enterprise Software Foundation (RESF) | Aims to be **bug-for-bug** compatible with RHEL.                           |
| **AlmaLinux**     | AlmaLinux OS Foundation                     | Aims to be **binary compatible** (ABI) with RHEL, but accepts differences. |
| **Oracle Linux**  | Oracle                                      | Offers a choice between its own kernel (UEK) and a RHEL-compatible kernel. |

Rocky Linux and AlmaLinux started with the same goal and made different choices after the 2023 change:

* **Rocky Linux** still aims to reproduce RHEL exactly, including its bugs. What works, or fails, on RHEL should behave the same way on Rocky Linux.
* **AlmaLinux** no longer aims to be an exact copy. Applications built for RHEL must still work, but the project can fix a bug before Red Hat does or add features. For example, AlmaLinux 10 also provides a version for older processors (x86-64-v2) that RHEL 10 no longer supports.

!!! info

    The RESF and the AlmaLinux OS Foundation are independent of Red Hat. Their distributions are free of charge, and companies offer paid support for them.

## Areas of use

A Linux distribution excels for:

* **Servers**: HTTP, email, groupware, file sharing, etc.
* **Security**: Gateway, firewall, router, proxy, etc.
* **Central computers**: Banks, insurance, industry, etc.
* **Embedded systems**: Routers, Internet boxes, SmartTVs, etc.

Linux is a suitable choice for hosting databases or websites, or as a mail server, DNS or firewall. In short, Linux can do just about anything, which explains the quantity of specific distributions.

## Shell

### Generalities

The **shell**, known as _command interface_, allows users to send commands to the operating system. It is less visible today since the implementation of graphical interfaces, but remains a privileged means on Linux systems which do not all have graphical interfaces and whose services do not always have a setting interface.

It offers a real programming language including classical structures (loops, alternatives) and common constituents (variables, passing of parameters, and sub-programs). It allows the creation of scripts to automate certain actions (backups, creation of users, system monitoring, etc.).

There are several types of shells available and configurable on a platform or according to the user's preference. A few examples include:

* sh, the POSIX standard shell
* csh, a shell with a syntax close to the C language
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

:heavy_check_mark: Which of the following are not shells:

* [ ] Jason  
* [ ] Jason-Bourne shell (jbsh)  
* [ ] Bourne-Again shell (bash)  
* [ ] C shell (csh)  
* [ ] Korn shell (ksh)  

:heavy_check_mark: Which distribution is upstream of RHEL and previews its next minor version?

* [ ] CentOS Linux  
* [ ] CentOS Stream  
* [ ] Rocky Linux  
* [ ] Oracle Linux  

:heavy_check_mark: What does a RHEL customer pay for?

* [ ] The Linux kernel license  
* [ ] A subscription that includes updates and support  
* [ ] The right to read the source code of free software  

:heavy_check_mark: What does "bug-for-bug compatible" mean?

* [ ] The distribution contains no bugs  
* [ ] The distribution aims to behave exactly like RHEL, including its bugs  
* [ ] The distribution fixes bugs before RHEL  

:heavy_check_mark: Which distribution chose binary compatibility rather than an exact copy of RHEL?

* [ ] Rocky Linux  
* [ ] AlmaLinux  
* [ ] Debian  

:heavy_check_mark: AppStream is:

* [ ] The new name of CentOS  
* [ ] A software repository  
* [ ] A distribution of the RHEL family  

## Sources

* [About Rocky Linux](https://rockylinux.org/about): the origin of the project and of its name.
* [Keeping Open Source Open](https://rockylinux.org/news/keeping-open-source-open): the Rocky Linux position after the 2023 change.
* [The Future of AlmaLinux](https://almalinux.org/blog/future-of-almalinux/): why AlmaLinux chose binary compatibility.
* [Comparing CentOS Linux and CentOS Stream](https://www.centos.org/cl-vs-cs/): the CentOS project's explanation.
* [Furthering the evolution of CentOS Stream](https://www.redhat.com/en/blog/furthering-evolution-centos-stream): the Red Hat announcement about the RHEL source code.
* [Red Hat Enterprise Linux Life Cycle](https://access.redhat.com/support/policy/updates/errata): the support phases and dates of RHEL.
* [Rocky Linux releases](https://docs.rockylinux.org/releases/): the supported versions and their end-of-life dates.
* [What is Free Software?](https://www.gnu.org/philosophy/free-sw.html): the four freedoms, explained by the GNU project.
* [Operating systems used by websites](https://w3techs.com/technologies/overview/operating_system): up-to-date market share statistics.
