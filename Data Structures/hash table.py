# -*- coding: utf-8 -*-
"""
Created on Fri Dec  6 16:52:24 2024

@author: Steve
"""

#hash table implementation python 
#dictionary is representation of hash table in python

#effectively hash tables are arrays with hashing fucntions that map keys to values

'''
stock_prices = {}
with open('aaap.txt', 'r') as f:
    for line in f:
        tokens = line.split(',')
        date = tokens[0]
        open = tokens[1]
        high = tokens[2]
        low = tokens[3]
        close = tokens[4]
        stock_prices[date] = [open,high,low,close]
# this gives the ohlc values for date ['2017-10-26'] in constant time operation i.e complexity O(1)
# WHEREAS USING AN ARRAY FOR THE SAME PROBLEM would require us to iterate over all elements in worst case(could use for loop)
# contd. thereby worst case complexity, O(n)
'''
'''just for reference purposes, here's representation of same problem by using array'''
'''
stk_pr = []
with open('aaap.txt', 'r') as f1:
    for line in f1:
        tokens1 = line.split(',')
        day = str(tokens1[0])
        o = tokens1[1]
        h = tokens1[2]
        low = tokens1[3]
        c = tokens1[4]
        stk_pr.append([day,o,h,low,c])
        
#to find the values according to the date when using array
for i in stk_pr:
    if i[0] == '2015-12-06':
        print(i[1])
        print(i[2])
        print(i[3])
        print(i[4])
 '''       
# but this is inefficient because in worst case, if date is at the bottom of the list, i will have to iterate over all values of stk_pr to reach the end
# this gives complexity as O(n)
#hence use dictionary(implementation of hash table) with complexity of O(1)

#ord() function returns the ASCII Value of any character
#now actual implementation


#print(3%5)

# first we define the hash function
#below is example of creating the hash function, you'll find actual code of hash table below
def get_hash(char):
    h = 0
    for i in char:
        h += ord(i)
    return h%100

for j in range(1,7):
    print(get_hash(f'march {j}'))

def sum_char(w):
    t = 0
    for l in w:
        t += ord(l)
    return t   

    
#creating the hash table
class Hash_Table():
    def __init__(self):
        self.max = 100
        self.arr = [None for i in range(self.max)]

    def get_hash(self, key):
        co = 0
        for c in key:
            co += ord(c)
        return co%self.max
    
    def __setitem__(self,key,val):
        d = get_hash(key) 
        self.arr[d] = val
        
    def __getitem__(self, key):
        l = get_hash(key)
        return self.arr[l]


#by using __setitem__ and __getitem__ we can set the data like a['march 6'] = 130
# and retrive data by using a['march 6'], (hit enter, gives 130 back)
    
    '''
    testing
    a = Hash_Table():
        a['march 1'] = 99
    
        a['march 2'] = 46
    '''
    
    '''
    
    a['march 4']
    Out[25]: 78
    
    '''