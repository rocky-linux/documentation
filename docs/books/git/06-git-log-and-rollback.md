---
title: Log management and version rollback in Git
author: tianci li
contributors: Steven Spencer, Serge Croisé 
update: 2026-11-30
---

## commit ID

Before performing a version rollback operation in Git, readers need to understand the commit ID in Git.

**commit ID**: Every time the user successfully executes the `git commit` command, Git internally generates an ID as an identifier.

Simply put:

- Git will package all the information for this commit (including the code you changed, who committed it, when you committed it, and what the previous version was) together, and then use a special algorithm to calculate a unique string

You should note that in different open source communities or technical documents, the name of the commit ID varies:

- commit ID - Common name
- commit hash - Often used in technical documents
- commit sha - Often used in technical documents
- object ID (OID) - Developers often use this name when researching and learning Git source code
- object name - Commonly used in Git official documentation

The commit ID outputs a 40 digits hexadecimal string (corresponding to a 160 bit value) through Git's internal algorithm, such as `cf2711224e65d372584f66b0aaab2aaa3ab14c01`. In daily use, Git also allows the use of the first 7 or more characters as a short ID to reference a single commit.

```text
PS > cd E:\git-test\

PS > git log
commit cf2711224e65d372584f66b0aaab2aaa3ab14c01 (HEAD -> master)
Author: xxxx <xxxx@outlook.com>
Date:   Sun Nov 29 13:36:16 2026 +0800

    rename

commit 155e16ee6b14373384e0394afc1c89f349d49c6e
Author: xxxx <xxxx@outlook.com>
Date:   Sun Nov 29 13:31:56 2026 +0800

    First commit

commit 8d28ba63811c21759544e318af7849b30eaa3b9c
Author: xxxx <xxxx@outlook.com>
Date:   Sun Nov 29 12:12:58 2026 +0800

    Create a new blank file tmp-file.txt
```

## `git log` command

`git log` is a powerful command that you can use to:

```text
git log [<options>] [<revision-range>] [[--] <path>…​]
```

Common options include:

- `--oneline` - Single line display of information for each commit ID
- `-p` - Display the differences of each update in the form of patches
- `--stat` - Display statistical information on the number of rows added or removed after each commit
- `--no-merges` - Display the entire commit history, but skip merged records

### Filter log content based on specific criteria

1. **According to date and time**

    - `--before=<date>` - Display commit information before a specific date and time. For example `git log --before="2026-03-09 13:20:30"`
    - `--after=<date>` - Display commit information after a specific date and time.

    There are many supported date and time formats, in addition to "YYYY-MM-DD HH:MM:SS", relative time (such as "2 hours ago", '2 weeks ago'), UNIX timestamps in seconds, etc. are also supported, but they are rarely used.

2. **According to the displayed quantity**

    - `-n <number>` - Display the latest n records

3. **According to the author**

    - `--author=<pattern>` - Filter authors according to regular expressions, for example `git log --author="Frank Lee | Jack Chen" -E`
    - `--regexp-ignore-case` - Ignore case in regular expressions
    - `-E` - Enable extended regular expressions (ERE)

    By default, the `--author=<pattern>` option uses BRE (basic regular expression). To use ERE (extended regular expression), add the `-E` option.

4. **According to the commit information**

    - `--grep=<pattern>` - Filter commit information according to regular expressions
    - `--regexp-ignore-case` - Ignore case in regular expressions
    - `-E` - Enable extended regular expressions (ERE)

    By default, the `--grep=<pattern>` option uses BRE (basic regular expression). To use ERE (extended regular expression), add the `-E` option.

5. **According to specific files or directories**

    As is well known, in Bash, the `--` character can be used to indicate the end of command options, and this also applies to `git log` command, such as:

    ```text
    # View all log information in the public directory
    git log -- public/

    # View log information for multiple files
    git log -- tmp.text README.md
    ```

6. **According to the branch**

    The author has not yet explained the concept of Git branches. Here is a brief introduction:

    ```text
    # View the log information of the master branch
    git log master

    # View log information for multiple branches
    git log master dev
    ## Or
    git log --branches=master,dev
    ```

    Comparison of log records between branches:

    ```text
    # Reverse comparison: Display commit records that exist in the dev branch but have not yet been merged into the master. In other words, it displays the commit records in the dev branch that are not present in the master branch.
    git log master..dev

    # Symmetric comparison: Use three '...' to represent all submission records that do not overlap between two branches (i.e. unique submission records of the two branches)
    git log master...dev
    ```

7. **According to the string of adding or subtracting file content**

    - `-S <string>` - Accurately locate commit records, for example `git log -S "First Line"`
    - `--pickaxe-regex` - Treat the \<string\> given to `-S` as an extended POSIX regular expression to match

8. **Match the strings of file additions and deletions according to regular expressions**

    - `-G <regex>`
    - `--regexp-ignore-case` - Ignore case in regular expressions
    - `-E` - Enable extended regular expressions (ERE)

The only thing users need to pay attention to is the difference between `-S <string>` and `-G <regex>`. The author illustrates through the following demonstration:

```text
PS > cd E:\git-test\

PS > new-Item lab-file.txt

PS > echo "hit = frotz(nitfol, mf2.ptr, 1, 0);" > lab-file.txt

PS > cat .\lab-file.txt
hit = frotz(nitfol, mf2.ptr, 1, 0);

PS > git add ./

PS > git commit -m "Initial content of lab-file.txt"

PS > echo "return frotz(nitfol, two->ptr, 1, 0);" > .\lab-file.txt

PS > git add ./

PS > git commit -m "Overwrite the contents of the lab-file.txt file"
```

The comparison between options is as follows:

```text
PS > git log -G "frotz\(nitfol" --oneline
7c1ea39 (HEAD -> master) Overwrite the contents of the lab-file.txt file
7d13022 Initial content of lab-file.txt

PS > git log -S "frotz\(nitfol"  --pickaxe-regex --oneline
7d13022 Initial content of lab-file.txt
```

**Q: Why is there only one submission record filtered out using the `-S <string>` option?**

Because the number of occurrences of the "frotz(nitfol" string has not changed. See the detailed explanation in this table:

| Option | Description | Regular expression |
| :--- | :--- | :--- |
| `-G <regex>` | It is sufficient that the regular expression matches both before and after the file content is modified | Native support |
| `-S <string>` |  Before and after modifying the file content, it is necessary to meet the number of times the corresponding string changes. If the matched string remains unchanged before and after modification, specific logs will not be filtered out | Need `--pickaxe-regex` option |

The above filtering conditions can be used in combination, but it is necessary to pay attention to the order from large to small of the scope.

## Version rollback

Use `git reset --hard <commit-ID>` to complete the version rollback operation, where you can query the commit ID through `git log`.

```text
PS > git log --oneline
7c1ea39 (HEAD -> master) Overwrite the contents of the lab-file.txt file
7d13022 Initial content of lab-file.txt
cf27112 rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```

Assuming you need to rollback to a version before the appearance of the lab-file.txt file:

```text
PS > git reset --hard cf27112
HEAD is now at cf27112 rename
```

Once a version rollback is performed, the logs of commits made after this version cannot be queried:

```text
PS > git log --oneline
cf27112 (HEAD -> master) rename
155e16e First commit
8d28ba6 Create a new blank file tmp-file.txt
```

If you need to query the commit records after this version, you can use the `git reflog` command:

```text
PS > git reflog
cf27112 (HEAD -> master) HEAD@{0}: reset: moving to cf27112
7c1ea39 HEAD@{1}: commit: Overwrite the contents of the lab-file.txt file
7d13022 HEAD@{2}: commit: Initial content of lab-file.txt
cf27112 (HEAD -> master) HEAD@{3}: commit (amend): rename
8b8f0d4 HEAD@{4}: commit: Rename tmp-file.txt to Tmp-File.txt
155e16e HEAD@{5}: commit: First commit
8d28ba6 HEAD@{6}: commit (initial): Create a new blank file tmp-file.txt
```

## HEAD dynamic pointer

In Git's underlying principles, the core is HEAD, which functions like a dynamic pointer. When the user is in the current branch, HEAD indirectly points to the latest commit record through the branch pointer.

1. **Normal situation (HEAD indirectly points to the latest commit record through branch pointer)**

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

        1. HEAD points to the master branch. On the disk, specifically referring to the file `.git\HEAD` in the project directory, its content is `ref: refs/heads/master`
        2. The branch pointer of the master branch points to the latest commit record. On the disk, specifically referring to the file `.git/refs/heads/master` in the project directory, its content is the specific commit ID
        3. The master branch pointer updates to C4, and the HEAD still indirectly points to C4 through the branch pointer, after committing C4 on C3.

2. **Detached HEAD (HEAD directly points to the specific commit ID)**

    If the user directly points the HEAD to a specific commit ID, a situation called Detached HEAD will occur. There are two ways to enter this situation:

    ```text
    # Operation of old versions of Git
    git checkout <commit-ID>
    ```

    ```text
    # Operation of new versions of Git
    git switch --detach <commit-ID>
    ```

    In the Detached HEAD state, any commit you make in the current state is not associated with the current active branch. In this case, you can select one of the following three methods to proceed to the next step:

    1. Create a new branch directly on the current commit record
    2. Perform modification operations based on the current commit record, then perform commit operations and bind to the branch. See the example below
    3. Directly switch branches and abandon commit records in Detached HEAD state

    ```text
    PS > git log --oneline
    cf27112 (HEAD -> master) rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt

    PS > git switch -d 155e16e
    HEAD is now at 155e16e First commit

    PS > git status
    HEAD detached at 155e16e
    nothing to commit, working tree clean

    PS > cat .\tmp-file.txt
    First Line

    PS > echo "Second Line" >> .\tmp-file.txt

    PS > git add ./

    PS > git commit -m "Add a second line to the tmp-file.txt file"

    # Create a new branch
    PS > git branch new-b

    PS > git switch new-b

    PS > git status
    On branch new-b
    nothing to commit, working tree clean
    ```

3. **Switch to new branch**

    HEAD points to a new branch pointer, which in turn points to the latest commit. At this point, HEAD still indirectly points to the latest commit record through the branch pointer.

    **Q: The above example is of a version rollback operation, but after executing the `git reflog` command, what do the "HEAD@{1}" and "HEAD@{2}" in the output information mean?**

    The number represents the last position where the dynamic pointer moved. 0 represents the current position of the dynamic pointer, 1 represents the previous position pointed to by the dynamic pointer, and so on.
