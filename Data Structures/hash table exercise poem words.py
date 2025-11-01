# -*- coding: utf-8 -*-
"""
Created on Tue Dec 31 18:11:45 2024

@author: Steve
"""


a = []
with open (r"C:\Users\Steve\OneDrive\Documents\DSA\the road not taken rfrost.txt", "r") as f:
    for i in f:
        a.extend(i.split())
        
def getf(g): 
    count = 0
    for k in range(len(a)):
        
        if a[k] == g:
            count+=1
    return count

b = set(a)

class HashTable():
    def __init__(self):
        self.MAX = 10
        self.arr = [[] for i in range(self.MAX)]
        
    def getf(self,key):
        count = 0
        for i in range(len(a)):
            if a[i] == key:
                count+=1
        return count
    
    def get_hash(self,l):
        h = 0
        for i in l:
            h += ord(i)
        return h%self.MAX
        
    
    def __setitem__(self,key,val):
        d = self.get_hash(key)
        found = False
        for idx, element in enumerate(self.arr[d]):
            if len(element) == 2 and element[0] == key:
                self.arr[d][idx] = val
                found = True
                break
        if found == False:
            self.arr[d].append((key,val))
            
    def sc(self):
        for i in b:
            self[f"{i}"] = self.getf(i)
            
ad = HashTable()
ad.sc()           
        
                
                