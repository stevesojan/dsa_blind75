# -*- coding: utf-8 -*-
"""
Created on Thu Jan  2 11:31:50 2025

@author: Steve
"""

from collections import deque
stack = deque()

class Stack():
    def __init__(self):
        self.container = deque()
        
    def push(self,val):
        self.container.append(val)
        
    def pop(self):
        self.container.pop()
    
    def peek(self):
        return self.container[-1]
    
    def isempty(self):
        return len(self.container) == 0
    
    def size(self):
        return len(self.container)
    
    
s = Stack()
s.push(8)
s.push(78)
s.push(46)
