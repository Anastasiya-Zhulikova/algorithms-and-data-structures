import sys

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None
        self.LNR = []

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
    #     self.order_up(node.left)
    #     self.LNR.append(node.data)
    #     self.order_up(node.right)

    def order_up(self):
        stack = []
        curr = self.root

        while stack or curr is not None:
            #левые корни/дети до упора в стек
            while curr is not None:
                stack.append(curr)
                curr = curr.left

            #достаем левый узел из стека
            curr = stack.pop()
            self.LNR.append(curr.data)

            #если у правого ребенка есть ещё левый ребёнок, то идём к этой ветке
            curr = curr.right


def main():
    tree = BinaryTree()
    for el in map(int, sys.stdin.read().split()):
        if el == 0:
            break
        tree.insert(el)
    tree.order_up()
    for i in tree.LNR:
        print(i)


if __name__ == '__main__':
    main()