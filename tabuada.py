#!/usr/bin/env python3
"""prints the multiplication table from 1 to 10.

Multiplication table from 1
1
2
3
...
---
Multiplication table from 2
2
4
6
...
---
"""
__version__ = "0.1.0"
__author__ = "Don"

# base = [1,2,3,4,5,6,7,8,9,10]
numbers = list(range(1,11))
print(numbers)

# Iterable 

for number in numbers:
    print("Multiplication table from:", number)
    for other_number in numbers:
        print(number * other_number)
    print("--------")
