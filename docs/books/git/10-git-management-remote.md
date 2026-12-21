---
title: Management of a remote repository
author: tianci li
contributors: Steven Spencer, Serge Croisé, Ganna Zhyrnova 
update: 2026-12-02
---

## Overview

Here you will learn how to manage a remote repository on GitHub.

The so-called **remote repository** refers to a repository hosted on a server (also known as a code hosting platform), where collaboration, backup, and version management are built in.

You can classify the code hosting platform according to the network environment as follows:

- The self-built GitLab in the local area network
- GitHub, GitLab, Gitee, etc., in the wide area network

From a project perspective:

- Open-source project
- Closed-source project (Private project)

## The relationship between the local repository and the remote repository

### The first situation

The internal team collaboratively develops, suitable for a closed-source project:

```mermaid
flowchart TB
ID1([Remote repository])
ID2([Local repository of team member A])
ID3([Local repository of team member B])
ID4([Local repository of team member C])

ID1 --> |pull| ID2
ID2 --> |push| ID1
ID1 --> |pull| ID3
ID3 --> |push| ID1
ID1 --> |pull| ID4
ID4 --> |push| ID1

style ID1 fill:yellow
```

The project leader first creates an empty project directory, then invites others to join the team through invitations or other means, and configures project members' permissions or roles.

Team members need to run `git clone` to copy the project to their local machine. After completing the modifications, team members can run `git push`. Whether to merge them into the mainline branch ultimately depends on whether the project leader (or other members with merge permissions) approves the changes.

### The second situation

Cross-team collaborative development, commonly used for open-source projects:

```mermaid
flowchart TB
A(["<b>Remote repository (Project source)</b><br/>The ownership of the repository belongs to an individual or a team"])
B(["<b>Remote repository (Project copy)</b><br/>The ownership of the repository belongs to jimcat8"])
C(["<b>Remote repository (Project copy)</b><br/>The ownership of the repository belongs to serge"])
D([Local repository of jimcat8])
E([Local repository of serge])

A --> |Fork| B --> |clone| D --> |push| B --> |PR/MR|A 
A --> |Fork| C --> |clone| E --> |push| C --> |PR/MR|A

style A fill:yellow
style B fill:#00FFFF
style C fill:#FF99CC
style D fill:#A0A0A0
style E fill:#A0A0A0
```

Reviewing historical knowledge:

> **Existing open-source project** - Contributes to the project by performing a "Fork" operation or by becoming a member of the project team.
> **Fork** - It refers to making a copy of a project you own. After "Fork" is completed, you will own this copied project. That is, as long as you comply with the open-source license agreement, you can make any modifications without permission restrictions. On GitHub, a "Fork" icon appears in the upper-right corner of each open-source project. Click it to copy the project to your remote repository.
> **Source branch** - Avoid using the term “downstream branch” to prevent confusion.
> **Target branch** - Avoid using the term “upstream branch” to prevent confusion.

Notes:

- **PR (Pull Request)** – A GitHub feature that allows you to propose changes and request a review from other project contributors.
- **MR (Merge Request)** - A GitLab feature that allows you to propose changes and request a review from other project contributors.
- **Project source** - In this guide, the term “project source” refers to the original repository from which you create a fork. Some documentation uses the term “upstream repository,” which may be confusing.

## Related commands

- `git clone` - Clones the complete project of the remote repository to the disk of the local computer.
- `git pull` - Fetches the latest changes from the remote repository and integrates them into the current local branch. When configured to use merging, this command is equivalent to running `git fetch` followed by `git merge`.
- `git push` - Pushes commits from one or more local branches to the corresponding branches in the remote repository.
- `git remote` - Manages a remote repository.
- `git ls-remote` - Lists references in a remote repository.

## Example

After you create a GitHub account, you can create a public or private repository. When creating a repository, you can configure the following settings:

1. Select the repository owner.
2. Enter the repository name.
3. Enter a repository description (optional).
4. Set the repository visibility to **Public** or **Private**.
5. Choose whether to add a `README` file.
6. Select a **.gitignore** template (optional).
7. Select a license (optional).

The following example shows how to clone a repository, manage remotes, and configure local branches to track remote branches.

```text
PS > git clone https://github.com/xxxxx/xxxxxx.git
remote: Enumerating objects: 33264, done.
remote: Counting objects: 100% (723/723), done.
remote: Compressing objects: 100% (345/345), done.
Receiving objects:   2% (666/33264), 580.00 KiB | 47.00 KiB/s

# By default, Git names the remote "origin". You can rename it later.
PS > git remote show
origin

# Use the following syntax to rename a remote.
PS > git remote rename <Old> <New>

# List all local and remote-tracking branches.
PS > git branch -a
* m_cn
  remotes/origin/HEAD -> origin/m_cn
  remotes/origin/fix
  remotes/origin/m_cn
  remotes/origin/p1
  remotes/origin/p2
  
# Create and switch to local branches that track the corresponding remote branches.
PS > git switch fix
branch 'fix' set up to track 'origin/fix'.
Switched to a new branch 'fix'

PS > git switch p1
branch 'p1' set up to track 'origin/p1'.
Switched to a new branch 'p1'

PS > git switch p2
branch 'p2' set up to track 'origin/p2'.
Switched to a new branch 'p2'

# Display detailed information about the remote and branch tracking configuration.
PS > git remote show origin
* remote origin
  Fetch URL: https://github.com/xxxx/xxxxx.git
  Push  URL: https://github.com/xxxxx/xxxx.git
  HEAD branch: m_cn
  Remote branches:
    fix  tracked
    m_cn tracked
    p1   tracked
    p2   tracked
  Local branches configured for 'git pull':
    fix  merges with remote fix
    m_cn merges with remote m_cn
    p1   merges with remote p1
    p2   merges with remote p2
  Local refs configured for 'git push':
    fix  pushes to fix  (up to date)
    m_cn pushes to m_cn (up to date)
    p1   pushes to p1   (up to date)
    p2   pushes to p2   (up to date)
```

To push your changes from the local m_cn branch to the remote repository, run the following commands:

```text
PS > git add ./

PS > git commit -m "Update the README file"

PS > git push origin m_cn

# By default, git push does not push tags to the remote repository.
## To push all local tags, use the --tags option.
PS > git push origin m_cn --tags
```

If you modify one or more files in a branch on GitHub, you can update the corresponding local branch using either of the following methods:

```text
# Method 1: Fetch and integrate changes in a single operation.
PS > git switch m_cn
PS > git pull origin m_cn

# Method 2: Fetch and merge changes in separate operations.
PS > git switch m_cn
PS > git fetch origin m_cn
PS > git merge origin/m_cn
```

## Contribute to open-source projects

Most open-source projects on GitHub accept contributions through pull requests (PRs). To contribute to a project, follow these steps:

1. Navigate to the original repository on GitHub and click Fork.
2. Configure the fork settings and click **Create fork**.
3. Clone your fork to your local computer using `git clone`.
4. Create a new branch, modify the relevant files, and commit your changes.
5. Push your changes to your fork using `git push`.
6. Navigate to your fork on GitHub, click "Contribute", and select Open pull request.
7. Verify the source and target branches, enter a title and description for your PR, and click Create pull request.

The project maintainers will review your PR. They may approve it, request changes, or close it without merging. Once your PR meets the project's requirements, the maintainers can merge it into the target branch.

**Q: Sometimes, your project copy might lag behind the commit records of the project source. How should you handle this?**

Check the status of the current branch in your fork. If the branch falls behind the corresponding branch in the original repository, GitHub displays a message similar to the following:

```text
10 commits behind
```
To synchronize your branch with the original repository, follow these steps:

1. Select Sync fork above the list of files.
2. Review the incoming commits.
3. Click Update branch.
   
If GitHub detects merge conflicts, it prompts you to create a pull request to resolve them.

**Q: Why does a branch in my fork appear both ahead of and behind the original repository while my pull request is under review?**

A branch in your fork can be both ahead of and behind the target branch if both branches contain commits the other branch doesn't have.

Consider the following example:

```text
The main branch of the project source: C1 ------- > C2 -------> C3
                                        │
                                        ▼
The m_cn branch of the project copy:   C1 -------> C1-1 ------> C1-2
```

Suppose you forked a repository yesterday when C1 was the latest commit on the main branch. You then created the m_cn branch, made two commits (C1-1 and C1-2), and submitted a pull request.

While your PR was under review, other contributors added two commits (C2 and C3) to the main branch of the original repository.

As a result, GitHub displays both ahead and behind statuses for your m_cn branch.

- **2 commits behind** – The main branch contains two commits (C2 and C3) that your m_cn branch does not have.
- **2 commits ahead** – Your m_cn branch contains two commits (C1-1 and C1-2) that the main branch does not have.

If the processing of your PR is complete, you can perform the following actions:

```text
# Perform version rollback on the commit records of the corresponding Git branch
PS > git switch <Branch-Name>
PS > git reset --hard <Commit-ID>

PS > git push -f <Remote-Name> <Remote-Branch-Name>
```

Then click the "Sync fork" button to synchronize the commit records.

!!! info "Editor's note"

    Throughout this book, the author recommends specific branch naming conventions. Follow your project's naming conventions when available. Otherwise, choose descriptive branch names that suit your workflow. The author's recommendations reflect personal preferences.
