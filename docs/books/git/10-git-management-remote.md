---
title: management of a remote repository
author: tianci li
contributors: Steven Spencer, Serge Croisé 
update: 2026-12-02
---

## Overview

Here you will learn how to manage a remote repository on GitHub.

The so-called **remote repository** refers to a repository hosted on a server (also known as a code hosting platform), on which collaboration, backup, and version management are all built.

You can classify the code hosting platform according to the network environment as follows:

- The self-built GitLab in the local area network
- GitHub, GitLab, Gitee, etc. in the wide area network

From a project perspective:

- Open-source project
- Closed-source project (Private project)

## The relationship between the local repository and the remote repository

### The first situation

The internal team collaboratively develops, suitable for closed-source project:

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

The project leader first creates an empty project directory, then invites others to join the team through invitations or other means, and configures the permissions or roles of project members.

Team members need to perform a `git clone` operation to clone the project to the local computer's disk. When team members have completed the modifications, they can perform a `git push` operation, and whether to merge it onto the mainline branch ultimately depends on whether the project leader (or other members with merge permissions) agrees to the modifications.

### The second situation

Cross team collaborative development, commonly used for open source project:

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

> **Existing open source project** - Contribute to the project by performing a "Fork" operation or by becoming a member of the project team
> **Fork** - It refers to copying a copy of a project whose owner is yourself. After "Fork" is completed, you will own the ownership of this copy project. That is, under the condition of complying with the open-source license agreement, you can make any modifications without being restricted by permissions. On GitHub, there is a "Fork" icon in the upper right corner of each open source project, click on it to copy a copy of the project to your remote repository
> **Source branch** - To avoid ambiguity and confusion, it is recommended that the term "downstream branch" should not be used
> **Target branch** - To avoid ambiguity and confusion, it is recommended that the term "upstream branch" should not be used

Notes:

- **PR (Pull Request)** - A notification mechanism in GitHub used to inform members of the project source that you have made content modifications
- **MR (Merge Request)** - A notification mechanism in GitLab used to inform members of the project source that you have made content modifications
- **Project source** - After performing the Fork operation, the author's personal habit is to call the original repository as the project source. Some documents might call the original repository as an upstream repository. In the author's opinion, this name can easily cause ambiguity

## Related commands

- `git clone` - Clone the complete project of the remote repository to the disk of the local computer
- `git pull` - First, obtain all the latest commit records from the relevant branches of the remote repository, and then merge the changed content into the corresponding local branch, which is equivalent to the two operations of `git fetch` and `git merge`
- `git push` - Push the modifications made by the relevant branches in the local repository to the corresponding branch in the remote repository
- `git remote` - Manage a remote repository
- `git ls-remote` - List references in a remote repository

## Example

After registering on GitHub, you can create a brand new public or private project. The content involved includes:

1. Owner of the project
2. Name of the project
3. Project Description
4. Project visibility, choose one of **public** or **private**
5. Enable or disable the README file
6. Choose a **.gitignore** template
7. Choose a license

The relevant Git operations are as follows:

```text
PS > git clone https://github.com/xxxxx/xxxxxx.git
remote: Enumerating objects: 33264, done.
remote: Counting objects: 100% (723/723), done.
remote: Compressing objects: 100% (345/345), done.
Receiving objects:   2% (666/33264), 580.00 KiB | 47.00 KiB/s

# By default, the name of the remote repository is "origin", which can also be changed in the future
PS > git remote show
origin

# Syntax for changing the name of a remote repository
PS > git remote rename <Old> <New>

# All branches of the local repository will correspond one-to-one with all branches of the remote repository
PS > git branch -a
* m_cn
  remotes/origin/HEAD -> origin/m_cn
  remotes/origin/fix
  remotes/origin/m_cn
  remotes/origin/p1
  remotes/origin/p2

PS > git switch fix
branch 'fix' set up to track 'origin/fix'.
Switched to a new branch 'fix'

PS > git switch p1
branch 'p1' set up to track 'origin/p1'.
Switched to a new branch 'p1'

PS > git switch p2
branch 'p2' set up to track 'origin/p2'.
Switched to a new branch 'p2'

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

Assuming you have made modifications to one or more files in the m_cn branch of the local repository, you can use the following steps to push them to the remote repository:

```text
PS > git add ./

PS > git commit -m "Modified the content of the README file"

PS > git push origin m_cn

# Once again, it should be emphasized that the default "git push" command does not push the relevant tags to the remote repository.
## If you want to receive all the tags, please add the --tags option.
PS > git push origin m_cn --tags
```

Another scenario is that you have made modifications to one or more files in a branch on the GitHub website, and the corresponding branch in your local repository needs to pull these changes:

```text
# This is a simple but not very safe convenient operation method
PS > git switch m_cn
PS > git pull origin m_cn

# Recommended safe operating methods
PS > git switch m_cn
PS > git fetch origin m_cn
PS > git merge origin/m_cn
```

## Contribute to one or more open source projects

In GitHub, the vast majority of open source projects support PR as a way to contribute to the project. The relevant steps are as follows:

1. Click the "Fork" button on the "Project source" page and perform some necessary prompts
2. Having your project copy
3. Perform the `git clone` operation on the local computer
4. After the contributor modifies one or more files of the relevant branch, perform a `git push` operation
5. Click "Contribute" on the project copy and follow the relevant prompts to proceed to the next step
6. After completing the content writing of a PR according to the relevant prompts, your PR is in a waiting state.
7. The members of the original project will review your PR, and if they approve it, then the next logical step will be to "merge" the PR. If it is not approved, the next logical step will be to "close" the PR.

**Q: Sometimes, your project copy might lag behind the commit records of the project source. How should you handle this?**

Firstly, you need to check the status of the project copy. If it is in a lagging state, there will be a prompt similar to this:

```text
10 commit behind
```

You can click the "Sync fork" button in the upper right corner of the project copy to synchronize the commit records of the current branch.

**Q: After contributing to an open source project, if the PR is in a waiting state, the corresponding branch of your project copy will display both "behind" and "ahead" simultaneously. What does this mean?**

```text
The main branch of the project source: C1 ------- > C2 -------> C3
                                        │
                                        ▼
The m_cn branch of the project copy:   C1 -------> C1-1 ------> C1-2
```

Assuming you clicked the "Fork" button one day ago, and the latest commit record for the project source at this time is C1, assuming you successfully submitted a PR (including the two commit records of C1-1 and C1-2) on the C1 record. One day later, your PR is still under review, but the update of the main branch of the project source is to C3, resulting in the status of "behind" and "ahead".

- **behind** - The commit records of a branch of your project copy lags behind the commit records of the project source
- **ahead** - As one of your PRs is still under review, for the project source, the commit records of contributors belong to the commit records after the project source

If the processing of your PR is complete, you can perform the following actions:

```text
# Perform version rollback on the commit records of the corresponding Git branch
PS > git switch <Branch-Name>
PS > git reset --hard <Commit-ID>

PS > git push -f <Remote-Name> <Remote-Branch-Name>
```

Then click the "Sync fork" button to synchronize the commit records.

!!! info "Editor's note"

    Throughout this book, the author has made certain recommendations regarding the naming of branches. Keep in mind that your project may dictate the actual names you use. If the project does not dictate the naming of branches, then it is completely within your power to name them according to what makes sense to you. There is nothing wrong with the author's philosophy, but it *is* an opinion.
