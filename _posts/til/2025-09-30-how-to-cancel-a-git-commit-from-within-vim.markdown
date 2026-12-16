---
layout: post
title: "How to cancel a git commit from within vim"
date: 2025-09-30
categories: til
tags: [vim, git]
---

If you want to abort a git commit but you are already in vim to write the commit message,
you can cancel the vim edit session with an error code with `:cq`

`:cq` to quit, without saving, with a nonzero exit code to indicate failure

Source: <https://stackoverflow.com/a/11828573>
