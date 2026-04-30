# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 16:32:47 2026

@author: User
"""

cart = ["shoes", "Watch", "Bag"]

try:

 index = int(input("Enter product index (0-2): "))

 print ("Selected product:", cart[index])

except IndexError:

 print("Error: Invalid product index!")

except ValueError:

 print("Please enter a valid number!")