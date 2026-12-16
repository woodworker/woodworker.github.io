---
layout: post
title: "Use graphlib in Python to resolve a dependency tree"
date: 2025-11-12
categories: til
tags: [python]
---

`graphlib` from the standard library puts tasks into an order that respects their dependencies.

```python
from graphlib import TopologicalSorter

ts = TopologicalSorter[str]()

def main() -> None:
    # Tasks and their dependencies
    ts.add("compile", "fetch_sources")
    ts.add("test", "compile")
    ts.add("package", "test")
    ts.add("deploy", "package")
    ts.add("fetch_sources")

    order = list(ts.static_order())
    print("Execution order:", order)

if __name__ == "__main__":
    main()
```

Source: <https://docs.python.org/3/library/graphlib.html>
