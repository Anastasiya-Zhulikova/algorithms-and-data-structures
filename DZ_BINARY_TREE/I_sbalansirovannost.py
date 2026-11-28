import sys
import queue

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
        self.left_len = 0
        self.right_len = 0

    def insert(self, x):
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
            else:
                return

    def get_height(self, node):
        if node is None:
            return 0
        return 1 + max(self.get_height(node.left), self.get_height(node.right))

    def is_balanced(self):
        q = queue.Queue()
        q.put(self.root)

        while not q.empty():
            node = q.get()
            if node is not None:
                left_h = self.get_height(node.left)
                right_h = self.get_height(node.right)

                if abs(left_h - right_h) > 1:
                    return False

                q.put(node.left)
                q.put(node.right)

        return True

def main():
    tree = BinaryTree()
    for el in map(int, sys.stdin.read().split()):
        if el == 0:
            break
        tree.insert(el)

    if tree.is_balanced():
        print("YES")
    else:
        print("NO")

if __name__ == '__main__':
    main()