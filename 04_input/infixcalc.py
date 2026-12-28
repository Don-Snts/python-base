#!/usr/bin/env python3
"""Infix Calculator

How its works:

[operation] [n1] [n2]

Operations:
sum -> +
sub -> -
mul -> *
div -> /

Use:
$ infixcalc.py sum 5 2
7

$ infixcalc.py mul 10 5
50

$ infixcalc.py
operation: sum
n1: 5
n2: 4
9

The results will be salved in `infixcalc.log`
"""
__version__ ="0.1.0"
__author__ = "Don"

import sys
import os 
from datetime import datetime

arguments = sys.argv[1:]

if not arguments:
    operation = input("Operation:")
    n1 = float(input("n1:"))
    n2 = float(input("n2:"))
    arguments = [operation, n1, n2]
    
if len(arguments) != 3:
    print("invalid number of arguments")
    print("ex: `num 5 5`")
    sys.exit(1)
else:
    operation, *nums = arguments

valid_operations = ("sum","sub","mul","div")

if operation not in valid_operations:
    print(f"Invalid Operation:`{operation}`")
    print(valid_operations)
    sys.exit(1)

validated_nums = []

for num in nums:
    if not num.replace(".","").isdigit():
        print(f"Invalid Number: {num}")
    if "." in num:
        num = float(num)
    else:     
        num = int(num)
    validated_nums.append(num)
n1,n2 = validated_nums

#TODO: user dict de funcoes

if operation == "sum":
    result = n1 + n2

elif operation == "sub":
    result = n1 - n2

elif operation == "mul":
    result = n1 * n2 

elif operation == "div":
    result = n1 / n2

path = os.curdir
filepath = os.path.join(path,"infixcalc.log")
timestamp = datetime.now().isoformat()
user = os.getenv("USER","anonymous")

print(f"O resultado é {result}")

try:
    with open(filepath, "a") as file_:
        file_.write(f"{timestamp} - {user} - {operation}, {n1}, {n2} = {result}\n")
except PermissionError as e:

    print(str(e))    
    sys.exit(1)
