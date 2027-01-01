---
title: Advanced Linux Commands
---

# Advanced Commands for Linux Users

Advanced commands offer greater customization and control in specialized situations once you are familiar with basic commands.

****

**Objectives**: In this chapter, future Linux administrators will learn:

:heavy_check_mark: some useful commands not covered in the previous chapter.  
:heavy_check_mark: some advanced commands.  

:checkered_flag: **user commands**, **Linux**  

**Knowledge**: :star:  
**Complexity**: :star: :star: :star:  

**Reading time**: 20 minutes

****

## `uniq` command

The `uniq` command is a powerful tool, often used with `sort`, especially for log file analysis. It allows you to sort and display entries by removing duplicates.

To illustrate how the `uniq` command works, let us use a `firstnames.txt` file containing a list of first names:

```text
antoine
xavier
steven
patrick
xavier
antoine
antoine
steven
```

!!! Note

    `uniq` requires the input file to be sorted before running because it only compares consecutive lines.

With no argument, the `uniq` command will not display identical lines that follow each other in the `firstnames.txt` file:

```bash
$ sort firstnames.txt | uniq
antoine
patrick
steven
xavier
```

To display only the rows that appear only once, use the `-u` option:

```bash
$ sort firstnames.txt | uniq -u
patrick
```

Conversely, to display only the lines that appear at least twice in the file, use the `-d` option:

```bash
$ sort firstnames.txt | uniq -d
antoine
steven
xavier
```

To simply delete lines that appear only once, use the `-D` option:

```bash
$ sort firstnames.txt | uniq -D
antoine
antoine
antoine
steven
steven
xavier
xavier
```

Finally, to count the number of occurrences of each line, use the `-c` option:

```bash
$ sort firstnames.txt | uniq -c
      3 antoine
      1 patrick
      2 steven
      2 xavier
```

```bash
$ sort firstnames.txt | uniq -cd
      3 antoine
      2 steven
      2 xavier
```

## `xargs` commands

The `xargs` command constructs and executes command lines from standard input.

The `xargs` command reads whitespace- or linefeed-delimited arguments from standard input, and executes the command (`/bin/echo` by default) one or more times using the initial arguments followed by the arguments read from standard input.

A first and simplest example would be the following:

```bash
$ xargs
use
of
xargs
<CTRL+D>
use of xargs
```

The `xargs` command waits for input from standard **stdin**. Three lines are entered. The end of the user input is specified to `xargs` by the keystroke sequence ++ctrl+d++. `xargs` then executes the default command `echo` followed by the three arguments corresponding to the user input, namely:

```bash
$ echo "use" "of" "xargs"
use of xargs
```

You can specify a command to run with `xargs`.

In the following example, `xargs` will run the command `ls -ld` on the set of folders specified in the standard input:

```bash
$ xargs ls -ld
/home
/tmp
/root
<CTRL+D>
drwxr-xr-x. 9 root root 4096  5 avril 11:10 /home
dr-xr-x---. 2 root root 4096  5 avril 15:52 /root
drwxrwxrwt. 3 root root 4096  6 avril 10:25 /tmp
```

In practice, `xargs` executed `ls -ld /home /tmp /root`.

What happens if the command doesn't accept multiple arguments, such as `find`?

```bash
$ xargs find /var/log -name
*.old
*.log
find: paths must precede expression: *.log
```

The `xargs` command attempted to execute the `find` command with multiple arguments behind the `-name` option, which caused `find` to generate an error:

```bash
$ find /var/log -name "*.old" "*.log"
find: paths must precede expression: *.log
```

In this case, `xargs` must be forced to execute `find` several times (once per line entered as standard input). The `-L` option followed by an **integer** allows you to specify the maximum number of entries to be processed with the command at one time:

```bash
$ xargs -L 1 find /var/log -name
*.old
/var/log/dmesg.old
*.log
/var/log/boot.log
/var/log/anaconda.yum.log
/var/log/anaconda.storage.log
/var/log/anaconda.log
/var/log/yum.log
/var/log/audit/audit.log
/var/log/anaconda.ifcfg.log
/var/log/dracut.log
/var/log/anaconda.program.log
<CTRL+D>
```

To specify both arguments on the same line, use the `-n 1` option:

```bash
$ xargs -n 1 find /var/log -name
*.old *.log
/var/log/dmesg.old
/var/log/boot.log
/var/log/anaconda.yum.log
/var/log/anaconda.storage.log
/var/log/anaconda.log
/var/log/yum.log
/var/log/audit/audit.log
/var/log/anaconda.ifcfg.log
/var/log/dracut.log
/var/log/anaconda.program.log
<CTRL+D>
```

Case study of a backup with a `tar` based on a search:

```bash
$ find /var/log/ -name "*.log" -mtime -1 | xargs tar cvfP /root/log.tar
$ tar tvfP /root/log.tar
-rw-r--r-- root/root      1720 2017-04-05 15:43 /var/log/boot.log
-rw-r--r-- root/root    499270 2017-04-06 11:01 /var/log/audit/audit.log
```

A key feature of the `xargs` command is that it places the input argument at the end of the command it runs. This works well with the example above, since the files passed in form the list of files to add to the archive.

Using the `cp` command as an example: to copy a list of files in a directory, you add the list at the end of the command, but `cp` expects the destination at the end. To do this,  use the `-I` option to put the input arguments somewhere other than at the end of the line.

```bash
find /var/log -type f -name "*.log" | xargs -I % cp % /root/backup
```

The `-I` option lets you specify a character (the `%` character in the example above) where `xargs` will place the input files.

## `yum-utils` package

The `yum-utils` package is a collection of utilities built for `yum` by various authors that make it easier and more powerful to use.

!!! Note

    While `yum` has been replaced by `dnf` in Rocky Linux 8, the package name remains `yum-utils`, though you can also install it as `dnf-utils`. These are classic YUM utilities implemented as CLI shims on top of DNF to maintain backward compatibility with `yum-3`.

Here are some examples.

### `repoquery` command

The `repoquery` command queries packages in the repository.

Examples of use:

* Display the dependencies of a package (it can be a software package that has been installed or not installed), equivalent to `dnf deplist <package-name>`

```bash
repoquery --requires <package-name>
```

* Display the files provided by an installed package (does not work for packages that are not installed), equivalent to `rpm -ql <package-name>`

```bash
$ repoquery -l yum-utils
/etc/bash_completion.d
/etc/bash_completion.d/yum-utils.bash
/usr/bin/debuginfo-install
/usr/bin/find-repos-of-install
/usr/bin/needs-restarting
/usr/bin/package-cleanup
/usr/bin/repo-graph
/usr/bin/repo-rss
/usr/bin/repoclosure
/usr/bin/repodiff
/usr/bin/repomanage
/usr/bin/repoquery
/usr/bin/reposync
/usr/bin/repotrack
/usr/bin/show-changed-rco
/usr/bin/show-installed
/usr/bin/verifytree
/usr/bin/yum-builddep
/usr/bin/yum-config-manager
/usr/bin/yum-debug-dump
/usr/bin/yum-debug-restore
/usr/bin/yum-groups-manager
/usr/bin/yumdownloader
…
```

### `yumdownloader` command

The `yumdownloader` command downloads RPM packages from the repositories.  Equivalent to `dnf download --downloadonly --downloaddir ./  package-name`

!!! Note

    This command is very useful for quickly building a local repository of a few RPMs!

Example: `yumdownloader` will download the _samba_ RPM package and all its dependencies:

```bash
$ yumdownloader --destdir /var/tmp --resolve samba
or
$ dnf download --downloadonly --downloaddir /var/tmp  --resolve  samba
```

| Options     |  Comments                                                       |
|-------------|-----------------------------------------------------------------|
| `--destdir` | The downloaded packages will be stored in the specified folder. |
| `--resolve` | Also downloads the package dependencies.                        |

## `psmisc` packages

The `psmisc` package contains utilities for managing system processes:

* `pstree`: the `pstree` command displays the current processes on the system in a tree-like structure.
* `killall`: the `killall` command sends a kill signal to all processes identified by name.
* `fuser`: the `fuser` command identifies the `PIDs` of processes that use the specified files or file systems.

Examples:

```bash
$ pstree
systemd─┬─NetworkManager───2*[{NetworkManager}]
        ├─agetty
        ├─auditd───{auditd}
        ├─crond
        ├─dbus-daemon───{dbus-daemon}
        ├─firewalld───{firewalld}
        ├─lvmetad
        ├─master─┬─pickup
        │        └─qmgr
        ├─polkitd───5*[{polkitd}]
        ├─rsyslogd───2*[{rsyslogd}]
        ├─sshd───sshd───bash───pstree
        ├─systemd-journal
        ├─systemd-logind
        ├─systemd-udevd
        └─tuned───4*[{tuned}]
```

```bash
# killall httpd
```

Kill processes (option `-k`) that access the `/etc/httpd/conf/httpd.conf` file:

```bash
# fuser -k /etc/httpd/conf/httpd.conf
```

## `watch` command

The `watch` command regularly executes a command and displays the result full-screen in the terminal.

The `-n` option allows you to specify the number of seconds between each execution of the command.

!!! Note

    To exit the `watch` command, press ++control+c++ to kill the process.

Examples:

* Display the end of the `/etc/passwd` file every 5 seconds:

```bash
watch -n 5 tail -n 3 /etc/passwd
```

Result:

```bash
Every 5.0s: tail -n 3 /etc/passwd                                                                                                                                rockstar.rockylinux.lan: Thu Jul  1 15:43:59 2021

sssd:x:996:993:User for sssd:/:/sbin/nologin
chrony:x:995:992::/var/lib/chrony:/sbin/nologin
sshd:x:74:74:Privilege-separated SSH:/var/empty/sshd:/sbin/nologin
```

* Monitoring the number of files in a folder:

```bash
watch -n 1 'ls -l | wc -l'
```

* Display a clock:

```bash
watch -t -n 1 date
```

## `install` command

Contrary to its name, the `install` command is not used to install new packages.

This command combines file copying (`cp`) and directory creation (`mkdir`), with rights management (`chmod`, `chown`) and other useful functionalities (like backups).

```bash
install source dest
install -t directory source [...]
install -d directory
```

Options:

| Options | Remarks                                                      |
| ------- | ------------------------------------------------------------ |
| `-b` or `--backup[=suffix]` | creates a backup of destination file     |
| `-d`    | treats arguments as directory names                          |
| `-D`    | creates all leading components before copying SOURCE to DEST |
| `-g` and `-o`    | sets ownership                                      |
| `-m`    | sets permissions                                             |
| `-p`    | preserves the timestamps of the source files                |
| `-t`    | copies all source arguments to the directory                 |

!!! note

    You can manage the SELinux context (see the manual page).

Examples:

Create a directory with the `-d` option:

```bash
install -d ~/samples
```

Copy a file from a source location to a directory:

```bash
install src/sample.txt ~/samples/
```

These two commands could have been carried out with a single command:

```bash
$ install -v -D -t ~/samples/ src/sample.txt
install: creating directory '~/samples'
'src/sample.txt' -> '~/samples/sample.txt'
```

This command already saves time. Combine it with owner, owner group, and rights management to improve the time savings:

```bash
sudo install -v -o rocky -g users -m 644 -D -t ~/samples/ src/sample.txt
```

!!! note

     `sudo` is required here to change ownership.

You can also create a backup of existing files thanks to the `-b` option:

```bash
$ install -v -b -D -t ~/samples/ src/sample.txt
'src/sample.txt' -> '~/samples/sample.txt' (archive: '~/samples/sample.txt~')
```

As you can see, the `install` command creates a backup file by appending a `~` to the original filename.

The suffix can be specified thanks to the `-S` option:

```bash
$ install -v -b -S ".bak" -D -t ~/samples/ src/sample.txt
'src/sample.txt' -> '~/samples/sample.txt' (archive: '~/samples/sample.txt.bak')
```

## `tree` command

Displays files and directories in a tree-like format.

| options | description |
| :--- | :--- |
| `-a` | All files are listed |
| `-h` | Prints the size in a more human-readable way |
| `-u` | Displays file owner or UID number |
| `-g` | Displays file group owner or GID number |
| `-p` | Print the protections for each file |

For example:

```bash
$ tree -hugp /etc/yum.repos.d/
/etc/yum.repos.d/
├── [-rw-r--r-- root     root      1.6K]  epel-modular.repo
├── [-rw-r--r-- root     root      1.3K]  epel.repo
├── [-rw-r--r-- root     root      1.7K]  epel-testing-modular.repo
├── [-rw-r--r-- root     root      1.4K]  epel-testing.repo
├── [-rw-r--r-- root     root       710]  Rocky-AppStream.repo
├── [-rw-r--r-- root     root       695]  Rocky-BaseOS.repo
├── [-rw-r--r-- root     root      1.7K]  Rocky-Debuginfo.repo
├── [-rw-r--r-- root     root       360]  Rocky-Devel.repo
├── [-rw-r--r-- root     root       695]  Rocky-Extras.repo
├── [-rw-r--r-- root     root       731]  Rocky-HighAvailability.repo
├── [-rw-r--r-- root     root       680]  Rocky-Media.repo
├── [-rw-r--r-- root     root       680]  Rocky-NFV.repo
├── [-rw-r--r-- root     root       690]  Rocky-Plus.repo
├── [-rw-r--r-- root     root       715]  Rocky-PowerTools.repo
├── [-rw-r--r-- root     root       746]  Rocky-ResilientStorage.repo
├── [-rw-r--r-- root     root       681]  Rocky-RT.repo
└── [-rw-r--r-- root     root      2.3K]  Rocky-Sources.repo

0 directories, 17 files
```

## `stat` command

The `stat` command displays the status of a file or file system.

```bash
$ stat /root/anaconda-ks.cfg
  File: /root/anaconda-ks.cfg
  Size: 1352            Blocks: 8          IO Block: 4096   regular file
Device: 10302h/66306d   Inode: 2757097     Links: 1
Access: (0755/-rwxr-xr-x)  Uid: (    0/    root)   Gid: (    0/    root)
Access: 2024-01-20 13:04:57.012033583 +0800
Modify: 2023-09-25 14:04:48.524760784 +0800
Change: 2024-01-24 16:37:34.315995221 +0800
 Birth: 2
```

* `File` - Displays the path location of the file.
* `Size` - Displays the file size in bytes. If this is a directory, it displays the fixed 4096 bytes occupied by the directory name.
* `Blocks` - Displays the number of allocated blocks. Attention, please! Each block in this command is 512 bytes. The default size of each block in `ls -ls` is 1024 bytes.
* `Device` - Device number in decimal or hexadecimal notation.
* `Inode` - Inode is a unique ID number the Linux kernel assigns to a file or directory.
* `Links` - Number of hard links. Hard links are sometimes called physical links.
* `Access` - The last access time of files and directories, i.e., `atime` in GNU/Linux.
* `Modify` - The last modification time of files and directories, i.e., `mtime` in GNU/Linux.
* `Change` - The last time the property is changed, i.e., `ctime` in GNU/Linux.
* `Birth` - Birth time (Creation time). In some documents, it is abbreviated as `btime` or `crtime`. You need a file system and kernel version higher than a certain version to display the creation time.

For files:

**atime** - After accessing the file content using commands such as `cat`, `less`, `more`, and `head`, the file's atime can be updated. Please pay attention! The file's atime is not updated in real time; for performance reasons, it waits a period of time before it can be displayed.
**mtime** - Modifying the file content can update the `mtime` of the file (such as appending to or overwriting the file content through redirection); because the file size is a property of the file, the `ctime` will also be updated simultaneously.
**ctime** - When a directory's permissions, owner, group, etc. change, the ctime is updated.

For directories:

**atime** - After using `cd` to enter a directory that has never been accessed before, you can update and fix that directory's `atime`.
**mtime** - Performing operations such as creating, deleting, and renaming files in this directory will update the `mtime` and `ctime` of the directory.
**ctime** - When the permissions, owner, group, etc. of a directory change, the `ctime` of the directory will be updated.

!!! tip

    * If you create a new file or directory, its `atime`, `mtime`, and `ctime` are the same
    * If the file content is modified, the `mtime` and `ctime` of the file will inevitably be updated.
    * If a brand new file is created in the directory, the `atime`, `ctime`, and `mtime` of that directory will be updated simultaneously.
    * If the `mtime` of a directory is updated, then the `ctime` of that directory must be updated.
