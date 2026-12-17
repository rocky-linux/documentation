---
title: The basic knowledge and project creation of Git
author: tianci li
contributors: Steven Spencer, Serge Croisé, Ganna Zhyrnova 
update: 2026-11-27
---

## Basic knowledge

Before learning Git, readers need to understand its structure, as the vast majority of Git commands that users use revolve around these structures:

```mermaid
flowchart TB

subgraph "Remote server"
a[("Remote repository")]
end

subgraph "Local computer"
b[("Local repository")]
c(["Stage/Index"])
d(["Workspace/Work directory"])
end

style b fill:#4ecdc4
style c fill:#ffa500
style d fill:#8080ff
```

There are three main areas on the local computer:

* **Working directory (or workspace)** - A directory where you view and edit your Git project files.
* **Staging area (or index)** - A temporary storage area (essentially an index file) that holds changes before they are committed.
* **Local repository** - The local storage area (.git directory) where Git permanently stores your committed changes and project history.

There is also one main area on a remote server:

* **Remote repository** - A version of your project hosted on the internet or a network (on platforms such as GitHub, GitLab, or Gitee) that enables collaboration and remote backup.

You can easily understand the basic operations of Git through the following flowchart:

```mermaid
flowchart TB

subgraph "Remote server"
a[("Remote repository")]
end

subgraph "Local computer"
b[("Local repository")] 
c(["Stage/Index"])
d(["Workspace/Work directory"])
end

a --->|"fetch/clone"| b
b --->|"push"| a
c --->|"commit"| b
d ---> |"add"| c
a ---> |"pull"| d

style b fill:#4ecdc4
style c fill:#ffa500
style d fill:#8080ff
```

## Creating or Joining a Git Project

There are three ways to get started with a Git project:

1. **New project** - Create a new Git project with the owner being yourself.
2. **Existing open-source project** - Contribute to the project by performing a "Fork" operation (explained later) or by becoming a member of the project team.
3. **Existing closed-source project** - Become a member of the project team through invitation or other means. Each project member has one or more role permissions.

### Create a brand new Git project

Taking the Windows operating system as an example, suppose you need to create a **git-test** directory on drive E and initialize it as a Git project:

```text
PS > cd E:\

PS > mkdir git-test

PS > cd .\git-test\

PS > git init
Initialized empty Git repository in E:/git-test/.git/

PS > ls -Force

    Directory: E:\git-test

Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
d--h-           2025/2/28    20:22                .git
```

Notes:

* "PS >" means using Windows PowerShell to execute commands
* After the Git project directory is successfully initialized, a **.git** hidden directory will be automatically generated

### Perform "Fork" operations on GitHub

**Fork**: It refers to copying a project so you own it. After completing the "Fork", you will own the copy of this project. That is, as long as you comply with the open source license agreement, you can make any modifications without permission restrictions.

On GitHub, there is a "Fork" icon in the upper-right corner of each open-source project; click it to copy the project to your remote repository.
