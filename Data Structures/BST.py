class BSTNode:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

    def add_child(self,data):
        if data == self.data:
            return
        if data<self.data:
            #adding to left sub tree
            #checks if there's existing node at the right
            if self.left:
                self.left.add_child(data)
                #recursively calls add_child on every self.left
            else:
                self.left = BSTNode(data)

        else:
            #adding node to right sub_tree
            #first check if there's existing node at the right
            if self.right:
                self.right.add_child(data)
            else:
                self.right = BSTNode(data)

    def in_order_traversal(self):
        elements = []

        if self.left:
            elements+=self.left.in_order_traversal()
            #this works because in_order_traversal always returns a list - elements

        #now we can't go further left, so left most element appended to elements
        elements.append(self.data)

        if self.right:
            elements += self.right.in_order_traversal()

        return elements

    def search(self,val):
        if self.data == val:
            return True

        if val < self.data:
            if self.left:
                return self.left.search(val)
            else:
                return False

        if val>self.data:
            if self.right:
                return self.right.search(val)
            else:
                return False
def build_tree(elements):
    root = BSTNode(elements[0])
    for i in range(1, len(elements)):
        root.add_child(elements[i])
    return root

if __name__ == '__main__':
    numbers = [17,8,2,3,35,20,7,42]
    ntree = build_tree(numbers)
    print(ntree.in_order_traversal())
    print(ntree.search(17))
    print(ntree.search(44))

    countries = ["India","USA","Pakistan","China","Zimbabwe"]
    ctree = build_tree(countries)

    #in_order_traversal sorts the strings alphabetically, because in python the >,< operators can work on strings to sort them alphabetically
    print(ctree.in_order_traversal())
    print(ctree.search("Pakistan"))
    print(ctree.search("Poland"))
