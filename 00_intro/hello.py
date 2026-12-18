#!/usr/bin/env python3
"""Hello World multilingual.

Depeding on the language configured in the enviroment, the program displays the corresponding message.

How to use:

Make sure the LANG variable is properly configured example:

    export LANG=pt_br

or specify it using the `--lang` argument in the CLI

Otherwise, the user will have to type

Execution:

    python3 hello.py
    or
    ./hello.py
"""
__version__ = "0.1.3"
__author__ = "Don"
__license__ = "Unlicense"

import os
import sys

arguments = {
    "lang": None,
    "count": 1,
}

for arg in sys.argv[1:]:
    # TODO: Tratar ValueError
    key,value = arg.split("=")
    key = key.lstrip("-").strip()
    value = value.strip()
    if key not in arguments:
        print(f"Invalid option `{key}`")
        sys.exit()
    arguments[key] = value

current_language = arguments["lang"]
if current_language is None:    
    current_language = os.getenv("LANG")
    # TODO: Usar repetição
    if "LANG" is os.environ:
        current_language = input("Choose a language:")

current_language = current_language[:5]

message = {
    "en_US": "Hello, World!",
    "pt_BR": "Olá, Mundo!",
    "it_IT": "Ciao, Mondo!",
    "es_SP": "Hola, Mundo!",
    "fr_FR": "Bonjour, Monde!",
}

# sets (Hash TAble) - O(1) - constante
# dicts (Hash table)
  
print(message[current_language] * int(arguments["count"])) 
