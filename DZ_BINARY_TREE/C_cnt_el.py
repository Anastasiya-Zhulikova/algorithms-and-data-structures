import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
        self.cnt_el = 0

    def insert(self, x):
        #дерево пустое
        if self.root is None:
            self.root = Node(x)
            self.cnt_el = 1
            return

        curr = self.root

        while True:
            if x < curr.data:
                if curr.left is None:
                    curr.left = Node(x)
                    self.cnt_el += 1
                    return
                curr = curr.left
            elif x > curr.data:
                if curr.right is None:
                    curr.right = Node(x)
                    self.cnt_el += 1
                    return
                curr = curr.right
            #дубликаты
            else:
                return

def main():
    tree = BinaryTree()
    for el in map(int, sys.stdin.read().split()):
        if el == 0:
            break
        tree.insert(el)
    print(tree.cnt_el)

if __name__ == '__main__':
    main()

# ls = set(map(int, input().split()))
# print(len(ls)-1)