---
title: Git merge conflicts
author: tianci li
contributors: Steven Spencer, Serge Croisé 
update: 2026-12-02
---

## Overview

Here you will learn how to resolve content conflicts that occur when performing merge operations in Git.

## Demonstrate merge conflicts in the local repository

**Step 1: Create a new branch on the latest commit record of the master branch**

```
PS > cd E:\git-test\

PS > git branch
* master

PS > git log --oneline
41342af (HEAD -> master) Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt

PS > ls

    Directory:E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a---           2026/12/1    19:18             11 start.log
-a---           2026/12/1    18:19             12 Tmp-File.txt

PS > git switch -c features 41342af
Switched to a new branch 'features'
```

**Step 2: Add the file error.log under the features branch**

```
PS > New-Item error.log

# In PowerShell, "`n" represents a line break
PS > echo "Windows`nGNU/Linux`nMacos" > error.log

PS > cat .\error.log
Windows
GNU/Linux
Macos

PS > git add ./

PS > git commit -m "Add three lines of content to the new file error.log"
[features 3a45dc3] Add three lines of content to the new file error.log
 1 file changed, 3 insertions(+)
 create mode 100644 error.log
```

**Step 3: Add a file with the same name in the master branch and have different content on the second line**

```
PS > git switch master

PS > New-Item error.log

PS > echo "Windows`nRockyLinux`nMacos" > error.log

PS > cat .\error.log
Windows
RockyLinux
Macos

PS > git add ./

PS > git commit -m "Add content to the new file error.log"
[master 986c763] Add content to the new file error.log
 1 file changed, 3 insertions(+)
 create mode 100644 error.log
```

**Step 4: Merge modifications from the features branch onto the master branch**

```
PS > git switch master

PS > git merge features
Auto-merging error.log
CONFLICT (add/add): Merge conflict in error.log
Automatic merge failed; fix conflicts and then commit the result.

PS > cat .\error.log
Windows
<<<<<<< HEAD
RockyLinux
=======
GNU/Linux
>>>>>>> features
Macos
```

As shown in the file content:

- Separate the modified content of two branches with "=========="
- Use "<<<<<<<" to indicate the target branch
- Use ">>>>>>>" to indicate the source branch

**Step 5: Manually resolve the conflicts that arise during the merge process**

Suppose I were the project leader; I would consider both branches' modifications to the same file to be reasonable:

```
# Use the relevant text editor to make modifications, and the corresponding file content is:
PS > cat .\error.log
Windows
RockyLinux
GNU/Linux
Macos

PS > git status
On branch master
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
        both added:      error.log

no changes added to commit (use "git add" and/or "git commit -a")

PS > git add ./

PS > git commit -m "Manually resolve the merge conflict of error.log and retain the modifications of each branch"
[master db409da] Manually resolve the merge conflict of error.log and retain the modifications of each branch

PS > git status
On branch master
nothing to commit, working tree clean

PS > cat .\error.log
Windows
RockyLinux
GNU/Linux
Macos

PS > git log --oneline
db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
986c763 Add content to the new file error.log
3a45dc3 (features) Add three lines of content to the new file error.log
41342af Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```

**Step 6: Delete the source branch that is no longer needed**

```
PS > git branch -d features
Deleted branch features (was 3a45dc3).

PS > git branch
* master
```
