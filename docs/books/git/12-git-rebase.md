---
title: Rebasing in Git
author: tianci li
contributors: Steven Spencer, Serge Croisé, Ganna Zhyrnova 
update: 2026-12-06
---

## Overview

As described in [Git branch management](./07-git-branch-management.md), Git provides two common methods for integrating changes from one branch into another:

* **"merge"** - Combines changes from the source branch into the target branch. Before you run `git merge`, switch to the target branch. Git preserves the existing commit history and creates a merge commit unless it performs a fast-forward merge.
* **"rebase"** - Reapplies commits from the source branch on top of the target branch. Before you run `git rebase`, switch to the source branch. Git creates new commits with new commit IDs to reflect the updated branch history.

!!! tip "Choose an integration method"

    Follow your project's contribution guidelines when choosing between `git merge` and `git rebase`.

This guide uses the following terminology:

* Source branch - The branch that contains the changes you want to integrate.
* Target branch - The branch into which you want to integrate the changes.

To avoid confusion, this guide uses source branch and target branch instead of downstream branch and upstream branch.

## "merge" vs "rebase"

### "merge"

The following diagram illustrates how Git merges the `dev` and `bug` branches into the `main` branch:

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

Advantages of merging:

- Preserves existing commits and their IDs.
- Retains the complete commit history and branch structure.
- Allows you to resolve conflicts in a single merge operation.
- Makes it easier to audit changes and trace their origins.
- Provides a straightforward workflow for beginners.

Disadvantages of merging:

Multiple merge commits can make the commit history more complex and difficult to navigate, especially when several developers work on different branches simultaneously.

### "rebase"

You can use the sandbox mode in [this web tool](https://learngitbranching.js.org/?locale=en_US&NODEMO=) to explore how rebasing works.

![Learn Git 01](./images/learn-git-01.png)

The main branch initially contains two commits, C0 and C1.

To reproduce the example, follow these steps:
1. Create a new branch named dev at commit C1.
2. Switch to the dev branch and create commit C2.
3. Switch to the main branch and create commit C3.
4. Switch back to the dev branch.
5. Run git rebase main to reapply the changes from C2 on top of C3.
Git uses main as the new base for the dev branch and creates a new commit, C2', that contains the changes from C2.

At this point, the dev branch points to C2', while the main branch still points to C3.

To move the main branch forward to C2', run the following commands:

```
git switch main
git rebase dev
```

![Learn Git 02](./images/learn-git-02.png)

Advantages of rebasing

- Creates a linear commit history that makes the output of git log easier to read.
- Avoids additional merge commits in a standard rebase workflow.
- Makes it easier to search the commit history and trace individual changes.
- 
Disadvantages of rebasing

- Requires a better understanding of Git and commit history.
- Can disrupt team collaboration if you rewrite commits that other contributors rely on.
- May require you to resolve conflicts multiple times if several commits modify the same lines.
- Can make it difficult to reconstruct the original branch structure and sequence of development.

#### Rebase multiple branches in sequence

In this example, you need to integrate changes from multiple branches while meeting the following requirements:
- Use `main` as the starting point for the combined commit history.
- Preserve the intended order of changes by rebasing the branches in the following sequence: `bugFix`, `side`, and `another`.

![Learn Git 03](./images/learn-git-03.png)

**Method 1:** Switch branches explicitly

Switch to each branch before you rebase it onto the preceding branch.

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

**Method 2:** Specify both branches in the rebase command

You can simplify the procedure by specifying both the new base and the branch you want to rebase in a single command.

```
git rebase main bugFix
git rebase bugFix side
git rebase side another
git rebase another main
```

Both methods produce the same result in this example.

## Resolve conflicts during a rebase

Git may encounter conflicts when you rebase a branch. If Git cannot apply a commit automatically, it pauses the rebase and prompts you to resolve the conflict.

You have three options:
1. **Abort the rebase** – Run `git rebase --abort` to restore the branch to its state before you started the rebase.
2. **Resolve the conflicts manually** – Edit the affected files, stage your changes using git add, and run `git rebase --continue`.
3. **Skip the conflicting commit** – Run `git rebase --skip` to continue the rebase without applying the current commit.

## Create a conflict

The following example demonstrates how a conflict occurs when two branches contain files with the same name but different content.

Navigate to your local repository and review the commit history.

```text
PS > cd E:\git-test\
```

Example output:

```text
PS > git log --oneline
db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
986c763 Add content to the new file error.log
3a45dc3 Add three lines of content to the new file error.log
41342af Create start.log file
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```

Create a branch named bug at commit db409da and switch to it.

```
PS > git branch bug db409da
PS > git switch bug
```
Create the `init.log file` and add the following content:

```
PS > echo "2025-12-02`nSystemV`n2025-12-06" >> init.log
```

Expected output:

```
2025-12-02
SystemV
2025-12-06
```
Stage and commit your changes.

```
PS > git add ./
PS > git commit -m "Create the init.log file and write the content"
```

Switch to the master branch and create another init.log file. Replace SystemV with Systemd on the second line.

```
PS > git switch master
PS > echo "2025-12-02`nSystemd`n2025-12-06" >> init.log
```

Stage and commit your changes.

```
PS > git add ./
PS > git commit -m "Create new file init.log"
```

Rebase the branch
Switch to the bug branch and rebase it onto master.

```
PS > git switch bug
PS > git rebase master
```

Git detects a conflict because both branches independently added the init.log file with different content.

```
CONFLICT (add/add): Merge conflict in init.log
error: could not apply ad16b3f... Create the init.log file and write the content
hint: Resolve all conflicts manually, mark them as resolved with
hint: "git add/rm <conflicted_files>", then run "git rebase --continue".
hint: You can instead skip this commit: run "git rebase --skip".
hint: To abort and get back to the state before "git rebase", run "git rebase --abort".
hint: Disable this message with "git config set advice.mergeConflict false"
Could not apply ad16b3f... # Create the init.log file and write the content
```
Resolve the conflict manually
Review the contents of init.log.

```
PS > cat .\init.log
```
Git inserts conflict markers to identify the conflicting lines.
```
2025-12-02
<<<<<<< HEAD
Systemd
=======
SystemV
>>>>>>> ad16b3f (Create the init.log file and write the content)
2025-12-06
```

Open init.log in a text editor, remove the conflict markers, and keep the changes from both branches.

Save the file with the following content:

```
PS > cat .\init.log
2025-12-02
Systemd
SystemV
2025-12-06
```
Stage the updated file and continue the rebase.

```
PS > git add ./
PS > git rebase --continue
```
If Git opens a text editor, review the commit message, save your changes, and close the editor.

Git completes the rebase and displays a confirmation message.

```
[detached HEAD 55ca79c] Create the init.log file and write the content
 1 file changed, 1 insertion(+)
Successfully rebased and updated refs/heads/bug.
```

Verify the rebase
Run the following command to review the updated commit history:
```
PS > git log --oneline
```

Example output:
```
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

The bug branch now points to commit 55ca79c, which contains the resolved changes from both branches. The master branch still points to commit 149670b.
