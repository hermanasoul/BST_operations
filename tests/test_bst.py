import pytest
from bst import BinarySearchTree


class TestBinarySearchTree:
    """Тесты для бинарного дерева поиска."""
    
    def test_empty_tree(self):
        """Тест пустого дерева."""
        bst = BinarySearchTree()
        
        assert bst.root is None
        assert bst.height() == 0
        assert bst.size() == 0
        assert bst.is_balanced() == True
        assert bst.search(10) is None
        assert bst.contains(10) == False
        assert bst.inorder_traversal() == []
    
    def test_insert_and_search(self):
        """Тест вставки и поиска."""
        bst = BinarySearchTree()
        
        # Вставляем элементы
        bst.insert(50, "A")
        bst.insert(30, "B")
        bst.insert(70, "C")
        bst.insert(20, "D")
        bst.insert(40, "E")
        
        # Проверяем поиск
        assert bst.search(50) == "A"
        assert bst.search(30) == "B"
        assert bst.search(70) == "C"
        assert bst.search(20) == "D"
        assert bst.search(40) == "E"
        assert bst.search(100) is None
        
        # Проверяем contains
        assert bst.contains(50) == True
        assert bst.contains(30) == True
        assert bst.contains(100) == False
    
    def test_insert_duplicate_key(self):
        """Тест вставки дубликата ключа."""
        bst = BinarySearchTree()
        
        bst.insert(10, "Old Value")
        assert bst.search(10) == "Old Value"
        
        # Вставляем с тем же ключом
        bst.insert(10, "New Value")
        assert bst.search(10) == "New Value"
    
    def test_inorder_traversal(self):
        """Тест inorder обхода."""
        bst = BinarySearchTree()
        
        # Вставляем элементы не в порядке
        bst.insert(50)
        bst.insert(30)
        bst.insert(70)
        bst.insert(20)
        bst.insert(40)
        bst.insert(60)
        bst.insert(80)
        
        # Inorder обход должен вернуть отсортированный список
        assert bst.inorder_traversal() == [20, 30, 40, 50, 60, 70, 80]
    
    def test_height(self):
        """Тест вычисления высоты."""
        bst = BinarySearchTree()
        
        # Пустое дерево
        assert bst.height() == 0
        
        # Дерево с одним элементом
        bst.insert(10)
        assert bst.height() == 1
        
        # Добавляем элементы для увеличения высоты
        bst.insert(5)
        assert bst.height() == 2
        
        bst.insert(15)
        assert bst.height() == 2
        
        bst.insert(3)
        assert bst.height() == 3
    
    def test_is_balanced(self):
        """Тест проверки сбалансированности."""
        bst = BinarySearchTree()
        
        # Пустое дерево сбалансировано
        assert bst.is_balanced() == True
        
        # Сбалансированное дерево
        bst.insert(50)
        bst.insert(30)
        bst.insert(70)
        assert bst.is_balanced() == True
        
        # Добавляем элемент, сохраняя баланс
        bst.insert(20)
        bst.insert(40)
        bst.insert(60)
        bst.insert(80)
        assert bst.is_balanced() == True
        
        # Создаем несбалансированное дерево
        unbalanced = BinarySearchTree()
        for i in range(1, 6):  # 1, 2, 3, 4, 5
            unbalanced.insert(i)
        
        # Вырожденное дерево не сбалансировано
        assert unbalanced.is_balanced() == False
    
    def test_delete_leaf(self):
        """Тест удаления листа."""
        bst = BinarySearchTree()
        
        bst.insert(50)
        bst.insert(30)
        bst.insert(70)
        bst.insert(20)
        bst.insert(40)
        
        assert bst.inorder_traversal() == [20, 30, 40, 50, 70]
        assert bst.size() == 5
        
        # Удаляем лист 20
        bst.delete(20)
        assert bst.inorder_traversal() == [30, 40, 50, 70]
        assert bst.size() == 4
        assert not bst.contains(20)
    
    def test_delete_node_with_one_child(self):
        """Тест удаления узла с одним потомком."""
        bst = BinarySearchTree()
        
        bst.insert(50)
        bst.insert(30)
        bst.insert(70)
        bst.insert(20)
        bst.insert(40)
        bst.insert(60)
        
        # Удаляем 70, у которого есть левый потомок 60
        bst.delete(70)
        assert bst.inorder_traversal() == [20, 30, 40, 50, 60]
        assert not bst.contains(70)
        assert bst.contains(60)
    
    def test_delete_node_with_two_children(self):
        """Тест удаления узла с двумя потомками."""
        bst = BinarySearchTree()
        
        bst.insert(50)
        bst.insert(30)
        bst.insert(70)
        bst.insert(20)
        bst.insert(40)
        bst.insert(60)
        bst.insert(80)
        
        # Удаляем корень 50, у которого два потомка
        bst.delete(50)
        
        # После удаления минимальный элемент правого поддерева (60) должен заменить корень
        assert bst.inorder_traversal() == [20, 30, 40, 60, 70, 80]
        assert not bst.contains(50)
        assert bst.contains(60)
    
    def test_delete_key_not_found(self):
        """Тест удаления несуществующего ключа."""
        bst = BinarySearchTree()
        
        bst.insert(10)
        bst.insert(20)
        
        # Попытка удалить несуществующий ключ должна вызывать KeyError
        with pytest.raises(KeyError, match="Ключ 30 не найден в дереве"):
            bst.delete(30)
    
    def test_traversals(self):
        """Тест различных обходов дерева."""
        bst = BinarySearchTree()
        
        # Создаем дерево
        #     50
        #    /  \
        #   30   70
        #  / \   / \
        # 20 40 60 80
        
        bst.insert(50)
        bst.insert(30)
        bst.insert(70)
        bst.insert(20)
        bst.insert(40)
        bst.insert(60)
        bst.insert(80)
        
        assert bst.inorder_traversal() == [20, 30, 40, 50, 60, 70, 80]
        assert bst.preorder_traversal() == [50, 30, 20, 40, 70, 60, 80]
        assert bst.postorder_traversal() == [20, 40, 30, 60, 80, 70, 50]
        assert bst.level_order_traversal() == [50, 30, 70, 20, 40, 60, 80]
    
    def test_size(self):
        """Тест размера дерева."""
        bst = BinarySearchTree()
        
        assert bst.size() == 0
        
        bst.insert(50)
        assert bst.size() == 1
        
        bst.insert(30)
        bst.insert(70)
        assert bst.size() == 3
        
        bst.delete(30)
        assert bst.size() == 2
    
    def test_balanced_after_operations(self):
        """Тест сохранения баланса после операций."""
        bst = BinarySearchTree()
        
        # Вставляем элементы в разном порядке
        elements = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 55, 65, 75, 85]
        
        for key in elements:
            bst.insert(key)
            # После каждой вставки дерево должно оставаться BST
            sorted_keys = sorted(elements[:elements.index(key) + 1])
            assert bst.inorder_traversal() == sorted_keys
    
    def test_complex_scenario(self):
        """Комплексный тест с множеством операций."""
        bst = BinarySearchTree()
        
        # 1. Вставка
        test_data = [
            (100, "Сто"),
            (50, "Пятьдесят"),
            (150, "Сто пятьдесят"),
            (25, "Двадцать пять"),
            (75, "Семьдесят пять"),
            (125, "Сто двадцать пять"),
            (175, "Сто семьдесят пять"),
        ]
        
        for key, value in test_data:
            bst.insert(key, value)
        
        # 2. Проверка размера и высоты
        assert bst.size() == 7
        assert bst.height() == 3
        
        # 3. Проверка сбалансированности
        assert bst.is_balanced() == True
        
        # 4. Проверка поиска
        assert bst.search(100) == "Сто"
        assert bst.search(25) == "Двадцать пять"
        
        # 5. Обновление значения
        bst.insert(100, "Сто обновленное")
        assert bst.search(100) == "Сто обновленное"
        
        # 6. Удаление
        bst.delete(100)
        assert bst.size() == 6
        assert not bst.contains(100)
        
        # 7. Проверка обходов
        inorder = bst.inorder_traversal()
        assert inorder == [25, 50, 75, 125, 150, 175]
        
        # 8. Проверка, что дерево все еще BST
        for i in range(1, len(inorder)):
            assert inorder[i] > inorder[i-1]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])