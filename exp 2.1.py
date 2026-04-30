# -*- coding: utf-8 -*-
"""
Created on Thu Apr 30 10:51:43 2026

@author: User
"""

print("Traffic Police Systems detector")



speed = float(input("Enter vehicle speed (ikm/h): "))

SPEED_LIMIT = 60 
if speed > SPEED_LIMIT:
     print( "Overspeeding detected!")
     print("Fine: 21000")
else:
    print("You are within the speed limit.Drive safely!")