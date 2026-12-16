---
layout: post
title: "Git signing via ssh key"
date: 2025-02-28
categories: til
tags: [linux, git]
---

Sign git commits with your SSH key.
Supported by GitHub and GitLab, so if you use your SSH key you set up in the system your commits will be shown as "verified"

Super einfach einzurichten:

1. `git config --global gpg.format ssh`
2. `git config --global user.signingkey ~/.ssh/examplekey.pub`

Source: <https://docs.gitlab.com/user/project/repository/signed_commits/ssh/>  
Source: <https://docs.github.com/en/authentication/managing-commit-signature-verification/telling-git-about-your-signing-key#telling-git-about-your-ssh-key>
