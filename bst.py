from typing import Any, Optional, Tuple


class TreeNode:
    """Узел бинарного дерева поиска."""
    
    def __init__(self, key: int, value: Any = None) -> None:
        """
        Инициализирует узел дерева.
        
        Args:
            key: Ключ узла
            value: Значение, хранимое в узле
        """
        self.key: int = key
        self.value: Any = value
        self.left: Optional[TreeNode] = None
        self.right: Optional[TreeNode] = None
        self.height: int = 1


class BinarySearchTree:
    """Бинарное дерево поиска."""
    
    def __init__(self) -> None:
        """Инициализирует пустое бинарное дерево поиска."""
        self.root: Optional[TreeNode] = None
    
    def insert(self, key: int, value: Any = None) -> None:
        """
        Вставляет элемент в дерево.
        
        Args:
            key: Ключ для вставки
            value: Значение для хранения
            
        Note:
            Если ключ уже существует, значение обновляется.
        """
        self.root = self._insert(self.root, key, value)
    
    def _insert(self, node: Optional[TreeNode], key: int, value: Any) -> TreeNode:
        """
        Рекурсивно вставляет элемент в поддерево.
        
        Args:
            node: Корень поддерева
            key: Ключ для вставки
            value: Значение для хранения
            
        Returns:
            Новый корень поддерева
        """
        if node is None:
            return TreeNode(key, value)
        
        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key > node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value = value
        
        # Обновляем высоту узла
        self._update_height(node)
        
        return node
    
    def search(self, key: int) -> Optional[Any]:
        """
        Ищет элемент по ключу.
        
        Args:
            key: Ключ для поиска
            
        Returns:
            Значение, если ключ найден, иначе None
        """
        node = self._search(self.root, key)
        return node.value if node else None
    
    def _search(self, node: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        """
        Рекурсивно ищет узел по ключу в поддереве.
        
        Args:
            node: Корень поддерева
            key: Ключ для поиска
            
        Returns:
            Найденный узел или None
        """
        if node is None or node.key == key:
            return node
        
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)
    
    def delete(self, key: int) -> None:
        """
        Удаляет элемент из дерева по ключу.
        
        Args:
            key: Ключ для удаления
            
        Raises:
            KeyError: Если ключ не найден в дереве
        """
        if not self.contains(key):
            raise KeyError(f"Ключ {key} не найден в дереве")
        
        self.root = self._delete(self.root, key)
    
    def _delete(self, node: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        """
        Рекурсивно удаляет узел из поддерева.
        
        Args:
            node: Корень поддерева
            key: Ключ для удаления
            
        Returns:
            Новый корень поддерева
        """
        if node is None:
            return None
        
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            # Узел найден, удаляем его
            # Случай 1: Узел без потомков или с одним потомком
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                # Случай 2: Узел с двумя потомками
                # Находим минимальный узел в правом поддереве
                min_node = self._find_min(node.right)
                # Копируем данные из минимального узла
                node.key = min_node.key
                node.value = min_node.value
                # Удаляем минимальный узел
                node.right = self._delete(node.right, min_node.key)
        
        # Обновляем высоту узла
        if node:
            self._update_height(node)
        
        return node
    
    def _find_min(self, node: TreeNode) -> TreeNode:
        """
        Находит узел с минимальным ключом в поддереве.
        
        Args:
            node: Корень поддерева
            
        Returns:
            Узел с минимальным ключом
        """
        current = node
        while current.left is not None:
            current = current.left
        return current
    
    def height(self) -> int:
        """
        Возвращает высоту дерева.
        
        Returns:
            Высота дерева (0 для пустого дерева)
        """
        return self._height(self.root)
    
    def _height(self, node: Optional[TreeNode]) -> int:
        """
        Рекурсивно вычисляет высоту узла.
        
        Args:
            node: Узел
            
        Returns:
            Высота узла (0 для None)
        """
        if node is None:
            return 0
        return node.height
    
    def _update_height(self, node: TreeNode) -> None:
        """
        Обновляет высоту узла на основе высот потомков.
        
        Args:
            node: Узел для обновления
        """
        node.height = 1 + max(
            self._height(node.left),
            self._height(node.right)
        )
    
    def is_balanced(self) -> bool:
        """
        Проверяет, является ли дерево сбалансированным.
        
        Returns:
            True если дерево сбалансировано, иначе False
            
        Note:
            Дерево считается сбалансированным, если для каждого узла
            разница высот левого и правого поддеревьев не превышает 1.
        """
        return self._is_balanced(self.root)
    
    def _is_balanced(self, node: Optional[TreeNode]) -> bool:
        """
        Рекурсивно проверяет сбалансированность поддерева.
        
        Args:
            node: Корень поддерева
            
        Returns:
            True если поддерево сбалансировано, иначе False
        """
        if node is None:
            return True
        
        left_height = self._height(node.left)
        right_height = self._height(node.right)
        
        if abs(left_height - right_height) > 1:
            return False
        
        return (self._is_balanced(node.left) and 
                self._is_balanced(node.right))
    
    def contains(self, key: int) -> bool:
        """
        Проверяет, содержит ли дерево ключ.
        
        Args:
            key: Ключ для проверки
            
        Returns:
            True если ключ найден, иначе False
        """
        return self._search(self.root, key) is not None
    
    def inorder_traversal(self) -> list:
        """
        Возвращает список ключей в порядке inorder обхода.
        
        Returns:
            Список ключей в отсортированном порядке
        """
        result = []
        self._inorder_traversal(self.root, result)
        return result
    
    def _inorder_traversal(self, node: Optional[TreeNode], result: list) -> None:
        """
        Рекурсивно выполняет inorder обход поддерева.
        
        Args:
            node: Корень поддерева
            result: Список для сохранения результатов
        """
        if node is None:
            return
        
        self._inorder_traversal(node.left, result)
        result.append(node.key)
        self._inorder_traversal(node.right, result)
    
    def preorder_traversal(self) -> list:
        """
        Возвращает список ключей в порядке preorder обхода.
        
        Returns:
            Список ключей
        """
        result = []
        self._preorder_traversal(self.root, result)
        return result
    
    def _preorder_traversal(self, node: Optional[TreeNode], result: list) -> None:
        """
        Рекурсивно выполняет preorder обход поддерева.
        
        Args:
            node: Корень поддерева
            result: Список для сохранения результатов
        """
        if node is None:
            return
        
        result.append(node.key)
        self._preorder_traversal(node.left, result)
        self._preorder_traversal(node.right, result)
    
    def postorder_traversal(self) -> list:
        """
        Возвращает список ключей в порядке postorder обхода.
        
        Returns:
            Список ключей
        """
        result = []
        self._postorder_traversal(self.root, result)
        return result
    
    def _postorder_traversal(self, node: Optional[TreeNode], result: list) -> None:
        """
        Рекурсивно выполняет postorder обход поддерева.
        
        Args:
            node: Корень поддерева
            result: Список для сохранения результатов
        """
        if node is None:
            return
        
        self._postorder_traversal(node.left, result)
        self._postorder_traversal(node.right, result)
        result.append(node.key)
    
    def level_order_traversal(self) -> list:
        """
        Возвращает список ключей в порядке level-order (по уровням).
        
        Returns:
            Список ключей по уровням
        """
        if not self.root:
            return []
        
        result = []
        queue = [self.root]
        
        while queue:
            node = queue.pop(0)
            result.append(node.key)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        return result
    
    def size(self) -> int:
        """
        Возвращает количество узлов в дереве.
        
        Returns:
            Количество узлов
        """
        return self._size(self.root)
    
    def _size(self, node: Optional[TreeNode]) -> int:
        """
        Рекурсивно вычисляет размер поддерева.
        
        Args:
            node: Корень поддерева
            
        Returns:
            Количество узлов в поддереве
        """
        if node is None:
            return 0
        return 1 + self._size(node.left) + self._size(node.right)
    
    def __str__(self) -> str:
        """
        Возвращает строковое представление дерева.
        
        Returns:
            Строковое представление
        """
        if not self.root:
            return "Пустое дерево"
        
        lines = []
        self._print_tree(self.root, "", True, lines)
        return "\n".join(lines)
    
    def _print_tree(self, node: Optional[TreeNode], prefix: str, is_left: bool, lines: list) -> None:
        """
        Рекурсивно формирует строковое представление дерева.
        
        Args:
            node: Текущий узел
            prefix: Префикс для текущей строки
            is_left: Является ли узел левым потомком
            lines: Список для сохранения строк
        """
        if node is None:
            return
        
        # Добавляем текущий узел
        lines.append(f"{prefix}{'└── ' if is_left else '┌── '}{node.key}({node.value})")
        
        new_prefix = prefix + ("    " if is_left else "│   ")
        
        self._print_tree(node.right, new_prefix, False, lines)
        self._print_tree(node.left, new_prefix, True, lines)