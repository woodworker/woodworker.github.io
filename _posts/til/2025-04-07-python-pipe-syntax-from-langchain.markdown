---
layout: post
title: "Python Pipe Syntax from Langchain"
date: 2025-04-07
categories: til
tags: [python, magic, langchain]
---

Pipe syntax in Python with `__or__` or `__ror__`

`a | b` calls `a.__or__(b)`. If `a` does not know what to do with that, Python tries `b.__ror__(a)`.
With these two methods you can chain steps together and push a value through them:

```python
class Step:
    def __init__(self, func):
        self.func = func

    def __or__(self, other):
        # step | step -> a new step that runs both
        return Step(lambda value: other.func(self.func(value)))

    def __ror__(self, value):
        # value | step -> run the step with that value
        return self.func(value)

clean = Step(str.strip)
shout = Step(str.upper)
exclaim = Step(lambda text: f"{text}!")

pipeline = clean | shout | exclaim

print("  hello world " | pipeline)
# HELLO WORLD!
```

Source: <https://medium.com/@MichaelHashimoto/why-the-pipe-character-works-in-langchains-lcel-b4e8685855f5>  
Source: <https://www.pinecone.io/learn/series/langchain/langchain-expression-language/>  
Source: <https://alexparsons.co.uk/function-pipes-in-python/>
