#!/usr/bin/env python3
"""prints the multiplication table from 1 to 10.

---Multiplication table from 1---
            1 x 1 = 1
            1 x 2 = 2
            1 x 3 = 3
...
#################################
---Multiplication table from 2---

            2 x 1 = 2
            2 x 2 = 4
            2 x 3 = 6
...
#################################
"""
__version__ = "0.1.1"
__author__ = "Don"

# base = [1,2,3,4,5,6,7,8,9,10]
# Iterable 
numbers = list(range(1,11))

for n1 in numbers:
    print("{:-^34}".format(f"Multiplication table from {n1}"))
    print()
    for n2 in numbers:
        result = n1 * n2
        print("{:^34}".format(f"{n1} x {n2} = {result}"))

    print("#"*34)
