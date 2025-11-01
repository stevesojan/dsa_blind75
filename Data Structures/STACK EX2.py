# -*- coding: utf-8 -*-
"""
Created on Thu Jan  2 14:15:38 2025

@author: Steve
"""

from collections import deque


class Stack:
    def __init__(self):
        self.container = deque()

    def push(self, k):
        self.container.append(k)

    def pop(self):
        return self.container.pop()

    def peek(self):
        return self.container[-1] if self.container else None

    def is_empty(self):
        return len(self.container) == 0

def isValid(self, s):
    """
    :type s: str
    :rtype: bool
    """
    a = self.Stack()
    pairs = {")": "(", "}": "{", "]": "["}
    
    for c in s:
        if c in pairs.values():
            a.push(c)
        elif c in pairs.keys():
            if a.peek() != pairs[c]:
                return False
            a.pop()
    return a.is_empty()                
                