---
title: Nano Text Editor
author: Antoine Le Morvan
---
<!-- markdownlint-disable MD025 -->
# Nano Text Editor

In this chapter you will learn how to work with the `nano` editor.

****

**Objectives**: In this chapter, future Linux administrators will learn how to:

:heavy_check_mark: open a file with `nano`, save it, and exit with or without saving;  
:heavy_check_mark: read the shortcuts displayed at the bottom of the screen;  
:heavy_check_mark: move the cursor by word, line, and screen, and go to a given line;  
:heavy_check_mark: cut, copy, paste, comment out, and indent lines;  
:heavy_check_mark: search for a string and replace it in a whole file;  
:heavy_check_mark: adapt `nano` with the `~/.nanorc` file.  

:checkered_flag: **user commands**, **linux**  

| Knowledge | Complexity | Reading time |
| --------- | ---------- | ------------ |
| :star:    | :star:     | 25 minutes   |

****

`nano` is a small text editor in text mode. It has no working modes: as soon as the file is open, you type and the text appears. The main shortcuts are always visible at the bottom of the screen, so there is nothing to memorize before you start.

This simplicity explains its success. More and more administrators, especially those of the new generation, use it every day, and several distributions have made it their default editor. This is why it has its own chapter, just like [VI](05-vi.md).

!!! Tip "VI or nano?"

    Both editors do the job, so choose the one that you prefer. If you choose `nano`, still learn how to open, modify, save, and exit a file with VI: one day, you will work on a server where `nano` is not installed.

    As for the legend that says that real administrators have a beard and use VIM, nobody has ever proved it. The beard is optional too.

## First steps

Create your first file:

1. Open the file: `nano ~/first.txt`.
2. Type a sentence.
3. Press ++control+o++, then ++enter++ to save.
4. Press ++control+x++ to exit.

Check the result:

```bash
$ cat ~/first.txt
My first file with nano!
```

!!! Tip

    Did you make a mistake? Press ++alt+u++ to undo the last action.

    Are you lost in a question at the bottom of the screen? Press ++control+c++ to cancel it.

## `nano` command

The `nano` command opens the *nano* text editor.

```bash
nano [-B] [-l] [-v] [+n] [file]
```

Example:

```bash
nano -l /home/rockstar/file
```

| Option | Description                                                                             |
| ------ | --------------------------------------------------------------------------------------- |
| `-B`   | Keeps the previous version of the file, with a `~` at the end of its name, when saving. |
| `-l`   | Shows the line numbers.                                                                 |
| `-v`   | Opens the file in read-only mode, to read it without modifying it by mistake.           |
| `+n`   | Opens the file at line `n`, for example the line given by an error message.             |

If the file does not exist, `nano` opens a blank page, and creates the file when you save it.

!!! Note

    A minimal installation does not provide `nano`. An administrator can install it with `dnf install nano`.

!!! Note "A bit of history"

    The older versions of `nano` cut the long lines automatically, which could break a configuration file. Administrators learned to always type `nano -w` to avoid it. You will still find this option in many tutorials, but it is no longer necessary.

## Reading the screen

The screen has three parts:

* The title bar, at the top, displays the version, the name of the file, and `Modified` if there are unsaved changes.
* The text is in the middle.
* The last lines display the messages, the questions, and the main shortcuts.

The shortcuts use two symbols:

| Symbol | Key         | Example                   |
| ------ | ----------- | ------------------------- |
| `^`    | ++control++ | `^X` means ++control+x++. |
| `M-`   | ++alt++     | `M-U` means ++alt+u++.    |

You do not need the ++shift++ key for the letters, even if they are displayed in uppercase.

!!! Tip

    If your terminal already uses the ++alt++ key, press ++escape++, release it, and then press the other key: ++escape++ ++"u"++ is the same as ++alt+u++.

    ++control+g++ displays the complete list of shortcuts, and ++control+x++ closes it.

!!! Note

    The shortcuts displayed at the bottom of the screen change slightly from one version to another. For example, the search is `^W` on most versions, and `^F` on the most recent ones. The shortcuts in this chapter work on all the versions provided by Rocky Linux.

## Moving the cursor

The arrow keys, ++home++, ++end++, ++page-up++, and ++page-down++ work as in any editor. These shortcuts are faster:

| Keys                                     | Action                                                        |
| ---------------------------------------- | ------------------------------------------------------------- |
| ++control+arrow-right++                  | Moves to the next word.                                       |
| ++control+arrow-left++                   | Moves to the previous word.                                   |
| ++control+a++                            | Moves to the beginning of the line.                           |
| ++control+e++                            | Moves to the end of the line.                                 |
| ++control+y++                            | Moves one screen backward.                                    |
| ++control+v++                            | Moves one screen forward.                                     |
| ++control+home++                         | Moves to the beginning of the file.                           |
| ++control+end++                          | Moves to the end of the file.                                 |
| ++alt+g++, then the number and ++enter++ | Moves to the line with this number.                           |
| ++control+c++                            | Displays the position of the cursor: line, column, character. |

!!! Warning

    In `nano`, ++control+c++ does not copy, and ++control+v++ does not paste. See the next section.

## Cutting, copying, and pasting

Without a selection, these shortcuts act on the whole line:

| Keys          | Action                                           |
| ------------- | ------------------------------------------------ |
| ++control+k++ | Cuts the line.                                   |
| ++alt+6++     | Copies the line.                                 |
| ++control+u++ | Pastes at the position of the cursor.            |
| ++alt+t++     | Cuts from the cursor to the **end of the file**. |
| ++alt+u++     | Undoes the last action.                          |
| ++alt+e++     | Redoes the last undone action.                   |

To cut or copy several lines, press ++control+k++ or ++alt+6++ several times in a row: `nano` keeps them all, and ++control+u++ pastes them together. A single ++alt+u++ also brings back all the lines cut this way.

To act on a part of the text only, select it first:

1. Move the cursor to the beginning of the text.
2. Press ++alt+a++ to start the selection.
3. Extend the selection with the arrow keys.
4. Press ++control+k++ to cut, or ++alt+6++ to copy.

Press ++alt+a++ again to cancel the selection. Do it before saving: otherwise, ++control+o++ offers to save only the selected text.

## Commenting out and indenting

These shortcuts are useful in scripts and configuration files. They act on the current line, or on all the selected lines:

| Keys        | Action                                                    |
| ----------- | --------------------------------------------------------- |
| ++alt+3++   | Comments out the line with a `#`, or removes the comment. |
| ++alt+"}"++ | Indents the line.                                         |
| ++alt+"{"++ | Removes one level of indentation.                         |

!!! Note

    `nano` chooses the comment character from the type of the file, and uses `#` if it does not know the type.

## Searching and replacing

| Keys          | Action                                 |
| ------------- | -------------------------------------- |
| ++control+w++ | Searches for a string from the cursor. |
| ++alt+w++     | Finds the next matching string.        |
| ++alt+r++     | Replaces a string.                     |

When `nano` reaches the end of the file, it continues from the beginning. The search ignores the case by default.

To replace a string:

1. Press ++alt+r++.
2. Type the string to search for, then press ++enter++.
3. Type the new string, then press ++enter++.
4. `nano` stops at each occurrence: press ++"y"++ to replace it, ++"n"++ to skip it, or ++"a"++ to replace them all.

There is no special character to worry about: a path such as `/etc/hosts` is typed as it is.

## Saving and exiting

| Keys          | Action                                                                |
| ------------- | --------------------------------------------------------------------- |
| ++control+o++ | Asks for the name of the file, then saves it. Confirm with ++enter++. |
| ++control+s++ | Saves the file directly, without any question.                        |
| ++control+x++ | Exits.                                                                |

To save under another name, press ++control+o++, change the name, and then press ++enter++. `nano` asks `Save file under DIFFERENT NAME?`: press ++"y"++ to confirm.

If there are unsaved changes, ++control+x++ asks `Save modified buffer?`:

* ++"y"++ saves the file and exits, after you confirm the name with ++enter++;
* ++"n"++ exits **without saving**;
* ++control+c++ returns to the text.

!!! Warning

    If you do not have the right to modify the file, `nano` opens it anyway, but displays `File '/etc/hosts' is unwritable`. You can type, but when you save, the `Permission denied` error is displayed.

    To keep your work, press ++control+o++ and save a copy in your home directory.

!!! Note

    If the connection is lost, `nano` saves your changes in a new file, with `.save` at the end of its name: `file.save`. If the power fails, the unsaved changes are lost: save your work regularly.

## Configuring `nano`

`nano` reads the `~/.nanorc` file in the user's home directory at each startup. Create it with... `nano`, of course:

```bash
nano ~/.nanorc
```

Here is an example, useful for YAML files, which do not accept tabs:

```text
set linenumbers
set autoindent
set tabsize 2
set tabstospaces
```

| Setting            | Description                                                |
| ------------------ | ---------------------------------------------------------- |
| `set linenumbers`  | Always shows the line numbers.                             |
| `set autoindent`   | Gives a new line the same indentation as the previous one. |
| `set tabsize 2`    | Sets the width of a tab to two columns.                    |
| `set tabstospaces` | Inserts spaces when you press the ++tab++ key.             |

### Default editor

Some commands open an editor by themselves, and it is often VI. They read the `EDITOR` variable to know which one you prefer. To choose `nano`, add this line at the end of your `~/.bashrc` file:

```bash
export EDITOR=nano
```

The change applies to the next terminals that you open.

## From VI to nano

| Action              | VI                      | nano                            |
| ------------------- | ----------------------- | ------------------------------- |
| Insert text         | ++"i"++                 | Type directly.                  |
| Save                | `:w`                    | ++control+o++, then ++enter++   |
| Exit without saving | `:q!`                   | ++control+x++, then ++"n"++     |
| Cut a line          | ++"d"++ ++"d"++         | ++control+k++                   |
| Copy a line         | ++"y"++ ++"y"++         | ++alt+6++                       |
| Paste               | ++"p"++                 | ++control+u++                   |
| Undo                | ++"u"++                 | ++alt+u++                       |
| Search              | `/string`               | ++control+w++                   |
| Replace             | `:% s/search/replace/g` | ++alt+r++, then ++"a"++         |
| Go to line 42       | `42` ++g++              | ++alt+g++, `42`, then ++enter++ |

## Practical exercise

This is the same exercise as in the VI chapter. If you have done both, you can choose your side.

You will work on a copy of the `/etc/passwd` file, so there is no risk for the system.

1. Copy the file with `cp /etc/passwd ~/users.txt`, then open the copy with `nano` and display the line numbers.
2. Go to the end of the file, then to line 3, and then back to the beginning.
3. Copy the first line, and paste it at the end of the file.
4. On this new line, replace the first word, `root`, with `student`.
5. Cut lines 2 to 4, and then undo this action.
6. Replace `/bin/bash` with `/bin/sh` in the whole file.
7. Insert a new first line that contains `# My copy of the users`.
8. Save without exiting.
9. Cut everything, and then exit without saving.

Check your work: the first command displays your comment, the second one displays the `student` line, and the third one displays `0`.

```bash
head -n 1 ~/users.txt
tail -n 1 ~/users.txt
grep -c "/bin/bash" ~/users.txt
```

### Solution

| Step | Keys or commands                                                          |
| ---- | ------------------------------------------------------------------------- |
| 1    | `nano -l ~/users.txt`                                                     |
| 2    | ++control+end++, then ++alt+g++, `3`, ++enter++, then ++control+home++    |
| 3    | ++alt+6++, then ++control+end++, then ++control+u++                       |
| 4    | ++arrow-up++, then ++delete++ four times, then type `student`             |
| 5    | ++alt+g++, `2`, ++enter++, then ++control+k++ three times, then ++alt+u++ |
| 6    | ++alt+r++, `/bin/bash`, ++enter++, `/bin/sh`, ++enter++, then ++"a"++     |
| 7    | ++control+home++, type the comment, then ++enter++                        |
| 8    | ++control+o++, then ++enter++                                             |
| 9    | ++control+home++, then ++alt+t++, then ++control+x++, then ++"n"++        |

## Check your Knowledge

:heavy_check_mark: What does `^X` mean at the bottom of the screen?

* [ ] Type `^`, then `X`  
* [ ] Press ++control+x++  
* [ ] The treasure is buried here  

:heavy_check_mark: Which keys copy a line, without cutting it?

* [ ] ++control+c++  
* [ ] ++control+k++  
* [ ] ++alt+6++  

:heavy_check_mark: Which keys paste the text?

* [ ] ++control+u++  
* [ ] ++control+v++  
* [ ] ++control+p++  

:heavy_check_mark: How do you exit without saving?

* [ ] `:q!`, out of habit  
* [ ] ++control+x++, then ++"n"++  
* [ ] ++control+x++, then ++"y"++  

:heavy_check_mark: A script fails at line 42. How do you open it at this line?

* [ ] `nano -42 script.sh`  
* [ ] `nano script.sh`, then ++arrow-down++ and a lot of patience  
* [ ] `nano +42 script.sh`  

:heavy_check_mark: `nano` displays `File '/etc/hosts' is unwritable`. What does it mean?

* [ ] The disk is full  
* [ ] You do not have the right to modify this file  
* [ ] The file is badly written  
