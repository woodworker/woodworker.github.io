---
layout: post
title: "Python round Funktion rundet komisch"
date: 2025-09-29
categories: til
tags: [python]
---

Python's round function uses "banker's rounding"
Means: Half to nearest even number

```python
print(round(1.5)) # 2
print(round(2.5)) # 2
```

if you want 0.5 to always go up (so -2.5 becomes -2) try this:

```python
import math

def round_half_up(n, decimals=0):
    multiplier = 10**decimals
    return math.floor(n * multiplier + 0.5) / multiplier
```

Source: <https://stackoverflow.com/questions/51689594/how-to-round-away-from-0-in-python-3-x>  
Source: <https://docs.python.org/3/library/functions.html#round>  
Source: <https://realpython.com/python-rounding/#rounding-half-up>
