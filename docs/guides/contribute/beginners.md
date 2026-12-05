---
title: Beginner Contributors Guide
author: Krista Burdine
contributors: Ezequiel Bruni, Steven Spencer, Ganna Zhyrnova, Sid Madireddy
ai-contributors: ChatGPT (GPT-6.2)
tags:
  - contributing
  - documentation
  - beginners
  - howto
---

## AI usage

This document adheres to the [AI contribution policy found here.](ai-contribution-policy.md) If you find any errors in the instructions, please let us know.

# First-Time Contributor Guide

*Everybody starts somewhere. If this is the first time you have contributed to open source documentation on GitHub, congratulations on taking this step. We cannot wait to see what you have to say!*

For best results read [our style guide](style_guide.md), which includes several other links to help you learn documentation best practices.

## Git and GitHub

All of our contributor instructions presuppose you have a GitHub account. If you have never done that, now is the time. If you have 12 minutes, learn the basics of what GitHub is with the [Beginner’s Guide to Git and GitHub](https://www.udacity.com/blog/2015/06/a-beginners-git-github-tutorial.html) from Udemy.

You might not start out creating and managing repositories for Rocky Linux, but this [Hello World tutorial](https://docs.github.com/en/get-started/quickstart/hello-world) walks you through creating a GitHub account, learning the lingo, and understanding how repositories work. Focus on learning how to make and Commit updates to existing docs, and how to create a Pull Request.

## Markdown

Markdown is an easy language that allows for the inclusion of formatting, code, and plain text in the same file. The first time you update a document, follow the existing code. It will not be long before you are ready to explore additional features. When the time comes, here are the basics.

- [Basic Markdown](https://www.markdownguide.org/basic-syntax#code)
- [Extended Markdown](https://www.markdownguide.org/extended-syntax/#fenced-code-blocks)
- Some of the more [advanced formatting](https://docs.rockylinux.org/guides/contribute/rockydocs_formatting/) options we use in our repository

## Local repository editor

To create a local repository, first find and install an IDE (Integrated Development Environment -- a programmer's editor) which works with your computer and operating system -- hopefully one which understands Markdown formatting. Here are some options, but there are others. Use what you know.

- [ReText](https://github.com/retext-project/retext) - Free, cross-platform, and open source
- [Zettlr](https://www.zettlr.com/) - Free, cross-platform, and open source
- [MarkText](https://github.com/marktext/marktext) - Free, cross-platform, and open source
- [Remarkable](https://remarkableapp.github.io/) - Linux and Windows, open source
- [NvChad](https://nvchad.com/) for the vi/vim user and the nvim client. A lot of plugins are available to enhance the editor for markdown. See [this document](https://docs.rockylinux.org/books/nvchad/) for a nice set of installation instructions.
- [VS Code](https://code.visualstudio.com/) - Partially open source, by Microsoft. VS Code is a lightweight and powerful editor available for Windows, Linux and macOS. To contribute to this document project, you should get the following extensions: Git Graph, HTML Preview, HTML Snippets, Markdown All in One, Markdown Preview Enhanced, Markdown Preview Mermaid Support, and any more that catch your fancy.

## Create a local repository

Once you have an IDE installed, follow its instructions to connect it to your GitHub account and download the Rocky Linux Documentation repository to your local machine. Every time you prepare to update a document, first follow these steps to sync your local and online forks with the main branch to ensure you are working with the most current version:

1. Within GitHub, sync your fork of the documentation repository with the main branch.
2. Follow your IDE’s instructions to sync your current fork with your local machine.
3. Inside your IDE, open the document you want to change.
4. Change the document.
5. Save.
6. Commit your changes within your IDE, which should sync your local repository with your online fork.
7. Within GitHub, find the updated document in your fork and create a Pull Request to merge it with the main document.

If you're using the `git` command instead of an IDE, you can download the Rocky Linux documentation to a local directory with `git clone https://github.com/rocky-linux/documentation`.

## Using Git from the command line

You can also contribute to the documentation using Git from a terminal. Make sure Git is installed on your computer before following these steps.

### Fork and clone the repository

Open the Rocky Linux documentation repository on GitHub and select **Fork**. Clone your fork to your local machine, replacing `YOUR_USERNAME` with your GitHub username.

```bash
git clone https://github.com/YOUR_USERNAME/documentation.git
cd documentation
```

### Configure your remotes

Add the original repository as an upstream remote so you can retrieve the latest changes.

```bash
git remote add upstream https://github.com/rocky-linux/documentation.git
git remote -v
```

The `origin` remote points to your fork, while `upstream` points to the original repository.

### Synchronize and create a branch

Update your local repository before starting a new contribution.

```bash
git switch main
git pull --ff-only upstream main
git switch -c update-documentation
```

Creating a separate branch keeps your changes independent of the main branch.

### Edit and review your changes

Open the Markdown file you want to update in an editor such as VS Code. Save your changes and review them using the following commands:

```bash
git status
git diff
```

Follow the [contribution guidelines](expert_contributing.md) to validate your changes before committing.

### Commit and push your changes

Stage the file you modified, replacing the example path with the actual file path.

```bash
git add docs/guides/example.md
git commit -m "Update documentation"
git push -u origin update-documentation
```

Open your fork on GitHub and select **Compare & pull request**. Review your changes and provide a description of your contribution before submitting the pull request.

## Submit an update

*Add a missing word, correct an error, or clarify a confusing bit of text.*

1. Start on the page you want to update.

   Click the “Edit” pencil in the upper right corner of the document you want to update. This will take you to the original document on GitHub.

   The first time you contribute to the Rocky Linux (RL) repository, you will see a prompt with a green button to “**Fork** this **repository** and propose changes.” This creates a duplicate copy of the RL repository where you make your suggested edits. Click the green button and continue.

2. Make your changes

   Follow the Markdown formatting. Perhaps there’s a missing word, or you need to fix the link on line 21, for example. Make the necessary change.

3. Propose changes

   At the bottom of the page, write a one-line description in the title of the block entitled, “**Propose changes”**. It is helpful, but not necessary, to reference the filename found at the top of the doc.

   If you updated a link within line 21 of the markdown text, you might say, "Update README.md with correct links."

   **Note: Word your action in the present tense.**

   Then click Propose changes, which will **Commit** your changes to a complete document within your forked repository.

4. Review changes

   You can now review your changes, line by line. Did you miss anything? Back up to the previous page and correct it again (you will have to start over), then click Propose Changes again.

   Once the doc is the way you want it, click the green button that says Create Pull Request. This provides one more chance to double-check your changes and confirm the doc is ready.

5. Create Pull Request (PR)

   You completed all of your work so far in your own repository, with no opportunity to break the RL main repository. Next, you submit it to the documentation team to merge your version into the main version of the document.

   Click the big green button that says Create Pull Request. Good news, you still have not broken anything, because now it goes to the RL documentation team for review.

6. Wait

   Once the RL team gets your request, they will respond in one of three ways.

    - Accept and merge your PR
    - Comment with feedback and ask for changes
    - Deny your PR with an explanation

   The last response is unlikely. We really want to include your perspective here! If you have to make changes, you will suddenly understand why you need a local repository. The team can [talk you through](https://chat.rockylinux.org/rocky-linux/channels/documentation) what to do next. In good news, it’s still fixable. If you need to add or change your pull request, a team member will add them to the comment section.

   Otherwise, the team will accept your request and merge it. Welcome to the team, you are officially a contributor now! Look for your name to show up on the all-contributors list at the bottom of the Contributor Guide in a few days.
