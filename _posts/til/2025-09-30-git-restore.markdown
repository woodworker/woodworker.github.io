---
layout: post
title: "Git Restore"
date: 2025-09-30
categories: til
tags: [git]
---

When you have added a previous state to your git stage and changed more, or let your AI
change more and you are not happy with the new changes you can use `git restore`

The command can also be used to restore the content in the index with `--staged`,
or restore both the working tree and the index with `--staged --worktree`.

By default, if `--staged` is given, the contents are restored from HEAD,
otherwise from the index. Use `--source` to restore from a different commit.

Source: <https://git-scm.com/docs/git-restore>
