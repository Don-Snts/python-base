#!/usr/bin/env python3

"""Cadastro de produto
"""

__version__ = "0.1.0"

from pprint import pprint

product = {
    "name": "pen",
    "colors": ["white","blue"],
    "price": 3.23,
    "dimension":{
        "height": 12.1,
        "width": 0.8,
    },
    "in_stock": True,
    "code": 45678,
    "codebar": None, 
}

customer = {
    "name": "Don",
}


order = {
    "customer": customer,
    "product": product,
    "quantity": 3
}

total_amount = order["product"]["price"] * order["quantity"]

print(
    f"The customer, {order["customer"]["name"]}, "
    f"bought {order["quantity"]} {order["product"]["name"]} "
    f"and paid a total of {total_amount}"
    )
