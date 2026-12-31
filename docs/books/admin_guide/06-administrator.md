---
title: Becoming an Administrator
author: Antoine Le Morvan
---
<!-- markdownlint-disable MD025 -->
# Becoming an Administrator

In this chapter you will learn how to work as an administrator, without spending your days in the shoes of `root`.

****

**Objectives**: In this chapter, future Linux administrators will learn how to:

:heavy_check_mark: list the main duties of an administrator;  
:heavy_check_mark: explain what the `root` account is, and why it is not used every day;  
:heavy_check_mark: change identity with `su`, and tell `su` from `su -`;  
:heavy_check_mark: run a command as an administrator with `sudo`;  
:heavy_check_mark: give a user all the administrator rights, or only one command;  
:heavy_check_mark: find in the logs who ran what.  

:checkered_flag: **administrator**, **security**, **sudo**  

| Knowledge     | Complexity    | Reading time |
| ------------- | ------------- | ------------ |
| :star: :star: | :star: :star: | 30 minutes   |

****

Until now, you have worked as a user: you know how to move around the system, handle files, and edit them. Every administrator uses these commands every day.

This chapter opens the second part of the guide. From here on, the commands modify the system itself: users, disks, services, network, software. A mistake no longer affects only your files, but everyone who uses the server.

## The duties of an administrator

The first time that you use the `sudo` command, it displays this message:

```text
We trust you have received the usual lecture from the local System
Administrator. It usually boils down to these three things:

    #1) Respect the privacy of others.
    #2) Think before you type.
    #3) With great power comes great responsibility.
```

It is a good summary of the job. In practice, an administrator must:

* **Back up** the data, and check that the backups can be restored;
* **Update** the system regularly;
* **Monitor** the server: disk space, services, logs;
* **Document** the changes, for colleagues and for oneself in six months;
* **Respect confidentiality**: being able to read all the files does not give the right to do so.

!!! Tip "Before a risky command"

    * Take a deep breath.
    * Check which server you are on, and with which account: `hostname`, then `whoami`.
    * Read the command again before pressing ++enter++, especially if it contains `rm` or a `*`.
    * Copy a configuration file before modifying it.
    * Ask yourself how you will go back if it does not work.
    * If you have any doubt, stop before it is too late.

## The `root` account

Each Linux system has an administrator account, named `root`. It is also called the *superuser*. This account is special:

* It has all the rights: the system refuses it almost nothing.
* It can cause irreparable damage: there is no trash can, and no confirmation.
* It is the favorite target of intruders, because its name is the same on every server.

The prompt shows which account you are using:

| Prompt | Account                      |
| ------ | ---------------------------- |
| `$`    | A standard user.             |
| `#`    | The `root` user. Be careful! |

This is why an administrator logs in with a standard account, takes the rights of `root` only for the time of a task, and then gives them back. There are two commands to do this: `su` and `sudo`.

!!! Note

    When you install a recent version of Rocky Linux, you can leave the `root` account disabled and make your own account an administrator. In this case, `root` has no usable password, and only `sudo` works.

## `su` command

The `su` (*Substitute User*) command changes your identity without logging out. You must know the password **of the other account**.

```bash
su [-] [-c command] [login]
```

Example:

```bash
[rockstar]$ su -
Password:
[root]# whoami
root
[root]# exit
[rockstar]$
```

| Option       | Description                                                                     |
| ------------ | ------------------------------------------------------------------------------- |
| `-`          | Loads the complete environment of the new user, as if they had just logged in.  |
| `-c command` | Runs only this command with the new identity, and then returns to your account. |

If you do not give a login, `su` uses `root`. Type `exit` to return to your previous identity.

The dash is small, but it matters. Without it, you become `root` while keeping a part of your own environment:

|                   | `su`              | `su -`                    |
| ----------------- | ----------------- | ------------------------- |
| Current directory | Does not change.  | Home directory of `root`. |
| `USER` variable   | Your login.       | `root`                    |
| `PATH` variable   | Yours, completed. | That of `root`.           |

!!! Tip

    Get into the habit of typing `su -`. Half-changed environments cause errors that are difficult to understand.

`su` has two disadvantages: all the administrators must share the password of `root`, and once they are `root`, nothing shows which of them ran a command.

## `sudo` command

The `sudo` command runs a command with the rights of another user, by default `root`. You type **your own** password, not that of `root`.

```bash
sudo [-u user] [-i] [-l] [-k] [command]
```

Example:

```bash
$ whoami
rockstar
$ sudo whoami
[sudo] password for rockstar:
root
```

| Option    | Description                                               |
| --------- | --------------------------------------------------------- |
| `-u user` | Runs the command as this user instead of `root`.          |
| `-i`      | Opens a session as `root`. Type `exit` to leave it.       |
| `-l`      | Lists the commands that you can run with `sudo`.          |
| `-k`      | Forgets your password: the next `sudo` asks for it again. |

`sudo` remembers your password for 5 minutes, so that you do not have to type it for each command.

Compared with `su`, `sudo` has several advantages:

* Nobody needs to know the password of `root`.
* The rights last only for one command.
* You can allow some commands only.
* Each command is recorded in the logs, with the name of the user.

!!! Tip

    You have forgotten `sudo`, and the system answers `Permission denied`? Type `sudo !!`: the shell replaces `!!` with the last command. Read this command again first, of course.

!!! Warning

    `sudo` does not apply to redirections, because your shell does them, with your rights. `sudo echo "text" > /etc/file` displays `Permission denied`. Use the `tee` command instead:

    `echo "text" | sudo tee /etc/file`

    Without the `-a` option, `tee` replaces the contents of the file.

### Modify a system file

To modify a file that belongs to `root`, you can run `sudo vi file`. There is a better way, the `sudoedit` command:

```bash
sudoedit /etc/hosts
```

`sudoedit` opens a copy of the file with your rights, and then replaces the original when you exit. It uses your default editor, the one in the [`EDITOR` variable](05b-nano.md#default-editor).

## `sudo -i`, `sudo su -`, or `su -`?

These three commands open a session as `root`, and you will see them all in tutorials:

| Command        | Password requested | When to use it                                                        |
| -------------- | ------------------ | --------------------------------------------------------------------- |
| `sudo command` | Yours              | For one command. This is the right choice most of the time.           |
| `sudo -i`      | Yours              | For several administration commands in a row.                         |
| `sudo su -`    | Yours              | Never necessary: `sudo -i` does the same thing with one command less. |
| `su -`         | That of `root`     | If `sudo` is not available or no longer works.                        |

In a `root` session, the logs only record that you have opened it, not the commands that you type in it. Leave it as soon as you have finished.

!!! Note

    In this guide, the commands that need administrator rights are preceded by `sudo`, or by the `[root]#` prompt.

## Giving administrator rights

Not everyone can use `sudo`. If you are not allowed, it answers:

```text
rockstar is not in the sudoers file.
```

!!! Note "Fun fact"

    For a long time, this message ended with `This incident will be reported.` Many beginners waited, a little worried, for someone to knock on their door. The incident is only written in the logs.

### The `wheel` group

On Rocky Linux, the members of the `wheel` group can run all the commands with `sudo`. A group is a set of users who share the same rights: the [User Management](06-users.md) chapter explains how to manage them.

To make `rockstar` an administrator, run this command as `root`:

```bash
[root]# usermod -aG wheel rockstar
```

!!! Warning

    Do not forget the `a` (*append*) of `-aG`. Without it, `rockstar` leaves all their other additional groups.

The change applies at the next login. The user can check it with `id`:

```bash
$ id -nG
rockstar wheel
```

!!! Note "A bit of history"

    A *big wheel* is an important person, hence the name of the group. On older distributions, being a member was not enough: you also had to uncomment the `%wheel` line in the `/etc/sudoers` file.

### `visudo` command

The `/etc/sudoers` file contains the rules of `sudo`. Never open it directly with an editor: use the `visudo` command, which checks the syntax before saving.

```bash
visudo [-c] [-f file]
```

| Option    | Description                                |
| --------- | ------------------------------------------ |
| `-c`      | Only checks the syntax of the files.       |
| `-f file` | Edits this file instead of `/etc/sudoers`. |

If you make a mistake, `visudo` shows the line and asks what to do:

```text
/etc/sudoers.d/support:1:37: syntax error
support ALL=(root /usr/sbin/shutdown
                                    ^
What now?
```

| Answer | Action                                        |
| ------ | --------------------------------------------- |
| `e`    | Opens the file again to correct it.           |
| `x`    | Exits without saving.                         |
| `Q`    | Saves in spite of the mistake. Do not use it! |

!!! Note

    `visudo` opens VI by default. To use `nano`, type `sudo EDITOR=nano visudo`.

!!! Note "A bit of history"

    On older distributions, one mistake in `/etc/sudoers` was enough to block `sudo` for everyone. Recent versions ignore the wrong line, display the error, and apply the other rules. `visudo` is still essential: the ignored line may be the one that gives you your rights.

### A simple rule

A rule fits on one line:

```text
support ALL=(root) /usr/sbin/shutdown
```

| Part                 | Meaning                                                                         |
| -------------------- | ------------------------------------------------------------------------------- |
| `support`            | The user. A name that begins with `%` is a group, for example `%wheel`.         |
| `ALL`                | The computers on which the rule applies. On a single server, always `ALL`.      |
| `(root)`             | The identity that the user can take.                                            |
| `/usr/sbin/shutdown` | The allowed command, with its full path. Separate several commands with commas. |

The `support` user can now run `sudo shutdown`, with all its options, and nothing else. If you write `/usr/sbin/shutdown -c`, only this exact command is allowed.

This is the principle of **least privilege**: give each person the rights that they need, no more.

!!! Warning

    Some commands give more rights than expected. From VI, `:!bash` opens a shell: a user who is allowed to run `sudo vi` can therefore do everything as `root`. To let someone modify a single file, allow `sudoedit` instead:

    `support ALL=(root) sudoedit /etc/motd`

    Also avoid the `NOPASSWD:` keyword, which removes the password request: anyone who sits down in front of the unlocked session becomes an administrator.

### The `/etc/sudoers.d/` directory

Do not add your rules to `/etc/sudoers`. Create one file for each need in the `/etc/sudoers.d/` directory: your rules stay separate from those of the system, and are easy to remove.

```bash
sudo visudo -f /etc/sudoers.d/support
sudo chmod 440 /etc/sudoers.d/support
sudo visudo -c
```

The second command makes the file readable only by `root` and its group, as `sudo` recommends. The [File System](07-file-systems.md) chapter explains these permissions.

The last command must display `parsed OK` for each file:

```text
/etc/sudoers: parsed OK
/etc/sudoers.d/support: parsed OK
```

!!! Warning

    `sudo` silently ignores the files whose name contains a dot or ends with `~`. This avoids applying a backup copy by mistake, such as `support.bak`. A rule in `support.conf` never applies. If your file is missing from the list displayed by `visudo -c`, check its name.

!!! Tip "Keep a way out"

    Before changing the rules, open a second terminal, type `sudo -i`, and leave it open. Test the new rules in the first one. If `sudo` no longer works, you can still repair it from the second.

## Who did what?

`sudo` records each command, and each refusal. On Rocky Linux, these messages are in the `/var/log/secure` file:

```bash
$ sudo grep COMMAND /var/log/secure
Dec 31 15:55:53 srv sudo[328]: rockstar : TTY=pts/8 ; PWD=/home/rockstar ; USER=root ; COMMAND=/bin/cat /etc/shadow
```

The line shows who ran the command (`rockstar`), from which directory (`PWD`), with which identity (`USER`), and the command itself.

The [Log Management](17-log.md) chapter covers this subject in detail.

## Practical exercise

Your team welcomes a new colleague, who must be able to shut down the server, but nothing else. Do this exercise on a virtual machine, with your own account, `rockstar` here.

1. Check that you are a member of the `wheel` group. If not, become an administrator.
2. Try to display the first line of `/etc/shadow`, first without `sudo`, and then with it.
3. Open a second terminal with a `root` session, and leave it open.
4. Create the `support` user, and give them a password.
5. In `/etc/sudoers.d/support`, allow `support` to run `/usr/sbin/shutdown`. Forget the closing parenthesis on purpose, read the message, and correct the mistake.
6. Set the permissions of the file, and check the syntax of all the files.
7. Become `support`, and list your rights. Schedule a shutdown in 60 minutes, and cancel it. Then try to display `/etc/shadow`.
8. Return to your account, and find the commands of `support` in the logs, including the refused one.
9. Delete the rule and the user, and close the `root` session.

### Solution

The [User Management](06-users.md) chapter explains `useradd`, `passwd`, and `userdel` in detail.

| Step | Commands                                                                                                      |
| ---- | ------------------------------------------------------------------------------------------------------------- |
| 1    | `id -nG`. If `wheel` is missing: `su -`, `usermod -aG wheel rockstar`, `exit`, then log out and log in again. |
| 2    | `head -n 1 /etc/shadow`, then `sudo !!`                                                                       |
| 3    | `sudo -i`                                                                                                     |
| 4    | `sudo useradd support`, then `sudo passwd support`                                                            |
| 5    | `sudo visudo -f /etc/sudoers.d/support`, then `e` to correct the mistake                                      |
| 6    | `sudo chmod 440 /etc/sudoers.d/support`, then `sudo visudo -c`                                                |
| 7    | `su - support`, `sudo -l`, `sudo shutdown +60`, `sudo shutdown -c`, then `sudo cat /etc/shadow`               |
| 8    | `exit`, then `sudo grep "support.*COMMAND" /var/log/secure`                                                   |
| 9    | `sudo rm /etc/sudoers.d/support`, `sudo userdel -r support`, then `exit` in the second terminal               |

In step 7, `sudo` must refuse the last command:

```text
Sorry, user support is not allowed to execute '/bin/cat /etc/shadow' as root on srv.
```

## Check your Knowledge

:heavy_check_mark: Which password does `sudo` ask for?

* [ ] That of `root`  
* [ ] Yours  
* [ ] The one on the sticky note under the keyboard  

:heavy_check_mark: What does the dash of `su -` do?

* [ ] It loads the complete environment of the new user  
* [ ] It removes the rights of the new user  
* [ ] It is purely decorative  

:heavy_check_mark: How do you make `rockstar` an administrator on Rocky Linux?

* [ ] `usermod -aG wheel rockstar`  
* [ ] `usermod -aG root rockstar`  
* [ ] By giving them the password of `root` and a big smile  

:heavy_check_mark: Why use `visudo` rather than opening `/etc/sudoers` with an editor?

* [ ] It is the only editor that can read this file  
* [ ] It encrypts the file  
* [ ] It checks the syntax before saving  

:heavy_check_mark: Your rule is in `/etc/sudoers.d/support.conf`, but it does not apply. Why?

* [ ] The server must be restarted  
* [ ] The name of the file contains a dot  
* [ ] `sudo` does not like the support team  

:heavy_check_mark: You must run a single administration command. What do you type?

* [ ] `sudo command`  
* [ ] `su -`, and you stay `root` until the evening  
* [ ] `sudo su -`, then the command  
