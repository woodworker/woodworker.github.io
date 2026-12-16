---
layout: post
title: "Use uv to run Python scripts with dependencies"
date: 2025-11-12
categories: til
tags: [python, uv]
---

uv can run single scripts with dependencies

```python
#!/usr/bin/env -S uv run --script
#
# /// script
# requires-python = ">=3.12"
# dependencies = ["httpx"]
# ///

import httpx

print(httpx.get("https://example.com"))
```

Source: <https://docs.astral.sh/uv/guides/scripts/#using-a-shebang-to-create-an-executable-file>
