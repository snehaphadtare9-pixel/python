# -*- coding: utf-8 -*-
"""
Created on Thu Apr 23 16:15:03 2026

@author: User
"""

class Student:

   def __init__(self, name, marks):

    self.name = name

    self.marks = marks

def calculate_grade(self) :

  if self.marks >= 90:

     grade = 'A'
 
  elif self.marks >=75:
  
        grade = 'C'

  else:

      grade = 'Fail'

  print(f"{self.name} 's Grade:", grade)