---
title: Linux Commands
author: Antoine Le Morvan
contributors: Steven Spencer, Aditya Putta, tianci li, Patrick Starrenburg, Serge Croisé, Krista Burdine, Srinivas Nishant Viswanadha, Ganna Zhyrnova
---
<!-- markdownlint-disable MD025 MD007 -->
# Commands for Linux Users

In this chapter, you will learn Linux commands and how to use them.

****

**Objectives**: In this chapter, future Linux administrators will learn how to:

:heavy_check_mark: **Move** within the system tree.  
:heavy_check_mark: **Create** a text file and **display** its contents.  
:heavy_check_mark: **Use** the most useful Linux commands.

:checkered_flag: **user commands**, **linux**

| Knowledge | Complexity | Reading time |
| --------- | ---------- | ------------ |
| :star:    | :star:     | 105 minutes  |

****

## Generalities

Current Linux systems have graphical tools for administrators. However, you must also know how to use the command line, for several reasons:

* Most system commands are common to all Linux distributions, unlike graphical tools.
* When the system does not start correctly, a backup command interpreter often remains accessible.
* Administrators manage remote servers on the command line, with an SSH terminal.
* To save server resources, administrators do not install the graphical interface, or start it only on demand.
* Administrators automate their work with scripts.

With these commands, an administrator can connect to a Linux terminal, manage its resources and files, and identify the station, the terminal, and the connected users.

### The users

The `/etc/passwd` file defines each user of a Linux system by:

* A **login name**, more commonly called "login", containing no spaces.
* A numeric identifier: **UID** (User Identifier).
* A group identifier: **GID** (Group Identifier).
* A **command interpreter**, that is, a shell, which can differ from one user to another.
* A **home directory**, also called "login directory" or "connection directory".

Other files define:

* A **password**, which is encrypted before being stored (`/etc/shadow`).
* A **command prompt**, or **prompt** login, which is symbolized by a
  
    * `#` for administrators
    * and a `$` for other users (`/etc/bashrc`).

Depending on the security policy of the system, the password must have a minimum length and meet certain complexity requirements.

The **Bourne-Again Shell** (`/bin/bash`) is the most common command interpreter. New users get it by default. Advanced users can choose other shells, such as the Korn Shell (`ksh`) or the C Shell (`csh`).

By convention, the user's home directory is in the `/home` directory. It contains the user's personal data and the configuration files of their applications. At login, the home directory becomes the current directory.

On a workstation, the graphical interface starts on terminal 1. Since Linux is multi-user, several users can connect several times, on different **physical terminals** (TTY) or **virtual terminals** (PTS). Virtual terminals are available within a graphical environment. To switch from one physical terminal to another, press  ++alt+"Fx"++ on the command line, or ++ctrl+alt+"Fx"++ in a graphical environment.

### The shell

Once the user logs in to a console, the shell displays the **command prompt**. For each command, it then repeats the same steps:

* Displays the command prompt.
* Reads the command.
* Analyzes the syntax.
* Substitutes special characters.
* Executes the command.
* Displays the command prompt.
* Etc.

To interrupt a running command, press ++ctrl+c++.

A command generally follows this pattern:

```bash
command [option(s)] [argument(s)]
```

The name of the command is often **lower case**.

A space separates each item.

**Short options** begin with a dash (`-l`), while **long options** begin with two dashes (`--list`).
A double dash (`--`) indicates the end of the option list.

You can group some short options together:

```bash
ls -l -i -a
```

is equivalent to:

```bash
ls -lia
```

An option can have several arguments:

```bash
ls -lia /etc /home /var
```

In books, the term "option" is equivalent to the term "parameter," which is more common in programming. Square brackets, `[` and `]`, enclose an optional option or argument. When you must choose between several options, a vertical bar, called a "pipe," separates them: `[a|e|i]`.

## General commands

### `apropos`, `whatis`, and `man` commands

No administrator knows all the commands and options in detail. Most installed commands have a manual.

#### `apropos` command

The `apropos` command searches for a keyword in these manual pages:

| Options                                     | Description                                                |
| ------------------------------------------- | ---------------------------------------------------------- |
| `-s`, `--sections list` or `--section list` | Limits the search to these manual sections.                |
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

To find the command that changes the password of an account:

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

Once you have found the manual with `apropos` or `whatis`, read it with `man` ("Man is your friend").
The manual has 8 standard sections, which group information by topic. A ninth, non-standard section covers the kernel routines:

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

To read about a section, type `man x intro`, where `x` is the section number.

The command:

```bash
man passwd
```

explains the `passwd` command and its options, whereas:

```bash
man 5 passwd
```

explains the files related to the command.

To move through the manual, press ++arrow-up++ and ++arrow-down++. To exit, press the ++"q"++ key.

!!! Tip

    Two other ways to get help: most commands accept the `--help` option, which displays a summary of their options (e.g., `ls --help`), and the `info` command displays documentation that is often more detailed than the manual (e.g., `info ls`).

### `shutdown` command

The `shutdown` command **powers off** (stops the system and cuts the electrical power) or restarts a Linux server, either immediately or after a delay.

```bash
shutdown [-h] [-r] [-c] [time] [message]
```

Specify the shutdown time in the format `hh:mm` for a precise time, or `+mm` for a delay in minutes. Without a time, the shutdown takes place one minute later.

To force an immediate stop, use the word `now` instead of the time. The command then sends the optional message to the users just before the system stops.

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

The `history` command displays the history of the commands that the user has entered.

The shell stores the commands in the `.bash_history` file, in the user's home directory. It only writes this file at the end of the session: until then, it keeps the commands of the session in memory.

Example:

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

To run a command of the history again, use these keys at the command prompt:

| Keys                | Function                                                                         |
| ------------------- | -------------------------------------------------------------------------------- |
| ++exclam+exclam++   | Runs the last command again.                                                     |
| ++exclam+n++        | Runs the command with this number in the list.                                   |
| ++exclam+"string"++ | Runs the most recent command beginning with the string.                          |
| ++arrow-up++        | Goes back through the history, from the most recent command.                     |
| ++arrow-down++      | Goes forward through the history.                                                |
| ++ctrl+r++          | Searches the history for the text you type. Press it again for an older command. |

!!! Warning

    With `!!`, `!n`, and `!string`, the command runs immediately, without confirmation. With the arrows and ++ctrl+r++, the command is only displayed: you can check it or change it before pressing ++enter++.

### Auto-complete

Auto-completion saves time and avoids typing errors: the shell completes commands, paths, and file names for you.

* If there is a single solution, press the ++tab++ key to complete the entry.
* If there are several solutions, press ++tab++ a second time to see them.

If nothing appears after you press ++tab++ twice, there is no solution.

## Display and Identification

### `clear` command

The `clear` command clears the terminal screen, and places the command prompt on the first line.

It also deletes the history of the virtual terminal: you can no longer go back to the previous display with the scrollbar. To keep this history, use the `-x` option:

```bash
clear -x
```

!!! Note

    On older distributions (CentOS 6 and earlier), the `clear` command did not delete the history of the virtual terminal.

!!! Tip

    ++control+l++ clears the screen but keeps the history of the virtual terminal, like `clear -x`.

### `echo` command

The `echo` command displays a string of characters.

Administration scripts often use it to inform the user during execution.

By default, `echo` adds a line break at the end of the string. The `-n` option removes it.

```bash
$ echo -n "123";echo "456"
123456

$ echo "123";echo "456"
123
456
```

The `;` character runs several commands one after the other (see [Special Points](#special-points)).

The `-e` option interprets special sequences, which start with a `\` character. The most common ones are:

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

    The POSIX standard does not define the `-n` and `-e` options, and some shells process them differently. In a script intended for several systems, the `printf` command is more reliable:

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

    The format of a date depends on the language defined in the `$LANG` environment variable.
    More precisely, it depends on the locale used for dates: `$LC_TIME` if it is defined, `$LANG` otherwise. The locale must be installed on the system (`locale -a` displays the list), or the default `C` format is used.

The `date` command accepts the following formats:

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

The `date` command also changes the system date and time, with the `-s` option.

```bash
[root]# date -s "2021-05-24 10:19"
```

After the `-s` option, use this format:

```bash
date -s "yyyy-MM-dd hh:mm[:ss]"
```

!!! Note

    On distributions that use `systemd`, the `timedatectl` command displays and changes the date, the time, and also the time zone (e.g., `timedatectl set-timezone Europe/Paris`). It is one of the `systemd` tools (see [About systemd](16-about-sytemd.md#command-related-to-other-components)).

### `id`, `who`, and `whoami` commands

The `id` command displays information about a user and their groups. Without a user name, it displays the information of the current user.

```bash
$ id rockstar
uid=1000(rockstar) gid=1000(rockstar) groups=1000(rockstar),10(wheel)
```

The `-g`, `-G`, and `-u` options display the GID of the primary group, the GIDs of all the user's groups, and the user's UID, respectively. The `-n` option, added to one of them, displays names instead of numeric identifiers:

```bash
$ id -un
rockstar
```

The `whoami` command displays the login of the current user, like `id -un`.

The `who` command displays the names of the logged-in users:

```bash
$ who
rockstar tty1   2021-05-24 10:30
root     pts/0  2021-05-24 10:31
```

Since Linux is multi-user, several sessions can be open on the same station, either physically or over the network. You may want to know which users are logged in, if only to send them messages.

* tty: represents a terminal.
* pts/: represents a virtual console, in a graphical environment or through an SSH connection, followed by the number of the virtual console (0, 1, 2, etc.).

The `-r` option also displays the runlevel (see the [System Startup](10-boot.md) chapter).

!!! Note

    On distributions that use `systemd`, "targets" replace the runlevels. The `who -r` command still displays the equivalent runlevel for compatibility: for example, `run-level 5` for `graphical.target`.

## File Tree

In Linux, the file tree is an inverted tree, called a **single hierarchical tree**, whose root is the `/` directory.

The **current directory** is the directory where the user is located.

The **home directory** is the working directory of a user. By default, the home directories are in the `/home` directory.

When the user logs in, the current directory is the home directory.

An **absolute path** gives the location of a file from the root, through the entire tree:

* `/home/groupA/alice/file`

A **relative path** gives the location of the same file from the current directory:

* `../alice/file`

In the above example, the "`..`" refers to the parent directory of the current directory.

A directory, even an empty one, always contains at least **two references**:

* `.`: reference to itself.
* `..`: reference to the parent directory of the current directory.

A relative path can thus start with `./` or `../`. For a subdirectory or file in the current directory, you can omit the `./`. You only need it to run an executable file.

The `~` character (_tilde_) is a shortcut to your home directory. For the user `rockstar`, `~/file` is the same as `/home/rockstar/file`, whatever the current directory is. Followed by a login, it refers to the home directory of this user: `~alice` is the home directory of `alice`.

Errors in paths can cause many problems: creating folders or files in the wrong places, unintentional deletions, etc. We therefore strongly recommend auto-completion when you enter paths.

![our example tree](images/commands-pathabsolute.png)

In the above example, we want to give the location of the `myfile` file from Bob's directory.

* By an **absolute path**, the current directory does not matter. We start at the root, and work our way down to the `home`, `groupA`, and `alice` directories, and finally to the `myfile` file: `/home/groupA/alice/myfile`.
* By a **relative path**, we start from the current directory, `bob`. We go up one level with `..` (into the `groupA` directory), then down into the `alice` directory, and finally to the `myfile` file: `../alice/myfile`.

### `pwd` command

The `pwd` (Print Working Directory) command displays the absolute path of the current directory.

```bash
$ pwd
/home/rockstar
```

To use a relative path, or to move to another directory with the `cd` command, you must know where you are in the file tree.

Depending on the shell and its configuration file, the command prompt displays the absolute or relative path of the current directory.

### `cd` command

The `cd` (Change Directory) command changes the current directory. In other words, it moves you through the tree.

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

As the last example shows, the `cd` command without any argument returns to the home directory. `cd ~` does the same thing.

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

| Option | Information                                                                               |
| ------ | ----------------------------------------------------------------------------------------- |
| `-a`   | Displays all files, even hidden ones. Hidden files in Linux are those beginning with `.`. |
| `-i`   | Displays inode numbers.                                                                   |
| `-l`   | Uses the long format: each line displays detailed information on a file or directory.     |

The `ls` command has many other options (see `man`):

| Option | Information                                                                                                                                                           |
| ------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `-d`   | Displays information about a directory instead of listing its contents.                                                                                               |
| `-g`   | Same as `-l`, but does not display the owner.                                                                                                                         |
| `-h`   | Displays file sizes in the most appropriate format (byte, kilobyte, megabyte, gigabyte, etc.). `h` stands for _human readable_. Use it with the `-l` or `-s` option.  |
| `-s`   | Displays the allocated size of each file, in blocks (see the note below).                                                                                             |
| `-A`   | Displays all files in the directory except `.` and `..`.                                                                                                              |
| `-R`   | Displays the contents of subdirectories recursively.                                                                                                                  |
| `-F`   | Displays the type of files. Prints a `/` for a directory, `*` for executables, `@` for a symbolic link, a vertical bar for a named pipe, and nothing for a text file. |
| `-X`   | Sorts files according to their extensions.                                                                                                                            |
| `-t`   | Sorts files by last modification date, newest first.                                                                                                                  |
| `-S`   | Sorts files by size, largest first.                                                                                                                                   |
| `-r`   | Reverses the order of the sort.                                                                                                                                       |
| `-Z`   | Displays the SELinux context of the files (see the [SELinux documentation](../../guides/security/learning_selinux.md)).                                               |

!!! Note

    By default, the `ls` command uses blocks of 1024 bytes. Do not confuse them with the blocks of the file system, the smallest unit of storage, which usually have a size of 4096 bytes. Windows calls this unit a "cluster."

* Columns displayed by the `ls -lia` command:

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

    For a directory, the size is the space occupied by the names of the files, not by the files themselves. To calculate the total size of a directory, use `du -sh rockstar/`.

    The fixed value of 4096 bytes for a directory comes from the ext4 file system, used by default on older distributions. With XFS, the default file system of Rocky Linux, this size varies with the contents of the directory, and can be only a few bytes.

    The [File System](07-file-systems.md) chapter covers inodes, file types, rights, and hard links in more detail.

!!! Note

    Common distributions often define **aliases** (see [`alias` and `unalias` commands](#alias-and-unalias-commands)), such as `ll`:

    ```
    alias ll='ls -l --color=auto'
    ```

Here are some advanced examples:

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

* List `/var` files larger than 1 megabyte but less than 1 gigabyte. The example here uses advanced `grep` commands with regular expressions. If you are a beginner, do not worry: this chapter explains the [`grep` command](#grep-command) and the [`|` character](#pipes) later, and a [special tutorial](../sed_awk_grep/1_regular_expressions_vs_wildcards.md) introduces regular expressions.

```bash
$ ls -lhR /var/ | grep ^\- | grep -E " [0-9.]+M "
...
-rw-r--r--. 1 apache apache 1.2M May 10 13:02 XB RiyazBdIt.ttf
-rw-r--r--. 1 apache apache 1.2M May 10 13:02 XB RiyazBd.ttf
-rw-r--r--. 1 apache apache 1.1M May 10 13:02 XB RiyazIt.ttf
...
```

Of course, the `find` command is a much better choice.

```bash
find /var -size +1M -a -size -1024M  -a -type f  -exec ls -lh {} \;
```

* Show the rights on a folder:

To find out the rights on a folder, `/etc` in our example, the following command is **not** appropriate:

```bash
$ ls -l /etc
total 1332
-rw-r--r--.  1 root root     44 Nov 18 17:04 adjtime
-rw-r--r--.  1 root root   1512 Jan 12  2010 aliases
-rw-r--r--.  1 root root  12288 Nov 17 17:41 aliases.db
drwxr-xr-x.  2 root root   4096 Nov 17 17:48 alternatives
...
```

By default, this command displays the contents of the folder. For the folder itself, use the `-d` option.

```bash
$ ls -ld /etc
drwxr-xr-x. 69 root root 4096 Nov 18 17:05 /etc
```

* Sort by file size, largest first:

```bash
ls -lhS
```

* Change the date and time format with `-l`:

```bash
$ ls -l --time-style="+%Y-%m-%d %m-%d %H:%M" /
total 12378
dr-xr-xr-x. 2 root root 4096 2014-11-23 11-23 03:13 bin
dr-xr-xr-x. 5 root root 1024 2014-11-23 11-23 05:29 boot
```

* Add the _trailing slash_ to the end of folders:

By default, the `ls` command does not display a slash at the end of the folders. In some cases, such as scripts, you may need it:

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

Otherwise, use the `-p` option.

| Option    | Information                                                          |
| --------- | -------------------------------------------------------------------- |
| `-p`      | Creates the parent directories if they do not exist.                 |
| `-m mode` | Sets the rights of the new directory (e.g., `mkdir -m 700 private`). |
| `-v`      | Displays a message for each directory created.                       |

!!! Info

    The [File System](07-file-systems.md#file-attributes) chapter covers rights, such as `700`.

!!! Danger

    Do not use the name of a Linux command as a directory or file name.

### `touch` command

The `touch` command changes the timestamp of a file, or creates an empty file if the file does not exist.

```bash
touch [-t date] [-d date] [-c] file
```

Example:

```bash
touch /home/rockstar/myfile
```

| Option    | Information                                                                                         |
| --------- | --------------------------------------------------------------------------------------------------- |
| `-t date` | Sets the last modification and last access dates of the file to the specified date.                 |
| `-d date` | Same as `-t`, with a date in a readable format (e.g., `-d "yesterday"` or `-d "2021-03-04 05:06"`). |
| `-c`      | Does not create the file if it does not exist.                                                      |

Date format for the `-t` option: `[[CC]YY]MMDDhhmm[.ss]` (century, year, month, day, hour, minute, second)

!!! Tip

    The `touch` command mainly creates empty files, but it can also help with incremental or differential backups: after a `touch`, the next backup saves the file, even if its contents have not changed.

### `rmdir` command

The `rmdir` command deletes an empty directory.

```bash
rmdir [-p] directory [directory] [...]
```

Example:

```bash
rmdir /home/rockstar/work
```

| Option | Information                                                               |
| ------ | ------------------------------------------------------------------------- |
| `-p`   | Removes the directory, and then its parent directories if they are empty. |

!!! Tip

    To delete both a non-empty directory and its contents, use the `rm` command.

### `rm` command

The `rm` command deletes a file or directory.

```bash
rm [-f] [-i] [-r] [-v] file [file] [...]
```

!!! Danger

    Any deletion of a file or directory is final.

| Options | Information                                     |
| ------- | ----------------------------------------------- |
| `-f`    | Does not ask for confirmation.                  |
| `-i`    | Asks for confirmation before each deletion.     |
| `-r`    | Deletes a directory and all its subdirectories. |
| `-v`    | Displays the name of each deleted file.         |

!!! Note

    The `rm` command itself does not ask for confirmation when deleting files. However, with a Red Hat/Rocky distribution, `rm` does ask the `root` user for confirmation of deletion because, for this user, the `rm` command is an `alias` of the `rm -i` command. The same is true for the `cp` and `mv` commands. Do not be surprised if another distribution, such as Debian, does not ask for confirmation.

To delete a folder with the `rm` command, whether it is empty or not, add the `-r` option.

A double dash, `--`, tells the command that the options end here.

In the example (see [Output redirection](#output-redirection) for the `>` character):

```bash
$ >-hard-hard # To create an empty file called -hard-hard
$ ls
-hard-hard
$ rm -f -- -hard-hard
```

The `-hard-hard` file name starts with a `-`. Without the `--`, the `rm` command interprets `-hard-hard` as a list of options, and refuses the first one, `-h`, which does not exist.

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

| Options | Information                                                                                              |
| ------- | -------------------------------------------------------------------------------------------------------- |
| `-f`    | Does not ask for confirmation before overwriting the destination file.                                   |
| `-i`    | Asks for confirmation before overwriting the destination file (default for `root`).                      |
| `-n`    | Never overwrites an existing destination file.                                                           |
| `-u`    | Moves the file only if it is newer than the destination file, or if the destination file does not exist. |
| `-v`    | Displays the name of each moved file.                                                                    |

A few concrete cases show the difficulties that can arise:

```bash
mv /home/rockstar/file1 /home/rockstar/file2
```

Renames `file1` to `file2`. If `file2` already exists, `file1` replaces it.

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
| `-i`    | Asks for confirmation before overwriting (default for `root`).                                              |
| `-p`    | Keeps the owner, permissions, and timestamp of the copied file.                                             |
| `-r`    | Copies a directory with its files and subdirectories.                                                       |
| `-s`    | Creates a symbolic link rather than copying.                                                                |
| `-u`    | Copies the file only if it is newer than the destination file, or if the destination file does not exist.   |
| `-v`    | Displays the name of each copied file.                                                                      |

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

The ++enter++ key moves line by line, and the ++space++ key moves page by page. `/text` searches for a string in the file. Press the ++"q"++ key to quit.

### `less` command

The `less` command displays the contents of one or more files. It is interactive, and has its own commands.

```bash
less file1 [files]
```

These commands are:

| Command                                                    | Action                                                                                |
| ---------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| ++"h"++ or ++h++                                           | Displays the help.                                                                    |
| ++arrow-up++ ++arrow-down++ ++arrow-right++ ++arrow-left++ | Moves one line up or down, or to the right or left.                                   |
| ++enter++                                                  | Moves one line down.                                                                  |
| ++space++                                                  | Moves one page down.                                                                  |
| ++page-up++ and ++page-down++                              | Moves one page up or down.                                                            |
| ++"g"++ and ++g++                                          | Moves to the first or last page.                                                      |
| `/text`                                                    | Searches for text.                                                                    |
| ++"n"++ and ++n++                                          | Moves to the next or previous search result.                                          |
| ++f++                                                      | Follows the changes to the file in real time, like `tail -f` (++control+c++ to stop). |
| ++"q"++ or ++q++                                           | Quits the `less` command.                                                             |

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

The `tac` command does the opposite of the `cat` command: it displays the contents of a file starting from the last line, which is useful to read logs.

Example, to display the last line of a log file first:

```bash
[root]# tac /var/log/messages | less
```

!!! Note

    On distributions that use `systemd`, you can also read the logs with the `journalctl` command. The [System Startup](10-boot.md#journalctl-command) chapter covers it.

### `head` command

The `head` command displays the beginning of a file.

```bash
head [-n x] file
```

| Option  | Description                                             |
| ------- | ------------------------------------------------------- |
| `-n x`  | Displays the first `x` lines of the file.               |
| `-n -x` | Displays all the lines of the file except the last `x`. |

Without the `-n` option, the `head` command displays the first 10 lines of the file.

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

With the `-f` option, `tail` displays the new lines of the file until you press ++control+c++. Administrators often use this option to follow log files in real time.

!!! Tip

    The system regularly archives the log files and replaces them with new empty files (rotation). After a rotation, `tail -f` stays on the old file and displays nothing more, whereas `tail -F` moves on to the new one.

Without the `-n` option, the `tail` command displays the last 10 lines of the file.

### `sort` command

The `sort` command sorts the lines of a file.

It sorts the result of a command or the contents of a file numerically, alphabetically, by size (KB, MB, GB), or in reverse order.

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

| Option         | Description                                                                   |
| -------------- | ----------------------------------------------------------------------------- |
| `-k columns`   | Specifies the columns to sort by (e.g., `-k 3,4`: from column 3 to column 4). |
| `-n`           | Requests a numeric sort.                                                      |
| `-h`           | Sorts by size (e.g., 69K, 18M, 4G).                                           |
| `-V`           | Sorts by version number, also useful for IP addresses.                        |
| `-R`           | Shuffles the lines.                                                           |
| `-o file`      | Saves the sort to the specified file.                                         |
| `-t delimiter` | Specifies the column delimiter.                                               |
| `-r`           | Reverses the order of the result. With `-n`, sorts from largest to smallest.  |
| `-u`           | Removes the duplicates after sorting, like `uniq`.                            |

The `sort` command only displays the result: it does not modify the file. To save the result, use the `-o` option or an output redirection, `>`.

!!! Warning

    Never redirect the result to the file being sorted: `sort file > file` empties the file, because the shell clears it before `sort` reads it. Use `sort -o file file` instead.

!!! Note

    With `-k 3`, the sort uses everything from column 3 to the end of the line. To sort by column 3 only, use `-k 3,3`.

    The alphabetical order depends on the locale: with `en_US`, `apple` comes before `Blue`, whereas with the `C` locale, uppercase letters come first.

By default, `sort` compares numbers character by character: "110" comes before "20," which comes before "3." To sort them by value, use the `-n` option.

The `sort` command reverses the order of the results, with the `-r` option:

```bash
$ sort -k 3 -t ":" -n -r /etc/passwd
nobody:x:65534:65534:Kernel Overflow User:/:/sbin/nologin
systemd-coredump:x:999:997:systemd Core Dumper:/:/sbin/nologin
polkitd:x:998:996:User for polkitd:/:/sbin/nologin
```

In this example, the `sort` command sorts the contents of the `/etc/passwd` file from the largest UID (user identifier) to the smallest.

Some advanced examples of using the `sort` command:

* Shuffle values

With the `-R` option, the `sort` command shuffles values:

```bash
sort -R /etc/passwd
```

* Sort IP addresses

System administrators often process IP addresses from the logs of their services, such as SMTP, VSFTP, or Apache. They typically extract these addresses with the `cut` command.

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

* Sort a file and remove the duplicates

With the `-u` option, the `sort` command removes the duplicates.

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

* Sort by size

With the `-h` option, the `sort` command recognizes file sizes, such as those displayed by `ls -lh`.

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

The `wc` command counts the number of lines, words, and bytes in a file.

```bash
wc [-c] [-l] [-m] [-w] file [files]
```

| Option | Description                      |
| ------ | -------------------------------- |
| `-c`   | Counts the number of bytes.      |
| `-m`   | Counts the number of characters. |
| `-l`   | Counts the number of lines.      |
| `-w`   | Counts the number of words.      |

## Search

### `find` command

The `find` command searches for the location of files or directories.

```bash
find directory [-maxdepth levels] [-name name] [-type type] [-user login] [-mtime days]
```

The `find` command has many options: see its manual.

If you do not specify a directory, the `find` command searches from the current directory.

| Option              | Description                                                                                                                  |
| ------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `-name name`        | Searches for files by their name.                                                                                            |
| `-iname name`       | Same as `-name`, but ignores the case.                                                                                       |
| `-type type`        | Searches for files by their type (`f`: file, `d`: directory, `l`: symbolic link).                                            |
| `-user login`       | Searches for files by their owner.                                                                                           |
| `-maxdepth levels`  | Limits the search to this number of directory levels (to be placed before the other options).                                |
| `-perm permissions` | Searches for files by their permissions.                                                                                     |
| `-size size`        | Searches for files by size (e.g., `+1M`: more than 1 MB).                                                                    |
| `-mtime days`       | Searches for files by the age, in days, of their last modification (`-7`: less than 7 days ago, `+7`: more than 7 days ago). |

### `-exec` option of the `find` command

The `-exec` option of the `find` command runs a command on each result:

```bash
find /tmp -name "*.txt" -exec rm -f {} \;
```

The previous command searches for all files in the `/tmp` directory named `*.txt` and deletes them.

!!! Tip "Understand the `-exec` option"

    In the example above, the `find` command builds the command to run.

    If it finds three files, named `log1.txt`, `log2.txt`, and `log3.txt`, it takes the string `rm -f {} \;` and replaces the braces with a result of the search, as many times as there are results.

    This gives:

    ```
    rm -f /tmp/log1.txt ; rm -f /tmp/log2.txt ; rm -f /tmp/log3.txt ;
    ```

    The `;` character is a special shell character. Protect it with a `\`, so that the shell does not interpret it before it reaches the `find` command.

!!! Tip

    With `{} +` instead of `{} \;`, the `find` command groups the results into a single command, which is faster: `rm -f /tmp/log1.txt /tmp/log2.txt /tmp/log3.txt`.

!!! Tip

    `$ find /tmp -name "*.txt" -delete` does almost the same thing: it also deletes the empty directories named `*.txt`. Add `-type f` to delete only files.

!!! Danger

    Always place the `-delete` option at the end: `find /tmp -delete -name "*.txt"` deletes the whole content of the directory, whatever the names!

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

The `grep` command displays the complete line that contains the string.

* The `^` special character searches for a string at the beginning of a line.
* The `$` special character searches for a string at the end of a line.

    ```bash
    $ grep -w "^root" /etc/passwd
    root:x:0:0:root:/root:/bin/bash
    ```

!!! Note

    This command is powerful, and we recommend that you read its manual. It has many derivatives.

    Two of them, `egrep` and `fgrep`, are now obsolete: recent distributions display a warning. Use `grep -E` and `grep -F` instead.

To search for a string in a file tree, use the `-R` option.

```bash
grep -R "Virtual" /etc/httpd
```

### Meta-characters (wildcards)

Meta-characters, also known as wildcards, replace one or more characters (or even no character) during a search. You can combine them.

The `*` character replaces any string of characters, even an empty one.

```bash
$ find /home -name "test*"
/home/rockstar/test
/home/rockstar/test1
/home/rockstar/test11
/home/rockstar/tests
/home/rockstar/test362
```

For more complex searches, replace the unknown parts of a word with these special characters.

The `?` character replaces a single character, whatever it is.

```bash
$ find /home -name "test?"
/home/rockstar/test1
/home/rockstar/tests
```

The square brackets, `[` and `]`, specify the values that a single character can take.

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

UNIX and Linux systems have three standard streams. Programs use them, through the `stdio.h` library, to receive and send information.

Each stream has a number, called a channel or a file descriptor.

By default:

* the keyboard is the input device for channel 0, called **stdin** ;
* the screen is the output device for channels 1 and 2, called **stdout** and **stderr**.

![standards channels](images/input-output.png)

**stderr** receives the errors of a command. Everything else goes to **stdout**.

These streams point to device files. Since everything is a file in UNIX/Linux, you can easily redirect them to other files. This principle is the strength of the shell.

### Input redirection

The `<` character redirects the input stream: the command reads a file instead of the keyboard:

```bash
ftp -in serverftp < ftp-commands.txt
```

!!! Warning

    The `ftp` command is used here as an example of an interactive command. The FTP protocol is not encrypted: passwords and files are sent in clear text. Use `sftp` instead.

!!! Note

    Input redirection only works with commands that expect keyboard input.

The `<<` characters simulate user input. The command reads the input stream until it finds the keyword given after these characters.

Scripts use this feature to run interactive commands:

```bash
$ ftp -in serverftp << END
user alice password
put file
bye
END
```

You can replace the `END` keyword with any word.

```bash
$ ftp -in serverftp << STOP
user alice password
put file
bye
STOP
```

The shell exits the `ftp` command when it receives a line containing only the keyword.

!!! Warning

    The ending keyword, `END` or `STOP` here, must be the only word on the line, and must be at the beginning of the line.

Input redirection is uncommon, because most commands accept a file name as an argument.

For example, with the `wc` command:

```bash
$ wc -l .bash_profile
27 .bash_profile # the number of lines is followed by the file name
$ wc -l < .bash_profile
27 # returns only the number of lines
```

### Output redirection

The `>` and `>>` characters redirect the standard output to a file.

The simple `>` redirection overwrites the contents of the output file:

```bash
date +%F > date_file
```

The double `>>` redirection adds the result of the command to the end of the file:

```bash
date +%F >> date_file
```

In both cases, the shell creates the file if it does not exist.

You can also redirect the standard error output to a file. This time, you must specify the channel number (you can omit it for channels 0 and 1):

```bash
ls -R / 2> errors_file

ls -R / 2>> errors_file
```

### Examples of redirection

Redirect the two outputs to two files:

```bash
ls -R / >> ok_file 2>> nok_file
```

Redirect the two outputs to a single file:

```bash
ls -R / >> log_file 2>&1
```

!!! Note

    The order is important: place `2>&1` after the redirection to the file. With `ls -R / 2>&1 >> log_file`, the errors still appear on the screen.

    With `bash`, `&>` and `&>>` are shortcuts to redirect both outputs: `ls -R / &>> log_file`.

Redirect _stderr_ to a "bottomless pit" (`/dev/null`):

```bash
ls -R / 2>> /dev/null
```

When you redirect both output streams, the screen displays nothing. To save the output and keep the display, use the [`tee` command](#tee-command).

### Pipes

A **pipe** links the standard output of a first command to the standard input of a second one.

This communication is unidirectional, and uses the `|` symbol. On a US keyboard, press ++shift+backslash++ to type it.

![pipe](images/pipe.png)

The command on the right of the pipe receives, on its standard input, everything that the command on the left sends to its standard output.

!!! Note

    Error messages do not go through the pipe. To send them too, add `2>&1` before the pipe: `ls -R / 2>&1 | less`.

The commands that you will use most after a pipe are filters.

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

The `tee` command saves the standard output of a command to a file, and still displays it on the screen.

Place it after a `|` pipe, so that it receives the output of the first command:

```bash
ls -lia / | tee file.txt

cat file.txt
```

The `-a` option adds to the file instead of overwriting it.

### The character `;`

The `;` character separates several commands on the same line.

Once you press ++enter++, the shell runs them one after the other, in this order.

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

An **alias** gives a short name to a command and its options.

For example:

```bash
ll
```

replaces the command:

```bash
ls -l
```

The `alias` command lists the aliases of the current session. Linux distributions define some by default. Here are the aliases of a Rocky Linux server:

```bash
$ alias
alias l.='ls -d .* --color=auto'
alias ll='ls -l --color=auto'
alias ls='ls --color=auto'
alias vi='vim'
alias which='alias | /usr/bin/which --tty-only --read-alias --show-dot --show-tilde'
```

An alias disappears at the end of the session.

To keep it, add it to:

* the `.bashrc` file in your home directory (`~/.bashrc`);
* the `/etc/bashrc` file, for all users, or preferably a file such as `/etc/profile.d/custom.sh`, which system updates do not change.

!!! Warning

    Be careful with aliases: some can be dangerous! For example, an alias set up without the administrator's knowledge:

    ```bash
    alias cd='rm -Rf'
    ```

The `unalias` command deletes aliases.

To delete a single alias:

```bash
unalias ll
```

To delete all aliases:

```bash
unalias -a
```

To ignore an alias once, type a `\` before its name: `\<alias name>`.

The `type` command indicates what the shell runs when you type a name: an alias, a function, a command of the shell itself, or a file.

For example:

```bash
type ls
```

can display:

```bash
ls is aliased to `ls -rt'
```

To compare the results with and without the alias, run:

```bash
$ ls file*   # order by time
file3.txt  file2.txt  file1.txt
$ \ls file*  # order by name
file1.txt  file2.txt  file3.txt
```

### Aliases and Useful Functions

A **function** groups one or more commands under a single name. Unlike an alias, it can use the arguments typed after its name: `$1` is the first one. Like an alias, it disappears at the end of the session, unless you add it to the `.bashrc` file.

* `grep` alias.

Color the result of the `grep` command: `alias grep='grep --color=auto'`

* `mcd` function

Create a folder, and then move into it: `mcd() { mkdir -p "$1" && cd "$1"; }`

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

* `cmount` alias

Display the mounted file systems in columns: `alias cmount="mount | column -t"`

The result of `cmount` looks like this:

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

You can often do the same thing in several ways. Here is one of them:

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

:heavy_check_mark: Which commands search for help on a command?

* [ ] `google`  
* [ ] `chuck --norris`  
* [ ] `info`  
* [ ] `apropos`  
* [ ] `whatis`  

:heavy_check_mark: Which command displays a user's history?

:heavy_check_mark: Which command searches for text in a file?

* [ ] `find`  
* [ ] `grep`  

:heavy_check_mark: Which command searches for a file?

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
