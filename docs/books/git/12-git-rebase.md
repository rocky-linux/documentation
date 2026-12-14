---
title: The rebase feature in Git
author: tianci li
contributors: Steven Spencer, Serge Croisé 
update: 2026-12-06
---

## Overview

The "[Git branch management](./07-git-branch-management.md)" document mentions that there are two ways to merge content in Git:

* **"merge"** - When using the "merge" merging method, you call the branch that provides modifications the source branch, while the branch that receives modifications is the target branch. So, you need to first switch to the target branch before you can perform the merge operation for the next step. Note that, when you have a successful merge, there is a commit record generated
* **"rebase"** - The commit records have been completely rewritten and the baseline has been reset. When using this method, you need to first switch to the source branch that provides the modifications, and then perform the merge operation

!!! tip "Friendly Reminder"

    Public repositories mostly use the "merge" method for merging, while private repositories use the "rebase" method in a few cases. Regardless of which method is used, it depends on the conventions followed by the project itself.

Terminology specification:

* Source branch - To avoid ambiguity and confusion, the author recommends that you should not use the term "downstream branch"
* Target branch - To avoid ambiguity and confusion, the author recommends that you should not use the term "upstream branch"

## "merge" vs "rebase"

### "merge"

The Git diagram is shown below:

```mermaid
---
title: Example Git diagram
config:
  logLevel: 'debug'
  theme: 'base'
---

gitGraph
commit id: "C1"
commit id: "C2"
branch dev

switch main
commit id: "C3"
branch bug

switch dev
commit
commit

switch bug
commit
commit

switch main
merge dev id: "C4" type: HIGHLIGHT
merge bug id: "C5" type: HIGHLIGHT
commit id: "C6" tag: "GA V-1.0.0"
```

Advantages of "merge": 

1. It will not modify any existing commit records
2. Keep the full commit history
3. Can quickly resolve and locate when encountering merge conflicts
4. Audit-friendly
5. Safer and more friendly for beginners

Disadvantages of "merge":

1. The output of `git log` is like multiple thin ropes intertwined together, making it require more time and effort to read and investigate.

### "rebase"

Using the sandbox module of [this web tool](https://learngitbranching.js.org/?locale=en_US&NODEMO=), you can quickly understand "rebase":

![Learn Git 01](./images/learn-git-01.png)

Notes:

* The main branch initially has two commit records, C0 and C1
* Create a new "dev" branch on C1
* Switch to the "dev" branch and commit a C2 record
* Switch to the "main" branch and commit a C3 record
* Switch to the source branch "dev" and perform `git rebase main` operation
* `git rebase main` indicates that the use of the "main" branch as the base branch
* `C2'` represents a copy of C2

The current issue is that the "main" branch does not point to the `C2'` commit record. Just reset the base branch:

```
git switch main && git rebase dev
```

![Learn Git 02](./images/learn-git-02.png)

Advantages of "rebase": 

1. The output of `git log` is a straight line, without any unnecessary confusing content
2. Compared to "merge", "rebase" has no extra merge commit records
3. The output of the related commands will be more concise and easier to search

Disadvantages of "rebase":

1. Raised higher requirements for the team's Git skills
2. Incorrect use of `git rebase` can disrupt the entire team's project collaboration
3. You must resolve conflicts commit-by-commit. If multiple commits touch the same files, you might face repeated conflicts, whereas "merge" resolves them all at once
4. Loss of historical timeline, that is, it cannot intuitively reflect the true chronological order in which the code was originally written

#### Multi-branch sequential execution "rebase"

The requirements are as follows:

* All branches must use the "main" branch as the baseline branch
* You cannot change the order of commits, that is, run`` `git rebase` in the chronological order of the commits

![Learn Git 03](./images/learn-git-03.png)

Less error prone method:

```
git switch bugFix 

git rebase main

git switch side 

git rebase bugFix

git switch another 

git rebase side

git switch main 

git rebase another
```

Concise method:

```
git rebase main bugFix

git rebase bugFix side

git rebase side another

git rebase another main
```

## Resolve content conflicts

Just as with the "merge" method, you also need to handle conflicts when using the "rebase" method. You have three options to resolve content conflicts:

1. Run `git rebase --abort` to cancel the rebase operation (that is, to restore the branch state to before `git rebase`)
2. Manually resolve content conflicts
3. Run `git rebase --skip` to skip conflicting commits, should use this method with caution

Demonstrate the occurrence of content conflicts in the local repository.

```
PS > cd E:\git-test\

PS > git log --oneline
db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
986c763 Add content to the new file error.log
3a45dc3 Add three lines of content to the new file error.log
41342af Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt

PS > git branch bug db409da

PS > git switch bug

PS > echo "2025-12-02`nSystemV`n2025-12-06" >> init.log

PS > cat .\init.log
2025-12-02
SystemV
2025-12-06

PS > git add ./

PS > git commit -m "Create the init.log file and write the content"

# Create a file with the same name in the master branch, but the content of the second line is different
PS > git switch master

PS > echo "2025-12-02`nSystemd`n2025-12-06" >> init.log

PS > git add ./

PS > git commit -m "Create new file init.log"
```

Execute the `git rebase` command:

```
PS > git switch bug

# Content conflict occurred
PS > git rebase master
CONFLICT (add/add): Merge conflict in init.log
error: could not apply ad16b3f... Create the init.log file and write the content
hint: Resolve all conflicts manually, mark them as resolved with
hint: "git add/rm <conflicted_files>", then run "git rebase --continue".
hint: You can instead skip this commit: run "git rebase --skip".
hint: To abort and get back to the state before "git rebase", run "git rebase --abort".
hint: Disable this message with "git config set advice.mergeConflict false"
Could not apply ad16b3f... # Create the init.log file and write the content

PS > cat .\init.log
2025-12-02
<<<<<<< HEAD
Systemd
=======
SystemV
>>>>>>> ad16b3f (Create the init.log file and write the content)
2025-12-06

# Manually resolve content conflicts:
PS > cat .\init.log
2025-12-02
Systemd
SystemV
2025-12-06

PS > git add ./

PS > git rebase --continue
[detached HEAD 55ca79c] Create the init.log file and write the content
 1 file changed, 1 insertion(+)
Successfully rebased and updated refs/heads/bug.

PS > git log --oneline
55ca79c (HEAD -> bug) Create the init.log file and write the content
149670b (master) Create new file init.log
db409da Manually resolve the merge conflict of error.log and retain the modifications of each branch
986c763 Add content to the new file error.log
3a45dc3 Add three lines of content to the new file error.log
41342af Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```
