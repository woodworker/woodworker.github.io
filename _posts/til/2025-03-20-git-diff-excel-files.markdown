---
layout: post
title: "Git diff excel files"
date: 2025-03-20
categories: til
tags: [git, excel, xlsx2csv]
---

Tools needed: git and xlsx2csv

1. install xlsx2csv

2. add a diff type to your `~/.gitconfig` (global) or `.git/config` (repo specific)

   ```
   [diff "xlsx-files"]
       textconv = sh -c 'xlsx2csv "$0"'
   ```

3. add `*.xlsx` files to be used with your xlsx text converter in the `.gitattributes` file

   ```
   *.xlsx binary diff=xlsx-files
   ```

4. profit / you are now able to diff xlsx files

this can be adapted to any binary files that can be converted into text like docx or PDFs

Source: <https://git-scm.com/docs/gitattributes#_performing_text_diffs_of_binary_files>
