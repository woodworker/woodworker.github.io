---
layout: post
title: "Python append vs extend"
date: 2025-05-25
categories: til
tags: [python]
---

Python `append` is single item only vs `extend` can add multiple items (iterable)
beware a string is iterable

## append

```python
l1 = ['a', 'b']
l1.append('bob')
# ['a', 'b', 'bob']
```

## extend

```python
l2 = ['a', 'b']
l2.extend(['bob'])
# ['a', 'b', 'bob']

l2.extend('bob') # a string is iterable, so every character gets added
# ['a', 'b', 'bob', 'b', 'o', 'b']
```

## append via `+`

there is also the option to append via `+` but beware that there is a small thing that could maybe hurt speed a tiny bit

```python
l1 = []
l1 = l1 + ["a", "b"] # this creates a new list object here

l2 = []
l2 += ["a", "b"] # this extends the original list object
```

Source: <https://www.youtube.com/watch?v=Lf7YWrTZprk>
