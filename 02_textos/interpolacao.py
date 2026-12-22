#!/usr/bin/env python3
"""Print the message from  an email

"""

__version__ ="0.1.0"

email_tmpl = """
Hello, %(name)s
 
Are you interested in buying %(product)s?

This product is great for solving %(text)s
 
Click now on %(link)s
 
Only %(quantity)d avaliable!

Special price %(price).2f
"""

import sys
import os

arguments = sys.argv[1:]
if not arguments:
    print ("Enter the name of the email file")
    sys.exit(1)

filename = arguments[0]
templatename = arguments[1]
path = os.curdir
filepath = os.path.join(path,filename)
templatepath = os.path.join(path,templatename)

for line in open(filepath):
    name, email = line.split(",")
    
    print(f"Sending an email to: {email}")
    print()
    print(open(templatepath).read()
    % {
        "name": name,
        "product": "pen",
        "text": "Write very good!",
        "link": "https://pen.com.br",
        "quantity": 3,
        "price": 50.5,
    }
    )
    print("-" * 50)
