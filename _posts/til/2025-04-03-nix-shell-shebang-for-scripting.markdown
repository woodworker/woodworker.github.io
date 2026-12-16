---
layout: post
title: "Nix-Shell Shebang for scripting"
date: 2025-04-03
categories: til
tags: [nix, nixos]
---

If you want to write a nice little script for your NixOS
system you can use the nix-shell in the shebang to define
dependencies that are not installed on your system but
can be used for that script

Simple Bash example (both examples are from the linked NixOS wiki page)
```bash
#! /usr/bin/env nix-shell
#! nix-shell -i bash -p imagemagick cowsay

# scale image by 50%
convert "$1" -scale 50% "$1.s50.jpg" &&
cowsay "done $1.s50.jpg"
```

`-i` defines the interpreter that should be run and `-p` is
the list of packages needed

This is also possible with every other scriptable language
like Python, but there is also a possibility to script in Rust

Python example
```python
#! /usr/bin/env nix-shell
#! nix-shell -i python3 -p python3Packages.pillow python3Packages.ansicolor

# scale image by 50%
import sys, PIL.Image, ansicolor
path = sys.argv[1]
image = PIL.Image.open(path)
factor = 0.5
image = image.resize((round(image.width * factor), round(image.height * factor)))
path = path + ".s50.jpg"
image.save(path)
print(ansicolor.green(f"done {path}"))
```

Source: <https://nixos.wiki/wiki/Nix-shell_shebang>
