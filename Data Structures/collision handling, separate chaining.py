# -*- coding: utf-8 -*-
"""
Created on Wed Dec 25 11:26:45 2024

@author: Steve
"""

#collision handling, here separate chaining

#defining the hash table
#effectively hash tables are arrays with hashing functions that map keys to values

#hash table that performs separate chaining for collision handling
#so first the array
class Hash_Table:
    def __init__(self):
        self.MAX = 10
        self.arr = [[] for i in range(self.MAX)]
        
#then the hash function
    def get_hash(self,char):
        h = 0
        for c in char:
            h += ord(c)
        return h%self.MAX
    
    def __setitem__(self,key,val):
        d = self.get_hash(key)
        found = False
        #now to make sure that a key already present can be overwritten
        for idx, element in enumerate(self.arr[d]):
            if len(element) == 2 and element[0] == key:
                self.arr[d][idx] = (key,val)
                found = True
                break
                
        if found == False:
            self.arr[d].append((key,val))
        
        
    def __getitem__(self,key):
        b = self.get_hash(key)
        for i in range(len(self.arr[b])):
            if self.arr[b][i][0] == key:
                return self.arr[b][i][1]
                break
    
    
a = Hash_Table()
a['march 6'] = 90
a['march 8'] = 76
a['march 4'] = 67
a['march 5'] = 50
a['march 17'] = 102

a.arr    