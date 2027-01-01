---
title: User Management
author: Antoine Le Morvan
contributors: Steven Spencer, tianci li, Serge Croisé, Ganna Zhyrnova, Patrick Starrenburg, Ezequiel Bruni, Stephen Simpson
---
<!-- markdownlint-disable MD025 -->
# User Management

In this chapter you will learn how to manage users.

****

**Objectives**: In this chapter, future Linux administrators will learn how to:

:heavy_check_mark: create, modify, and delete a **group**, and check the result in `/etc/group`;  
:heavy_check_mark: create, modify, and delete a **user**, with the right options;  
:heavy_check_mark: add a user to a **group**, and remove them from it;  
:heavy_check_mark: read each field of the `/etc/passwd`, `/etc/shadow`, `/etc/group`, and `/etc/gshadow` files;  
:heavy_check_mark: change the *owner* and the *group owner* of a file;  
:heavy_check_mark: lock an account, define how long its password is valid, and handle the departure of a user;  
:heavy_check_mark: define the default settings of the new users.  

:checkered_flag: **users**, **groups**, **security**  

| Knowledge     | Complexity    | Reading time |
| ------------- | ------------- | ------------ |
| :star: :star: | :star: :star: | 55 minutes   |

****

## General

Each user must have a group called the user's **primary group**.

Several users can be part of the same group.

Groups other than the primary group are called the user's **supplementary groups**.

!!! Note

    Each user has a primary group and can be invited into one or more supplementary groups.

Groups and users are managed by their unique numerical identifiers `GID` and `UID`.

* `UID`: *User IDentifier*. Unique user ID.
* `GID`: *Group IDentifier*. Unique group identifier.

The kernel only knows these numbers, not the names. The superuser is the user whose `UID` is 0, whatever their name is: by convention, it is `root`.

The files related to users/groups are:

* `/etc/passwd`
* `/etc/shadow`
* `/etc/group`
* `/etc/gshadow`
* `/etc/skel/`
* `/etc/default/useradd`
* `/etc/login.defs`

!!! Danger

    You should always use the administration commands instead of manually editing the files.

!!! Note

    Most of the commands in this chapter require administrator rights, so they are preceded by `sudo`. The [previous chapter](06-administrator.md) explains `sudo`, and how to change identity with `su`.

!!! Note

    The names in the examples (`alain`, `patrick`, `carine`, `philippe`...) are fictitious. To try a command, first create the account, for example with `sudo useradd alain`. The `UID` and `GID` that you get may differ from those displayed here.

## Group management

### `/etc/group` file

This file contains the group information (separated by `:`).

```bash
$ tail -1 /etc/group
GroupP:x:1016:patrick
  (1)  (2)(3)    (4)
```

* 1: Name of the group.
* 2: The group password is identified by `x`. The group password is stored in `/etc/gshadow`.
* 3: GID.
* 4: Supplementary users in the group (excluding the unique primary user).

!!! Note

    Each line in the `/etc/group` file corresponds to a group. The primary user info is stored in `/etc/passwd`.

### `/etc/gshadow` file

This file contains the security information about the groups (separated by `:`).

```bash
$ sudo grep GroupA /etc/gshadow
GroupA:$6$2,9,v...SBn160:alain:rockstar
   (1)      (2)            (3)      (4)
```

* 1: Name of the group.
* 2: Encrypted password.
* 3: Name of the group administrator.
* 4: Supplementary users in the group (excluding the unique primary user).

!!! Warning

    The name of the group in `/etc/group` and `/etc/gshadow` must correspond one by one. That is, each line in the `/etc/group` file must have a corresponding line in the `/etc/gshadow` file.

An `!` in the password indicates it is locked.
Thus, no user can use the password to access the group (since group members do not need it).

### `groupadd` command

The `groupadd` command adds a group to the system.

```bash
groupadd [-f] [-g GID] group
```

Example:

```bash
sudo groupadd -g 1011 GroupA
sudo groupadd -g 1012 GroupB
sudo groupadd -g 1015 GroupP
```

| Option   | Description                                                                                                                        |
| -------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `-g GID` | Defines the `GID` of the group to create.                                                                                          |
| `-f`     | Does not fail if the group already exists. With `-g`, chooses another `GID` if this one is taken.                                  |
| `-r`     | Creates a system group with a `GID` between `SYS_GID_MIN` and `SYS_GID_MAX`. These two variables are defined in `/etc/login.defs`. |

Group naming rules:

* No accents or special characters;
* Different from the name of an existing group.

!!! Note

    Debian recommends its own commands, `addgroup` and `delgroup`. `groupadd` also works there, and remains the right choice for a script intended for all distributions.

### `groupmod` command

The `groupmod` command allows you to modify an existing group on the system.

```bash
groupmod [-g GID] [-n name] group
```

Example:

```bash
sudo groupmod -g 1016 GroupP
sudo groupmod -n GroupC GroupB
```

| Option    | Description                       |
| --------- | --------------------------------- |
| `-g GID`  | New `GID` of the group to modify. |
| `-n name` | New name.                         |

It is possible to change the name of a group, its `GID`, or both simultaneously.

After a change of `GID`, the files that belonged to the group keep the old number. They must be reassigned to the new `GID`, with the [`chgrp` command](#chgrp-command):

```bash
sudo find / -gid 1015 -exec chgrp 1016 {} \;
```

### `groupdel` command

The `groupdel` command deletes an existing group on the system.

```bash
groupdel group
```

Example:

```bash
sudo groupdel OldGroup
```

!!! Tip

    When you delete a group, there are two cases:

    * If the group is the primary group of a user, `groupdel` refuses to delete it.
    * If the group is only a supplementary group, `groupdel` deletes it without asking for confirmation.

    Examples:

    ```bash
    $ sudo useradd test
    $ id test
    uid=1000(test) gid=1000(test) groups=1000(test)
    $ sudo groupdel test
    groupdel: cannot remove the primary group of user 'test'

    $ sudo usermod -g users -G test test
    $ id test
    uid=1000(test) gid=100(users) groups=100(users),1000(test)
    $ sudo groupdel test
    ```

!!! Tip

    Each group has a unique `GID`. Multiple users can use a group as a supplementary group. By convention, the GID of the super administrator is 0. The GIDs up to 999 are reserved for services and processes: these are the system groups. The GID for users is usually greater than or equal to 1000. These ranges are defined in the [`/etc/login.defs` file](#etclogindefs-file), described at the end of this chapter.

!!! Tip

    Since a user is necessarily part of a group, it is best to create the groups before adding the users. Therefore, a group may not have any members.

## User management

### Types of users

There are three types of users:

* **root** (`UID` 0): the system administrator;
* **system users** (`UID` from 1 to 999): used by the services, to limit their access rights;
* **regular users** (`UID` from 1000): the accounts used to log in to the system.

### `/etc/passwd` file

This file contains user information (separated by `:`).

```bash
$ head -1 /etc/passwd
root:x:0:0:root:/root:/bin/bash
(1)(2)(3)(4)(5)  (6)    (7)
```

* 1: Login name;
* 2: Password. `x` means that the encrypted password, if there is one, is in the second field of `/etc/shadow`;
* 3: UID;
* 4: GID of the primary group;
* 5: Comments;
* 6: Home directory;
* 7: Shell (`/bin/bash`, `/sbin/nologin`, ...).

### `/etc/shadow` file

This file contains the users' security information (separated by `:`).

```bash
$ sudo head -1 /etc/shadow
root:$6$...:15399:0:99999:7:::
 (1)    (2)  (3) (4) (5) (6)(7,8,9)
```

* 1: Login name.
* 2: Encrypted password. The algorithm is defined by the `ENCRYPT_METHOD` of `/etc/login.defs`.
* 3: Date of the last password change, as a number of days since January 1, 1970.
* 4: Minimum lifetime of the password: number of days to wait before the user can change it again. The default is 0 (no limit), defined by the `PASS_MIN_DAYS` of `/etc/login.defs`.
* 5: Maximum lifetime of the password. That is, the validity period of the password (related to the third field). Defined by the `PASS_MAX_DAYS` of `/etc/login.defs`.
* 6: The number of warning days before the password expires (related to the fifth field). The default is 7 days, defined by the `PASS_WARN_AGE` of `/etc/login.defs`.
* 7: Number of days of grace after password expiration (related to the fifth field).  
* 8: Expiration date of the account, as a number of days since January 1, 1970. **Note that an account expiration differs from a password expiration. When the account has expired, the user can no longer log in. When the password has expired, the user must change it at the next login.**
* 9: Reserved for future use.

!!! Danger

    For each line in the `/etc/passwd` file there must be a corresponding line in the `/etc/shadow` file.

The beginning of the second field tells you more about the password:

| Beginning   | Meaning                                               |
| ----------- | ----------------------------------------------------- |
| `$6$`       | Encrypted with SHA512.                                |
| `$y$`       | Encrypted with yescrypt.                              |
| `!` or `!!` | Locked, or not defined yet.                           |
| `*`         | No login with a password, as for the system accounts. |

!!! Note

    Rocky Linux 8 and 9 use SHA512. Rocky Linux 10 uses yescrypt, which makes it slower to guess a password from a stolen `/etc/shadow` file. The older distributions used MD5 (`$1$`), which is no longer safe.

For time stamp and date conversion, please refer to the following command format:

```bash
# The timestamp is converted to a date, "17718" indicates the timestamp to be filled in.
$ date -u -d "1970-01-01 17718 days"

# The date is converted to a timestamp, "2018-07-06" indicates the date to be filled in.
$ echo $(($(date -u -d "2018-07-06" +%s)/86400))
```

### `getent` command

The `getent` command searches for an entry in the system databases, such as the users and the groups.

```bash
getent database [key]
```

Examples:

```bash
$ getent passwd root
root:x:0:0:root:/root:/bin/bash

$ getent group wheel
wheel:x:10:
```

It displays the same line as `grep` in `/etc/passwd` or `/etc/group`, but it also finds the accounts that are not in these files. In a company, the users are often in a central directory (LDAP, Active Directory).

### `useradd` command

The `useradd` command adds a user.

```bash
useradd [-u UID] [-g GID] [-d directory] [-s shell] login
```

Example:

```bash
sudo mkdir /home/GroupC
sudo useradd -u 1101 -g 1012 -d /home/GroupC/carine carine
```

| Option              | Description                                               |
| ------------------- | --------------------------------------------------------- |
| `-u UID`            | `UID` of the user to create.                              |
| `-g GID`            | Primary group (1).                                        |
| `-G GID1,[GID2]...` | Supplementary groups, separated by commas (1).            |
| `-d directory`      | Path of the home directory.                               |
| `-s shell`          | Specifies the user's shell.                               |
| `-c comment`        | Adds a comment.                                           |
| `-U`                | Creates a group with the same name as the user (2).       |
| `-M`                | Does not create the user's home directory.                |
| `-r`                | Creates a system account.                                 |
| `-e YYYY-MM-DD`     | Expiration date of the account.                           |
| `-f DAYS`           | Delay before deactivation, once the password has expired. |

* (1) A group can be given by its `GID` or by its name. It must already exist.
* (2) This is the default behavior on Rocky Linux, unless you use `-g`. This group becomes the primary group of the user.

At creation, the account has no password and is locked. The administrator must define one with the [`passwd` command](#passwd-command) to unlock it.

When invoking the `useradd` command without any options, the following default settings are set for the new user:

* A home directory with the same name as the username is created;
* A primary group with the same name as the username is created;
* A default shell that points to `/bin/bash` is assigned to the user;
* The user's UID and primary group GID values are automatically deduced. This is usually a unique value between 1000 and 60,000.

!!! Note

    The default settings and values are obtained from the following configuration files:

    `/etc/login.defs` and `/etc/default/useradd`

```bash
$ sudo useradd test1

$ tail -n 1 /etc/passwd
test1:x:1000:1000::/home/test1:/bin/bash

$ sudo tail -n 1 /etc/shadow
test1:!!:19253:0:99999:7:::

$ tail -n 1 /etc/group ; sudo tail -n 1 /etc/gshadow
test1:x:1000:
test1:!::
```

Account naming rules:

* Lowercase letters, numbers, underscores, hyphens, and dots are allowed; other special characters such as asterisks, percent signs, and full-width symbols are not accepted;
* A name made up only of numbers is refused;
* Although you can use an uppercase user name in Rocky Linux, we do not recommend it;
* It is not recommended to start with numbers and underscores, although you may be allowed to do so;
* Different from the name of an existing user or group. If a group already has this name, `useradd` fails: add `-g` to use this group as the primary group;
* The user name can contain up to 32 characters.

!!! Warning

    On older distributions, `useradd` only creates the last directory of the path. For `/home/GroupC/carine`, the administrator must first create `/home/GroupC`, as in the example above. Recent versions create the missing directories.

`useradd` copies the files from [`/etc/skel`](#etcskel-directory) into the new home directory.

**A user can belong to several groups besides their primary group.**

Example:

```bash
sudo useradd -u 1201 -g GroupA -G GroupP,GroupC albert
```

Example, for a trainee who leaves at the end of the year. The account stops working on its own:

```bash
sudo useradd -c "Trainee" -e 2027-12-31 trainee
```

Example, for an account used only by a service. It has no home directory, and nobody can open a session with it:

```bash
sudo useradd -r -s /sbin/nologin myapp
```

!!! Note

    Under Debian, `useradd` does not create the home directory unless you add `-m`. Debian recommends its own commands, `adduser` and `deluser`, except in scripts intended for all distributions.

### `usermod` command

The `usermod` command modifies a user.

```bash
usermod [-u UID] [-g GID] [-d directory] [-m] login
```

Example:

```bash
sudo usermod -u 1044 carine
```

Options identical to the `useradd` command.

| Option          | Description                                      |
| --------------- | ------------------------------------------------ |
| `-m`            | Moves the home directory, with `-d` (1).         |
| `-l login`      | Modifies the login name (2).                     |
| `-e YYYY-MM-DD` | Modifies the account expiration date.            |
| `-s shell`      | Changes the shell (5).                           |
| `-L`            | Locks the password (3).                          |
| `-U`            | Unlocks the password.                            |
| `-G`            | Replaces the supplementary groups (4).           |
| `-a`            | Adds to the supplementary groups, with `-G` (4). |

* (1) The contents of the old home directory move to the new one. If the old directory does not exist, the new one is not created.
* (2) The home directory keeps its old name: rename it too, with `-d` and `-m`.
* (3) An `!` is added at the beginning of the password field in `/etc/shadow`. The lock is permanent, until you use `-U`. Only the password is locked: a user who has an SSH key can still log in. To block the account, see [When a user leaves](#when-a-user-leaves).
* (4) Without `-a`, the user leaves all the supplementary groups that are not in the list.
* (5) With `/sbin/nologin`, the user can no longer open a session. This is the usual shell of the accounts used by the services.

!!! Warning

    Do not forget the `-a`! With `sudo usermod -G GroupA alain`, Alain joins `GroupA` but leaves all his other supplementary groups, including `wheel`: he can no longer use `sudo`. If he was the only administrator, and `root` has no password, nobody can repair the mistake without restarting the server in rescue mode.

!!! Tip

    To change the `UID`, the login, or the home directory of a user, this user must be logged out and have no running processes. The other changes are always possible, but a new group only applies at the next login.

After a change of `UID`, the files in the home directory are updated, but not those located elsewhere. They must be reassigned with the [`chown` command](#chown-command). Here, `1101` is the old `UID` and `1044` is the new one:

```bash
sudo find / -uid 1101 -exec chown 1044 {} \;
```

Example, to lock and unlock a password:

```bash
$ sudo usermod -L test1
$ sudo grep test1 /etc/shadow
test1:!$6$n.hxglA.X5r7X0ex$qCXeTx.kQVmqsPLeuvIQnNidnSHvFiD7bQTxU7PLUCmBOcPNd5meqX6AEKSQvCLtbkdNCn.re2ixYxOeGWVFI0:19259:0:99999:7:::

$ sudo usermod -U test1
```

The difference between the `-aG` option and the `-G` option can be explained by the following example:

```bash
$ sudo groupadd groupA ; sudo groupadd groupB ; sudo groupadd groupC ; sudo groupadd groupD
$ id test1
uid=1000(test1) gid=1000(test1) groups=1000(test1)

$ sudo usermod -aG groupA test1
$ id test1
uid=1000(test1) gid=1000(test1) groups=1000(test1),1002(groupA)

$ sudo usermod -G groupB,groupC test1
$ id test1
uid=1000(test1) gid=1000(test1) groups=1000(test1),1003(groupB),1004(groupC)

$ sudo usermod -aG groupD test1
$ id test1
uid=1000(test1) gid=1000(test1) groups=1000(test1),1003(groupB),1004(groupC),1005(groupD)
```

### `userdel` command

The `userdel` command lets you delete a user's account.

```bash
sudo userdel -r carine
```

| Option | Description                                                                                   |
| ------ | --------------------------------------------------------------------------------------------- |
| `-r`   | Deletes the user's home directory and mail files located in the `/var/spool/mail/` directory. |

!!! Tip

    To be deleted, a user must be logged out and have no running processes.

The `userdel` command removes the corresponding lines in `/etc/passwd`, `/etc/shadow`, `/etc/group`, and `/etc/gshadow`. With or without `-r`, it also deletes the group that has the same name as the user, unless this group is still used by someone else.

!!! Warning

    `userdel -r` deletes the home directory without asking for confirmation. Make a backup first.

The files located outside the home directory remain, and `ls -l` displays a number instead of their owner. To find them:

```bash
sudo find / -nouser
```

Reassign or delete these files: a new user who receives the same `UID` would become their owner.

## File owners

!!! Danger

    All files necessarily belong to one user and one group.

By default, the primary group of the user creating the file is the group that owns the file.

The owner and the group of a file decide which permissions apply to each user. The [File System](07-file-systems.md) chapter explains these permissions.

### `chown` command

The `chown` command allows you to change the owners of a file.

```bash
chown [-R] [-v] login[:group] file
```

| Option | Description                                                   |
| ------ | ------------------------------------------------------------- |
| `-R`   | Also changes the owners of all the files under the directory. |
| `-v`   | Displays the changes.                                         |

Examples:

| Command                             | What changes                                                    |
| ----------------------------------- | --------------------------------------------------------------- |
| `sudo chown albert file`            | The owner.                                                      |
| `sudo chown :GroupA file`           | The group.                                                      |
| `sudo chown albert:GroupA file`     | The owner and the group.                                        |
| `sudo chown albert: file`           | The owner, and the group becomes the primary group of `albert`. |
| `sudo chown -R albert:GroupA /dir1` | The owner and the group of a directory and all its contents.    |

!!! Danger

    Read the path twice before you use `chown -R`. `chown` does not keep the old owners, so you cannot undo the command. On `/`, `/etc`, or `/usr`, it can make the system unusable.

### `chgrp` command

The `chgrp` command allows you to change the owner group of a file.

```bash
chgrp [-R] [-v] group file
```

Example:

```bash
sudo chgrp GroupA file
```

| Option | Description                                                                        |
| ------ | ---------------------------------------------------------------------------------- |
| `-R`   | Recursively changes the groups of the directory and all files under the directory. |
| `-v`   | Displays the changes.                                                              |

The `chown` and `chgrp` commands can also take another file as a reference. Here, `file2` receives the owner and the group of `file1`:

```bash
sudo chown --reference=file1 file2
```

## Members of a group

### `gpasswd` command

The `gpasswd` command manages the members, the administrators, and the password of a group.

```bash
gpasswd [option] group
```

Examples:

```bash
$ sudo gpasswd -A alain GroupA
[alain]$ gpasswd -a patrick GroupA
```

| Option        | Description                                                                          |
| ------------- | ------------------------------------------------------------------------------------ |
| `-a USER`     | Adds the user to the group. For the added user, this group is a supplementary group. |
| `-A USER,...` | Sets the list of administrative users.                                               |
| `-d USER`     | Removes the user from the group.                                                     |
| `-r`          | Removes the password of the group.                                                   |
| `-M USER,...` | Sets the list of group members.                                                      |

The `-M` option replaces the list of members: those that are not in the new list leave the group.

To check the groups of a user, use the [`id` command](03-commands.md#id-who-and-whoami-commands), for example `id alain`.

Without any option, `gpasswd` defines a password for the group:

```bash
$ sudo gpasswd GroupA
New Password:
Re-enter new password:
```

Anyone who knows this password can join the group with `newgrp`. A shared password does not stay secret for long, so this feature is rarely used: add the users to the group instead. `sudo gpasswd -r GroupA` removes the password.

!!! Note

    In addition to using `gpasswd -a` to add users to a group, you can also use the `usermod -aG` command mentioned earlier.

### `newgrp` command

The `newgrp` command **temporarily** changes the primary group of the user. The files that they create then belong to this group.

```bash
newgrp [group]
```

Example, for the user `test1`, who is a member of `groupB`:

```bash
$ touch a.txt
$ newgrp groupB
$ touch b.txt
$ ls -l
-rw-r--r-- 1 test1 test1  0 Oct  7 14:02 a.txt
-rw-r--r-- 1 test1 groupB 0 Oct  7 14:02 b.txt
$ exit
```

`newgrp` opens a new shell: type `exit` to leave it, and to return to your usual primary group.

## Securing

### `passwd` command

The `passwd` command manages a password.

```bash
passwd [-d] [-l] [-S] [-u] [login]
```

Examples:

```bash
sudo passwd -l albert

sudo passwd -n 1 -x 90 -w 7 -i 10 patrick
```

| Option    | Description                                                 |
| --------- | ----------------------------------------------------------- |
| `-d`      | Deletes the password (1).                                   |
| `-l`      | Locks the password (2).                                     |
| `-u`      | Unlocks the password.                                       |
| `-S`      | Displays the status of the password.                        |
| `-e`      | Forces the user to change their password at the next login. |
| `-n DAYS` | Minimum lifetime of the password.                           |
| `-x DAYS` | Maximum lifetime of the password.                           |
| `-w DAYS` | Warning time before the password expires.                   |
| `-i DAYS` | Delay before deactivation, once the password has expired.   |

* (1) The account then has **no password at all**. To block a user, use `-l` instead.
* (2) As with `usermod -L`, `passwd -l` adds an `!` (`!!` on Rocky Linux 8 and 9) at the beginning of the password field in `/etc/shadow`.

These options are for the administrator only, and the changes are permanent. For the lifetimes, the [`chage` command](#chage-command) is more complete.

Example:

* Alain changes his password:

```bash
[alain]$ passwd
```

* `root` changes Alain's password:

```bash
sudo passwd alain
```

!!! Note

    Users can change their own password with `passwd`, which first asks for the current one. `root` can change the password of any user.

The new password must comply with the security policy of the system, which is checked by **PAM** (*Pluggable Authentication Modules*).

When managing user accounts by shell script, setting a default password after creating the user may be useful.

This can be done by passing the password to the `passwd` command.

Example:

```bash
echo "azerty,1" | sudo passwd --stdin philippe
```

!!! Warning

    The password is entered in clear text, `passwd` encrypts it. It also stays in the history of the shell: force the user to change it with `passwd -e`.

The `--stdin` option does not exist on all distributions. The `chpasswd` command does the same thing everywhere, and can define several passwords at once. It reads lines in the `login:password` format:

```bash
echo "philippe:azerty,1" | sudo chpasswd
```

### `chage` command

The `chage` command changes the expiry information of a password.

```bash
chage [-d date] [-E date] [-I days] [-l] [-m days] [-M days] [-W days] [login]
```

Example:

```bash
sudo chage -m 1 -M 90 -W 7 -I 10 alain
```

| Option    | Description                                               |
| --------- | --------------------------------------------------------- |
| `-l`      | Displays the policy details.                              |
| `-m DAYS` | Minimum lifetime of the password.                         |
| `-M DAYS` | Maximum lifetime of the password.                         |
| `-W DAYS` | Warning time before the password expires.                 |
| `-I DAYS` | Delay before deactivation, once the password has expired. |
| `-d DATE` | Date of the last password change (1).                     |
| `-E DATE` | Expiration date of the account (1).                       |

* (1) In the `YYYY-MM-DD` format, or as a number of days since January 1, 1970.

All these changes are permanent.

Examples:

```bash
# The `chage` command also offers an interactive mode.
$ sudo chage philippe

# With `-d 0`, the user must change their password at the next login.
$ sudo chage -d 0 philippe
```

![Lifetime of an account and of its password, with the chage and passwd options](images/chage-timeline.png)

### When a user leaves

Carine leaves the company. Do not delete her account immediately: someone may need her files.

1. Block the account. `-L` locks the password, and `-e 1` sets an expiration date in the past (January 2, 1970), which also blocks the SSH keys:

    ```bash
    sudo usermod -L -e 1 carine
    ```

2. Close the sessions that are still open, because blocking an account does not close them:

    ```bash
    sudo pkill -KILL -u carine
    ```

    The [Process Management](08-process.md) chapter explains `pkill`.

3. Find her files, then back them up or give them to a colleague:

    ```bash
    sudo find / -user carine
    ```

4. Later, when nobody needs the account anymore, delete it:

    ```bash
    sudo userdel -r carine
    ```

If Carine comes back before the last step, unblock her account:

```bash
sudo usermod -U -e "" carine
```

## Advanced management

Configuration files:

* `/etc/default/useradd`
* `/etc/login.defs`
* `/etc/skel`

!!! Note

    Editing the `/etc/default/useradd` file is done with the `useradd` command.

    The other files are to be modified with a text editor.

### `/etc/default/useradd` file

This file contains the default data settings.

!!! Tip

    If the options are not specified when creating a user, the system uses the default values defined in `/etc/default/useradd`.

The `useradd -D` command displays or modifies these values:

```bash
useradd -D [-b directory] [-g group] [-s shell]
```

Example:

```bash
sudo useradd -D -b /home -s /bin/bash
```

These are already the default values: the command changes nothing here.

| Option              | Description                                       |
| ------------------- | ------------------------------------------------- |
| `-D`                | Displays or sets the default values (1).          |
| `-b base_directory` | Directory that contains the home directories (2). |
| `-g group`          | Sets the default group.                           |
| `-s shell`          | Sets the default shell.                           |
| `-f days`           | Delay before disabling the account (3).           |
| `-e date`           | Sets the date for disabling the account.          |

* (1) Without any other option, `useradd -D` displays the current values.
* (2) It corresponds to the `HOME` variable of `/etc/default/useradd`, which is `/home` by default.
* (3) Number of days after the password expires.

The file contains:

```bash
$ grep -v ^# /etc/default/useradd
GROUP=100
HOME=/home
INACTIVE=-1
EXPIRE=
SHELL=/bin/bash
SKEL=/etc/skel
CREATE_MAIL_SPOOL=yes
```

| Parameter           | Description                                   |
| ------------------- | --------------------------------------------- |
| `GROUP`             | `GID` of the default primary group (3).       |
| `HOME`              | Directory that contains the home directories. |
| `INACTIVE`          | Days of grace after the password expires (1). |
| `EXPIRE`            | Expiration date of the account (2).           |
| `SHELL`             | Command interpreter.                          |
| `SKEL`              | Skeleton directory of the home directories.   |
| `CREATE_MAIL_SPOOL` | Creates the mailbox in `/var/spool/mail/`.    |

* (1) Corresponds to the 7th field of `/etc/shadow`. With `-1`, the account is never disabled for this reason.
* (2) Corresponds to the 8th field of `/etc/shadow`.
* (3) Only used when no group with the same name is created, for example with `useradd -N`.

If you do not need a primary group with the same name when creating users, you can do this:

```bash
$ sudo useradd -N test2
$ id test2
uid=1001(test2) gid=100(users) groups=100(users)
```

!!! Note

    GNU/Linux has two group mechanisms:

    1. Public group, its primary group is GID=100
    2. Private group, that is, when adding users, a group with the same name is created as its primary group. This group mechanism is commonly used by RHEL and related downstream distributions.

### `/etc/login.defs` file

```bash
# Comment line ignored
$ cat /etc/login.defs
MAIL_DIR        /var/spool/mail
UMASK           022
HOME_MODE       0700
PASS_MAX_DAYS   99999
PASS_MIN_DAYS   0
PASS_MIN_LEN    5
PASS_WARN_AGE   7
UID_MIN                  1000
UID_MAX                 60000
SYS_UID_MIN               201
SYS_UID_MAX               999
GID_MIN                  1000
GID_MAX                 60000
SYS_GID_MIN               201
SYS_GID_MAX               999
CREATE_HOME     yes
USERGROUPS_ENAB yes
ENCRYPT_METHOD SHA512
```

`UMASK` and `HOME_MODE` define the default permissions of the new files and of the home directories. With `HOME_MODE 0700`, only the user and `root` can access the home directory. The [File System](07-file-systems.md) chapter explains permissions and the `umask` command.

With `USERGROUPS_ENAB yes`, `useradd` creates a group with the same name as the user, and `userdel` deletes it.

A change in this file only applies to the accounts created afterwards. For the password lifetimes of an existing account, use `chage`.

!!! Note

    Do not rely on `PASS_MIN_LEN` for the minimum length of the passwords. On current distributions, PAM checks the passwords, with the settings of `/etc/security/pwquality.conf` (8 characters by default).

### `/etc/skel` directory

When a user is created, their home directory receives a copy of the files in `/etc/skel`:

* `.bash_logout`
* `.bash_profile`
* `.bashrc`

You can add your own files and directories to it. The existing users do not receive them.

### `pwck` and `grpck` commands

The `pwck` command checks the `/etc/passwd` and `/etc/shadow` files, and `grpck` checks `/etc/group` and `/etc/gshadow`. They are useful after a manual change, or when an account behaves strangely.

```bash
sudo pwck -r
sudo grpck -r
```

With `-r`, these commands only display the problems. Without it, they offer to repair them.

Example, with a group that is missing in `/etc/gshadow`:

```bash
$ sudo grpck -r
no matching group file entry in /etc/gshadow
add group 'bad' in /etc/gshadow? No
grpck: no changes
```

!!! Note

    `pwck` may report that the home directory of a system account does not exist. This is not a problem.

## Practical exercise

Three people join the team of a new project: Alain, who leads it, Patrick, and Carine, who has a fixed-term contract. Do this exercise on a virtual machine, with an account that can use `sudo`.

1. Check that the `alain`, `patrick`, and `carine` users and the `project` group do not exist yet. If they do, because you tried the examples of this chapter, delete them.
2. Each new user must find a `README.txt` file in their home directory. Prepare this file.
3. Create the `project` group with the `GID` 2000, and then the three users. `project` is their supplementary group, and the account of Carine expires on December 31, 2027.
4. Give a password to each user. Patrick must change his at the next login. Check the accounts of Patrick and Carine.
5. Create the `/srv/project` directory, with the `plan.txt` and `budget.txt` files. Everything belongs to `carine` and to the `project` group.
6. Make Alain the administrator of the `project` group. Become `alain`, remove Patrick from the group without `sudo`, and add him again.
7. Carine leaves earlier than planned. Block her account, and check the result in `/etc/shadow`.
8. Nobody needs the account of Carine anymore: delete it. Find the files that have no owner, and give them to Alain.
9. Check the files of the users and the groups, and then delete everything that you created.

### Solution

```bash
# Step 1: no result means that the entry does not exist
getent passwd alain patrick carine
getent group project
# Step 2
echo "Read the house rules on the wiki." | sudo tee /etc/skel/README.txt
# Step 3
sudo groupadd -g 2000 project
sudo useradd -c "Project leader" -G project alain
sudo useradd -G project patrick
sudo useradd -G project -e 2027-12-31 carine
sudo ls /home/alain
# Step 4
sudo passwd alain
sudo passwd patrick
sudo passwd carine
sudo chage -d 0 patrick
sudo chage -l patrick
sudo chage -l carine
# Step 5
sudo mkdir /srv/project
sudo touch /srv/project/plan.txt /srv/project/budget.txt
sudo chown -R carine:project /srv/project
ls -l /srv/project
# Step 6
sudo gpasswd -A alain project
su - alain
gpasswd -d patrick project
gpasswd -a patrick project
exit
getent group project
# Step 7
sudo usermod -L -e 1 carine
sudo grep carine /etc/shadow
# Step 8
sudo userdel -r carine
ls -l /srv/project
sudo find /srv -nouser
sudo chown -R alain /srv/project
# Step 9
sudo pwck -r
sudo grpck -r
sudo userdel -r alain
sudo userdel -r patrick
sudo groupdel project
sudo rm -r /srv/project
sudo rm /etc/skel/README.txt
```

In step 7, the password of Carine starts with `!`, and the eighth field contains `1`:

```text
carine:!$6$...:20819:0:99999:7::1:
```

In step 8, `ls -l` displays the old `UID` of Carine instead of her name, `1003` here:

```text
-rw-r--r--. 1 1003 project 0 Jan  1 14:02 budget.txt
-rw-r--r--. 1 1003 project 0 Jan  1 14:02 plan.txt
```

## Check your Knowledge

:heavy_check_mark: What makes `root` the superuser?

* [ ] Its name  
* [ ] Its `UID`, which is 0  
* [ ] Its strong character  

:heavy_check_mark: Where are the encrypted passwords of the users?

* [ ] In `/etc/passwd`, as its name says  
* [ ] In `/etc/shadow`  
* [ ] In `/etc/login.defs`  

:heavy_check_mark: Alain is a member of `GroupA`. You run `sudo usermod -G wheel alain`. What happens?

* [ ] Alain joins `wheel`, and stays in `GroupA`  
* [ ] Nothing, `-G` only works with `useradd`  
* [ ] Alain joins `wheel`, but leaves `GroupA`  

:heavy_check_mark: Each new user must find a `README.txt` file in their home directory. Where do you put it?

* [ ] In `/etc/skel`  
* [ ] In `/home`  
* [ ] In an email, and you hope that someone reads it  

:heavy_check_mark: What does `sudo chage -d 0 philippe` do?

* [ ] It deletes the account of Philippe  
* [ ] It removes the password of Philippe  
* [ ] It forces Philippe to change the password at the next login  

:heavy_check_mark: `ls -l` displays `1002` instead of the owner of a file. Why?

* [ ] The account of the owner no longer exists  
* [ ] The file is encrypted  
* [ ] The owner wants to stay anonymous  

:heavy_check_mark: A colleague leaves the company, and has an SSH key. How do you block the account?

* [ ] `sudo passwd -l carine`  
* [ ] `sudo usermod -L -e 1 carine`  
* [ ] By asking them kindly not to log in anymore  
