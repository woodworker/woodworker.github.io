---
layout: post
title: "Solve Git Merge Conflicts for Binary Files"
date: 2025-04-07
categories: til
tags: [git]
---

Simple Workflow:

1. get their file
2. copy that file to another place
3. get our file
4. do the merge in the program that can edit the binary file
5. add the merged file
6. rebase continue

## Get Their File
`git checkout --theirs -- path/to/conflicted-file.bin`

## Get Our File
`git checkout --ours -- path/to/conflicted-file.bin`

## Careful with rebase

During a `git rebase` the two sides are swapped: `--ours` is the branch you rebase onto
and `--theirs` is your own commit that gets applied.

Source: <https://stackoverflow.com/a/2163926/441269>
