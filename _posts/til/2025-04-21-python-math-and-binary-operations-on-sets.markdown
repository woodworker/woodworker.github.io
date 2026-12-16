---
layout: post
title: "Python Math and Binary Operations on sets"
date: 2025-04-21
categories: til
tags: [python, set]
---

If you have 2 sets in Python you can do a bit of binary math to
get items only in one of them, both of them, etc.

```python
set_a: set[int] = {1, 2, 3, 4, 5}
set_b: set[int] = {4, 5, 6, 7, 8}
```

union
```python
print(set_a | set_b) # {1, 2, 3, 4, 5, 6, 7, 8}
```

difference from the subtracted set
```python
print(set_a - set_b) # {1, 2, 3}
print(set_b - set_a) # {8, 6, 7}
```

intersection
```python
print(set_a & set_b) # {4, 5}
```

only unique / symmetric difference
```python
print(set_a ^ set_b) # {1, 2, 3, 6, 7, 8}
```

there are also other operators working on sets like `>`, `>=`, `<` and `<=`

Note: the non-operator versions of `union()`, `intersection()`, `difference()`, `symmetric_difference()`, `issubset()`, and `issuperset()` methods will accept any iterable as an argument.

Source: <https://www.youtube.com/watch?v=sQ1Q96-Vhjk>  
Source: <https://docs.python.org/3/library/stdtypes.html#set>
