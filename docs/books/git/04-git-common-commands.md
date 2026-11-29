---
title: The basic usage commands of Git
author: tianci li
contributors: 
update: 2026-11-29
---

## File Status

Before officially using Git related commands, it is necessary for readers to understand the file status in Git:

```mermaid
stateDiagram-v2
direction LR

classDef color1 fill:#E0E0E0
classDef color2 fill:#00CCCC
classDef color3 fill:#FFFF33
classDef color4 fill:#FF6666

state "Untracked" as s1
state "Unmodified" as s2
state "Modified" as s3
state "Staged" as s4

s1 --> s4: Add the file
s2 --> s3: Edit the file
s3 --> s4: Stage the file
s2 --> s1: Remove the file
s4 --> s2: Commit

class s1 color1
class s2 color2
class s3 color3
class s4 color4
```

* **Untracked** - One or more files are stored in the Git project directory but are not recognized or tracked by Git. You can use `git add` to change the status of these files to "Staged".
* **Unmodified** - One or more files have been recognized and tracked by Git, but their file contents have not been modified. If the file content of one or more files is modified, their status will change to "Modified".
* **Modified** - The file content of one or more files has been modified. You can use `git restore` to undo the modifications made.
* **Staged** - One or more file modifications are temporarily stored in a temporary area. You can use the `git commit` command to change the status of these files to "Unmodified". For newly tracked files, you can use `git rm --cached` to change the status of these files to "Untracked".

For those who are not familiar with Git, these contents may not be easy to understand. The author uses the following examples to illustrate.

## Command Description

* `git add` - Store newly added files or modifications to existing files in the temporary storage area
* `git status` - View the status of files in the current project directory
* `git commit` - Commit to local repository
* `git rm` - Delete files from the workspace or temporary storage area
* `git log` - Query log content other than version rollback

## File Status Demonstration

In the previous document, the author used E:\git-test\ as the Git project directory.

In Power Shell, `new-Item` represents creating a file with blank content, partially similar to the `touch` command in GNU/Linux. Add a new file to the project directory, and the file status is "Untracked" at this time:

```
PS > cd E:\git-test\

PS > new-Item tmp-file.txt

    Directory: E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a---            2025/3/1    10:48              0 tmp-file.txt

PS > git status
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        tmp-file.txt

nothing added to commit but untracked files present (use "git add" to track)
```

As shown in the output text information:

* Currently on the master branch
* The status of the newly added file is "Untracked"

Save the file to the temporary storage area and change the file status to "Staged":

```
PS > git add ./

PS > git status
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   tmp-file.txt
```

!!! tip "Friendly Reminder"

    There are two path reference symbols in GNU/Linux and Windows:

    - `.` - Indicates referencing the current directory
    - `..` - Indicate the higher-level directory that references the current directory

At this point, the status of **tmp-file.txt** is "Staged". As needed, you can use `git rm --cached` to change the file status to "Untracked", or use `git commit` to change the file status to "Unmodified".

```
PS > git commit -m "Create a new blank file tmp-file.txt"
[master (root-commit) 8d28ba6] Create a new blank file tmp-file.txt
 1 file changed, 0 insertions(+), 0 deletions(-)
 create mode 100644 tmp-file.txt

PS > git status
On branch master
nothing to commit, working tree clean
```

If the content of the **tmp-file.txt** file is modified, it will change from the "Unmodified" state to the "Modified" state:

```
PS > echo "This is a text content" > E:\git-test\tmp-file.txt

PS > git status
On branch master
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   tmp-file.txt

no changes added to commit (use "git add" and/or "git commit -a")
```

As needed, you can use `git add` to keep the modified content in the temporary storage area, or use `git restore` to undo the modifications:

```
PS > git restore .\tmp-file.txt

PS > cat .\tmp-file.txt

PS > git status
On branch master
nothing to commit, working tree clean
```

Notes:

- Considering that most people use Windows OS, this document prioritizes using Windows OS as a demonstration. If using GNU/Linux, the specific operation is also similar
- In Windows, you can use either a forward slash (`/`) to represent a path or a backward slash (`\`) to represent a path
- The Windows Power Shell, like Bash, supports command alias functionality, such as the example `cat` (`Get-Content`) and `echo` (`Write-Output`) commands
- Windows' Power Shell does not distinguish between uppercase and lowercase commands

!!! question "Path to local repository"

    Although I performed a `git commit` operation, I did not see any other files in the project directory. Did I execute it incorrectly? Did not. The local repository is located in the **.git** hidden directory of the project directory.

## Other common operations

### Modify the last commit

If after executing a `git commit`, you find that some files have not yet been committed or the information for the previous commit was written incorrectly, you can use the `--amend` option to recommit:

```
PS > git commit --amend -m "The commit information to be entered"
```

Regarding the writing error of commit information:

* Since the last commit, no modifications have been made. Using `git commit --amend -m "new commit"` directly will keep the snapshot unchanged and only modify the commit information

If some files are omitted during the commit operation, please follow the steps below to proceed:

```
PS > git commit -m 'initial commit'

PS > git add forgotten_file

PS > git commit --amend -m "new commit"
```

Although two commit operations were executed, only one commit information will be recorded in the log.

### Delete

The relevant usage is:

```
git rm [ optinons ] FILE ...
```

Delete the file from the working area or the staging area. If it is a recursive operation, the `-r` option needs to be added. If you only want to delete the files in the staging area, use `git rm --cached FILE ...`.

### File or directory renaming

!!! tip "Friendly Reminder"

    You should use `git mv` to rename files or directories instead of using the `mv` command in Power Shell or Bash.

Correct file renaming:

```
PS > echo "First Line" > .\tmp-file.txt

PS > git add ./

PS > git commit -m "First commit"
[master 155e16e] First commit
 1 file changed, 1 insertion(+)

PS > git mv .\tmp-file.txt .\Tmp-File.txt

PS > git status
On branch master
Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
        renamed:    tmp-file.txt -> Tmp-File.txt
```

According to the output information, the renamed file is in the "Staged" state.

Commit to local repository:

```
PS > git commit -m "Rename tmp-file.txt to Tmp-File.txt"
[master 8b8f0d4] Rename tmp-file.txt to Tmp-File.txt
 1 file changed, 0 insertions(+), 0 deletions(-)
 rename tmp-file.txt => Tmp-File.txt (100%)
```

Assuming the commit information is written incorrectly this time:

```
PS > git commit --amend -m "rename"
[master cf27112] rename
 Date: Sun Nov 29 13:36:16 2026 +0800
 1 file changed, 0 insertions(+), 0 deletions(-)
 rename tmp-file.txt => Tmp-File.txt (100%)
```

View log records:

```
PS > git log --oneline
cf27112 (HEAD -> master) rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```
