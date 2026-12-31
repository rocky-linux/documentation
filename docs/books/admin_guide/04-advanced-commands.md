---
title: Advanced Linux Commands
author: Antoine Le Morvan
contributors: Steven Spencer, tianci li, Wale Soyinka, Srinivas Nishant Viswanadha, Serge Croisé, Patrick Starrenburg, Krista Burdine, Ganna Zhyrnova
---
<!-- markdownlint-disable MD025 -->
# Advanced Commands for Linux users

Advanced commands provide greater customization and controls in more specialized situations once you become familiar with basic commands.

This chapter is optional. You can skip it for now and come back to it later, once you have some experience with the basic user commands of the [previous chapter](03-commands.md). It can also serve as a memory aid, to review these notions or to discover new commands.

****

**Objectives**: In this chapter, future Linux administrators will learn:

:heavy_check_mark: some useful commands not covered in the previous chapter.  
:heavy_check_mark: some advanced commands.  

:checkered_flag: **user commands**, **Linux**  

| Knowledge | Complexity           | Reading time |
| --------- | -------------------- | ------------ |
| :star:    | :star: :star: :star: | 30 minutes   |

****

## `cut` command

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

## `tr` command

The `tr` command replaces or deletes characters. It does not accept a file name as an argument: it is used after a pipe, or with an input redirection.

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

    The `cut` and `tr` commands are often used in scripts. You will find other examples in the [Learning Bash](../learning_bash/03-data-entry-and-manipulations.md#the-cut-command) book.

## `uniq` command

The `uniq` command is a very powerful command, used with the `sort` command, especially for log file analysis. It allows you to display the entries of a sorted file by removing duplicates.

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

The options can be combined, for example to count only the lines that appear at least twice:

```bash
$ sort firstnames.txt | uniq -cd
      3 antoine
      2 steven
      2 xavier
```

The `-i` option ignores the case: `Steven` and `steven` are then considered identical.

!!! Tip

    To sort the result from the most frequent to the least frequent, add a second `sort`. This is a classic of log file analysis, to find the most frequent IP addresses or errors:

    ```bash
    $ sort firstnames.txt | uniq -c | sort -nr
          3 antoine
          2 xavier
          2 steven
          1 patrick
    ```

## `diff` command

The `diff` command displays the differences between two files. It is very useful to compare a configuration file with its backup, for example.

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

## `xargs` command

The `xargs` command allows the construction and execution of command lines from standard input.

The `xargs` command reads whitespace or linefeed delimited arguments from standard input, and executes the command (`/bin/echo` by default) one or more times using the initial arguments followed by the arguments read from standard input.

A first and simplest example would be the following:

```bash
$ xargs
use
of
xargs
<CTRL+D>
use of xargs
```

The `xargs` command waits for an input from the standard **stdin** input. Three lines are entered. The end of the user input is specified to `xargs` by the keystroke sequence ++ctrl+d++. `xargs` then executes the default command `echo` followed by the three arguments corresponding to the user input, namely:

```bash
$ echo "use" "of" "xargs"
use of xargs
```

It is possible to specify a command to be run by `xargs`.

In the following example, `xargs` will run the command `ls -ld` on the set of folders specified in the standard input:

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

In practice, the `xargs` command executed the `ls -ld /home /tmp /root` command.

What happens if the command to be executed does not accept multiple arguments, such as with the `find` command?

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

In this case, the `xargs` command must be forced to execute the `find` command several times (once per line entered as standard input). The `-L` option followed by an **integer** allows you to specify the maximum number of lines to be processed with the command at one time:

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

To specify both arguments on the same line, use the `-n 1` option, which limits the number of arguments instead of the number of lines:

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

!!! Warning

    This example is only suitable for a small number of files. When the list is too long for a single command, `xargs` runs `tar` several times, and each run overwrites the previous archive: the backup is incomplete, without any error message.

    Moreover, `xargs` cuts the file names that contain spaces. For a real backup, let `tar` read the list itself, with names separated by a null character:

    ```bash
    find /var/log/ -name "*.log" -mtime -1 -print0 | tar cvfP /root/log.tar --null -T -
    ```

The special feature of the `xargs` command is that it places the input argument at the end of the called command. This works very well with the above example since the files passed in will form the list of files to be added to the archive.

Using the example of the `cp` command, to copy a list of files in a directory, this list of files will be added at the end of the command... but what the `cp` command expects at the end of the command is the destination. To do this,  use the `-I` option to put the input arguments somewhere else than at the end of the line.

```bash
find /var/log -type f -name "*.log" | xargs -I % cp % /root/backup
```

The `-I` option allows you to specify a character (the `%` character in the above example) where the input files to `xargs` will be placed.

The main options of the `xargs` command are:

| Option | Description                                                                                                              |
| ------ | ------------------------------------------------------------------------------------------------------------------------ |
| `-L n` | Uses at most `n` lines for each run of the command.                                                                      |
| `-n n` | Uses at most `n` arguments for each run of the command.                                                                  |
| `-I %` | Places each input line where the `%` character is.                                                                       |
| `-0`   | Expects names separated by a null character, as displayed by `find -print0`. Required for the names that contain spaces. |
| `-r`   | Does not run the command if the input is empty.                                                                          |
| `-t`   | Displays each command before running it.                                                                                 |

## `yum-utils` package

The `yum-utils` package is a collection of utilities, built for `yum` by various authors, which make it easier and more powerful to use.

!!! Note

    While `yum` has been replaced by `dnf` in Rocky Linux 8, the package name has remained `yum-utils`, although it can be installed as `dnf-utils` as well. These are classic YUM utilities implemented as CLI shims on top of DNF to maintain backwards compatibility with `yum-3`.

Here are some examples of these utilities.

### `repoquery` command

The `repoquery` command is used to query the packages in the repository.

Examples of use:

* Display the dependencies of a package (it can be a software package that has been installed or not installed), equivalent to `dnf deplist <package-name>`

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

### `yumdownloader` command

The `yumdownloader` command downloads RPM packages from the repositories.  Equivalent to `dnf download --downloadonly --downloaddir ./  package-name`

!!! Note

    This command is very useful to quickly build a local repository of a few rpms!

Example: `yumdownloader` will download the _samba_ rpm package and all its dependencies:

```bash
$ yumdownloader --destdir /var/tmp --resolve samba
# or
$ dnf download --downloadonly --downloaddir /var/tmp  --resolve  samba
```

| Options     | Comments                                                        |
| ----------- | --------------------------------------------------------------- |
| `--destdir` | The downloaded packages will be stored in the specified folder. |
| `--resolve` | Also downloads the package dependencies.                        |

## `psmisc` package

The `psmisc` package contains utilities for managing system processes:

* `pstree`: the `pstree` command displays the current processes on the system in a tree-like structure.
* `killall`: the `killall` command sends a kill signal to all processes identified by name.
* `fuser`: the `fuser` command identifies the `PID` of processes that use the specified files or file systems.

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

Kill processes (option `-k`) that access the `/var/log/httpd/access_log` file:

```bash
# fuser -k /var/log/httpd/access_log
```

## `df` and `du` commands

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

When a file system is full, `df` shows which one, then `du` helps to find the largest directories:

```bash
du -h --max-depth=1 /home/rockstar | sort -hr | head
```

!!! Note

    File systems and inodes are covered in the [File System](07-file-systems.md) chapter.

## `uptime` and `uname` commands

The `uptime` command displays how long the system has been running, the number of connected users, and the load of the system:

```bash
$ uptime
 16:21:16 up 2 days,  8:18,  1 user,  load average: 0.42, 0.73, 0.79
```

The three values of the load average correspond to the last 1, 5, and 15 minutes. They are to be compared with the number of processors, displayed by the `nproc` command: a load that stays higher than this number means that processes are waiting.

The `uname` command displays information about the system. The most useful options are:

| Option | Description                                 |
| ------ | ------------------------------------------- |
| `-r`   | Displays the version of the running kernel. |
| `-m`   | Displays the architecture (e.g., `x86_64`). |
| `-a`   | Displays all the information.               |

!!! Tip

    To display the version of Rocky Linux, use `cat /etc/redhat-release`.

## `watch` command

The `watch` command regularly executes a command and displays the result in the terminal in full screen.

The `-n` option allows you to specify the number of seconds between each execution of the command.

The `-d` option highlights what changed since the previous execution, and the `-g` option stops the command as soon as the result changes.

!!! Note

    To exit the `watch` command, you must type the keys: ++control+c++ to kill the process.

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

Contrary to what its name might suggest, the `install` command is not used to install new packages.

This `install` command combines file copying (`cp`) and directory creation (`mkdir`), with rights management (`chmod`, `chown`) and other useful functionalities (like backups).

```bash
install source dest
install -t directory source [...]
install -d directory
```

Options:

| Options       | Remarks                                                       |
| ------------- | ------------------------------------------------------------- |
| `-b`          | Creates a backup of destination file.                         |
| `-S suffix`   | Specifies the suffix of the backup file (`~` by default).     |
| `-d`          | Treats arguments as directory names.                          |
| `-D`          | Creates all leading components before copying SOURCE to DEST. |
| `-g` and `-o` | Sets ownership.                                               |
| `-m`          | Sets permissions.                                             |
| `-p`          | Preserves the timestamps of the sources files.                |
| `-t`          | Copies all source arguments to the directory.                 |

!!! note

    There are options for managing the SELinux context (see the manual page).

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

These two commands could have been carried out with a single command:

```bash
$ install -v -D -t ~/samples/ src/sample.txt
install: creating directory '/home/rocky/samples'
'src/sample.txt' -> '/home/rocky/samples/sample.txt'
```

This command already saves time. Combine it with owner, owner group, and rights management to improve the time savings:

```bash
sudo install -v -o rocky -g users -m 644 -D -t ~/samples/ src/sample.txt
```

!!! note

     `sudo` is required in this case to make property changes.

You can also create a backup of existing files thanks to the `-b` option:

```bash
$ install -v -b -D -t ~/samples/ src/sample.txt
'src/sample.txt' -> '/home/rocky/samples/sample.txt' (backup: '/home/rocky/samples/sample.txt~')
```

As you can see, the `install` command creates a backup file with a `~` tilde appended to the original file name.

The suffix can be specified thanks to the `-S` option:

```bash
$ install -v -b -S ".bak" -D -t ~/samples/ src/sample.txt
'src/sample.txt' -> '/home/rocky/samples/sample.txt' (backup: '/home/rocky/samples/sample.txt.bak')
```

## `tree` command

Expand the files or directories in the directory in a tree-like manner.

| Options | Description                                      |
| ------- | ------------------------------------------------ |
| `-a`    | All files are listed.                            |
| `-h`    | Prints the size in a more human-readable way.    |
| `-u`    | Displays file owner or UID number.               |
| `-g`    | Displays file group owner or GID number.         |
| `-p`    | Print the protections for each file.             |
| `-d`    | Displays only the directories.                   |
| `-L n`  | Limits the display to `n` levels of directories. |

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
 Birth: 2023-09-25 14:04:48.500760789 +0800
```

!!! Note

    Many of the notions below (inodes, blocks, links, rights) are covered in the [File System](07-file-systems.md) chapter. You do not need to know them all for now.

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

    For performance reasons, the `atime` is not updated at each access: by default, it is only updated if the file has been modified since the last access, or if the last access was more than one day ago.

The `-c` option displays only the chosen information, which is useful in a script:

```bash
$ stat -c "%a %U %n" /etc/passwd
644 root /etc/passwd
```

In this example, `%a` displays the rights, `%U` the owner, and `%n` the name of the file.
