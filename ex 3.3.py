# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 15:36:57 2026

@author: User
"""

def total_stairs(n):

# Base case

 if n == 0:

      return 0

# Recursive case
 return 1 + total_stairs(n - 1)

 # Example usage

 stairs = int(input ("Enter number of steps climbed: "))

 print("Total stairs climbed:", total_stairs(stairs))

