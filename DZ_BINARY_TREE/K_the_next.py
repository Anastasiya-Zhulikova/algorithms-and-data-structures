import sys

class Node:
    #Жестко ограничиваем количество полей класса, чтобы
    #мы не могли добавлять новые. По умолчанию Python выделяет
    #больше памяти, чтобы такая функция была доступна
    __slots__ = ("data", "left", "right")

    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:

    def __init__(self):
        self.root = None

    def add(self, x):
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

    def next(self, x):
        curr = self.root
        ans = -1

        while curr is not None:
            if curr.data >= x:
                ans = curr.data
                curr = curr.left
            else:
                curr = curr.right

        return ans


def main():
    ls = sys.stdin.read().splitlines()
    if not ls:
        return

    n = int(ls[0])
    tree = BinaryTree()
    last_op = "+"
    last_ans = 0

    for line in ls[1 : n+1]:
        op, el_str = line.split()
        el = int(el_str)

        if op == "+":
            if last_op == "?":
                tree.add((el + last_ans) % 10**9)
            else:
                tree.add(el)
            last_op = "+"
        else:
            last_ans = tree.next(el)
            print(last_ans)
            last_op = "?"


if __name__ == "__main__":
    main()