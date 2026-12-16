---
layout: post
title: "Python Context Manager"
date: 2025-04-02
categories: til
tags: [python, magic]
---

Context managers are objects in Python that have an enter and exit method
that handles a specific context, the most well known example is opening a file
and closing it when you are done reading it.

A context manager is extremely helpful for tasks where you need to do
something at the end of your task, like closing a file, committing a
database transaction, or cleaning up memory

A context manager is an object that needs 2 methods
- `__enter__(self)`
- `__exit__(self, exc_type, exc_val, exc_tb)`

Example Code
```python
class MyContextManager:
    def __init__(self, name: str):
        self.name = name

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            print(f"{self.name} is done")
        else:
            print(f"{self.name} failed: {exc_val}")
        # returning True here would swallow the exception
        return False

with MyContextManager("demo") as manager:
    print(f"working in {manager.name}")
# working in demo
# demo is done
```

You call a context manager with the `with` keyword,
when you then leave the block defined by that manager the `__exit__` method is called

```python
with open("hello.txt", mode="w") as file:
    file.write("Hello, World!")
```

Source: <https://realpython.com/python-with-statement/>
