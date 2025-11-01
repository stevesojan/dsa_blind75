#PRACTICING CODE for implementing a bst
#functions involve init, add_child, in_order_traversal and search

class BSTnode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

    def add_child(self,data):
        if data == self.data:
            return "Cannot have duplicate values"

        if data<self.data:
            if self.left:
                self.left.add_child(data)
            else:
                self.left = BSTnode(data)

        if data>self.data:
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BSTnode(data)

    def in_order_traversal(self):
        #so in a micro way during recursion, it creates multiple instances of an
        #array elements for each node, which are added in a micro way and eventually
        #sum up to give the final array, elements,
        elements = []
        if self.left:
            elements+=self.left.in_order_traversal()
        elements.append(self.data)
        if self.right:
            elements+=self.right.in_order_traversal()
        return elements

    def search(self,val):
        if self.data == val:
            return True

        if val<self.data:
            if self.left:
                return self.left.search(val)
            return False

        if val>self.data:
            if self.right:
                return self.right.search(val)
            return False

def build_tree(elements):
    root = BSTnode(elements[0])
    for i in range(1,len(elements)):
        root.add_child(elements[i])
    return root

if __name__ == "__main__":
    num_tree = build_tree([23,32,34,67,31,42,59,60])
    print(num_tree.search(56))
    print(num_tree.search(31))
    print(num_tree.in_order_traversal())


