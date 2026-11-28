class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinaryTree:
    def __init__(self):
        self.root = None

    def search(self, node, x):
        if node is None:
            return False
        if node.data == x:
            return True
        if x < node.data:
            return self.search(node.left, x)
        return self.search(node.right, x)

    def insert(self, node, x):
        if node is None:
            return Node(x)
        if x < node.data:
            node.left = self.insert(node.left, x)
        elif x > node.data:
            node.right = self.insert(node.right, x)
        return node

    def find_min_node(self, node):
        if node.left is None:
            return node
        return self.find_min_node(node.left)

    def find_max_node(self, node):
        if node.right is None:
            return node
        return self.find_max_node(node.right)

    def delete(self, node, x):
        # ищем элемент
        if node is None:
            return None
        if x < node.data:
            node.left = self.delete(node.left, x)
        elif x > node.data:
            node.right = self.delete(node.right, x)
        #если ребенка два
        elif not (node.left is None) and not (node.right is None):
            node.data = self.find_max_node(node.left).data
            node.left = self.delete(node.left, node.data)
        #если ребенок один
        elif not (node.left is None):
            node = node.left
        elif not (node.right is None):
            node = node.right
        #если детей нет
        else:
            node = None
        return node

    def printtree(self, node, level):
        if node is None:
            return None
        self.printtree(node.left, level+1)
        print("." * level + str(node.data))
        self.printtree(node.right, level+1)

tree = BinaryTree()

while True:
    try:
        command = input().strip()
        if command[:3] == "ADD":
            n = int(command[3:])
            if tree.search(tree.root, n) is True:
                print("ALREADY")
            else:
                tree.root = tree.insert(tree.root, n)
                print("DONE")
        elif command[:6] == "DELETE":
            n = int(command[6:])
            if tree.search(tree.root, n) is True:
                tree.root = tree.delete(tree.root, n)
                print("DONE")
            else:
                print("CANNOT")
        elif command[:6] == "SEARCH":
            n = int(command[6:])
            if tree.search(tree.root, n) is True:
                print("YES")
            else:
                print("NO")
        elif command == "PRINTTREE":
            tree.printtree(tree.root, 0)
    except EOFError:
        break
