---
title: Git's tagging feature
author: tianci li
contributors: Steven Spencer, Serge Croisé 
update: 2026-12-02
---

## Overview

In daily life, you use tags, as their name suggests, to mark things or objects so that they can be quickly located in the future.

In Git, in addition to the commit ID and the commit information, you can also add a tag to a specific commit record, which makes it convenient to quickly search for and locate it in the future.

Note that tags are not mandatory in Git commit record. You can selectively add tags as needed, either on new commit record or on existing commit record.

There are two types of tags in Git:

1. **Lightweight tag** - Put a temporary mark on a new commit record or an existing commit record
2. **Annotated tag** - A complete object stored in a Git database that contains information such as the tagger's name, email address, date and time, tag signature, and allows for verification and validation of this information

## Related commands

- `git tag` - Create, delete, view, rename, and validate tags. Common options include:

    - `-l` - List existing tags. Among them, `git tag` is equivalent to `git tag -l`. This option also supports optional "pattern", which refers to the wildcard used by Bash, such as using `?` to match a single character; Use `*` to match 0 or more arbitrary characters; Match any individual character in parentheses with `[ ]`
    - `-n <Num>` - Use this in conjunction with the `-l` option to display the first n lines of tag comments (if any). If "Num" is not specified, then the default value of "Num" is 1
    - `-a` - Create a annotated tag
    - `-m` - Add single or multiple lines of explanatory text to an annotated tag. In Bash, please use `\n` to wrap multiple lines of text, while other platforms may consider ignoring the `-m` option to call the relevant text editor
    - `-s` - Create a tag with GPG signature
    - `-d` - Delete one or more existing tags
    - `--sort=<Key>` - Sort by specific "Key". The "Key" is one of objectsize, authordate, committerdate, creatordate, taggerdate and version:refname. For example, `git tag-l --sort=creatordate` will arrange tags in positive order according to the creation time of the commit record (so, Git ranks the tag name of the oldest commit record first); `git tag -l --sort=-creatordate` will arrange tags in reverse order according to the creation time of the commit record (so, Git lists the name of the latest commit record first)

- `git show <Tag-Name>` - Display detailed information of a specific tag

- `git ls-remote --tags <Remote-Name>` - Display tag information for remote repository

The standard requirements for tag names:

1. It should not end with a `.`
2. It cannot contain `*`, `?`, `[`, `~`, `^`, `:`, `..`, `\` and space
3. It has no special requirements for the capitalization of words
4. You can connect multiple words with hyphens or underscores
5. Other special characters not mentioned

## Lightweight tag

The following is an example of using lightweight tag:

1. **Add a tag to the latest commit record**

    ```text
    PS > git log --oneline
    db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
    986c763 Add content to the new file error.log
    3a45dc3 Add three lines of content to the new file error.log
    41342af Create start.log file
    cf27112 rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt

    PS > git tag Merge-conflict db409da

    PS > git tag -l
    Merge-conflict
    ```

2. **Add a tag to the old commit record**

    ```text
    PS > git tag Rename cf27112

    PS > git tag -l
    Merge-conflict
    Rename
    ```

    **By default, the sorting of tags is not based on the chronological order of adding tags, but on the lexicographic order of tag names.**

3. **Query the information of an existing tag**

    ```text
    PS > git show Rename
    commit cf2711224e65d372584f66b0aaab2aaa3ab14c01 (tag: Rename)
    Author: xxxx <xxxx@outlook.com>
    Date:   Sun Nov 29 13:36:16 2026 +0800

        rename

    diff --git a/tmp-file.txt b/Tmp-File.txt
    similarity index 100%
    rename from tmp-file.txt
    rename to Tmp-File.txt
    ```

4. **Delete one or more existing tags**

    ```text
    PS > git tag -d Merge-conflict
    Deleted tag 'Merge-conflict' (was db409da)
    ```

5. **Rename an existing tag**

    Git does not support renaming existing tag names directly. For example, you need to perform the renaming operation indirectly.

    ```text
    PS > git tag -d Rename

    PS > git tag Tmp-File cf27112
    ```

6. **Sort tags**

    ```text
    PS > git tag alpha 8d28ba6

    PS > git tag beta 41342af

    PS > git tag c1 986c763

    PS > git log --oneline
    db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
    986c763 (tag: c1) Add content to the new file error.log
    3a45dc3 Add three lines of content to the new file error.log
    41342af (tag: beta) Create start.log file
    cf27112 (tag: Tmp-File) rename
    155e16e First commit
    8d28ba6 (tag: alpha) Create a new blank file tmp-file.txt

    # The default sorting is lexicographic order
    PS > git tag -l
    Tmp-File
    alpha
    beta
    c1

    # Arrange tags in chronological order according to the creation time of the commit records
    PS > git tag -l --sort=creatordate
    alpha
    Tmp-File
    beta
    c1

    # Sort the tags in reverse chronological order based on the creation time of the commit records
    PS > git tag -l --sort=-creatordate
    c1
    beta
    Tmp-File
    alpha
    ```

## Annotated tag

First, remove the lightweight tags demonstrated earlier:

```text
PS > git tag -d c1 beta Tmp-File alpha
Deleted tag 'c1' (was 986c763)
Deleted tag 'beta' (was 41342af)
Deleted tag 'Tmp-File' (was cf27112)
Deleted tag 'alpha' (was 8d28ba6)
```

1. **Create an annotated tag for the latest commit record**

    ```text
    PS > git log --oneline
    db409da (HEAD -> master) Manually resolve the merge conflict of error.log and retain the modifications of each branch
    986c763 Add content to the new file error.log
    3a45dc3 Add three lines of content to the new file error.log
    41342af Create start.log file
    cf27112 rename
    155e16e First commit
    8d28ba6 Create a new blank file tmp-file.txt

    # Assuming "db409a" is the upcoming version to be released
    PS > git tag -a "v-1.0.0-2026-12-02"  -m "The first release version" db409da

    PS > git tag -l
    v-1.0.0-2026-12-02

    PS > git show v-1.0.0-2026-12-02
    tag v-1.0.0-2026-12-02
    Tagger: xxxx <xxxx@outlook.com>
    Date:   Wed Dec 2 20:15:32 2026 +0800

    The first release version

    commit db409daf2a4d154b8b76ee538f5f78a5a1d169b9 (HEAD -> master, tag: v-1.0.0-2026-12-02)
    Merge: 986c763 3a45dc3
    Author: xxxx <xxxx@outlook.com>
    Date:   Wed Dec 2 14:15:44 2026 +0800

        Manually resolve the merge conflict of error.log and retain the modifications of each branch

    diff --cc error.log
    index fa17872,3e5c121..7c53563
    --- a/error.log
    +++ b/error.log
    @@@ -1,3 -1,3 +1,4 @@@
    Windows
    +RockyLinux
    + GNU/Linux
    Macos
    ```

    As you can see, the output information of the annotated tag is divided into three parts:

    1. The metadata of the annotated tag itself
    2. Information corresponding to the commit record
    3. Change of file content

2. **Create an annotated tag for the historical commit record**

    ```text
    PS > git tag -a "v-0.0.1" -m "test" 41342af
    ```

Remove the annotated tags from the demonstration:

```text
PS > git tag -d v-0.0.1 v-1.0.0-2026-12-02
Deleted tag 'v-0.0.1' (was 018892c)
Deleted tag 'v-1.0.0-2026-12-02' (was acbf661)
```

## Remote repository

### Push tags to remote repository

By default, the `git push` command does not push lightweight tags or annotated tags to remote repository.

- `git push <Remote-Name> <Tag-Name>` - Push a single tag
- `git push <Remote-Name> --tags` - Push all tags at once

### Delete tags from remote repository

Usage:

```text
# Delete the tags of the local repository first
PS > git tag -d <Tag-Name> ...

# Delete the tags of the remote repository again
PS > git push <Remote-Name> -d <Tag-Name> ...
```

### View the tags of the remote repository

Usage:

```text
PS > git ls-remote --tags <Remote-Name>
```
