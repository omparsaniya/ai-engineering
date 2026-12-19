# TREE IMPLEMENTATION USING CLASS
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
class BinaryTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self._insert_recursively(self.root, data)

    def _insert_recursively(self, node, data):
        if data < node.data:
            if node.left is None:
                node.left = Node(data)
            else:
                self._insert_recursively(node.left, data)
        else:
            if node.right is None:
                node.right = Node(data)
            else:
                self._insert_recursively(node.right, data)

    def inorder_traversal(self, node):
        if node:
            self.inorder_traversal(node.left)
            print(node.data, end=' ')
            self.inorder_traversal(node.right)

    def preorder_traversal(self, node):
        if node:
            print(node.data, end=' ')
            self.preorder_traversal(node.left)
            self.preorder_traversal(node.right)

    def postorder_traversal(self, node):
        if node:
            self.postorder_traversal(node.left)
            self.postorder_traversal(node.right)
            print(node.data, end=' ')

# BINARY SEARCH TREE IMPLEMENTATION
class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self._insert_recursively(self.root, data)

    def _insert_recursively(self, node, data):
        if data < node.data:
            if node.left is None:
                node.left = Node(data)
            else:
                self._insert_recursively(node.left, data)
        else:
            if node.right is None:
                node.right = Node(data)
            else:
                self._insert_recursively(node.right, data)

    def search(self, data):
        return self._search_recursively(self.root, data)

    def _search_recursively(self, node, data):
        if node is None or node.data == data:
            return node
        if data < node.data:
            return self._search_recursively(node.left, data)
        return self._search_recursively(node.right, data)


# AVL TREE IMPLEMENTATION
class AVLTree:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
        else:
            self.root = self._insert_recursively(self.root, data)

    def _insert_recursively(self, node, data):
        if node is None:
            return Node(data)

        if data < node.data:
            node.left = self._insert_recursively(node.left, data)
        else:
            node.right = self._insert_recursively(node.right, data)

        # Update the height of the ancestor node
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))

        # Get the balance factor
        balance = self._get_balance(node)

        # If the node becomes unbalanced, then there are 4 cases

        # Left Left Case
        if balance > 1 and data < node.left.data:
            return self._right_rotate(node)

        # Right Right Case
        if balance < -1 and data > node.right.data:
            return self._left_rotate(node)

        # Left Right Case
        if balance > 1 and data > node.left.data:
            node.left = self._left_rotate(node.left)
            return self._right_rotate(node)

        # Right Left Case
        if balance < -1 and data < node.right.data:
            node.right = self._right_rotate(node.right)
            return self._left_rotate(node)

        return node

    def _left_rotate(self, z):
        y = z.right
        T2 = y.left

        # Perform rotation
        y.left = z
        z.right = T2
        # Update heights
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        return y
    def _right_rotate(self, z):
        y = z.left
        T3 = y.right

        # Perform rotation
        y.right = z
        z.left = T3
        # Update heights
        z.height = 1 + max(self._get_height(z.left), self._get_height(z.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        return y
    def _get_height(self, node):
        if node is None:
            return 0
        return node.height
    def _get_balance(self, node):
        if node is None:
            return 0
        return self._get_height(node.left) - self._get_height(node.right)
    def inorder_traversal(self, node):
        if node:
            self.inorder_traversal(node.left)
            print(node.data, end=' ')
            self.inorder_traversal(node.right)
    def preorder_traversal(self, node):
        if node:
            print(node.data, end=' ')
            self.preorder_traversal(node.left)
            self.preorder_traversal(node.right)
    def postorder_traversal(self, node):
        if node:
            self.postorder_traversal(node.left)
            self.postorder_traversal(node.right)
            print(node.data, end=' ')
# 2-3 TREE IMPLEMENTATION
class TwoThreeNode:
    def __init__(self, data):
        self.data = [data]
        self.children = []
        self.is_leaf = True
    def insert(self, data):
        if self.is_leaf:
            self.data.append(data)
            self.data.sort()
            if len(self.data) > 2:
                return self.split()
            return None
        else:
            if data < self.data[0]:
                child = self.children[0]
            elif len(self.data) == 1 or data < self.data[1]:
                child = self.children[1]
            else:
                child = self.children[2]
            new_child = child.insert(data)
            if new_child:
                self.data.append(new_child.data[0])
                self.data.sort()
                self.children.append(new_child)
                self.children.sort(key=lambda x: x.data[0])
                if len(self.data) > 2:
                    return self.split()
            return None
    def split(self):
        mid_index = 1
        mid_value = self.data[mid_index]
        new_node = TwoThreeNode(mid_value)
        new_node.is_leaf = self.is_leaf
        new_node.data = self.data[mid_index + 1:]
        self.data = self.data[:mid_index]
        if not self.is_leaf:
            new_node.children = self.children[mid_index + 1:]
            self.children = self.children[:mid_index + 1]
        return new_node
    def search(self, data):
        if data in self.data:
            return True
        if self.is_leaf:
            return False
        if data < self.data[0]:
            return self.children[0].search(data)
        elif len(self.data) == 1 or data < self.data[1]:
            return self.children[1].search(data)
        else:
            return self.children[2].search(data)
    