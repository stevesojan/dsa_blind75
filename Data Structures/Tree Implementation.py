class TreeNode:
    def __init__(self,data):
        self.data = data
        self.children = []
        self.parent = None

    def add_child(self,child):
        child.parent = self
        self.children.append(child)

    def print_tree(self):
        print(self.data)
        if self.children:
            for i in self.children:
                i.print_tree()

    def get_level(self):
        level = 0
        current_node = self
        while current_node.parent:
            current_node = current_node.parent
            level +=1
        return level

    def pretty_print(self):
        current = self
        level = current.get_level()
        print("|" + "-"*5*level +self.data)
        if self.children:
            for i in self.children:
                i.pretty_print()


def build_tree():
    root = TreeNode("Electronics")
    laptop = TreeNode("Laptops")
    mobiles = TreeNode("Mobiles")
    tv = TreeNode("TV")

    root.add_child(laptop)
    root.add_child(mobiles)
    root.add_child(tv)

    laptop.add_child(TreeNode('Mac'))
    laptop.add_child(TreeNode("ThinkPad"))
    laptop.add_child(TreeNode("Razer"))

    mobiles.add_child(TreeNode("Nothing"))
    mobiles.add_child(TreeNode("Apple"))
    mobiles.add_child(TreeNode("Samsung"))

    tv.add_child(TreeNode("Sony"))
    tv.add_child(TreeNode("LG"))
    tv.add_child(TreeNode("Samsung"))

    return root


t = build_tree()
t.pretty_print()




