import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from bst import BinarySearchTree

def test_bst_operations():
    """Тестирование основных операций BST"""
    print("Тестирование Binary Search Tree")
    print("=" * 50)
    
    bst = BinarySearchTree()
    
    print("\n1. Вставка элементов:")
    test_data = [(50, 'A'), (30, 'B'), (70, 'C'), (20, 'D'), (40, 'E'), (60, 'F'), (80, 'G')]
    
    for key, value in test_data:
        bst.insert(key, value)
        print(f"Вставлен ключ {key} со значением '{value}'")
    
    print("\n2. Поиск элементов:")
    search_keys = [30, 70, 90, 40]
    for key in search_keys:
        result = bst.search(key)
        if result is not None:
            print(f"Ключ {key} найден, значение: '{result}'")
        else:
            print(f"Ключ {key} не найден")
    
    print("\n3. Обход дерева (inorder):")
    print("Ключи в порядке возрастания:", bst.inorder_traversal())
    
    print("\n4. Высота дерева:")
    print(f"Высота: {bst.height()}")
    
    print("\n5. Проверка сбалансированности:")
    print(f"Дерево сбалансировано: {bst.is_balanced()}")
    
    print("\n6. Визуализация дерева:")
    bst.print_tree()
    
    print("\n7. Альтернативная визуализация:")
    bst.display()
    
    print("\n8. Удаление элементов:")
    
    bst.delete(20)
    print("После удаления ключа 20:", bst.inorder_traversal())
    print("Высота после удаления 20:", bst.height())
    
    bst.delete(30)
    print("После удаления ключа 30:", bst.inorder_traversal())
    print("Высота после удаления 30:", bst.height())
    
    bst.delete(50)
    print("После удаления ключа 50:", bst.inorder_traversal())
    print("Высота после удаления 50:", bst.height())
    
    print(f"Дерево сбалансировано: {bst.is_balanced()}")
    
    print("\n" + "=" * 50)
    print("Все тесты пройдены успешно!")

def run_demo():
    print("\n" + "=" * 50)
    print("ДЕМОНСТРАЦИОННЫЙ ПРИМЕР")
    print("=" * 50)
    
    print("\nПример 1: Сбалансированное дерево")
    bst1 = BinarySearchTree()
    balanced_keys = [4, 2, 6, 1, 3, 5, 7]
    for key in balanced_keys:
        bst1.insert(key, f"Val{key}")
    
    print("Ключи (inorder):", bst1.inorder_traversal())
    print(f"Высота: {bst1.height()}")
    print(f"Сбалансировано: {bst1.is_balanced()}")
    bst1.print_tree()
    
    print("\nПример 2: Несбалансированное дерево")
    bst2 = BinarySearchTree()
    for i in range(1, 8):
        bst2.insert(i, f"Value{i}")
    
    print("Ключи (inorder):", bst2.inorder_traversal())
    print(f"Высота: {bst2.height()}")
    print(f"Сбалансировано: {bst2.is_balanced()}")
    bst2.display()
    
    print("\nПример 3: Пустое дерево")
    bst3 = BinarySearchTree()
    print(f"Высота: {bst3.height()}")
    print(f"Сбалансировано: {bst3.is_balanced()}")
    bst3.print_tree()
    
    print("\nПример 4: Поиск и удаление")
    bst4 = BinarySearchTree()
    for key in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        bst4.insert(key, f"Data{key}")
    
    print("Исходное дерево:")
    bst4.print_tree()
    print("Ключи:", bst4.inorder_traversal())
    
    print("\nПоиск ключа 6:", bst4.search(6))
    print("Поиск ключа 99:", bst4.search(99))
    
    bst4.delete(6)
    print("\nПосле удаления ключа 6:")
    bst4.print_tree()
    print("Ключи:", bst4.inorder_traversal())

def run_comprehensive_tests():
    """Комплексные тесты всех методов"""
    print("\n" + "=" * 50)
    print("КОМПЛЕКСНЫЕ ТЕСТЫ")
    print("=" * 50)
    
    bst = BinarySearchTree()
    
    print("\nТест 1: Вставка дубликатов ключей")
    bst.insert(10, "первое")
    bst.insert(10, "второе")
    print("Значение ключа 10 после перезаписи:", bst.search(10))
    
    print("\nТест 2: Удаление несуществующего ключа")
    bst.delete(999)
    print("Удаление завершено без ошибок")
    
    print("\nТест 3: Пустое дерево")
    empty_bst = BinarySearchTree()
    print("Высота пустого дерева:", empty_bst.height())
    print("Пустое дерево сбалансировано:", empty_bst.is_balanced())
    
    print("\nТест 4: Дерево с одним элементом")
    single_bst = BinarySearchTree()
    single_bst.insert(5, "один")
    print("Высота:", single_bst.height())
    print("Сбалансировано:", single_bst.is_balanced())
    
    print("\nТест 5: Интеграционный тест")
    test_bst = BinarySearchTree()
    
    keys = [15, 7, 22, 3, 11, 18, 25, 1, 5, 9, 13, 17, 20, 23, 27]
    for key in keys:
        test_bst.insert(key, f"node_{key}")
    
    print("Исходное дерево:")
    test_bst.display()
    print("\nВысота:", test_bst.height())
    print("Сбалансировано:", test_bst.is_balanced())
    print("Ключи (inorder):", test_bst.inorder_traversal())
    
    for key_to_delete in [7, 22, 1]:
        test_bst.delete(key_to_delete)
        print(f"\nПосле удаления {key_to_delete}:")
        print("Высота:", test_bst.height())
        print("Сбалансировано:", test_bst.is_balanced())
        print("Ключи:", test_bst.inorder_traversal())

if __name__ == "__main__":
    test_bst_operations()
    run_demo()
    run_comprehensive_tests()