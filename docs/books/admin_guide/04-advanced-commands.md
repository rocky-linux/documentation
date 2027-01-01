---
title: Advanced Linux Commands
author: Antoine Le Morvan
contributors: Steven Spencer, tianci li, Wale Soyinka, Srinivas Nishant Viswanadha, Serge Croisé, Patrick Starrenburg, Krista Burdine, Ganna Zhyrnova
---
<!-- markdownlint-disable MD025 -->
# Advanced Commands for Linux users

Once you are familiar with the basic commands, advanced commands give you more control in specialized situations.

This chapter is optional. You can skip it for now and come back to it later, once you have some experience with the basic user commands of the [previous chapter](03-commands.md). It can also serve as a memory aid, to review these notions or discover new commands.

If you are preparing for the LPIC-1 certification, do come back to it: most of these commands are part of the exam.

All the examples work with an ordinary user account. Some packages, such as `tree`, `psmisc`, and `yum-utils`, may be missing from a minimal installation: in this case, ask your administrator to install them.

****

**Objectives**: In this chapter, future Linux administrators will learn how to:

:heavy_check_mark: extract, transform, and compare text with four commands (`cut`, `tr`, `uniq`, `diff`);  
:heavy_check_mark: display the properties of a file, check its integrity, and copy it with the right permissions;  
:heavy_check_mark: check the load, the memory, and the disk space of a system;  
:heavy_check_mark: run a command on a list of files with `xargs`, including names that contain spaces;  
:heavy_check_mark: find the files and the dependencies of a package without installing it.  

:checkered_flag: **user commands**, **Linux**  

| Knowledge | Complexity           | Reading time |
| --------- | -------------------- | ------------ |
| :star:    | :star: :star: :star: | 45 minutes   |

****

## Text processing

### `cut` command

The `cut` command extracts columns from a file or from the result of a command.

```bash
cut [-d delimiter] [-f columns] [-c characters] [file]
```

Example, to display the login and the shell of the users:

```bash
$ cut -d ":" -f 1,7 /etc/passwd
root:/bin/bash
bin:/sbin/nologin
…
```

| Option          | Description                                                            |
| --------------- | ---------------------------------------------------------------------- |
| `-d delimiter`  | Specifies the column delimiter (a tab by default).                     |
| `-f columns`    | Specifies the columns to extract (e.g., `-f 1,7` or `-f 1-3`).         |
| `-c characters` | Specifies the positions of the characters to extract (e.g., `-c 1-4`). |

### `tr` command

The `tr` command replaces or deletes characters. It does not accept a file name as an argument: use it after a pipe, or with an input redirection.

```bash
tr [-d] [-s] characters1 [characters2]
```

Example, to convert a text to uppercase:

```bash
$ echo "rocky" | tr "a-z" "A-Z"
ROCKY
```

| Option | Description                                              |
| ------ | -------------------------------------------------------- |
| `-d`   | Deletes the characters instead of replacing them.        |
| `-s`   | Replaces a sequence of the same character with only one. |

The `-s` option is useful before `cut`, when several spaces separate the columns:

```bash
ls -l /etc | tr -s " " | cut -d " " -f 5,9
```

!!! Tip

    Scripts often use the `cut` and `tr` commands. You will find other examples in the [Learning Bash](../learning_bash/03-data-entry-and-manipulations.md#the-cut-command) book.

### `uniq` command

The `uniq` command displays the lines of a sorted file without the duplicates. Combined with the `sort` command, it is powerful, especially for log file analysis.

The following examples use a `firstnames.txt` file, which contains a list of first names:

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

    Sort the file before you run `uniq`, because it only compares consecutive lines.

Without any option, the `uniq` command displays only once the identical lines that follow each other in the `firstnames.txt` file:

```bash
$ sort firstnames.txt | uniq
antoine
patrick
steven
xavier
```

To display only the lines that appear once, use the `-u` option:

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

To display all the lines that appear several times, with all their duplicates, use the `-D` option:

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

You can combine the options, for example to count only the lines that appear at least twice:

```bash
$ sort firstnames.txt | uniq -cd
      3 antoine
      2 steven
      2 xavier
```

The `-i` option ignores the case: `Steven` and `steven` are then considered identical.

!!! Tip

    To sort the result from the most frequent to the least frequent, add a second `sort`. Administrators often do this in log file analysis, to find the most frequent IP addresses or errors:

    ```bash
    $ sort firstnames.txt | uniq -c | sort -nr
          3 antoine
          2 xavier
          2 steven
          1 patrick
    ```

### `diff` command

The `diff` command displays the differences between two files. For example, use it to compare a configuration file with its backup.

```bash
diff [-u] [-y] [-r] [-q] file1 file2
```

Example:

```bash
$ diff -u old.conf new.conf
--- old.conf    2026-12-30 16:21:16.111821356 +0000
+++ new.conf    2026-12-30 16:21:16.111821356 +0000
@@ -1,3 +1,4 @@
-port=80
+port=8080
 name=web
 log=on
+ssl=on
```

The lines that begin with a `-` only exist in the first file, and those that begin with a `+` only exist in the second one. If the files are identical, the command displays nothing.

| Option | Description                                               |
| ------ | --------------------------------------------------------- |
| `-u`   | Displays the differences in the unified format, as above. |
| `-y`   | Displays the two files side by side.                      |
| `-r`   | Compares two directories and their subdirectories.        |
| `-q`   | Only indicates whether the files are different.           |

### Other text commands

These small commands each do a single thing. They are less common, but useful to know:

| Command                    | Description                                                                                                      |
| -------------------------- | ---------------------------------------------------------------------------------------------------------------- |
| `nl file`                  | Displays the file with the line numbers. Unlike `cat -n`, it does not number the empty lines.                    |
| `paste file1 file2`        | Displays the files side by side: line 1 of each file, then line 2, etc.                                          |
| `split -l 1000 file part-` | Cuts the file into files of 1000 lines, named `part-aa`, `part-ab`, etc.                                         |
| `od -c file`               | Displays all the characters, including the invisible ones.                                                       |
| `zcat file.gz`             | Displays a compressed file without decompressing it. `bzcat` and `xzcat` do the same for `.bz2` and `.xz` files. |

The `od` command helps you understand why a file that looks correct does not work. Here, the `\r` shows that the file comes from Windows:

```bash
$ od -c windows.conf
0000000   p   o   r   t   =   8   0  \r  \n
0000011
```

!!! Note

    Two other commands are essential to process text: `sed` and `awk`. They have their own book, [Sed, Awk, and Grep](../sed_awk_grep/index.md).

## File management

### `tree` command

The `tree` command displays the contents of a directory as a tree.

| Options | Description                                          |
| ------- | ---------------------------------------------------- |
| `-a`    | Displays all the files, even the hidden ones.        |
| `-h`    | Displays the sizes in a human-readable format.       |
| `-u`    | Displays the owner of the files, or their UID.       |
| `-g`    | Displays the group owner of the files, or their GID. |
| `-p`    | Displays the permissions of each file.               |
| `-d`    | Displays only the directories.                       |
| `-L n`  | Limits the display to `n` levels of directories.     |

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

### `stat` command

The `stat` command displays the status of a file or file system.

```bash
$ stat /etc/passwd
  File: /etc/passwd
  Size: 1352            Blocks: 8          IO Block: 4096   regular file
Device: 10302h/66306d   Inode: 2757097     Links: 1
Access: (0644/-rw-r--r--)  Uid: (    0/    root)   Gid: (    0/    root)
Access: 2024-01-20 13:04:57.012033583 +0800
Modify: 2023-09-25 14:04:48.524760784 +0800
Change: 2024-01-24 16:37:34.315995221 +0800
 Birth: 2023-09-25 14:04:48.500760789 +0800
```

!!! Note

    The [File System](07-file-systems.md) chapter covers many of the notions below (inodes, blocks, links, rights). You do not need to know them all for now.

`File`
:   Path of the file.

`Size`
:   Size in bytes. For a directory, it is the space occupied by the names of the files, not the size of its contents.

`Blocks`
:   Number of allocated blocks, of 512 bytes each (`ls -s` uses blocks of 1024 bytes).

`Device`
:   Number of the device that contains the file.

`Inode`
:   Unique number of the file in its file system.

`Links`
:   Number of hard links.

`Access` (first line)
:   Rights, owner, and group of the file.

`Access` (`atime`)
:   Date of the last access: reading a file, or displaying the contents of a directory.

`Modify` (`mtime`)
:   Date of the last modification of the contents: writing to a file, or creating, deleting, or renaming a file in a directory.

`Change` (`ctime`)
:   Date of the last change of the properties: rights, owner, links, etc. A modification of the contents also updates it.

`Birth`
:   Date of creation, if the file system supports it.

!!! Tip

    For performance reasons, the system does not update the `atime` at each access: by default, it updates it only if the file has changed since the last access, or if the last access was more than one day ago.

The `-c` option displays only the chosen information, which is useful in a script:

```bash
$ stat -c "%a %U %n" /etc/passwd
644 root /etc/passwd
```

In this example, `%a` displays the rights, `%U` the owner, and `%n` the name of the file.

### `sha256sum` command

The `sha256sum` command calculates the checksum of a file: a kind of fingerprint, which changes completely as soon as a single character of the file changes.

```bash
$ sha256sum src/sample.txt
87428fc522803d31065e7bce3cf03fe475096631e5e07bbd7a0fde60c4cf25c7  src/sample.txt
```

Use it mostly to check that a downloaded file is complete and that nobody has modified it. For example, the Rocky Linux download site provides a `CHECKSUM` file next to the ISO images. Download both files to the same directory, then use the `-c` option:

```bash
$ sha256sum -c CHECKSUM --ignore-missing
Rocky-10.3-20261112.0-x86_64-boot.iso: OK
```

| Option             | Description                                                                     |
| ------------------ | ------------------------------------------------------------------------------- |
| `-c file`          | Checks the files against the checksums listed in this file.                     |
| `--ignore-missing` | Ignores the files of the list that are not present, instead of failing on them. |

!!! Note

    Similar commands exist for other algorithms, such as `sha512sum` and `md5sum`, and work in the same way. You will still find MD5 checksums on many download sites, but they only protect against transfer errors: anyone can create two different files with the same MD5 checksum.

### `install` command

Contrary to what its name suggests, the `install` command does not install new packages.

It combines file copying (`cp`) and directory creation (`mkdir`) with rights management (`chmod`, `chown`) and other useful features, such as backups.

```bash
install source dest
install -t directory source [...]
install -d directory
```

Options:

| Options       | Remarks                                                                 |
| ------------- | ----------------------------------------------------------------------- |
| `-b`          | Creates a backup of the destination file.                               |
| `-S suffix`   | Specifies the suffix of the backup file (`~` by default).               |
| `-d`          | Creates the directories given as arguments.                             |
| `-D`          | Creates the missing directories of the destination path before copying. |
| `-g` and `-o` | Set the group owner and the owner.                                      |
| `-m`          | Sets the permissions.                                                   |
| `-p`          | Preserves the timestamps of the source files.                           |
| `-t`          | Copies all the source files to this directory.                          |

!!! Note

    Other options manage the SELinux context (see the manual page).

    Without the `-m` option, the copied file gets the `755` rights, and is therefore executable, whatever the rights of the source file.

Examples:

Create a directory with the `-d` option:

```bash
install -d ~/samples
```

Copy a file from a source location to a directory:

```bash
install src/sample.txt ~/samples/
```

A single command can do the same thing:

```bash
$ install -v -D -t ~/samples/ src/sample.txt
install: creating directory '/home/rockstar/samples'
'src/sample.txt' -> '/home/rockstar/samples/sample.txt'
```

This command already saves time. To save even more, combine it with rights management:

```bash
install -v -m 644 -D -t ~/samples/ src/sample.txt
```

!!! Note

    The `-o` and `-g` options, which change the owner and the owner group, are mostly for administrators: an ordinary user cannot give a file to someone else.

The `-b` option creates a backup of the existing files:

```bash
$ install -v -b -D -t ~/samples/ src/sample.txt
'src/sample.txt' -> '/home/rockstar/samples/sample.txt' (backup: '/home/rockstar/samples/sample.txt~')
```

The `install` command adds a tilde (`~`) at the end of the original file name to name the backup.

The `-S` option specifies another suffix:

```bash
$ install -v -b -S ".bak" -D -t ~/samples/ src/sample.txt
'src/sample.txt' -> '/home/rockstar/samples/sample.txt' (backup: '/home/rockstar/samples/sample.txt.bak')
```

## System information

### `which` command

The `which` command displays the location of a command. It searches the directories of the [`$PATH` variable](03-commands.md#environment-variables-and-path), in order:

```bash
$ which find
/usr/bin/find
```

With the `-a` option, it displays all the locations, not only the first one, for example when the system has two versions of the same program.

### `uptime` and `uname` commands

The `uptime` command displays how long the system has been running, the number of connected users, and the load of the system:

```bash
$ uptime
 16:21:16 up 2 days,  8:18,  1 user,  load average: 0.42, 0.73, 0.79
```

The three values of the load average correspond to the last 1, 5, and 15 minutes. Compare them with the number of processors, which the `nproc` command displays: a load that stays higher than this number means that processes are waiting.

The `uname` command displays information about the system. The most useful options are:

| Option | Description                                 |
| ------ | ------------------------------------------- |
| `-r`   | Displays the version of the running kernel. |
| `-m`   | Displays the architecture (e.g., `x86_64`). |
| `-a`   | Displays all the information.               |

!!! Tip

    To display the version of Rocky Linux, use `cat /etc/redhat-release`.

### `free` command

The `free` command displays the memory and the swap used by the system:

```bash
$ free -h
               total        used        free      shared  buff/cache   available
Mem:           3.6Gi       1.1Gi       340Mi        24Mi       2.2Gi       2.3Gi
Swap:          2.0Gi          0B       2.0Gi
```

| Option | Description                                           |
| ------ | ----------------------------------------------------- |
| `-h`   | Displays the sizes in a readable format (Ki, Mi, Gi). |
| `-s n` | Repeats the display every `n` seconds.                |

!!! Tip

    Look at the `available` column rather than `free`. Linux uses the free memory as a cache to speed up file access, and gives it back to the applications when they need it: a low `free` value is not a problem.

### `df` and `du` commands

A full disk is one of the most common failures on a server. The `df` command displays the space used on each file system, and the `du` command displays the space used by files and directories.

```bash
$ df -h /
Filesystem           Size  Used Avail Use% Mounted on
/dev/mapper/rl-root   17G  4.2G   13G  25% /
```

| Option of `df` | Description                                                   |
| -------------- | ------------------------------------------------------------- |
| `-h`           | Displays the sizes in a readable format (K, M, G).            |
| `-T`           | Also displays the type of the file system.                    |
| `-i`           | Displays the number of inodes used instead of the space used. |

| Option of `du`  | Description                                            |
| --------------- | ------------------------------------------------------ |
| `-h`            | Displays the sizes in a readable format (K, M, G).     |
| `-s`            | Displays only the total size of each argument.         |
| `--max-depth=n` | Limits the display to this number of directory levels. |

When a file system is full, `df` shows which one, and then `du` helps you find the largest directories:

```bash
du -h --max-depth=1 /home/rockstar | sort -hr | head
```

!!! Note

    The [File System](07-file-systems.md) chapter covers file systems and inodes.

### `psmisc` package

The `psmisc` package contains utilities to manage system processes:

* `pstree` displays the current processes on the system as a tree.
* `killall` sends a kill signal to all the processes that have the given name.
* `fuser` identifies the `PID` of the processes that use the specified files or file systems.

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

Stop all your `sleep` processes:

```bash
killall sleep
```

Display the processes that use a file, then kill them (option `-k`):

```bash
$ fuser -v ~/myfile
                     USER        PID ACCESS COMMAND
/home/rockstar/myfile:
                     rockstar    101 f.... tail
$ fuser -k ~/myfile
/home/rockstar/myfile:   101
```

!!! Note

    A user can only stop their own processes. The [Process Management](08-process.md) chapter covers processes, signals, and the options of `killall` and `pstree`.

## Repeating commands

### `watch` command

The `watch` command runs a command at regular intervals, and displays the result in full screen in the terminal.

The `-n` option specifies the number of seconds between two runs of the command.

The `-d` option highlights what changed since the previous execution, and the `-g` option stops the command as soon as the result changes.

!!! Note

    To exit the `watch` command, press ++control+c++.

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

* Monitor the number of files in a directory:

```bash
watch -n 1 'ls -l | wc -l'
```

* Display a clock:

```bash
watch -t -n 1 date
```

### `xargs` command

The `xargs` command builds and runs command lines from the standard input.

It reads arguments, separated by spaces or line feeds, from the standard input. It then runs the command (`/bin/echo` by default) one or more times, with the initial arguments followed by those read from the standard input.

Here is the simplest example:

```bash
$ xargs
use
of
xargs
<CTRL+D>
use of xargs
```

The `xargs` command waits for an input from the standard input, **stdin**. The user enters three lines, and then presses ++ctrl+d++ to end the input. `xargs` then runs the default command, `echo`, followed by the three arguments entered by the user:

```bash
$ echo "use" "of" "xargs"
use of xargs
```

You can specify the command that `xargs` runs.

In the following example, `xargs` runs the `ls -ld` command on the directories given in the standard input:

```bash
$ xargs ls -ld
/home
/tmp
/root
<CTRL+D>
drwxr-xr-x. 9 root root 4096 Apr  5 11:10 /home
dr-xr-x---. 2 root root 4096 Apr  5 15:52 /root
drwxrwxrwt. 3 root root 4096 Apr  6 10:25 /tmp
```

In practice, `xargs` ran the `ls -ld /home /tmp /root` command.

What happens if the command does not accept multiple arguments, as is the case with the `-name` option of `find`? The following examples search a `~/logs` directory, which contains a few log files:

```bash
$ xargs find ~/logs -name
*.old
*.log
<CTRL+D>
find: paths must precede expression: `*.log'
```

`xargs` tried to run `find` with several arguments after the `-name` option, which caused an error:

```bash
$ find ~/logs -name "*.old" "*.log"
find: paths must precede expression: `*.log'
```

In this case, force `xargs` to run `find` several times, once per line of the standard input. The `-L` option, followed by an **integer**, specifies the maximum number of lines to process in each run:

```bash
$ xargs -L 1 find ~/logs -name
*.old
/home/rockstar/logs/dmesg.old
*.log
/home/rockstar/logs/boot.log
/home/rockstar/logs/dnf.log
<CTRL+D>
```

If both arguments are on the same line, use the `-n 1` option, which limits the number of arguments instead of the number of lines:

```bash
$ xargs -n 1 find ~/logs -name
*.old *.log
/home/rockstar/logs/dmesg.old
/home/rockstar/logs/boot.log
/home/rockstar/logs/dnf.log
<CTRL+D>
```

Here is a backup with `tar`, based on a search (the [Backup and Restore](09-backups.md) chapter covers the `tar` command):

```bash
$ find ~/logs -name "*.log" -mtime -1 | xargs tar cvfP ~/logs.tar
$ tar tvfP ~/logs.tar
-rw-r--r-- rockstar/rockstar 1720 2026-12-31 07:46 /home/rockstar/logs/boot.log
-rw-r--r-- rockstar/rockstar 5270 2026-12-31 07:46 /home/rockstar/logs/dnf.log
```

!!! Warning

    This example is only suitable for a small number of files. When the list is too long for a single command, `xargs` runs `tar` several times, and each run overwrites the previous archive: the backup is incomplete, without any error message.

    Moreover, `xargs` cuts the file names that contain spaces. For a real backup, let `tar` read the list itself, with names separated by a null character:

    ```bash
    find ~/logs -name "*.log" -mtime -1 -print0 | tar cvfP ~/logs.tar --null -T -
    ```

`xargs` places the input arguments at the end of the command that it runs. This works well in the above example, because these arguments are the files to add to the archive.

With the `cp` command, it does not work: `xargs` adds the list of files at the end, where `cp` expects the destination. In this case, use the `-I` option to place the input arguments elsewhere in the line.

```bash
find ~/logs -type f -name "*.log" | xargs -I % cp % ~/backup
```

The `-I` option specifies a character (`%` in the above example), which `xargs` replaces with the input files.

The main options of the `xargs` command are:

| Option | Description                                                                                                              |
| ------ | ------------------------------------------------------------------------------------------------------------------------ |
| `-L n` | Uses at most `n` lines for each run of the command.                                                                      |
| `-n n` | Uses at most `n` arguments for each run of the command.                                                                  |
| `-I %` | Places each input line where the `%` character is.                                                                       |
| `-0`   | Expects names separated by a null character, as displayed by `find -print0`. Required for the names that contain spaces. |
| `-r`   | Does not run the command if the input is empty.                                                                          |
| `-t`   | Displays each command before running it.                                                                                 |

## Querying packages

### `yum-utils` package

The `yum-utils` package is a collection of utilities, written by various authors, which make `yum` easier to use and more powerful.

!!! Note

    While `dnf` has replaced `yum` in Rocky Linux 8, the package is still named `yum-utils`, although you can also install it as `dnf-utils`. These are classic YUM utilities implemented as CLI shims on top of DNF to maintain backwards compatibility with `yum-3`.

Here are some examples of these utilities. They only query or download packages. The [Software Management](13-softwares.md) chapter explains how to install them.

#### `repoquery` command

The `repoquery` command queries the packages in the repositories.

Examples of use:

* Display the dependencies of a package (installed or not), equivalent to `dnf deplist <package-name>`

```bash
repoquery --requires <package-name>
```

* Display the files provided by a package, installed or not. For an installed package, it is equivalent to `rpm -ql <package-name>`

```bash
$ repoquery -l yum-utils
/usr/bin/debuginfo-install
/usr/bin/find-repos-of-install
/usr/bin/needs-restarting
/usr/bin/package-cleanup
/usr/bin/repo-graph
/usr/bin/repoclosure
/usr/bin/repodiff
/usr/bin/repomanage
/usr/bin/repoquery
/usr/bin/reposync
/usr/bin/repotrack
/usr/bin/yum-builddep
/usr/bin/yum-config-manager
/usr/bin/yum-groups-manager
/usr/bin/yumdownloader
…
```

#### `yumdownloader` command

The `yumdownloader` command downloads RPM packages from the repositories. It is equivalent to `dnf download --downloadonly --downloaddir ./  package-name`

!!! Note

    With this command, you can quickly build a local repository of a few RPM packages.

Example, to download the _samba_ RPM package and all its dependencies:

```bash
$ yumdownloader --destdir /var/tmp --resolve samba
# or
$ dnf download --downloadonly --downloaddir /var/tmp  --resolve  samba
```

| Options     | Comments                                                   |
| ----------- | ---------------------------------------------------------- |
| `--destdir` | Stores the downloaded packages in the specified directory. |
| `--resolve` | Also downloads the package dependencies.                   |

## Practical exercise

You receive a small log file from a web server. Each line contains an address, a page, and a result code. Do this exercise with your standard user account.

1. Create the `~/lab` directory, and go to it. Create the `access.log` file with the lines below: type `cat > access.log`, paste the lines, press ++enter++, and then ++ctrl+d++.

    ```text
    192.168.1.10 /index.html 200
    192.168.1.12 /login 401
    192.168.1.12 /login 401
    192.168.1.10 /style.css 200
    192.168.1.15 /index.html 200
    192.168.1.12 /login 401
    ```

2. Display only the addresses.
3. Count the lines of each address, the most frequent first. Which address fails to log in?
4. Save the checksum of `access.log` in the `SUMS` file, and check it.
5. Copy `access.log` to `new.log`, and add a line to `new.log`. Display the differences between both files.
6. Replace `access.log` with `new.log`, and check the checksum again. What happens?
7. Create an empty file named `my report.txt`. With `find` and `xargs`, run `ls -l` on all the files of `~/lab`.
8. Display the size of `~/lab`, and the free space of the file system that contains it.
9. Return to your home directory, and delete `~/lab`.

### Solution

For step 3, the address is `192.168.1.12`. In step 6, the check fails, because the file has changed.

```bash
# Step 1
mkdir ~/lab
cd ~/lab
# Step 2
cut -d " " -f 1 access.log
# Step 3
cut -d " " -f 1 access.log | sort | uniq -c | sort -nr
# Step 4
sha256sum access.log > SUMS
sha256sum -c SUMS
# Step 5
cp access.log new.log
echo "192.168.1.15 /old-page 404" >> new.log
diff -u access.log new.log
# Step 6
mv new.log access.log
sha256sum -c SUMS
# Step 7
touch "my report.txt"
find ~/lab -type f -print0 | xargs -0 ls -l
# Step 8
du -sh ~/lab
df -h ~/lab
# Step 9
cd
rm -r ~/lab
```

## Check your Knowledge

:heavy_check_mark: Which command displays the most frequent lines of a file first?

* [ ] `sort firstnames.txt | uniq -c | sort -nr`  
* [ ] `uniq -c firstnames.txt`  
* [ ] `sort -nr firstnames.txt`  
* [ ] None, you have to count by hand, on a rainy Sunday  

:heavy_check_mark: Which command displays only the login and the shell of the users?

* [ ] `cut -f 1,7 /etc/passwd`  
* [ ] `cut -d ":" -f 1,7 /etc/passwd`  
* [ ] `tr ":" /etc/passwd`  

:heavy_check_mark: The `diff file1 file2` command displays nothing. Why?

* [ ] The files are too different  
* [ ] The files are identical  
* [ ] `diff` is sulking  

:heavy_check_mark: The disk is full. Which command shows which file system is concerned?

* [ ] `uptime`  
* [ ] `du -sh`  
* [ ] `df -h`  
* [ ] `rm -rf /`, and the problem is solved  

:heavy_check_mark: Which option of `xargs` handles the names that contain spaces, when used with `find -print0`?

* [ ] `-n 1`  
* [ ] `-t`  
* [ ] `-0`  

:heavy_check_mark: What is the risk of `find ~ -type f | xargs tar cvf /tmp/backup.tar` with 40,000 files?

* [ ] An incomplete backup, without any error message  
* [ ] A backup that is too big  
* [ ] None, it worked very well with 3 files  

:heavy_check_mark: You have downloaded an ISO image, and `sha256sum -c` answers `FAILED`. What do you do?

* [ ] You install it anyway, it is probably nothing  
* [ ] You rename the file `OK.iso`  
* [ ] You do not use it, and you download it again  
