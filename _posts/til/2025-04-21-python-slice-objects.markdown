---
layout: post
title: "Python Slice Objects"
date: 2025-04-21
categories: til
tags: [python]
---

If you want to slice multiple Python Iterables with the same slice options
you can use a slice object.

Instead of
```python
slice_1 = list_1[::-1] # reverse the list_1
slice_2 = list_2[::-1] # reverse the list_2
```

you can write

```python
reverse = slice(None, None, -1) # create a slice that reverses a list

slice_1 = list_1[reverse]
slice_2 = list_2[reverse]
```

Source: <https://www.youtube.com/watch?v=sQ1Q96-Vhjk>  
Source: <https://docs.python.org/3/library/functions.html#slice>
