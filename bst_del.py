class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = TreeNode(data)
        else:
            self._insert(self.root, data)

    def _insert(self, node, data):
        if data < node.data:
            if node.left is None:
                node.left = TreeNode(data)
            else:
                self._insert(node.left, data)
        else:
            if node.right is None:
                node.right = TreeNode(data)
            else:
                self._insert(node.right, data)

    def delete(self, data):
        self.root = self._delete(self.root, data)

    def _delete(self, node, data):
        if node is None:
            return node

        if data < node.data:
            node.left = self._delete(node.left, data)

        elif data > node.data:
            node.right = self._delete(node.right, data)

        else:
            if node.left is None and node.right is None:
                return None

            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            successor = self._find_min(node.right)
            node.data = successor.data
            node.right = self._delete(node.right, successor.data)

        return node

    def _find_min(self, node):
        while node.left:
            node = node.left
        return node

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


# Test
bst = BST()
values = [50, 30, 70, 20, 40, 60, 80, 25, 35]

for v in values:
    bst.insert(v)

print("Original BST:", end=" ")
bst.inorder(bst.root)
print()

print("Delete 20:")
bst.delete(20)
bst.inorder(bst.root)
print()

print("Delete 30:")
bst.delete(30)
bst.inorder(bst.root)
print()

print("Delete 50:")
bst.delete(50)
bst.inorder(bst.root)
print()