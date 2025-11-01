# -*- coding: utf-8 -*-

        

#if linkedlist is empty and you want to insert at the end
"""
Created on Wed Nov 27 21:13:49 2024

@author: Steve
"""

#linkedlist

class Node:
    def __init__(self, data = None, next=None):
        self.data = data
        self.next = next
        
class LinkedList:
    def __init__(self):
        self.head = None 
        self.arr = []
        
    def insert_at_beginning(self,data):
        node = Node(data,self.head)
        self.head = node

    def print(self):
        if self.head is None:
            print('LL is empty')
            return
    
        itr = self.head
        llstr = ''
        
        while itr:
            llstr += str(itr.data,) + '-->'
            itr = itr.next
            
        print(llstr)
    #if linkedlist is empty and you want to insert at the end
    def insert_at_end(self,data):
        if self.head is None:        
        
            self.head = Node(data,None)
            return
#if linkedlist is not empty and you have to iterate over the entire LL
        itr = self.head
        while itr.next:
            itr = itr.next
        itr.next = Node(data,None)

#take list of values as input and create a new fresh linkedlist 

    def insert_as_list(self,data_list):
        self.head = None
        for data in data_list:
            self.insert_at_end(data)

#to implement function that will return the lebgth of the linkedlist

    def get_length(self,ll):
        i = 0
        itr = self.head
        while itr:
            i +=1
            itr= itr.next
        return i 

#to implement function in a LL which can remove an element at a given index    
    def remove_at(self,index):
        if index < 0 or index>= self.get_length(ll):
            raise Exception("Invalid index boy *facepalm")
            
        if index == 0:
            self.head = self.head.next
            return
        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                itr.next = itr.next.next
                break
            count+=1
            itr = itr.next
            
    def insert_at(self, index, data):
        if index<0 or index> self.get_length(ll):
            raise Exception("Index to sahi daal de bhai")
        
        if index == 0:
            self.insert_at_beginning(data)
            return
            
        if index == ll.get_length(ll):
            self.insert_at_end(data)
            return
            
        count = 0
        itr = self.head
        while itr:
            if count == index - 1:
                #we stop at previous element in count == index -1, because we have to modify the link of the previous elemnt, then new element, alongwith the pointer to the next element
                itr.next = Node(data,itr.next)
                break
            itr = itr.next
            count += 1
            
#performing linkedList exercise
    def insert_after_value(self, data_after, data_to_insert):
        itr = self.head
        while itr:
            if itr.data == data_after:
                itr.next = Node(data_to_insert, itr.next)
                break
            itr = itr.next
            
    def remove_by_value(self,data):
        itr = self.head
        while itr:
            if self.head.data == data:
                self.head = self.head.next
                break
            if itr.next.data == data:
                itr.next = itr.next.next
                break
            itr = itr.next
                
            
    def accessbyidx(self,idx):
        if idx == 0:
            return self.head.data
        
        count = 0
        itr = self.head
        while itr:
            count+=1
            if count == idx:
                return itr.data
        itr = itr.next
        

'''
if __name__ == "__main__":
    ll = LinkedList()
    ll.insert_at_beginning(23)
    ll.insert_at_beginning(47)
    ll.insert_at_end(90)

    ll.insert_at_end(87)
    
    ll.print()
    
'''
'''
if __name__ == '__main__':
    #used to ensure program is running directly from script and not as an imported module from another script
    ll = LinkedList()
    ll.insert_as_list(['23',4,"Pierre"])
    print(ll.get_length(ll))
    ll.print()
    ll.insert_at(2,9090)
    ll.insert_at(0,'223')
    ll.insert_at(4,'pp')
    ll.insert_at(4,'last')
    ll.insert_at(6,'abs last')
    print(ll.get_length(ll))
    ll.print()
    ll.insert_after_value(4, 'lets go!')
    ll.print()
    ll.remove_by_value(4)
    ll.remove_by_value('last')
    ll.print()
''' 

if __name__ == '__main__':
    ll = LinkedList()
    ll.insert_as_list(["banana","mango","grapes","orange"])
    ll.print()
    ll.insert_after_value("mango","apple") # insert apple after mango
     # remove orange from linked list
    ll.print()
    ll.remove_by_value("banana")
    ll.remove_by_value("mango")
    ll.remove_by_value("apple")
    ll.remove_by_value("grapes")
    
    ll.print()
    ll.accessbyidx(0)                  