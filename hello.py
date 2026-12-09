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
__version__ = "0.0.1"
__author__ = "Don"
__license__ = "Unlicense"

import os

current_language = os.getenv("LANG","en_US")[:5]

message = "Hello World"

if current_language == "pt_BR":
    message = "Olá, Mundo!"
elif current_language == "it_IT":
    message = "Ciao, Mondo!"
elif current_language == "es_SP":
    message = "Hola, Mundo!"
elif current_language == "fr_FR":
    message = "Bonjour Monde"
print(message) 
