# -*- coding: utf-8 -*-
"""
Created on Thu Jan  2 13:51:47 2025

@author: Steve
"""
from collections import deque
string  = "We will conquer COVID-19"
a = []
class Stack:
    
    def __init__(self):
        self.container = deque()
        
    def push(self,val):
        self.container.append(val)
        
    def pop(self):
        return self.container.pop()
        
    def size(self):
        return len(self.container)

d = Stack()
for i in range(len(string)):
    d.push(string[i])
d.container
for i in range(d.size()):
    a.append(d.pop())
    
print("".join(a))
        


    
        
    