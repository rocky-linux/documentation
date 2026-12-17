---
title: Git overview
author: tianci li
contributors: Steven Spencer, Serge Croisé, Ganna Zhyrnova 
update: 2026-11-26
---

## Introduction

When it comes to Git, version control is a key concept to mention.

**Version control**: a method used during development to manage the modification history of files, directories, projects, code, and other content, so it can be easily rolled back, backed up, and viewed.

The benefits of using version control include:

* Multi-person collaborative development across regions
* Tracking and recording the history of one or more files
* Organizing and protecting the source code and documentation
* Statistical workload
* Parallel development to enhance development efficiency
* Recording the entire software development process
* Reducing the burden on developers, saving time and costs, and minimizing human errors

For most people with no experience with Git, version control is already an integral part of their daily work. For example, contracts, resumes, and important documents often have many versions. This manual version control method mainly distinguishes them through file names:

```text
Resume-2026-10-01-v1.pdf
Resume-2026-10-03-v2.pdf
...
```

However, in a business environment, a commercial contract might involve personnel from different departments, and understanding the specific details of any modifications can be very tricky. In software projects and engineering, it is also necessary to solve such headaches, which is why Git was born.

The official definition of Git is:

> Git is a free and open-source distributed version control system designed to handle everything from small to very large projects with speed and efficiency.

In addition to [Git](https://git-scm.com/), there are also version control systems such as [SVN](https://subversion.apache.org/) and [CVS](https://cvs.nongnu.org/).

## Classification of version control

1. **Local version control** - Stores the historical versions of files on the local computer's hard drive and records file updates through snapshots or patch files. This version control does not support multi-person, cross-device collaboration and is better suited for individuals. A typical representative is [RCS](https://www.gnu.org/software/rcs/).
2. **C/S version control (Also known as centralized version control)** - Stores all version history data uniformly on the central server, and users only keep the latest synchronized file copy locally. To submit updates and view historical versions, a user must have an Internet connection. If the central server fails, all data will be lost; this is a single point of failure. A typical representative is SVN.
3. **Distributed version control** - Each user synchronizes the complete project version history locally, allowing offline submission and viewing of the full history without the need for an internet connection. A typical representative is Git.

## Birth history

If you are familiar with the birth history of GNU/Linux, you should know the timeline of these major events:

> 1982: AT&T's UNIX became a commercial version, which not only required payment but also did not allow free distribution or replication.
> 1987: Influenced by BSD, many amateur experts developed their own versions of UNIX-like systems. To teach the operating system course, Professor **Andrew S. Tanenbaum** from a Dutch university developed MINIX (a simplified version of UNIX, based on the 7th edition of the then-current UNIX), allowing students to read and obtain the full source code of the operating system.
> 1991: A student named Linus Torvalds from the University of Helsinki in Finland, majoring in computer science and studying the [MINIX](http://www.minix3.org/) operating system at that time. Later, Linus and some enthusiasts took the MINIX operating system as a template, used tools such as Bash and GCC, combined them with patches from Linus himself and other contributors, developed a version of the Linux kernel, and made it available on the Internet for people to learn, download, and improve. In September of the same year, version 0.01 of the Linux kernel was released on [FUNET's FTP server](https://ftp.funet.fi/), with 10239 lines of code. FUNET stands for Finnish University and Research Network. In October of the same year, version 0.02 was released. In December of the same year, version 0.11 was released.
> 1992-02: The 0.12 version of the Linux kernel is released and licensed under the GPL open source license. The previous version of the Linux kernel did not allow commercial redistribution.
> 1994-03-14: Release of Linux kernel version 1.0.0

Linus made the Linux kernel open source, and many open-source enthusiasts around the world have participated. Before 2002, while maintaining the Linux kernel, Linus spent considerable time on tedious tasks such as submitting patches and saving archives.

In 2002, as the Linux kernel's code size increased significantly, maintaining it became more difficult. So the entire project team adopted a proprietary distributed version control system, [BitKeeper](https://www.bitkeeper.org/), to manage and maintain the code.

Many technical experts in the open source community were preparing to research and crack BitKeeper, including Australian programmer **Andrew Tridgwell**, who developed Samba.

In 2005, the commercial company BitMover, which developed BitKeeper, ended its partnership with the Linux kernel open-source community and revoked the Linux kernel community's right to use BitKeeper for free. The reason was that community experts discovered cracking behavior.

Since they could no longer use BitKeeper, and since maintaining the Linux kernel had to continue, Linus developed Git in C in about 2 weeks. Linus spent one month managing the Linux kernel source code with Git.

As of this document's release, the Git version is 2.56.1 (2026-10-26).

## Installation

* For the Windows operating system, download the [installation package](https://github.com/git-for-windows/git/releases/download/v2.56.1.windows.1/Git-2.56.1-64-bit.exe) to the local computer and perform the installation operation. After installation, right-clicking a blank area on the desktop will prompt you to use Git.
* For the GNU/Linux operating system - For upstream and downstream distributions based on RHEL, type `dnf -y install git`.

For detailed installation instructions, [see the official instructions](https://git-scm.com/install/).

## Version naming conventions

The current software versions mainly adopt two naming conventions:

* **SemVer (Semantic Versioning‌)** - Proposed by **Tom Preston-Werner** and widely used in the global open source community. In daily conversations, it is also known as the three-segment version naming specification or the dot-separated version naming specification. Its core format is **X.Y.Z (Major-version.Minor-version.Revision-number)**, sometimes with additional extended version identifiers. For example:

    ```text
    1.0.0
    2.1.5
    3.0.0-alpha
    4.2.5-beta.2
    5.6.0+20261125
    ```

  The software versions in the Rocky Linux repository adopt this naming convention.

  Please note that the SemVer specification explicitly prohibits leading zeros; for example, this kind of version naming does not comply with the specification:

    ```text
    01.02.03
    1.02.3
    2.1.005
    ```

  For more information, [see the official site](https://semver.org/).

* **CalVer (‌Calendar Versioning)** - A version naming convention centered around the project release calendar. The mainstream formats include:

    * **YYYY.MINOR.MICRO** - "YYYY" represents a four-digit year, with "MINOR" and "MICRO" increasing from 0 each year. For example, `2026.0.0`
    * **YYYY.M.D** - The year, month, and day corresponding to the natural date. Dates with fewer than two digits are usually uniformly padded with a leading zero, for example `2026.01.14`
    * **YYYY.M.D-modifier.N‌** - for example `2026.5.4-alpha.2`
