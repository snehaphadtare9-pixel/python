# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 15:41:46 2026

@author: User
"""

# Shop Receipt Printing using Nested Loops

items = int(input("Enter number of items: "))
copies = int(input("Enter number of receipt copies: "))

for i in range(1, copies + 1):
    print("\nReceipt Copy", i)

    for j in range(1, items + 1):
        print("Item", j)