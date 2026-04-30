# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 16:08:33 2026

@author: User
"""

# Appending attendance

with open ("attendance.txt", "a") as file:

 roll = input("Enter roll number: ")

name = input("Enter name: ")

status = input ("Present/Absent: ")

file.write(f"{roll},{name},{status}\n")

print ("Record added successfully!")