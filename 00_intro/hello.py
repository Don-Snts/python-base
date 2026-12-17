#!/usr/bin/env python3
"""Hello World multilingual.

Depeding on the language configured in the enviroment, the program displays the corresponding message.

How to use:

Make sure the LANG variable is properly configured example:

    export LANG=pt_br


Execution:

    python3 hello.py
    or
    ./hello.py
"""
__version__ = "0.1.2"
__author__ = "Don"
__license__ = "Unlicense"

import os

current_language = os.getenv("LANG","en_US")[:5] #slice table

message = {
    "en_US": "Hello, World!",
    "pt_BR": "Olá, Mundo!",
    "it_IT": "Ciao, Mondo!",
    "es_SP": "Hola, Mundo!",
    "fr_FR": "Bonjour, Monde!",
}

# sets (Hash TAble) - O(1) - constante
# dicts (Hash table)
  
print(message[current_language]) 
