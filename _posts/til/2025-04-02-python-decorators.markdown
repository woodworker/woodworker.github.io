---
layout: post
title: "Python Decorators"
date: 2025-04-02
categories: til
tags: [python, magic]
---

You can define an object or function decorator.
Objects just need the `__call__` magic method,
functions just get the function as a parameter.

Function based decorator (example from the linked Real Python article)
```python
def decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@decorator
def say_whee():
    print("Whee!")
```

Object based decorator

```python
class Pizza(object):
    def __init__(self):
        self.toppings = []

    def __call__(self, topping):
        # When using '@instance_of_pizza' before a function definition
        # the function gets passed onto 'topping'.
        self.toppings.append(topping())

    def __repr__(self):
        return str(self.toppings)

pizza = Pizza()

@pizza
def cheese():
    return 'cheese'
@pizza
def sauce():
    return 'sauce'

print(pizza)
# ['cheese', 'sauce']
```

Source: <https://realpython.com/primer-on-python-decorators/>
