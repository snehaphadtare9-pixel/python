# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 16:29:18 2026

@author: User
"""

try:

 total_bill = float(input("Enter total bill: "))

 people = int(input("Enter number of people:"))

 share = total_bill / people

 print("Each person should pay:", share)

except ZeroDivisionError:

 print("Error: Cannot divide among zero people!")

except ValueError:

 print("Invalid input!")