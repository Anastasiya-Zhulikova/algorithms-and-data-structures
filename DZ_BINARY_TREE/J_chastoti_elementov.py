import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
        self.LNR_with_counter = {}



    def insert(self, x):
        if x in self.LNR_with_counter:
            #дубликаты
            self.LNR_with_counter[x] += 1
            return
        else:
            self.LNR_with_counter[x] = 1


        #дерево пустое
        if self.root is None:
            self.root = Node(x)
            return

        curr = self.root

        while True:
            if x < curr.data:
                if curr.left is None:
                    curr.left = Node(x)
                    return
                curr = curr.left
            elif x > curr.data:
                if curr.right is None:
                    curr.right = Node(x)
                    return
                curr = curr.right

def main():
    tree = BinaryTree()
    for el in map(int, sys.stdin.read().split()):
        if el == 0:
            break
        tree.insert(el)
    for key, val in sorted(tree.LNR_with_counter.items()):
        print(key, val)

if __name__ == '__main__':
    main()