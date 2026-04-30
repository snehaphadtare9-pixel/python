# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 16:06:24 2026

@author: User
"""

inventory = { 

"Apples": 50,

"Bananas": 30

}

item = input("Enter item name: ")

quantity = int(input ("Enter quantity to add: "))

if item in inventory:

 inventory[item] += quantity

else:

 inventory [item] = quantity

print ("Updated Inventory:", inventory)