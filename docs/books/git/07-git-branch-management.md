---
title: Git branch management
author: tianci li
contributors: 
update: 2026-12-01
---

## Overview

As stated in the previous document, under normal circumstances, the HEAD dynamic pointer will point to the branch pointer, which will point to the latest commit record.

```
HEAD (Dynamic pointer)
  │
  ▼
[master] (Branch pointer)
  │
  ▼
Commit C3 (Latest commit record)
```

Notes:

1. HEAD points to the master branch. On the disk, specifically referring to the file `.git\HEAD` in the project directory, its content is `ref: refs/heads/master`
2. The branch pointer of the master branch points to the latest commit record. On the disk, specifically referring to the file `.git/refs/heads/master` in the project directory, its content is the specific commit ID
3. After committing C4 on C3, the master branch pointer will be updated to C4, and HEAD will still indirectly point to C4 through the branch pointer

Git branches are essentially lightweight pointers that are not code replicas, resulting in low performance overhead and easy management.

As one of the core features of Git, the advantages of branching include:

* **Efficient collaboration** - Each developer or each development team maintains their own dedicated branch, and finally the modified results of these branches are merged into the mainline branch
* **Risk isolation** - Each developer or each development team performs debugging and modification operations on their own dedicated branch, without affecting the actual operation of the business
* **Parallel development** - The large and complex business systems usually have multiple core modules. With the branching function of Git, multiple business functions or modules can be advanced simultaneously without interfering with each other

When multiple branches modify the same location in the same file, conflicts are highly likely to occur, requiring the project manager to resolve them manually. This document only covers the management of Git branches, and the occurrence of conflicts and how to manually resolve them will be explained in the next document.

Most developers use Git with branches like this:

* `master`
* `develop`
* `release`
* `features`

## Related commands

The commonly used commands involved include:

* `git branch` - Creation, deletion, and viewing of branches
* `git switch` - Switching branch in the new version of Git
* `git checkout` - Switching branch in the old version of Git

### `git branch`

1. **View all branches of the local repository**

    ```
    PS > git branch
    * master
    new-b
    ```

    Use `*` to indicate on which branch Git is currently located.

2. **View all branches of the remote repository**

    ```
    PS > git branch -r
    ```

3. **View all branches of local and remote repositories**

    ```
    PS > git branch -a
    ```

4. **Create a new branch**

    ```
    PS > git branch
    * master
    new-b

    PS > git log --oneline
    cf27112 (HEAD -> master) rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt
    ```

    Assuming you need to create a new branch on the `cf27112` commit record:

    ```
    PS > git branch b1 cf27112

    PS > git switch b1
    Switched to branch 'b1'

    PS > git log --oneline
    cf27112 (HEAD -> b1, master) rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt
    ```

5. Delete one or more branches


    The operation of deleting a branch involves the following two options:

    * `-d` - The corresponding branch must be merged into the target branch before this option can be used for deletion. Support deleting multiple branches on a single command
    * `-D` - Force deletion of the corresponding branch regardless of whether it is merged into the target branch or not. Support deleting multiple branches on a single command
    
    ```
    PS > git branch -d <branch-name> ...

    PS > git branch -D <branch-name> ...
    ```

### `git switch`

1. Switch branch

    ```
    PS > git switch <Branch-Name>
    ```

2. Switch to a new branch while creating it

    ```
    PS > git switch -c <Branch-Name>
    ```

    As mentioned in the previous document:

    > HEAD points to a new branch pointer, which in turn points to the latest commit. At this point, HEAD still indirectly points to the latest commit record through the branch pointer.

### `git checkout`

1. Switch branch

    ```
    PS > git checkout <Branch-Name>
    ```

2. Switch to a new branch while creating it

    ```
    PS > git checkout -b <Branch-Name>
    ```

### Usage example

Delete the demonstrated branch and only keep the master branch:

```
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

The following demonstrates the complete process from branch creation, merging to deletion.

```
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

# In the current two branches, the status of the file is in the "Untracked" state.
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

```
PS > git switch dev

PS > git add ./

PS > git commmit -m "Create start.log file"
[dev 41342af] Create start.log file
 1 file changed, 1 insertion(+)
 create mode 100644 start.log
```

If dev performs a commit operation, the status of the master branch is:

```
PS > git switch master
Switched to branch 'master'

PS > git status
On branch master
nothing to commit, working tree clean
```

Merge the modifications on the dev branch into the master branch:

```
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

Since the modification operation of the dev branch has been merged into the master branch, the dev branch is no longer needed:

```
PS > git branch -d dev
Deleted branch dev (was 41342af).

PS > git log --oneline
41342af (HEAD -> master) Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```

When using the "merge" merging method, the branch that provides modifications is called the source branch, while the branch that receives modifications is called the target branch. In other words, you need to first switch to the target branch before you can perform the merge operation for the next step.

* Source branch - To avoid ambiguity and confusion, it is recommended that the term "downstream branch" should not be used
* Target branch - To avoid ambiguity and confusion, it is recommended that the term "upstream branch" should not be used
