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

import logging
import os
import sys

log_level = os.getenv("LOG_LEVEL", "WARNING").upper()
log = logging.Logger("don", log_level)
ch = logging.StreamHandler()
ch.setLevel(log_level)
fmt = logging.Formatter(
    "%(asctime)s  %(name)s  %(levelname)s " "l:%(lineno)d f:%(filename)s: %(message)s"
)
ch.setFormatter(fmt)
log.addHandler(ch)

arguments = {
    "lang": None,
    "count": 1,
}

for arg in sys.argv[1:]:
    try:
        key,value = arg.split("=")
    except ValueError as e:
        log.error(
          "You need to use `=`, you passed %s, try --key=value: %s",
            arg,
            str(e)
        )
        sys.exit(1)
            
    key = key.lstrip("-").strip()
    value = value.strip()
    
    if key not in arguments:
        print(f"Invalid option `{key}`")
        sys.exit()        
        
    arguments[key] = value
    
current_language = arguments["lang"]

if current_language is None:    
    # TODO: Usar repetição
    if "LANG" in os.environ:
        current_language = os.getenv("LANG")
    else:
        current_language = input("Choose a language:")    

current_language = current_language[:5]

msg = {
    "en_US": "Hello, World!",
    "pt_BR": "Olá, Mundo!",
    "it_IT": "Ciao, Mondo!",
    "es_SP": "Hola, Mundo!",
    "fr_FR": "Bonjour, Monde!",
}

#EAFP

try:
    message= msg[current_language]
except KeyError as e:
    print(f"[ERRO] str(e)")
    print(f"Language is insvalid, choose from {list(msg.keys())}")
    sys.exit(1)
  
print(message * int(arguments["count"])) 
