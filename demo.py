from bst import BinarySearchTree


def main() -> None:
    """Демонстрация работы бинарного дерева поиска."""
    
    print("=" * 60)
    print("ДЕМОНСТРАЦИЯ БИНАРНОГО ДЕРЕВА ПОИСКА (BST)")
    print("=" * 60)
    
    # Создаем дерево
    bst = BinarySearchTree()
    
    print("\n1. Вставка элементов:")
    print("-" * 40)
    
    # Вставляем элементы
    elements = [
        (50, "Root"),
        (30, "Left child"),
        (70, "Right child"),
        (20, "Left-left"),
        (40, "Left-right"),
        (60, "Right-left"),
        (80, "Right-right"),
        (10, "Left-left-left"),
        (25, "Left-left-right"),
    ]
    
    for key, value in elements:
        bst.insert(key, value)
        print(f"Вставлен: ключ={key}, значение='{value}'")
    
    print(f"\nРазмер дерева: {bst.size()}")
    print(f"Высота дерева: {bst.height()}")
    print(f"Сбалансировано ли дерево: {bst.is_balanced()}")
    
    print("\n2. Поиск элементов:")
    print("-" * 40)
    
    # Поиск существующих элементов
    search_keys = [50, 30, 10, 90]
    for key in search_keys:
        value = bst.search(key)
        if value is not None:
            print(f"Ключ {key} найден, значение: '{value}'")
        else:
            print(f"Ключ {key} не найден")
    
    print("\n3. Обходы дерева:")
    print("-" * 40)
    
    print(f"Inorder (отсортированный): {bst.inorder_traversal()}")
    print(f"Preorder: {bst.preorder_traversal()}")
    print(f"Postorder: {bst.postorder_traversal()}")
    print(f"Level-order: {bst.level_order_traversal()}")
    
    print("\n4. Графическое представление дерева:")
    print("-" * 40)
    print(bst)
    
    print("\n5. Удаление элементов:")
    print("-" * 40)
    
    # Удаляем элемент без потомков
    print("Удаляем ключ 10 (лист)...")
    bst.delete(10)
    print(f"После удаления 10: inorder = {bst.inorder_traversal()}")
    
    # Удаляем элемент с одним потомком
    print("\nУдаляем ключ 20 (имеет одного потомка 25)...")
    bst.delete(20)
    print(f"После удаления 20: inorder = {bst.inorder_traversal()}")
    
    # Удаляем элемент с двумя потомками
    print("\nУдаляем ключ 30 (имеет двух потомков)...")
    bst.delete(30)
    print(f"После удаления 30: inorder = {bst.inorder_traversal()}")
    
    print("\n6. Проверка сбалансированности после удалений:")
    print("-" * 40)
    print(f"Высота дерева: {bst.height()}")
    print(f"Сбалансировано ли дерево: {bst.is_balanced()}")
    
    print("\n7. Графическое представление после удалений:")
    print("-" * 40)
    print(bst)
    
    print("\n8. Создание несбалансированного дерева:")
    print("-" * 40)
    
    # Создаем новое дерево, которое будет несбалансированным
    unbalanced_bst = BinarySearchTree()
    
    # Вставляем элементы в порядке возрастания
    for i in range(1, 8):
        unbalanced_bst.insert(i, f"Value{i}")
    
    print(f"Inorder: {unbalanced_bst.inorder_traversal()}")
    print(f"Высота: {unbalanced_bst.height()}")
    print(f"Сбалансировано ли: {unbalanced_bst.is_balanced()}")
    
    print("\nГрафическое представление несбалансированного дерева:")
    print(unbalanced_bst)
    
    print("\n9. Работа с пустым деревом:")
    print("-" * 40)
    
    empty_bst = BinarySearchTree()
    print(f"Высота пустого дерева: {empty_bst.height()}")
    print(f"Сбалансировано ли пустое дерево: {empty_bst.is_balanced()}")
    print(f"Размер пустого дерева: {empty_bst.size()}")
    
    # Проверка поиска в пустом дереве
    try:
        value = empty_bst.search(100)
        print(f"Поиск в пустом дереве: {value}")
    except Exception as e:
        print(f"Поиск в пустом дереве: {type(e).__name__}: {e}")
    
    # Проверка удаления из пустого дерева
    try:
        empty_bst.delete(100)
    except KeyError as e:
        print(f"Попытка удаления из пустого дерева: KeyError: {e}")
    
    print("\n" + "=" * 60)
    print("ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА")
    print("=" * 60)


if __name__ == "__main__":
    main()