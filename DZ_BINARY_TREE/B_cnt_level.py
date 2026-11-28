import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
        self.max_depth = 0

    def insert(self, x):
        #дерево пустое
        if self.root is None:
            self.root = Node(x)
            self.max_depth = 1
            return

        curr = self.root
        depth = 1

        while True:
            depth += 1
            if x < curr.data:
                if curr.left is None:
                    curr.left = Node(x)
                    if depth > self.max_depth:
                        self.max_depth = depth
                    return
                curr = curr.left
            elif x > curr.data:
                if curr.right is None:
                    curr.right = Node(x)
                    if depth > self.max_depth:
                        self.max_depth = depth
                    return
                curr = curr.right
            #дубликаты
            else:
                return

tree = BinaryTree()
ls = map(int, sys.stdin.read().split())
for el in ls:
    if el == 0:
        break
    tree.insert(el)
print(tree.max_depth)