#!/usr/bin/env python3
import os
import logging
from logging import handlers

#BOILERPLATE
# TODO: use funciton
# TODO: User lib (loguru)
log_level = os.getenv("LOG_LEVEL", "WARNING").upper()
log = logging.Logger("don", log_level)
#ch = logging.StreamHandler() #Console/Terminal/stderr
#ch.setLevel(log_level)
fh = handlers.RotatingFileHandler(
    "meulog.log", 
    maxBytes=10**6, # 10**6
    backupCount = 10,)
fmt = logging.Formatter(
    "%(asctime)s  %(name)s  %(levelname)s " "l:%(lineno)d f:%(filename)s: %(message)s"
)
#ch.setFormatter(fmt)
fh.setFormatter(fmt)
#log.addHandler(ch)
log.addHandler(fh)

"""
log.debug("Message for developers, QA, and sysadmins")
log.info("General message for users")
log.warning("Warning that does not cause an error")
log.error("Error that affects a single execution")
log.critical("General error, e.g., database is down")
"""
try:
    1/0
except ZeroDivisionError as e:
    log.error("Deu ruim %s",str(e))
