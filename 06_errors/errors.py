#!/usr/bin/env python3
import os
import sys

# EAFP - Easy to ASk Forgiveness than permission
# (É mais fácil pedir perdão do que permissão)

try:
    names = open("names.txt").readlines() 
except FileNotFoundError as e: 
    print(f"[Error] {str(e)}")
    sys.exit(1)
    #TODO: usar retry   
 
try:
    print(names[2])
except: #Bare except 
    print("[Error] Missing name in the list")
    sys.exit(1)
