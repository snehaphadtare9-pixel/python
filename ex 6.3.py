# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 16:12:22 2026

@author: User
"""

# Reading complaints

try:

 with open ("complaints.txt", "r") as file:

  print("Complaints List:")

  for line in file:

   print(line.strip())

except FileNotFoundError:

 print("Complaint file not found!")