class TreeNode:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


class BinarySearchTree:
    
    def __init__(self):
        self.root = None
    
    def insert(self, key, value=None):
        if not self.root:
            self.root = TreeNode(key, value)
        else:
            self._insert_recursive(self.root, key, value)
    
    def _insert_recursive(self, node, key, value):
        if key < node.key:
            if node.left is None:
                node.left = TreeNode(key, value)
            else:
                self._insert_recursive(node.left, key, value)
        elif key > node.key:
            if node.right is None:
                node.right = TreeNode(key, value)
            else:
                self._insert_recursive(node.right, key, value)
        else:
            node.value = value
        
        self._update_height(node)
    
    def search(self, key):
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node, key):
        if node is None:
            return None
        if key == node.key:
            return node.value
        elif key < node.key:
            return self._search_recursive(node.left, key)
        else:
            return self._search_recursive(node.right, key)
    
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)
    
    def _delete_recursive(self, node, key):
        if node is None:
            return None
        
        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            
            min_node = self._find_min(node.right)
            node.key = min_node.key
            node.value = min_node.value
            node.right = self._delete_recursive(node.right, min_node.key)
        
        if node:
            self._update_height(node)
        
        return node
    
    def _find_min(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def height(self):
        return self._height_recursive(self.root)
    
    def _height_recursive(self, node):
        if node is None:
            return 0
        return node.height
    
    def _update_height(self, node):
        if node:
            left_height = self._height_recursive(node.left)
            right_height = self._height_recursive(node.right)
            node.height = max(left_height, right_height) + 1
    
    def is_balanced(self):
        """Проверка сбалансированности дерева"""
        return self._is_balanced_recursive(self.root)
    
    def _is_balanced_recursive(self, node):
        if node is None:
            return True
        
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        
        if abs(left_height - right_height) > 1:
            return False
        
        return (self._is_balanced_recursive(node.left) and 
                self._is_balanced_recursive(node.right))
    
    def inorder_traversal(self):
        """Обход дерева в порядке возрастания (для теста)"""
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)
    
    def print_tree(self):
        """Визуализация дерева (упрощенная версия)"""
        if not self.root:
            print("Дерево пустое")
            return
        
        lines = []
        self._print_tree_recursive(self.root, "", True, lines)
        print("\n" + "=" * 40)
        print("Визуализация дерева:")
        print("=" * 40)
        for line in lines:
            print(line)
    
    def _print_tree_recursive(self, node, prefix, is_left, lines):
        if node is not None:
            lines.append(prefix + ("└── " if is_left else "┌── ") + str(node.key))
            
            if node.left or node.right:
                if node.right:
                    self._print_tree_recursive(node.right, prefix + ("    " if is_left else "│   "), False, lines)
                if node.left:
                    self._print_tree_recursive(node.left, prefix + ("    " if is_left else "│   "), True, lines)
    
    def display(self):
        """Альтернативный метод отображения дерева"""
        if not self.root:
            print("Дерево пустое")
            return
        
        print("\nСтруктура дерева:")
        self._display_recursive(self.root, 0)
    
    def _display_recursive(self, node, level):
        if node is not None:
            self._display_recursive(node.right, level + 1)
            print(' ' * 4 * level + '->', node.key, f"(h={node.height})")
            self._display_recursive(node.left, level + 1)