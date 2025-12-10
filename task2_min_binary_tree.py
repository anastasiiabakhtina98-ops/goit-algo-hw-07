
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

def find_min(root):
    if root is None:
        return None  
    current = root
    while current.left is not None:
        current = current.left
    return current.key

root = None
for value in [5, 3, 7, 2, 4, 6, 8]:
    root = insert(root, value)

min_value = find_min(root)
print("Найменше значення в дереві:", min_value)  # виведе 2



