---
title: Ignore specific files and directories in Git
author: tianci li
contributors: Steven Spencer, Serge Croisé, Ganna Zhyrnova 
update: 2026-11-30
---

## File format and content description

In Git, you can use the **.gitignore** file to ignore files or directories you do not want to track. Format description of the content of this file:

* All blank lines do not match any file or directory and are only used as separators for content to help with readability.

* Lines starting with `#` represent comment lines.

* Each line represents an ignore rule (pattern matching).

* You can escape conflicting content with `\`.

* Git will read the contents of the **.gitignore** file from top to bottom and match them in order.

You can store the **.gitignore** file in various locations, including:

* The project's root directory
* Any subdirectory within the project
* The current user's home directory

  Git checks ignore rules (pattern matching) from many sources, which raises a priority issue that the author will introduce later.

* Starting with `/` indicates the delimiter applied to the current directory, which can appear at the beginning, middle, and end of the **.gitignore** file. For example, if you store your **.gitignore** file in the root of the project directory, then `/` indicates matching from the root of the project.

* Ending with `/` means ignoring the corresponding directory; ending without `/` means matching both files and directories

* To include certain files or directories (The "include" here refers to not ignoring), you can add an exclamation mark (`!`) before the ignore rule. Note that if you ignore the directory containing a file in advance, using an exclamation mark will not take effect. The exclamation mark indicates inversion.

* `*` indicates matching any character except for `/`

* `?` indicates matching any individual character except for `/`

* You can also use range matching. For example:

    * `[a-zA-Z]` - Match any single letter character within the range
    * `[0-9]` - Match any numeric character
    * `[!a-zA-Z]` - Match a single non-letter character within the range

* `**` has many meanings, as follows:

    1. `**` followed by `/` indicates matching all directories. For example, `**/foo` means that it can match any **foo** file or directory in any path, equivalent to `foo`; `**/foo/bar` refers to matching the **bar** file or **bar** directory in the **foo** directory
    2. `/**` indicates matching all content. For example, `abc/**` represents recursive matching of all contents in the **abc** directory
    3. `/` followed by `**` and `/` can match 0 or more directories. For example, `a/**/b` indicates that it can match `a/b`, `a/x/b`, `a/x/y/b`, etc

Please note the difference between `abc/*` and `abc/**`:

| Ignore rules | Range | Example |
| :---: | :---: | :---: |
| `abc/*`  | Only match direct sub items of the **abc** directory | Match `abc/file.txt`, but do not match `abc/subdir/file.txt` |
| `abc/**` | Recursively match all contents of the **abc** directory | Both `abc/file.txt` and `abc/subdir/file.txt` match |

## Ignore the priority of rules

The priority from high to low is:

1. Available ignore rules read from the command line

2. The farther the **.gitignore** file is from the root directory of the project (so, the deeper the file path where **.gitignore** is), the higher the priority. Each **.gitignore** file only applies to its own directory and subdirectories. For example, the root directory rules can affect the entire project, but subdirectory rules override the parent directory rules with the same name. Assuming **/project-a/** is a Git project directory:

    * **/project-a/.gitignore** - Lowest priority
    * **/project-a/dir1/.gitignore** - Medium priority
    * **/project-a/dir1/images/.gitignore** - High priority

3. `.git/info/exclude` file

4. The **.gitignore** file in the user's home directory has the value of the variable `core.excludesFile`

## Example

1. Ignore all files ending in **.a**

    ```text
    *.a

    # Or

    **/*.a
    ```

2. Track all **lib.a** files, even if you are ignoring the **.a** file at the beginning of the line

    ```text
    *.a

    !lib.a
    ```

3. Ignore only the **build** files in the current directory and not the **build** files in subdirectories

    ```text
    /build
    ```

4. Ignore **public** directory

    ```text
    public/
    ```

5. Ignore subitems in the **public** directory

    ```text
    public/*
    ```

6. Ignore the **doc/notes.txt** file, but do not ignore the **doc/server/arch.txt** file

    ```text
    doc/*.txt
    ```

7. Ignore **.pdf** files in the **doc** directory and all its subdirectories

    ```text
    doc/**/*.pdf
    ```

8. Ignore all **temp.log** files

    ```text
    temp.log

    # Or

    **/temp.log
    ```

9. Ignore all files starting with img

    ```text
    img*

    # Or

    **/img*
    ```

10. Precautions for using exclamation marks

    After you write these file contents, Git will not include **access.log** again because of the exclusion, even if you move the file within the directory.

    ```text
    public/

    !public/access.log
    ```

    Correct usage:

    ```text
    public/*

    !public/access.log
    ```

GitHub provides a list of **.gitignore** files for dozens of programming languages. You can find [that list here](https://github.com/github/gitignore). Developers or Git users can modify the content of the **.gitignore** file as needed for specific scenarios.

## Notes on using Git to ignore features

You can use `git check-ignore -v {File-Name | DIR-Name}` to check if Git is ignoring a file or directory. If Git is ignoring a file or directory, it will output something.

Once a specific file or directory complies with the ignore rule, `git add` under normal circumstances will not track it. If you really need to track these ignored files, you can use the `-f` option:

```text
git add -f Ignored-File-Name ...
```

Also note that **.gitignore** can only ignore files or directories that Git has not historically tracked. If Git has already tracked the ignored file or directory, you can run this command:

```text
git rm -r --cached { Ignored-File-Name | Ignored-Dir-Name}

git add { Ignored-File-Name | Ignored-Dir-Name}

git commit 
```
