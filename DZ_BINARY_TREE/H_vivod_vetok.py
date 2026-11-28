import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
        self.NLR = []
        self.stick_in_tree = []

    def insert(self, x):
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

    # def order_up(self, node):
    #     if node is None:
    #         return
    #     self.NLR.append(node.data)
    #     self.order_up(node.left)
    #     self.order_up(node.right)

    def order_up(self):
        if self.root is None:
            return
        stack = [self.root]

        while stack:
            kids = 0
            #достаем текущий корень из стека
            curr = stack.pop()
            self.NLR.append(curr.data)

            #если есть правый ребёнок, отправляем в стек
            if curr.right is not None:
                stack.append(curr.right)
                kids += 1

            #если есть левый ребёнок, отправляем в стек
            if curr.left is not None:
                stack.append(curr.left)
                kids += 1

            if kids == 1:
                self.stick_in_tree.append(curr.data)


def main():
    tree = BinaryTree()
    for el in map(int, sys.stdin.read().split()):
        if el == 0:
            break
        tree.insert(el)
    tree.order_up()
    for i in sorted(tree.stick_in_tree):
        print(i)

if __name__ == '__main__':
    main()