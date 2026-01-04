def binary_search(arr, target):

    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound = None
    
    while left <= right:
        iterations += 1
        mid = (left + right) // 2
        
        if arr[mid] == target:
            # Знайдено точний збіг, верхня межа - це сам елемент
            return (iterations, arr[mid])
        elif arr[mid] < target:
            left = mid + 1
        else:
            # arr[mid] > target, продовжуємо пошук зліва
            right = mid - 1
    
    # Після циклу left вказує на перший елемент >= target (якщо він існує)
    # Це і є верхня межа - найменший елемент >= target
    if left < len(arr):
        upper_bound = arr[left]
    else:
        # target більший за всі елементи
        upper_bound = None
    
    return (iterations, upper_bound)


# Тестуємо функцію
if __name__ == "__main__":
    # Тест 1: Масив з дробовими числами
    arr1 = [1.1, 2.3, 3.5, 4.7, 5.9, 6.2, 7.8, 8.4, 9.1, 10.5]
    target1 = 5.9
    result1 = binary_search(arr1, target1)
    print(f"Масив: {arr1}")
    print(f"Шукаємо: {target1}")
    print(f"Результат: {result1[0]} ітерацій, верхня межа: {result1[1]}")
    print()
    
    # Тест 2: Елемент, якого немає, але є більші
    target2 = 6.0
    result2 = binary_search(arr1, target2)
    print(f"Шукаємо: {target2}")
    print(f"Результат: {result2[0]} ітерацій, верхня межа: {result2[1]}")
    print()
    
    # Тест 3: Елемент менший за всі
    target3 = 0.5
    result3 = binary_search(arr1, target3)
    print(f"Шукаємо: {target3}")
    print(f"Результат: {result3[0]} ітерацій, верхня межа: {result3[1]}")
    print()
    
    # Тест 4: Елемент більший за всі
    target4 = 15.0
    result4 = binary_search(arr1, target4)
    print(f"Шукаємо: {target4}")
    print(f"Результат: {result4[0]} ітерацій, верхня межа: {result4[1]}")
    print()
    
    # Тест 5: Інший масив
    arr2 = [0.1, 0.5, 1.2, 2.8, 3.3, 4.9, 5.6]
    target5 = 2.8
    result5 = binary_search(arr2, target5)
    print(f"Масив: {arr2}")
    print(f"Шукаємо: {target5}")
    print(f"Результат: {result5[0]} ітерацій, верхня межа: {result5[1]}")

