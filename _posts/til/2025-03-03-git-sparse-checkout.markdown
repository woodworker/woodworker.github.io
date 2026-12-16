---
layout: post
title: "Git sparse-checkout"
date: 2025-03-03
categories: til
tags: [git]
---

sparse checkout is a feature for git to work on giant mono repos
when you only really need a few folders

```bash
# clone a git repo without blobs and without checking out files
git clone --filter=blob:none --no-checkout <repository>

# go into the repo folder
cd <repository>

# set folders you are interested in
git sparse-checkout set FOLDER1 FOLDER2

# checkout the branch you want to work on but git will only get you FOLDER1, FOLDER2 and all the files in the root folder
git checkout main
```

Source: <https://dev.to/ccoveille/git-sparsecheckout-5gog>  
Source: <https://git-scm.com/docs/git-sparse-checkout>
