# -*- coding: utf-8 -*-
"""
Created on Thu Dec 26 20:12:40 2024

@author: Steve
"""
#hash table exercise

class Hash_Table:
    def __init__(self):
        self.MAX = 12
        self.arr = [[] for i in range(self.MAX)]
        
    def get_hash(self,char):
        h = 0
        for c in char:
            h += ord(c)
        return h%self.MAX
    
    def __setitem__(self,key,val):
        k = self.get_hash(key)
        found = False
        for idx, element in enumerate(self.arr[k]):
            if len(element) == 2 and element[0] == 'key':
                self.arr[k][idx] = val
                found = True
                break
                
        if found == False:
            self.arr[k].append((key,val))
    
    def __getitem__(self,key):
        b = self.get_hash(key)
        for i in range(len(self.arr[b])):
            if self.arr[b][i][0] == key:
                return self.arr[b][i][1]
                break
        
    def average_temp(self,t):
        h = 0
        for i in range(t):
            h += self[f'Jan {i+1}']
        return h/t
    
    def f_max(self,t):
        ab  = []
        for i in range(1,t):
            ab.append(self[f'Jan {i}'])
            
        return max(ab)
            
    
a = Hash_Table()
a['Jan 1'] = 27
a['Jan 2'] = 31
a['Jan 3'] = 23
a['Jan 4'] = 34
a['Jan 5'] = 37
a['Jan 6'] = 38
a['Jan 7'] = 29
a['Jan 8'] = 30
a['Jan 9'] = 35
a['Jan 10'] = 30


#average temp in the first week of jan
    

    