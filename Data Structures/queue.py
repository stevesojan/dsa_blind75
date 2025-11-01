from collections import deque
#creating class queue

class Queue:
    def __init__(self):
        self.buffer =deque()
        
    def enqueue(self,k):
        self.buffer.appendleft(k)
        
    def dequeue(self,k):
        self.buffer.pop()
        
    def is_empty(self):
        return len(self.buffer)==0
    
    def size(self):
        return len(self.buffer)

