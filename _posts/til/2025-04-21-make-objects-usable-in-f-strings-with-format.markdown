---
layout: post
title: "Make Objects usable in f-strings with __format__"
date: 2025-04-21
categories: til
tags: [python]
---

If you want to use an object in an f-string and format it you can just implement `__format__`

```python
from typing import Any

class Book:
  def __init__(self, title: str, pages: int) -> None:
    self.title = title
    self.pages = pages

  def __format__(self, format_spec: Any) -> str:
    match format_spec:
      case 'time':
        # time it takes to read with 60 pages per hour
        return f'{self.pages / 60:.2f}h'
      case 'caps':
        # title in caps
        return self.title.upper()
      case _:
        raise ValueError(f'Unknown specifier for Book')

book: Book = Book("Amazing Book", 300)

print(f'{book:caps} takes {book:time} to read')
```

Downside is the strange syntax of `:time` or `:caps`

Source: <https://www.youtube.com/watch?v=sQ1Q96-Vhjk>  
Source: <https://docs.python.org/3/reference/datamodel.html#object.__format__>
