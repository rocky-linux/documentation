---
title: Git branch management
author: tianci li
contributors: Steven Spencer, Serge Croisé 
update: 2026-12-01
---

## Overview

As stated in an earlier document, under normal circumstances, the HEAD dynamic pointer points to the branch pointer, which in turn points to the latest commit record.

```text
HEAD (Dynamic pointer)
  │
  ▼
[master] (Branch pointer)
  │
  ▼
Commit C3 (Latest commit record)
```

!!! info "Notes:"

    1. HEAD points to the master branch. On disk, specifically in the file `.git\HEAD` in the project directory, its content is `ref: refs/heads/master`.
    2. The master branch pointer points to the latest commit. On disk, specifically in the file `.git/refs/heads/master` in the project directory, it contains the specific commit ID.
    3. After you commit C4 on top of C3, the master branch pointer moves to C4, and HEAD points to C4 indirectly through master.

Git branches are lightweight pointers, not code replicas, so they have low overhead and are easy to manage.

As one of the core features of Git, the advantages of branching include:

- **Efficient collaboration** - Each developer or development team maintains a dedicated branch and merges it into the mainline branch when the changes are ready.
- **Risk isolation** - Each developer or development team debugs and modifies the code on their own dedicated branch without disrupting business operations.
- **Parallel development** - Large, complex business systems typically consist of multiple core modules. Git branching allows you to develop multiple features or modules in parallel without interfering with one another.

When multiple branches modify the same location in the same file, conflicts are likely, requiring the project manager to resolve them manually. This document covers only Git branch management. The next document explains how conflicts occur and how to resolve them manually.

Most developers use Git with branches such as:

- `master`
- `develop`
- `release`
- `features`

## Related commands

The commonly used commands involved include:

- `git branch` - Creation, deletion, and viewing of branches
- `git switch` - Switching branches in the new version of Git
- `git checkout` - Switching branches in the old version of Git

### `git branch`

1. **View all branches of the local repository**

    ```text
    PS > git branch
    * master
    new-b
    ```

    Use `*` to indicate which branch Git is currently on.

2. **View all branches of the remote repository**

    ```text
    PS > git branch -r
    ```

3. **View all branches of local and remote repositories**

    ```text
    PS > git branch -a
    ```

4. **Create a new branch**

    ```text
    PS > git branch
    * master
    new-b

    PS > git log --oneline
    cf27112 (HEAD -> master) rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt
    ```

    Assuming you need to create a new branch on the `cf27112` commit record:

    ```text
    PS > git branch b1 cf27112

    PS > git switch b1
    Switched to branch 'b1'

    PS > git log --oneline
    cf27112 (HEAD -> b1, master) rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt
    ```

5. **Delete one or more branches**

   
    The operation of deleting a branch involves the following two options:

    - `-d` - You must merge the corresponding branch into the target branch before using this option to delete it. Supports deleting multiple branches in a single command.
    - `-D` - Force deletion of the corresponding branch without merging it into the target branch. Supports deleting multiple branches in a single command.

    ```text
    PS > git branch -d <branch-name> ...

    PS > git branch -D <branch-name> ...
    ```

### `git switch`

1. Switch branch

    ```text
    PS > git switch <Branch-Name>
    ```

2. Switch to a new branch while creating it

    ```text
    PS > git switch -c <Branch-Name>
    ```

    As mentioned in the earlier document:

    > HEAD points to a new branch pointer, which in turn points to the latest commit. At this point, HEAD still indirectly points to the latest commit record through the branch pointer.

### `git checkout`

1. Switch branch

    ```text
    PS > git checkout <Branch-Name>
    ```

2. Switch to a new branch while creating it

    ```text
    PS > git checkout -b <Branch-Name>
    ```

### Usage example

Delete the demonstrated branch and only keep the master branch:

```text
PS > git branch
* b1
  master
  new-b

PS > git switch master
Switched to branch 'master'

PS > git branch -D b1 new-b
Deleted branch b1 (was cf27112).
Deleted branch new-b (was e34355a).
```

The following demonstrates the complete process from branch creation and merging to deletion.

```text
PS > git log --oneline
cf27112 (HEAD -> master) rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt

PS > git switch -c dev cf27112
Switched to a new branch 'dev'

PS > git branch
* dev
  master

PS > git log --oneline
cf27112 (HEAD -> dev, master) rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt

# Create a new file on the dev branch and write the file content into it
PS > new-Item start.log
PS > echo "GNU/Linux" > .\start.log

PS > git switch master
Switched to branch 'master'

# Files created in other branches can also be displayed on the master branch
PS > ls

    Directory:E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a---           2026/12/1    19:00             11 start.log
-a---           2026/12/1    18:19             12 Tmp-File.txt

# In the current two branches, the file is in the "Untracked" state.
PS > git status
On branch master
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        start.log

nothing added to commit but untracked files present (use "git add" to track)

PS > git switch dev && git status
Switched to branch 'dev'
On branch dev
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        start.log

nothing added to commit but untracked files present (use "git add" to track)
```

Perform a commit operation on the dev branch:

```text
PS > git switch dev

PS > git add ./

PS > git commit -m "Create start.log file"
[dev 41342af] Create start.log file
 1 file changed, 1 insertion(+)
 create mode 100644 start.log
```

If dev performs a commit operation, the status of the master branch is:

```text
PS > git switch master
Switched to branch 'master'

PS > git status
On branch master
nothing to commit, working tree clean
```

Merge the modifications on the dev branch into the master branch:

```text
# The merging method used here is "merge", and there is another type called "rebase" for merging
PS > git switch master

PS > git merge dev
Updating cf27112..41342af
Fast-forward
 start.log | 1 +
 1 file changed, 1 insertion(+)
 create mode 100644 start.log

PS > ls

    Directory:E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a---           2026/12/1    19:18             11 start.log
-a---           2026/12/1    18:19             12 Tmp-File.txt

PS > cat .\start.log
GNU/Linux
```

Since you have successfully merged the dev branch into the master branch, the dev branch is no longer needed:

```text
PS > git branch -d dev
Deleted branch dev (was 41342af).

PS > git log --oneline
41342af (HEAD -> master) Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```

When using the "merge" merge method, the source branch provides the modifications, while the target branch receives them. In other words, you need to switch to the target branch first before you can perform the merge operation in the next step.

- Source branch - To avoid ambiguity and confusion, the recommendation is that you should not use the term "downstream branch".
- Target branch - To avoid ambiguity and confusion, the recommendation is that you should not use the term "upstream branch".
