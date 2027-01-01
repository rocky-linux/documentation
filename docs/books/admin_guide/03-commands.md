---
title: Linux Commands
author: Antoine Le Morvan
contributors: Steven Spencer, Aditya Putta, tianci li, Patrick Starrenburg, Serge Croisé, Krista Burdine, Srinivas Nishant Viswanadha, Ganna Zhyrnova
---
<!-- markdownlint-disable MD025 MD007 -->
# Commands for Linux Users

In this chapter you will learn Linux commands and how to use them.

****

**Objectives**: In this chapter, future Linux administrators will learn how to:

:heavy_check_mark: **Move** within the system tree.  
:heavy_check_mark: **Create** a text file and **display** its contents.  
:heavy_check_mark: **Use** the most useful Linux commands.

:checkered_flag: **user commands**, **linux**

| Knowledge | Complexity | Reading time |
| --------- | ---------- | ------------ |
| :star:    | :star:     | 115 minutes  |

****

## Generalities

Current Linux systems have graphical utilities dedicated to the work of an administrator. However, it is important to be able to use the interface in command line mode for several reasons:

* The majority of system commands are common to all Linux distributions, which is not the case for graphical tools.
* It can happen that the system does not start correctly but that a backup command interpreter remains accessible.
* Remote administration is done on the command line with an SSH terminal.
* In order to preserve server resources, the graphical interface is either not installed or launched on demand.
* Administration is done by scripts.

Learning these commands allows the administrator to connect to a Linux terminal, to manage its resources and files, to identify the station, the terminal, and the connected users, etc.

### The users

The user of a Linux system will be defined in the `/etc/passwd` file, by:

* A **login name**, more commonly called "login", containing no spaces.
* A numeric identifier: **UID** (User Identifier).
* A group identifier: **GID** (Group Identifier).
* A **command interpreter**, e.g., a shell, which can be different from one user to another.
* A **home directory**, also called "login directory" or "connection directory".

In other files the user will be defined by:

* A **password**, which is encrypted before being stored (`/etc/shadow`).
* A **command prompt**, or **prompt** login, which is symbolized by a
  
    * `#` for administrators
    * and a `$` for other users (`/etc/bashrc`).

Depending on the security policy implemented on the system, the password will require a certain number of characters and meet certain complexity requirements.

Among the existing command interpreters, the **Bourne-Again Shell** (`/bin/bash`) is the one most frequently used. It is assigned by default to new users. For various reasons, advanced Linux users can choose alternative shells such as the Korn Shell (`ksh`), the C Shell (`csh`), etc.

The user's home directory is by convention stored in the `/home` directory of the workstation. It will contain the user's personal data and the configuration files of his applications. By default, at login, the home directory is selected as the current directory.

A workstation-type installation (with graphical interface) starts this interface on terminal 1. Linux being multi-user, it is possible to connect several users several times, on different **physical terminals** (TTY) or **virtual terminals** (PTS). Virtual terminals are available within a graphical environment. A user switches from one physical terminal to another using  ++alt+"Fx"++ from the command line or using ++ctrl+alt+"Fx"++.

### The shell

Once the user is connected to a console, the shell displays the **command prompt**. It then behaves like an infinite loop, repeating the same pattern with each statement entered:

* Displays the command prompt.
* Reads the command.
* Analyzes the syntax.
* Substitutes special characters.
* Executes the command.
* Displays the command prompt.
* Etc.

The key sequence ++ctrl+c++ is used to interrupt a running command.

The use of a command generally follows this sequence:

```bash
command [option(s)] [argument(s)]
```

The name of the command is often **lower case**.

A space separates each item.

**Short options** begin with a dash (`-l`), while **long options** begin with two dashes (`--list`).
A double dash (`--`) indicates the end of the option list.

It is possible to group some short options together:

```bash
ls -l -i -a
```

is equivalent to:

```bash
ls -lia
```

There can be several arguments after an option:

```bash
ls -lia /etc /home /var
```

In the literature, the term "option" is equivalent to the term "parameter," which is more commonly used in programming. The optional side of an option or argument is symbolized by enclosing it in square brackets `[` and `]`. When more than one option is possible, a vertical bar called a "pipe" separates them `[a|e|i]`.

## General commands

### `apropos`, `whatis` and `man` commands

It is impossible for an administrator at any level to know all the commands and options in detail. A manual is usually available for all installed commands.

#### `apropos` command

The command `apropos` allows you to search by keyword within these manual pages:

| Options                                     | Description                                                |
| ------------------------------------------- | ---------------------------------------------------------- |
| `-s`, `--sections list` or `--section list` | Limited to manual sections.                                |
| `-a` or `--and`                             | Displays only the item matching all the provided keywords. |

Example:

```bash
$ apropos clear
clear (1)            - clear the terminal screen
clear_console (1)    - clear the console
clearenv (3)         - clear the environment
clearerr (3)         - check and reset stream status
clearerr_unlocked (3) - nonlocking stdio functions
feclearexcept (3)    - floating-point rounding and exception handling
fwup_clear_status (3) - library to support management of system firmware updates
klogctl (3)          - read and/or clear kernel message ring buffer; set console_loglevel
sgt-samegame (6)     - block-clearing puzzle
syslog (2)           - read and/or clear kernel message ring buffer; set console_loglevel
timerclear (3)       - timeval operations
XClearArea (3)       - clear area or window
XClearWindow (3)     - clear area or window
XSelectionClearEvent (3) - SelectionClear event structure
```

To find the command that will allow changing the password of an account:

```bash
$ apropos --exact password  -a change
chage (1)            - change user password expiry information
passwd (1)           - change user password
```

#### `whatis` command

The `whatis` command displays the description of the command passed as argument:

```bash
whatis clear
```

Example:

```bash
$ whatis clear
clear (1)            - clear the terminal screen
```

#### `man` command

Once found by `apropos` or `whatis`, the manual is read by `man` ("Man is your friend").
This set of manuals is divided into 8 standard sections, grouping information by topic. A ninth section, non-standard, covers the kernel routines:

1. Executable programs or commands.
2. System calls (functions given by the kernel).
3. Library calls (functions given by the library).
4. Special files (usually found in /dev).
5. File Formats and conventions (configuration files such as `/etc/passwd`).
6. Games (such as character-based applications).
7. Miscellaneous (e.g. man (7)).
8. System administration commands (usually only for root).
9. Kernel routines (non-standard).

If the same name exists in several sections, `man` displays the first page found, starting with section 1.

Information about each section can be accessed by typing `man x intro`, where `x` is the section number.

The command:

```bash
man passwd
```

will tell the administrator about the passwd command, its options, etc. While a:

```bash
man 5 passwd
```

will inform him about the files related to the command.

Navigate through the manual with the arrows ++arrow-up++ and ++arrow-down++. Exit the manual by pressing the ++q++ key.

!!! Tip

    Two other ways to get help: most commands accept the `--help` option, which displays a summary of their options (e.g., `ls --help`), and the `info` command displays documentation that is often more detailed than the manual (e.g., `info ls`).

### `shutdown` command

The `shutdown` command allows you to **power off** (stop the system and cut the electrical power) or restart a Linux server, either immediately or after a certain period of time.

```bash
shutdown [-h] [-r] [-c] [time] [message]
```

Specify the shutdown time in the format `hh:mm` for a precise time, or `+mm` for a delay in minutes. Without a time, the shutdown takes place one minute later.

To force an immediate stop, use the word `now` in place of the time. The optional message is then sent to the users of the system just before it stops.

!!! Info "Fun fact"

    On older distributions such as CentOS 6, users never saw the message sent with `shutdown now` without any option. The command did send it, but it started the shutdown without waiting: the sessions were probably closed before the message could be displayed. With `systemd`, the message is displayed.

    Another difference: without any option, `shutdown now` did not power off the system, it switched it to maintenance (single-user) mode. With `systemd`, it powers it off.

Examples:

```bash
[root]# shutdown -h 0:30 "Server shutdown at 0:30"
[root]# shutdown -r +5
[root]# shutdown -c
```

Options:

| Options | Remarks                                              |
| ------- | ---------------------------------------------------- |
| `-h`    | Powers off the system (the electrical power is cut). |
| `-r`    | Restarts the system.                                 |
| `-c`    | Cancels a scheduled shutdown.                        |

!!! Note

    On distributions that use `systemd`, `shutdown` is kept for compatibility: it is a link to the `systemctl` command, which has its own equivalents, `systemctl poweroff` and `systemctl reboot`. See [System Startup](10-boot.md#shutdown-suspension-and-hibernation).

### `history` command

The `history` command displays the history of commands that have been entered by the user.

The commands are stored in the `.bash_history` file in the user's home directory. This file is only written at the end of the session: until then, the commands of the session are kept in memory.

Example of a history command

```bash
$ history
147 man ls
148 man history
```

| Options | Comments                                                                                       |
| ------- | ---------------------------------------------------------------------------------------------- |
| `-w`    | Writes the current history to the history file, without waiting for the end of the session.    |
| `-c`    | Deletes the history of the current session (but not the contents of the `.bash_history` file). |
| `-d n`  | Deletes the command number `n` from the history (a password typed by mistake, for example).    |

* Manipulating history:

To manipulate the history, the following commands entered from the command prompt will:

| Keys                | Function                                                                              |
| ------------------- | ------------------------------------------------------------------------------------- |
| ++exclam+exclam++   | Runs the last command again.                                                          |
| ++exclam+n++        | Runs the command with this number in the list.                                        |
| ++exclam+"string"++ | Runs the most recent command beginning with the string.                               |
| ++arrow-up++        | Navigates through your history working backward in time from the most recent command. |
| ++arrow-down++      | Navigates through your history working forward in time.                               |
| ++ctrl+r++          | Searches the history for the text you type. Press it again for an older command.      |

!!! Warning

    With `!!`, `!n`, and `!string`, the command runs immediately, without confirmation. With the arrows and ++ctrl+r++, the command is only displayed: you can check it or change it before pressing ++enter++.

### Auto-complete

Auto-completion is a great help.

* Completes commands, entered paths, or file names.
* Press the ++tab++ key to complete the entry in the case of a single solution.
* In the case of multiple solutions, press ++tab++ a second time to see options.

If double-pressing the ++tab++ key presents no options, then there is no solution to the current completion.

## Display and Identification

### `clear` command

The `clear` command clears the contents of the terminal screen. More accurately, it shifts the display so that the command prompt is at the top of the screen on the first line.

The `clear` command also deletes the history of the virtual terminal: it is no longer possible to go back to the previous display with the scrollbar. To keep this history, use the `-x` option:

```bash
clear -x
```

!!! Note

    On older distributions (CentOS 6 and earlier), the `clear` command did not delete the history of the virtual terminal.

!!! Tip

    ++control+l++ clears the screen but keeps the history of the virtual terminal, like `clear -x`.

### `echo` command

The `echo` command is used to display a string of characters.

This command is most commonly used in administration scripts to inform the user during execution.

The `-n` option indicates no newline output string (by default, newline output string).

```bash
$ echo -n "123";echo "456"
123456

$ echo "123";echo "456"
123
456
```

The `;` character runs several commands one after the other (see [Special Points](#special-points)).

For various reasons, the script developer may need to use special sequences (starting with a `\` character). In this case, the `-e` option will be stipulated, allowing interpretation of the sequences.

Among the frequently used sequences, we can mention:

| Sequence | Result                                                   |
| -------- | -------------------------------------------------------- |
| `\a`     | Sends a beep.                                            |
| `\b`     | Backspace: moves the cursor back one character.          |
| `\c`     | Stops the display here, without a line break.            |
| `\n`     | Adds a line break.                                       |
| `\r`     | Carriage return: goes back to the beginning of the line. |
| `\t`     | Adds a horizontal tab.                                   |
| `\v`     | Adds a vertical tab.                                     |
| `\\`     | Displays a `\`.                                          |

!!! Note

    The `-n` and `-e` options are not defined by the POSIX standard, and some shells process them differently. In a script intended for several systems, the `printf` command is more reliable:

    ```bash
    printf "Name:\t%s\n" "rockstar"
    ```

### `date` command

The `date` command displays the date and time. The command has the following syntax:

```bash
date [-d yyyyMMdd] [format]
```

Examples:

```bash
$ date
Mon May 24 16:46:53 CEST 2021
$ date -d 20210517 +%j
137
```

In this last example, the `-d` option displays a given date. The `+%j` option formats this date to show only the day of the year.

!!! Warning

    The format of a date can change depending on the value of the language defined in the environment variable `$LANG`.
    More precisely, it depends on the locale used for dates: `$LC_TIME` if it is defined, `$LANG` otherwise. The locale must be installed on the system (`locale -a` displays the list), or the default `C` format is used.

The date display can follow the following formats:

| Option | Format                                                                                             |
| ------ | -------------------------------------------------------------------------------------------------- |
| `+%A`  | Locale's full weekday name (e.g., Sunday).                                                         |
| `+%B`  | Locale's full month name (e.g., January).                                                          |
| `+%c`  | Locale's date and time (e.g., Thu Mar  3 23:05:25 2005).                                           |
| `+%d`  | Day of month (e.g., 01).                                                                           |
| `+%F`  | Date in `YYYY-MM-DD` format.                                                                       |
| `+%G`  | Year that the ISO week belongs to, to use with `+%V` (see below).                                  |
| `+%H`  | Hour (00..23).                                                                                     |
| `+%j`  | Day of the year (001..366).                                                                        |
| `+%m`  | Month number (01..12).                                                                             |
| `+%M`  | Minute  (00..59).                                                                                  |
| `+%R`  | Time in `hh:mm` format.                                                                            |
| `+%s`  | Seconds since January 1, 1970.                                                                     |
| `+%S`  | Second (00..60).                                                                                   |
| `+%T`  | Time in `hh:mm:ss` format.                                                                         |
| `+%u`  | Day of the week (`1` for Monday).                                                                  |
| `+%V`  | ISO week number (01..53).                                                                          |
| `+%x`  | Date in the format of the current locale (e.g., 12/31/1999 with `en_US`, 31/12/1999 with `fr_FR`). |
| `+%Y`  | Year.                                                                                              |

!!! Note

    An ISO week goes from Monday to Sunday and is never split between two years. For example, January 1, 2027 is a Friday that belongs to week 53 of 2026: `+%Y` displays `2027`, but `+%G` displays `2026`. Use `+%Y` for a date, and `+%G` only with the week number, for example `date +%G-W%V`.

The `date` command also allows you to change the system date and time. In this case, the `-s` option will be used.

```bash
[root]# date -s "2021-05-24 10:19"
```

The format to be used following the `-s` option is this:

```bash
date -s "yyyy-MM-dd hh:mm[:ss]"
```

!!! Note

    On distributions that use `systemd`, the `timedatectl` command displays and changes the date, the time, and also the time zone (e.g., `timedatectl set-timezone Europe/Paris`). It is one of the `systemd` tools (see [About systemd](16-about-sytemd.md#command-related-to-other-components)).

### `id`, `who` and `whoami` commands

The `id` command is used to display information about users and groups. By default, no user parameter is added, and the information of the currently logged in user and group is displayed.

```bash
$ id rockstar
uid=1000(rockstar) gid=1000(rockstar) groups=1000(rockstar),10(wheel)
```

The `-g`, `-G` and `-u` options display the main group GID, the GIDs of all the user's groups, and the user's UID respectively. The `-n` option, added to one of them, displays names instead of numeric identifiers:

```bash
$ id -un
rockstar
```

The `whoami` command displays the login of the current user, like `id -un`.

The `who` command alone displays the names of logged in users:

```bash
$ who
rockstar tty1   2021-05-24 10:30
root     pts/0  2021-05-24 10:31
```

Since Linux is multi-user, it is possible that multiple sessions are open on the same station, either physically or over the network. It is interesting to know which users are logged in, if only to communicate with them by sending messages.

* tty: represents a terminal.
* pts/: represents a virtual console, in a graphical environment or through an SSH connection, with the number after representing the instance of the virtual console (0, 1, 2...)

The `-r` option also displays the runlevel (see the [System Startup](10-boot.md) chapter).

!!! Note

    On distributions that use `systemd`, "targets" replace the runlevels. The `who -r` command still displays the equivalent runlevel for compatibility: for example, `run-level 5` for `graphical.target`.

## File Tree

In Linux, the file tree is an inverted tree, called a **single hierarchical tree**, whose root is the directory `/`.

The **current directory** is the directory where the user is located.

The **home directory** is the working directory associated with the user. The home directories are, by default, stored in the `/home` directory.

When the user logs in, the current directory is the home directory.

An **absolute path** references a file from the root by traversing the entire tree to the file level:

* `/home/groupA/alice/file`

The **relative path** references that same file by traversing the entire tree from the current directory:

* `../alice/file`

In the above example, the "`..`" refers to the parent directory of the current directory.

A directory, even if it is empty, will necessarily contain at least **two references**:

* `.`: reference to itself.
* `..`: reference to the parent directory of the current directory.

A relative path can thus start with `./` or `../`. When the relative path refers to a subdirectory or file in the current directory, then the `./` is often omitted. Mentioning the first `./` in the tree will only really be required to run an executable file.

The `~` character (_tilde_) is a shortcut to your home directory. For the user `rockstar`, `~/file` is the same as `/home/rockstar/file`, whatever the current directory is. Followed by a login, it refers to the home directory of this user: `~alice` is the home directory of `alice`.

Errors in paths can cause many problems: creating folders or files in the wrong places, unintentional deletions, etc. It is therefore strongly recommended to use auto-completion when entering paths.

![our example tree](images/commands-pathabsolute.png)

In the above example, we are looking to give the location of the file `myfile` from the directory of bob.

* By an **absolute path**, the current directory does not matter. We start at the root, and work our way down to the directories `home`, `groupA`, `alice` and finally the file `myfile`: `/home/groupA/alice/myfile`.
* By a **relative path**, our starting point being the current directory `bob`, we go up one level through `..` (i.e., into the `groupA` directory), then down into the alice directory, and finally the `myfile` file: `../alice/myfile`.

### `pwd` command

The `pwd` (Print Working Directory) command displays the absolute path of the current directory.

```bash
$ pwd
/home/rockstar
```

To use a relative path to reference a file or directory, or use the `cd` command to move to another directory, you must know its location in the file tree.

Depending on the type of shell and the different parameters of its configuration file, the terminal prompt (also known as the command prompt) will display the absolute or relative path of the current directory.

### `cd` command

The `cd` (Change Directory) command allows you to change the current directory -- in other words, to move through the tree.

```bash
$ cd /tmp
$ pwd
/tmp
$ cd ../
$ pwd
/
$ cd
$ pwd
/home/rockstar
```

As you can see in the last example above, the command `cd` with no arguments moves the current directory to the home directory. `cd ~` does the same thing.

To go back to the previous directory, use `cd -`. The command displays the directory where you arrive:

```bash
$ cd /tmp
$ cd /etc
$ cd -
/tmp
```

### `ls` command

The `ls` command displays the contents of a directory.

```bash
ls [-a] [-i] [-l] [directory1] [directory2] […]
```

Example:

```bash
$ ls -a /home
.    ..    rockstar
```

The main options of the `ls` command are:

| Option | Information                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------- |
| `-a`   | Displays all files, even hidden ones. Hidden files in Linux are those beginning with `.`.               |
| `-i`   | Displays inode numbers.                                                                                 |
| `-l`   | Use a long listing format, that is, each line displays long format information for a file or directory. |

The `ls` command, however, has a lot of options (see `man`):

| Option | Information                                                                                                                                                             |
| ------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `-d`   | Displays information about a directory instead of listing its contents.                                                                                                 |
| `-g`   | Like `-l` option, but do not list owner.                                                                                                                                |
| `-h`   | Displays file sizes in the most appropriate format (byte, kilobyte, megabyte, gigabyte, ...). `h` stands for Human Readable. Needs to be used with `-l` or `-s` option. |
| `-s`   | Displays the allocated size of each file, in blocks (see the note below).                                                                                               |
| `-A`   | Displays all files in the directory except `.` and `..`.                                                                                                                |
| `-R`   | Displays the contents of subdirectories recursively.                                                                                                                    |
| `-F`   | Displays the type of files. Prints a `/` for a directory, `*` for executables, `@` for a symbolic link, a vertical bar for a named pipe, and nothing for a text file.   |
| `-X`   | Sorts files according to their extensions.                                                                                                                              |
| `-t`   | Sorts files by last modification date, newest first.                                                                                                                    |
| `-S`   | Sorts files by size, largest first.                                                                                                                                     |
| `-r`   | Reverses the order of the sort.                                                                                                                                         |
| `-Z`   | Displays the SELinux context of the files (see the [SELinux documentation](../../guides/security/learning_selinux.md)).                                                 |

!!! Note

    In the `ls` command, the default size of a single block is 1024-Byte. In the GNU/Linux operating system, "block" is the smallest unit of storage in the file system, and generally speaking, one block is equal to 4096-Byte. In the Windows operating system, taking the NTFS file system as an example, its smallest storage unit is called a "Cluster". The definition of the minimum storage unit name may vary depending on different file systems.

* Description of columns generated by running the `ls -lia` command:

```bash
$ ls -lia /home
78489 drwx------ 4 rockstar rockstar 4096 Oct 25 08:10 rockstar
```

| Value          | Information                                                                            |
| -------------- | -------------------------------------------------------------------------------------- |
| `78489`        | Inode Number.                                                                          |
| `drwx------`   | File type (`d`) and rights (`rwx------`).                                              |
| `4`            | Number of subdirectories (`.` and `..` included) or, for a file, number of hard links. |
| `rockstar`     | User ownership.                                                                        |
| `rockstar`     | Group ownership.                                                                       |
| `4096`         | Size in bytes (see the note below for directories).                                    |
| `Oct 25 08:10` | Last modified date.                                                                    |
| `rockstar`     | The name of the file (or directory).                                                   |

!!! Note

    For a file, a number of hard links of 1 represents the file itself.

    For a directory, the size is the space occupied by the file naming, not by the files it contains. To calculate the total size of a directory, use `du -sh rockstar/`.

    The fixed value of 4096 bytes for a directory comes from the ext4 file system, used by default on older distributions. With XFS, the default file system of Rocky Linux, this size varies with the contents of the directory, and can be only a few bytes.

    Inodes, file types, rights, and hard links are covered in more detail in the [File System](07-file-systems.md) chapter.

!!! Note

    **Aliases** are frequently positioned in common distributions (see [`alias` and `unalias` commands](#alias-and-unalias-commands)).

    This is the case of the alias `ll`:

    ```
    alias ll='ls -l --color=auto'
    ```

The `ls` command has many options. Here are some advanced examples of uses:

* List the files in `/etc` in order of last modification:

```bash
$ ls -ltr /etc
total 1332
-rw-------.  1 root root    122 May 12  2021 securetty
-rw-r--r--.  1 root root    272 May 17  2021 mailcap
-rw-r--r--.  1 root root    662 May 29  2021 logrotate.conf
...
-rw-r--r--.  2 root root     85 May 18 17:04 resolv.conf
-rw-r--r--.  1 root root     44 May 18 17:04 adjtime
-rw-r--r--.  1 root root    283 May 18 17:05 mtab
```

* List `/var` files larger than 1 megabyte but less than 1 gigabyte. The example here uses advanced `grep` commands with regular expressions. Novices don't have to struggle too much: the [`grep` command](#grep-command) and the [`|` character](#pipes) are explained later in this chapter, and there is a [special tutorial](../sed_awk_grep/1_regular_expressions_vs_wildcards.md) to introduce these regular expressions.

```bash
$ ls -lhR /var/ | grep ^\- | grep -E " [0-9.]+M "
...
-rw-r--r--. 1 apache apache 1.2M May 10 13:02 XB RiyazBdIt.ttf
-rw-r--r--. 1 apache apache 1.2M May 10 13:02 XB RiyazBd.ttf
-rw-r--r--. 1 apache apache 1.1M May 10 13:02 XB RiyazIt.ttf
...
```

Of course, we highly recommend that you use the `find` command.

```bash
find /var -size +1M -a -size -1024M  -a -type f  -exec ls -lh {} \;
```

* Show the rights on a folder:

To find out the rights to a folder, in our example `/etc`, the following command would **not** be appropriate:

```bash
$ ls -l /etc
total 1332
-rw-r--r--.  1 root root     44 Nov 18 17:04 adjtime
-rw-r--r--.  1 root root   1512 Jan 12  2010 aliases
-rw-r--r--.  1 root root  12288 Nov 17 17:41 aliases.db
drwxr-xr-x.  2 root root   4096 Nov 17 17:48 alternatives
...
```

The above command will display the contents of the folder (inside) by default. For the folder itself, you can use the `-d` option.

```bash
$ ls -ld /etc
drwxr-xr-x. 69 root root 4096 Nov 18 17:05 /etc
```

* Sort by file size, largest first:

```bash
ls -lhS
```

* time/date format with `-l`:

```bash
$ ls -l --time-style="+%Y-%m-%d %m-%d %H:%M" /
total 12378
dr-xr-xr-x. 2 root root 4096 2014-11-23 11-23 03:13 bin
dr-xr-xr-x. 5 root root 1024 2014-11-23 11-23 05:29 boot
```

* Add the _trailing slash_ to the end of folders:

By default, the `ls` command does not display the last slash of a folder.
In some cases, like for scripts for example, it is useful to display them:

```bash
$ ls -dF /etc
/etc/
```

* Hide some extensions:

```bash
ls /etc --hide=*.conf
```

### `mkdir` command

The `mkdir` command creates a directory or directory tree.

```bash
mkdir [-p] [-m mode] [-v] directory [directory] [...]
```

Example:

```bash
mkdir /home/rockstar/work
```

The "rockstar" directory must exist to create the "work" directory.

Otherwise, the `-p` option should be used.

| Option    | Information                                                          |
| --------- | -------------------------------------------------------------------- |
| `-p`      | Creates the parent directories if they do not exist.                 |
| `-m mode` | Sets the rights of the new directory (e.g., `mkdir -m 700 private`). |
| `-v`      | Displays a message for each directory created.                       |

!!! Info

    Rights, such as `700`, are covered in the [File System](07-file-systems.md#file-attributes) chapter.

!!! Danger

    It is not recommended to use Linux command names as directory or file names.

### `touch` command

The `touch` command changes the timestamp of a file or creates an empty file if the file does not exist.

```bash
touch [-t date] [-d date] [-c] file
```

Example:

```bash
touch /home/rockstar/myfile
```

| Option    | Information                                                                                         |
| --------- | --------------------------------------------------------------------------------------------------- |
| `-t date` | Changes the dates of last modification and last access of the file with the specified date.         |
| `-d date` | Same as `-t`, with a date in a readable format (e.g., `-d "yesterday"` or `-d "2021-03-04 05:06"`). |
| `-c`      | Does not create the file if it does not exist.                                                      |

Date format for the `-t` option: `[[CC]YY]MMDDhhmm[.ss]` (century, year, month, day, hour, minute, second)

!!! Tip

    The `touch` command is primarily used to create an empty file, but it can be useful for incremental or differential backups for example. Indeed, the only effect of executing a `touch` on a file will be to force it to be saved during the next backup.

### `rmdir` command

The `rmdir` command deletes an empty directory.

```bash
rmdir [-p] directory [directory] [...]
```

Example:

```bash
rmdir /home/rockstar/work
```

| Option | Information                                                                    |
| ------ | ------------------------------------------------------------------------------ |
| `-p`   | Removes the directory, then its parent directories provided if they are empty. |

!!! Tip

    To delete both a non-empty directory and its contents, use the `rm` command.

### `rm` command

The `rm` command deletes a file or directory.

```bash
rm [-f] [-i] [-r] [-v] file [file] [...]
```

!!! Danger

    Any deletion of a file or directory is final.

| Options | Information                                                   |
| ------- | ------------------------------------------------------------- |
| `-f`    | Do not ask whether to delete.                                 |
| `-i`    | Ask whether to delete.                                        |
| `-r`    | Delete a directory and recursively delete its subdirectories. |
| `-v`    | Display the name of each deleted file.                        |

!!! Note

    The `rm` command itself does not ask for confirmation when deleting files. However, with a Red Hat/Rocky distribution, `rm` does ask the `root` user for confirmation of deletion because, for this user, the `rm` command is an `alias` of the `rm -i` command. The same is true for the `cp` and `mv` commands. Don't be surprised if on another distribution, like Debian for example, you don't get a confirmation request.

Deleting a folder with the `rm` command, whether the folder is empty or not, will require the `-r` option to be added.

The end of the options is signaled to the command by a double dash `--`.

In the example (see [Output redirection](#output-redirection) for the `>` character):

```bash
$ >-hard-hard # To create an empty file called -hard-hard
$ ls
-hard-hard
$ rm -f -- -hard-hard
```

The `-hard-hard` file name starts with a `-`. Without the use of the `--` the `rm` command would have interpreted `-hard-hard` as a list of options, and would have refused the first one, `-h`, which does not exist.

!!! Info "Fun fact"

    Today, the `rm` command itself gives you the solution:

    ```bash
    $ rm -hard-hard
    rm: invalid option -- 'h'
    Try 'rm ./-hard-hard' to remove the file '-hard-hard'.
    Try 'rm --help' for more information.
    ```

    With `./` in front of the name, the argument no longer starts with a `-`. On older distributions, the error message did not suggest this solution, and many administrators pulled their hair out trying to delete this kind of file!

### `mv` command

The `mv` command moves and renames a file.

```bash
mv [-f] [-i] [-n] [-u] [-v] file [file ...] destination
```

Examples:

```bash
mv /home/rockstar/file1 /home/rockstar/file2

mv /home/rockstar/file1 /home/rockstar/file2 /tmp
```

| Options | Information                                                                                          |
| ------- | ---------------------------------------------------------------------------------------------------- |
| `-f`    | Don't ask for confirmation if overwriting the destination file.                                      |
| `-i`    | Request confirmation if overwriting destination file (default for `root`).                           |
| `-n`    | Never overwrite an existing destination file.                                                        |
| `-u`    | Move only if the file is newer than the destination file, or if the destination file does not exist. |
| `-v`    | Display the name of each moved file.                                                                 |

A few concrete cases will help you understand the difficulties that can arise:

```bash
mv /home/rockstar/file1 /home/rockstar/file2
```

Renames `file1` to `file2`. If `file2` already exists, it is replaced by `file1`.

```bash
mv /home/rockstar/file1 /home/rockstar/file2 /tmp
```

Moves `file1` and `file2` into the `/tmp` directory.

```bash
mv file1 /repexist/file2
```

Moves `file1` into `repexist` and renames it `file2`.

```bash
mv file1 file2
```

`file1` is renamed to `file2`.

```bash
mv file1 /repexist
```

If the destination directory exists, `file1` is moved to `/repexist`.

```bash
mv file1 /wrongrep
```

If the destination directory does not exist, `file1` is renamed to `wrongrep` in the root directory.

!!! Tip

    Add a `/` at the end of the destination when it must be a directory: with `mv file1 /wrongrep/`, the command displays an error if the directory does not exist, instead of renaming the file. This also works with the `cp` command.

### `cp` command

The `cp` command copies a file.

```bash
cp [-a] [-i] [-p] [-r] [-s] [-u] [-v] file [file ...] destination
```

Example:

```bash
cp -r /home/rockstar /tmp
```

| Options | Information                                                                                                 |
| ------- | ----------------------------------------------------------------------------------------------------------- |
| `-a`    | Makes a faithful copy of a directory: same as `-r`, and keeps the owner, permissions, timestamp, and links. |
| `-i`    | Request confirmation if overwriting (default for `root`).                                                   |
| `-p`    | Keeps the owner, permissions and timestamp of the copied file.                                              |
| `-r`    | Copies a directory with its files and subdirectories.                                                       |
| `-s`    | Creates a symbolic link rather than copying.                                                                |
| `-u`    | Copy only if the file is newer than the destination file, or if the destination file does not exist.        |
| `-v`    | Display the name of each copied file.                                                                       |

!!! Warning

    The `-f` option of `cp` is misleading: unlike with `rm` and `mv`, it does not remove the confirmation request. For `root`, `cp -f` still asks before overwriting a file, because `cp` is an alias of `cp -i`. To copy without confirmation, put a `\` in front of the command to ignore the alias: `\cp file1 file2`.

!!! Note

    Without the `-r` option (or `-a`), `cp` does not copy directories: it displays a message and ignores them.

    If the destination directory already exists, the directory is copied inside it: `cp -r dir1 dir2` creates `dir2/dir1`.

```bash
cp file1 /repexist/file2
```

`file1` is copied to `/repexist` under the name `file2`.

```bash
cp file1 file2
```

`file1` is copied as `file2` to this directory.

```bash
cp file1 /repexist
```

If the destination directory exists, `file1` is copied to `/repexist`.

```bash
cp file1 /wrongrep
```

If the destination directory does not exist, `file1` is copied under the name `wrongrep` to the root directory.

## Visualization

### `file` command

The `file` command displays the type of a file.

```bash
file file1 [files]
```

Example:

```bash
$ file /etc/passwd /etc
/etc/passwd:    ASCII text
/etc:        directory
```

### `more` command

The `more` command displays the contents of one or more files screen by screen.

```bash
more file1 [files]
```

Example:

```bash
$ more /etc/passwd
root:x:0:0:root:/root:/bin/bash
...
```

Using the ++enter++ key, the move is line by line. Using the ++space++ key, the move is page by page. `/text` allows you to search for the occurrence in the file. Use the ++"q"++ key to quit.

### `less` command

The `less` command displays the contents of one or more files. The `less` command is interactive and has its own commands for use.

```bash
less file1 [files]
```

The commands specific to `less` are:

| Command                                                    | Action                                                                               |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------ |
| ++"h"++ or ++h++                                           | Help.                                                                                |
| ++arrow-up++ ++arrow-down++ ++arrow-right++ ++arrow-left++ | Move up, down a line, or to the right or left.                                       |
| ++enter++                                                  | Move down one line.                                                                  |
| ++space++                                                  | Move down one page.                                                                  |
| ++page-up++ and ++page-down++                              | Move up or down one page.                                                            |
| ++"g"++ and ++g++                                          | Move to the first and last pages.                                                    |
| `/text`                                                    | Search for text.                                                                     |
| ++"n"++ and ++n++                                          | Move to the next or previous search result.                                          |
| ++f++                                                      | Follow the changes to the file in real time, like `tail -f` (++control+c++ to stop). |
| ++"q"++ or ++q++                                           | Quit the `less` command.                                                             |

### `cat` command

The `cat` command concatenates the contents of multiple files and displays the result on the standard output.

```bash
cat file1 [files]
```

Example 1 - Displaying the contents of a file to the standard output:

```bash
cat /etc/passwd
```

Example 2 - Displaying the contents of multiple files to standard output:

```bash
cat /etc/passwd /etc/group
```

Example 3 - Combining the contents of multiple files into one file using output redirection:

```bash
cat /etc/passwd /etc/group > usersAndGroups.txt
```

Example 4 - Displaying the line numbering:

```bash
$ cat -n /etc/profile
     1    # /etc/profile
     2
     3    # System wide environment and startup programs, for login setup
     4    # Functions and aliases go in /etc/bashrc
     5
     6    # It's NOT a good idea to change this file unless you know what you
…
```

Example 5 - Shows the numbering of non-empty lines:

```bash
$ cat -b /etc/profile
     1    # /etc/profile

     2    # System wide environment and startup programs, for login setup
     3    # Functions and aliases go in /etc/bashrc

     4    # It's NOT a good idea to change this file unless you know what you
…
```

### `tac` command

The `tac` command does almost the opposite of the `cat` command. It displays the contents of a file starting from the end (which is particularly interesting for reading logs!).

Example: Display a log file by displaying the last line first:

```bash
[root]# tac /var/log/messages | less
```

!!! Note

    On distributions using `systemd`, the logs can also be read with the `journalctl` command, covered in the [System Startup](10-boot.md#journalctl-command) chapter.

### `head` command

The `head` command displays the beginning of a file.

```bash
head [-n x] file
```

| Option  | Description                                            |
| ------- | ------------------------------------------------------ |
| `-n x`  | Display the first `x` lines of the file.               |
| `-n -x` | Display all the lines of the file except the last `x`. |

By default (without the `-n` option), the `head` command will display the first 10 lines of the file.

### `tail` command

The `tail` command displays the end of a file.

```bash
tail [-f] [-F] [-n x] file
```

| Option  | Description                                                                |
| ------- | -------------------------------------------------------------------------- |
| `-n x`  | Displays the last `x` lines of the file.                                   |
| `-n +x` | Displays the file starting from line `x`.                                  |
| `-f`    | Displays changes to the file in real time.                                 |
| `-F`    | Same as `-f`, but keeps following the file if it is replaced by a new one. |

Example:

```bash
$ tail -n 3 /etc/passwd
sshd:x:74:74:Privilege-separated SSH:/var/empty/sshd:/sbin/nologin
tcpdump:x:72:72::/:/sbin/nologin
user1:x:1000:1000:grp1:/home/user1:/bin/bash
```

With the `-f` option, the change information of the file will always be output unless the user exits the monitoring state with ++control+c++. This option is very frequently used to track log files (the logs) in real time.

!!! Tip

    Log files are regularly archived and replaced by a new empty file (rotation). After a rotation, `tail -f` stays on the old file and displays nothing more, whereas `tail -F` moves on to the new one.

Without the `-n` option, the `tail` command displays the last 10 lines of the file.

### `sort` command

The `sort` command sorts the lines of a file.

It allows you to order the result of a command or the content of a file in a given order, numerically, alphabetically, by size (KB, MB, GB) or in reverse order.

```bash
sort [-k columns] [-n] [-r] [-u] [-o file] [-t delimiter] file
```

Example:

```bash
$ sort -k 3,4 -t ":" -n /etc/passwd
root:x:0:0:root:/root:/bin/bash
bin:x:1:1:bin:/bin:/sbin/nologin
daemon:x:2:2:daemon:/sbin:/sbin/nologin
adm:x:3:4:adm:/var/adm:/sbin/nologin
…
```

| Option         | Description                                                                                                                                                            |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `-k columns`   | Specify the columns to sort by (e.g., `-k 3,4`: from column 3 to column 4).                                                                                            |
| `-n`           | Requests a numeric sort.                                                                                                                                               |
| `-h`           | Sorts by size (e.g., 69K, 18M, 4G).                                                                                                                                    |
| `-V`           | Sorts by version number, also useful for IP addresses.                                                                                                                 |
| `-R`           | Shuffles the lines.                                                                                                                                                    |
| `-o file`      | Saves the sort to the specified file.                                                                                                                                  |
| `-t delimiter` | Specify a delimiter, which requires that the contents of the corresponding file must be regularly delimited column contents, otherwise they cannot be sorted properly. |
| `-r`           | Reverse the order of the result. Used in conjunction with the `-n` option to sort in order from largest to smallest.                                                   |
| `-u`           | Remove duplicates after sorting. Equivalent to sending the result of `sort` to the `uniq` command.                                                                     |

The `sort` command sorts the file only on the screen. The file is not modified by the sorting. To save the sort, use the `-o` option or an output redirection `>`.

!!! Warning

    Never redirect the result to the file being sorted: `sort file > file` empties the file, because the shell clears it before `sort` reads it. Use `sort -o file file` instead.

!!! Note

    With `-k 3`, the sort uses everything from column 3 to the end of the line. To sort by column 3 only, use `-k 3,3`.

    The alphabetical order depends on the locale: with `en_US`, `apple` comes before `Blue`, whereas with the `C` locale, uppercase letters come first.

By default, the numbers are sorted according to their character. Thus, "110" will be before "20", which will itself be before "3". The `-n` option must be specified so that the numeric character blocks are sorted by their value.

The `sort` command reverses the order of the results, with the `-r` option:

```bash
$ sort -k 3 -t ":" -n -r /etc/passwd
nobody:x:65534:65534:Kernel Overflow User:/:/sbin/nologin
systemd-coredump:x:999:997:systemd Core Dumper:/:/sbin/nologin
polkitd:x:998:996:User for polkitd:/:/sbin/nologin
```

In this example, the `sort` command will sort the contents of the `/etc/passwd` file this time from largest uid (user identifier) to smallest.

Some advanced examples of using the `sort` command:

* Shuffling values

The `sort` command also allows you to shuffle values with the `-R` option:

```bash
sort -R /etc/passwd
```

* Sorting IP addresses

A system administrator is quickly confronted with the processing of IP addresses from the logs of his services such as SMTP, VSFTP or Apache. These addresses are typically extracted with the `cut` command.

The `-V` option compares the addresses number by number, whereas `-n` would place 192.168.1.9 after 192.168.1.10.

Here is an example with the file `dns-client.txt`:

```text
192.168.1.10
192.168.1.200
5.1.150.146
208.128.150.98
208.128.150.99
```

```bash
$ sort -Vr dns-client.txt
208.128.150.99
208.128.150.98
192.168.1.200
192.168.1.10
5.1.150.146
```

* Sorting file by removing duplicates

The `sort` command knows how to remove the duplicates from the file output using `-u` as option.

Here is an example with the file `colours.txt`:

```text
Red
Green
Blue
Red
Pink
```

```text
$ sort -u colours.txt
Blue
Green
Pink
Red
```

* Sorting file by sizes

The `sort` command knows how to recognize file sizes, from commands like `ls` with the `-h` option.

Here is an example with the file `size.txt`:

```text
1.7G
18M
69K
2.4M
1.2M
4.2G
6M
124M
12.4M
4G
```

```bash
$ sort -hr size.txt
4.2G
4G
1.7G
124M
18M
12.4M
6M
2.4M
1.2M
69K
```

### `wc` command

The `wc` command counts the number of lines, words and/or bytes in a file.

```bash
wc [-c] [-l] [-m] [-w] file [files]
```

| Option | Description                     |
| ------ | ------------------------------- |
| `-c`   | Count the number of bytes.      |
| `-m`   | Count the number of characters. |
| `-l`   | Counts the number of lines.     |
| `-w`   | Counts the number of words.     |

## Search

### `find` command

The `find` command searches for files or directories location.

```bash
find directory [-maxdepth levels] [-name name] [-type type] [-user login] [-mtime days]
```

Since there are so many options to the `find` command, it is best to refer to the `man`.

If the search directory is not specified, the `find` command will search from the current directory.

| Option              | Description                                                                                                                |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `-name name`        | Search for files by their name.                                                                                            |
| `-iname name`       | Same as `-name`, but ignores the case.                                                                                     |
| `-type type`        | Search for files by their type (`f`: file, `d`: directory, `l`: symbolic link).                                            |
| `-user login`       | Search for files by their owner.                                                                                           |
| `-maxdepth levels`  | Limits the search to this number of directory levels (to be placed before the other options).                              |
| `-perm permissions` | Search for files by their permissions.                                                                                     |
| `-size size`        | Search for files by size (e.g., `+1M`: more than 1 MB).                                                                    |
| `-mtime days`       | Search for files by the age, in days, of their last modification (`-7`: less than 7 days ago, `+7`: more than 7 days ago). |

### `-exec` option of the `find` command

It is possible to use the `-exec` option of the `find` command to execute a command on each result line:

```bash
find /tmp -name "*.txt" -exec rm -f {} \;
```

The previous command searches for all files in the `/tmp` directory named `*.txt` and deletes them.

!!! Tip "Understand the `-exec` option"

    In the example above, the `find` command will construct a string representing the command to be executed.

    If the `find` command finds three files named `log1.txt`, `log2.txt`, and `log3.txt`, then the `find` command will construct the string by replacing in the string `rm -f {} \;` the braces with one of the results of the search, and do this as many times as there are results.

    This will give us:

    ```
    rm -f /tmp/log1.txt ; rm -f /tmp/log2.txt ; rm -f /tmp/log3.txt ;
    ```

    The `;` character is a special shell character that must be protected by a `\` to prevent it from being interpreted by the shell before it reaches the `find` command.

!!! Tip

    With `{} +` instead of `{} \;`, the `find` command groups the results into a single command, which is faster: `rm -f /tmp/log1.txt /tmp/log2.txt /tmp/log3.txt`.

!!! Tip

    `$ find /tmp -name "*.txt" -delete` does almost the same thing: it also deletes the empty directories named `*.txt`. Add `-type f` to delete only files.

!!! Danger

    The `-delete` option must be placed at the end: `find /tmp -delete -name "*.txt"` deletes the whole content of the directory, whatever the names!

    Before deleting files with `-exec` or `-delete`, always run the `find` command without these options to check the list of files.

### `whereis` command

The `whereis` command searches for files related to a command.

```bash
whereis [-b] [-m] [-s] command
```

Example:

```bash
$ whereis -b ls
ls: /usr/bin/ls
```

| Option | Description                     |
| ------ | ------------------------------- |
| `-b`   | Searches only the binary file.  |
| `-m`   | Searches only for man pages.    |
| `-s`   | Searches only for source files. |

!!! Tip

    To know which command is run when you type its name, use `command -v ls`. The `which` command gives a similar answer, but it is not part of the POSIX standard and is not always installed.

### `grep` command

The `grep` command searches for a string in a file.

```bash
grep [-w] [-i] [-v] [-n] [-c] [-l] [-r] [-E] "string" file
```

Example:

```bash
$ grep -w "root:" /etc/passwd
root:x:0:0:root:/root:/bin/bash
operator:x:11:0:operator:/root:/sbin/nologin
```

| Option | Description                                                      |
| ------ | ---------------------------------------------------------------- |
| `-i`   | Ignores the case of the searched string.                         |
| `-v`   | Excludes lines containing the string.                            |
| `-w`   | Searches for the exact word.                                     |
| `-n`   | Displays the line numbers.                                       |
| `-c`   | Counts the lines containing the string.                          |
| `-l`   | Displays only the names of the files containing the string.      |
| `-r`   | Searches in all the files of a directory and its subdirectories. |
| `-R`   | Same as `-r`, but also follows the symbolic links.               |
| `-E`   | Uses extended regular expressions (e.g., `grep -E "[0-9]{4}"`).  |
| `-A x` | Also displays the `x` lines after.                               |
| `-B x` | Also displays the `x` lines before.                              |
| `-C x` | Also displays the `x` lines before and after.                    |

The `grep` command returns the complete line containing the string you are looking for.

* The `^` special character is used to search for a string at the beginning of a line.
* The special character `$` searches for a string at the end of a line.

    ```bash
    $ grep -w "^root" /etc/passwd
    root:x:0:0:root:/root:/bin/bash
    ```

!!! Note

    This command is very powerful and it is highly recommended to consult its manual. It has many derivatives.

    Two of them, `egrep` and `fgrep`, are now obsolete: recent distributions display a warning. Use `grep -E` and `grep -F` instead.

It is possible to search for a string in a file tree with the `-R` option.

```bash
grep -R "Virtual" /etc/httpd
```

### Meta-characters (wildcards)

Meta-characters replace one or more characters (or even an absence of characters) during a search. These meta-characters are also known as wildcards.

They can be combined.

The `*` character replaces a string composed of any characters. The `*` character can also represent an absence of character.

```bash
$ find /home -name "test*"
/home/rockstar/test
/home/rockstar/test1
/home/rockstar/test11
/home/rockstar/tests
/home/rockstar/test362
```

Meta-characters allow more complex searches by replacing all or part of a word. Simply replace the unknowns with these special characters.

The character `?` replaces a single character, whatever it is.

```bash
$ find /home -name "test?"
/home/rockstar/test1
/home/rockstar/tests
```

The square brackets `[` and `]` are used to specify the values that a single character can take.

```bash
$ find /home -name "test[123]*"
/home/rockstar/test1
/home/rockstar/test11
/home/rockstar/test362
```

The square brackets also accept a range of values, such as `[a-z]` or `[0-9]`. With a `!` in first position, they exclude the values: `test[!1]` matches `tests`, but not `test1`.

!!! Note

    Always surround words containing meta-characters with `"` to prevent them from being replaced by the names of files that meet the criteria. The [Quotes](#quotes) section explains why.

!!! Warning

    Do not confuse shell meta-characters with regular expression meta-characters. The `grep` command uses regular expression meta-characters.

## Redirects and pipes

### Standard input and output

On UNIX and Linux systems, there are three standard streams. They allow programs, via the `stdio.h` library, to input or output information.

These streams are called X channel or X file descriptor.

By default:

* the keyboard is the input device for channel 0, called **stdin** ;
* the screen is the output device for channels 1 and 2, called **stdout** and **stderr**.

![standards channels](images/input-output.png)

**stderr** receives the error streams returned by a command. The other streams are directed to **stdout**.

These streams point to peripheral files, but since everything is a file in UNIX/Linux, I/O streams can easily be diverted to other files. This principle is the strength of the shell.

### Input redirection

It is possible to redirect the input stream from another file with the character `<`. The command will read the file instead of the keyboard:

```bash
ftp -in serverftp < ftp-commands.txt
```

!!! Warning

    The `ftp` command is used here as an example of an interactive command. The FTP protocol is not encrypted: passwords and files are sent in clear text. Use `sftp` instead.

!!! Note

    Only commands that require keyboard input will be able to handle input redirection.

Input redirection can also be used, with the characters `<<`, to simulate user interactivity. The command will read the input stream until it encounters the defined keyword after the input redirection.

This feature is used to script interactive commands:

```bash
$ ftp -in serverftp << END
user alice password
put file
bye
END
```

The keyword `END` can be replaced by any word.

```bash
$ ftp -in serverftp << STOP
user alice password
put file
bye
STOP
```

The shell exits the `ftp` command when it receives a line containing only the keyword.

!!! Warning

    The ending keyword, here `END` or `STOP`, must be the only word on the line and must be at the beginning of the line.

The standard input redirection is rarely used because most commands accept a filename as an argument.

The command `wc` could be used like this:

```bash
$ wc -l .bash_profile
27 .bash_profile # the number of lines is followed by the file name
$ wc -l < .bash_profile
27 # returns only the number of lines
```

### Output redirection

Standard output can be redirected to other files using the `>` or `>>` characters.

The simple `>` redirection overwrites the contents of the output file:

```bash
date +%F > date_file
```

When the `>>` character is used, it indicates that the output result of the command is appended to the file content.

```bash
date +%F >> date_file
```

In both cases, the file is automatically created when it does not exist.

The standard error output can also be redirected to another file. This time it will be necessary to specify the channel number (which can be omitted for channels 0 and 1):

```bash
ls -R / 2> errors_file

ls -R / 2>> errors_file
```

### Examples of redirection

Redirection of 2 outputs to 2 files:

```bash
ls -R / >> ok_file 2>> nok_file
```

Redirection of the 2 outputs to a single file:

```bash
ls -R / >> log_file 2>&1
```

!!! Note

    The order is important: `2>&1` must be placed after the redirection to the file. With `ls -R / 2>&1 >> log_file`, the errors are still displayed on the screen.

    With `bash`, `&>` and `&>>` are shortcuts to redirect both outputs: `ls -R / &>> log_file`.

Redirection of _stderr_ to a "bottomless pit" (`/dev/null`):

```bash
ls -R / 2>> /dev/null
```

When both output streams are redirected, no information is displayed on the screen. To use both the output redirection and to keep the display, you will have to use the command `tee`.

### Pipes

A **pipe** is a mechanism allowing you to link the standard output of a first command to the standard input of a second command.

This communication is unidirectional and is done with the `|` symbol. The pipe symbol `|` is obtained by pressing the  ++shift+bar++ simultaneously.

![pipe](images/pipe.png)

All data sent by the control on the left of the pipe through the standard output channel is sent to the standard input channel of the control on the right.

!!! Note

    Error messages do not go through the pipe. To send them too, add `2>&1` before the pipe: `ls -R / 2>&1 | less`.

The commands particularly used after a pipe are filters.

* Examples:

Display only the beginning:

```bash
ls -lia / | head
```

Display only the end:

```bash
ls -lia / | tail
```

Sort the result:

```bash
ls -lia / | sort
```

Count the number of lines / words / characters:

```bash
ls -lia / | wc
```

Search for a string in the result:

```bash
ls -lia / | grep file
```

## Special Points

### `tee` command

The `tee` command is used to redirect the standard output of a command to a file while maintaining the screen display.

It is combined with the `|` pipe to receive as input the output of the command to be redirected:

```bash
ls -lia / | tee file.txt

cat file.txt
```

The `-a` option adds to the file instead of overwriting it.

### The character `;`

The `;` character strings the commands.

The commands will all run sequentially in the order of input once the user presses ++enter++.

```bash
ls /; cd /home; ls -lia; cd /
```

### The characters `&&` and `||`

With `;`, each command runs even if the previous one failed. Two other separators take the result into account:

* `&&` runs the next command only if the previous one **succeeded**.
* `||` runs the next command only if the previous one **failed**.

```bash
mkdir /tmp/work && cd /tmp/work
ls /wrongrep || echo "This directory does not exist"
```

!!! Danger

    Never write `cd /tmp/work ; rm -rf *`: if the directory does not exist, `cd` fails, and `rm` deletes the contents of the current directory! With `cd /tmp/work && rm -rf *`, nothing is deleted.

### Environment variables and `$PATH`

The shell keeps settings in **variables**. To display the value of a variable, use `echo` with a `$` before its name:

```bash
$ echo $HOME
/home/rockstar
```

To create a variable, or to change its value, write its name without the `$`, and without any space around the `=`. By default, only the shell knows this variable. With `export`, it becomes an **environment variable**, which the shell passes to the commands that it starts:

```bash
$ COLOR=green
$ echo $COLOR
green
$ export COLOR
```

Like an alias, a variable disappears at the end of the session. To keep it, add the `export` line to your `~/.bashrc` file.

The `env` command displays the environment variables:

```bash
$ env
SHELL=/bin/bash
HISTSIZE=1000
HOME=/home/rockstar
LANG=en_US.UTF-8
USER=rockstar
PATH=/home/rockstar/.local/bin:/home/rockstar/bin:/usr/local/bin:/usr/bin:/usr/local/sbin:/usr/sbin
…
```

The `$PATH` variable is the most important one: it contains the list of the directories, separated by a `:`, where the shell looks for commands. The shell runs the first one that it finds.

If the command is not in any of these directories, the shell does not find it, even if the file is in the current directory. You must then give its path:

```bash
$ hello.sh
bash: hello.sh: command not found
$ ./hello.sh
Hello!
```

!!! Tip

    `~/bin` is in the `$PATH` of the users by default: create this directory, and put your own scripts in it to run them from anywhere. The [Learning Bash](../learning_bash/02-using-variables.md) book covers variables in detail.

### Quotes

Before running a command, the shell uses the spaces to separate the arguments, and replaces the variables and the meta-characters. Quotes prevent it from doing so:

| Characters | Effect                                                                       |
| ---------- | ---------------------------------------------------------------------------- |
| `"…"`      | Protects the spaces and the wildcards, but the variables are still replaced. |
| `'…'`      | Protects everything: the text is used exactly as it is written.              |
| `\`        | Protects only the character that follows.                                    |

```bash
$ echo "My directory is $HOME"
My directory is /home/rockstar
$ echo 'My directory is $HOME'
My directory is $HOME
$ echo My directory is \$HOME
My directory is $HOME
```

Quotes are essential when a file name contains a space:

```bash
touch "my notes.txt"
```

!!! Warning

    Without the quotes, `rm my notes.txt` does not delete this file: it tries to delete two files, `my` and `notes.txt`. If one of them exists, it is lost.

### `alias` and `unalias` commands

Using **alias** is a way to ask the shell to remember a particular command with its options and give it a name.

For example:

```bash
ll
```

will replace the command:

```bash
ls -l
```

The `alias` command lists the aliases for the current session. Aliases are set by default on Linux distributions. Here, the aliases for a Rocky server:

```bash
$ alias
alias l.='ls -d .* --color=auto'
alias ll='ls -l --color=auto'
alias ls='ls --color=auto'
alias vi='vim'
alias which='alias | /usr/bin/which --tty-only --read-alias --show-dot --show-tilde'
```

The aliases are only defined temporarily, for the time of the user session.

For permanent use, they must be created in the:

* `.bashrc` file in the user's home directory (`~/.bashrc`);
* `/etc/bashrc` file for all users, or preferably a file such as `/etc/profile.d/custom.sh`, which is not affected by system updates.

!!! Warning

    Special care must be taken when using aliases which can be potentially dangerous! For example, an alias set up without the administrator's knowledge:

    ```bash
    alias cd='rm -Rf'
    ```

The `unalias` command allows you to delete aliases.

To delete a single alias:

```bash
unalias ll
```

To delete all aliases:

```bash
unalias -a
```

To disable an alias temporarily, the combination is `\<alias name>`.

The `type` command indicates what the shell runs when you type a name: an alias, a function, a command of the shell itself, or a file.

For example if we do:

```bash
type ls
```

it might return the following:

```bash
ls is aliased to `ls -rt'
```

Now that this is known, we can see the results of using the alias or disabling it one time with the `\` by executing the following:

```bash
$ ls file*   # order by time
file3.txt  file2.txt  file1.txt
$ \ls file*  # order by name
file1.txt  file2.txt  file3.txt
```

### Aliases and Useful Functions

A **function** groups one or more commands under a single name. Unlike an alias, it can use the arguments typed after its name: `$1` is the first one. Like an alias, it must be added to the `.bashrc` file to be permanent.

* `grep` alias.

Colorize the result of the `grep` command: `alias grep='grep --color=auto'`

* `mcd` function

It is common to create a folder and then move around in it: `mcd() { mkdir -p "$1" && cd "$1"; }`

* `cls` function

Move to a folder and list its contents: `cls() { cd "$1" && ls; }`

* `backup` function

Create a backup copy of a file: `backup() { cp "$1"{,.bak}; }`. The shell replaces `file{,.bak}` with `file file.bak`, so there is no need to type the name twice.

* `extract` function

Extract any type of archive:

```bash
extract () {
  if [ -f "$1" ] ; then
    case "$1" in
      *.tar.bz2) tar xjf "$1" ;;
      *.tar.gz) tar xzf "$1" ;;
      *.tar.xz) tar xJf "$1" ;;
      *.bz2) bunzip2 "$1" ;;
      *.rar) unrar e "$1" ;;
      *.gz) gunzip "$1" ;;
      *.tar) tar xf "$1" ;;
      *.tbz2) tar xjf "$1" ;;
      *.tgz) tar xzf "$1" ;;
      *.zip) unzip "$1" ;;
      *.Z) uncompress "$1" ;;
      *.7z) 7z x "$1" ;;
      *)
        echo "'$1' cannot be extracted via extract()" ;;
    esac
  else
    echo "'$1' is not a valid file"
  fi
}
```

!!! Note

    The tools for some formats, such as `unrar` and `7z`, are not in the base repositories of Rocky Linux.

* If `alias cmount` returns the following: `alias cmount="mount | column -t"`

Then we can use `cmount` to show all of the system mounts in columns like this: `[root]# cmount`

which would return our mounted filesystem in the following format:

```bash
/dev/simfs  on  /                                          type  simfs        (rw,relatime,usrquota,grpquota)
proc        on  /proc                                      type  proc         (rw,relatime)
sysfs       on  /sys                                       type  sysfs        (rw,relatime)
none        on  /dev                                       type  devtmpfs     (rw,relatime,mode=755)
none        on  /dev/pts                                   type  devpts       (rw,relatime,mode=600,ptmxmode=000)
none        on  /dev/shm                                   type  tmpfs        (rw,relatime)
none        on  /proc/sys/fs/binfmt_misc                   type  binfmt_misc  (rw,relatime)
```

!!! Tip

    On recent distributions, the `findmnt` command displays the mounted file systems in a similar way, without any alias.

## Practical exercise

Do this exercise with your standard user account. Everything happens in your home directory.

1. Go to your home directory, and display its path.
2. With a single command, create the `training/docs` and `training/logs` directories.
3. Go to `training/docs`. Create the `names.txt` file, which contains three names, one per line: `patrick`, `alain`, and `carine`.
4. Sort these names in a new file, `sorted.txt`, and display it.
5. Without leaving `docs`, copy `/etc/passwd` to the `logs` directory, under the name `users.txt`. Use a relative path.
6. Count the lines of `users.txt` that contain `nologin`, with a pipe.
7. Create a file named `my notes.txt`, with the space, and then rename it `notes.txt`.
8. List the contents of `/etc` and `/root`, with all their subdirectories. Some directories are forbidden to you, so there will be errors. Send the result to `etc.txt` and the errors to `errors.txt`, both in the `logs` directory. Display the last line of `errors.txt`.
9. Find all the files whose name ends with `.txt` in `training`.
10. Return to your home directory, and delete `training` and its contents.

Check your work after step 9: `find` must display these six files, in any order.

```text
/home/rockstar/training/docs/names.txt
/home/rockstar/training/docs/sorted.txt
/home/rockstar/training/docs/notes.txt
/home/rockstar/training/logs/users.txt
/home/rockstar/training/logs/etc.txt
/home/rockstar/training/logs/errors.txt
```

### Solution

There are often several ways to do the same thing. Here is one of them:

| Step | Commands                                                                                                   |
| ---- | ---------------------------------------------------------------------------------------------------------- |
| 1    | `cd`, then `pwd`                                                                                           |
| 2    | `mkdir -p training/docs training/logs`                                                                     |
| 3    | `cd training/docs`, `echo patrick > names.txt`, `echo alain >> names.txt`, then `echo carine >> names.txt` |
| 4    | `sort names.txt > sorted.txt`, then `cat sorted.txt`                                                       |
| 5    | `cp /etc/passwd ../logs/users.txt`                                                                         |
| 6    | See below.                                                                                                 |
| 7    | `touch "my notes.txt"`, then `mv "my notes.txt" notes.txt`                                                 |
| 8    | `ls -R /etc /root > ../logs/etc.txt 2> ../logs/errors.txt`, then `tail -n 1 ../logs/errors.txt`            |
| 9    | `find ~/training -name "*.txt"`                                                                            |
| 10   | `cd`, then `rm -r training`                                                                                |

For step 6, with a pipe, and then without it:

```bash
cat ../logs/users.txt | grep nologin | wc -l
grep -c nologin ../logs/users.txt
```

## Check your Knowledge

:heavy_check_mark: What defines a user under Linux? (7 answers)

:heavy_check_mark: What characterizes a long option for a command?

:heavy_check_mark: Which commands allow you to search for help on a command?

* [ ] `google`  
* [ ] `chuck --norris`  
* [ ] `info`  
* [ ] `apropos`  
* [ ] `whatis`  

:heavy_check_mark: Which command allows you to view a user's history?

:heavy_check_mark: Which command allows you to search for text in a file?

* [ ] `find`  
* [ ] `grep`  

:heavy_check_mark: Which command allows you to search for a file?

* [ ] `find`  
* [ ] `grep`  

:heavy_check_mark: Which command redirects the error stream of a command to a new `errors.log` file?

* [ ] `ls -R / 2> errors.log`  
* [ ] `ls -R / 2>> errors.log`  
* [ ] `ls -R / 2> errors.log 2>&1`  

:heavy_check_mark: You have just typed `shutdown +5` on the wrong server. How do you cancel it?

* [ ] `shutdown -c`  
* [ ] `shutdown --oops`  
* [ ] `history -d`, so that nobody ever knows  
* [ ] Update your resume, you have 5 minutes  

:heavy_check_mark: Which commands delete the file named `-hard-hard`? (2 answers)

* [ ] `rm -hard-hard`  
* [ ] `rm -- -hard-hard`  
* [ ] `rm ./-hard-hard`  
* [ ] `rm --please -hard-hard`  

:heavy_check_mark: Which command follows a log file in real time, even after a rotation?

* [ ] `tail -f`  
* [ ] `tail -F`  
* [ ] `cat`, typed again and again, very fast  

:heavy_check_mark: What does the `names.txt` file contain after running `sort names.txt > names.txt`?

* [ ] The sorted names  
* [ ] The names in their original order  
* [ ] Nothing at all, and you now hope that there is a backup  

:heavy_check_mark: The `/tmp/work` directory does not exist. Which command could ruin your day?

* [ ] `cd /tmp/work && rm -rf *`  
* [ ] `cd /tmp/work ; rm -rf *`

:heavy_check_mark: You are in `/home/rockstar/docs`. Which path leads to `/home/rockstar/logs`? (2 answers)

* [ ] `./logs`  
* [ ] `../logs`  
* [ ] `~/logs`  
* [ ] `/logs`  

:heavy_check_mark: Which command deletes the file named `my notes.txt`?

* [ ] `rm my notes.txt`  
* [ ] `rm "my notes.txt"`  
* [ ] `rm my, notes.txt, and nothing else please`  
