# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 16:03:03 2026

@author: User
"""

library = { 

"Maths": 500,

"Science": 650,

"English": 400
}
book = input("Enter book name to update price: ")

if book in library:

  new_price = int(input("Enter new price: "))

  library[book] = new_price

  print("Updated Library:", library)

else:

 print("Book not found")

