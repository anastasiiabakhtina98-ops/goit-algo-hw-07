class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root


def sum_tree(root):
    if root is None:
        return 0
    return root.key + sum_tree(root.left) + sum_tree(root.right)


root = None
for value in [5, 3, 7, 2, 4, 6, 8]:
    root = insert(root, value)

total_sum = sum_tree(root)
print("Сума всіх значень у дереві:", total_sum)  # Виведе 35
