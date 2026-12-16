---
layout: post
title: "Python pathlib"
date: 2025-11-12
categories: til
tags: [python]
---

pathlib is great for handling file/folder paths in Python

```python
from pathlib import Path

def main() -> None:
    base = Path("my_project")
    config = base / "config" / "settings.toml"

    print("Config path:", config)

    if config.exists():
        print("File size:", config.stat().st_size)
    else:
        config.parent.mkdir(parents=True, exist_ok=True)
        config.write_text("[settings]\nname = 'Example'")
```

Source: <https://docs.python.org/3/library/pathlib.html>
