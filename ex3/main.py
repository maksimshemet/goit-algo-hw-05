import timeit
from typing import List, Optional


def boyer_moore(text: str, pattern: str) -> Optional[int]:
    """
    Алгоритм Боєра-Мура для пошуку підрядка.
    Повертає позицію першого входження або None.
    Використовує bad character rule.
    """
    if not pattern:
        return 0
    if len(pattern) > len(text):
        return None
    
    m = len(pattern)
    n = len(text)
    
    # Побудова таблиці зсувів (bad character rule)
    bad_char = {}
    for i in range(m):
        bad_char[pattern[i]] = i
    
    i = 0
    while i <= n - m:
        j = m - 1
        
        # Порівняння справа наліво
        while j >= 0 and pattern[j] == text[i + j]:
            j -= 1
        
        if j < 0:
            return i
        
        # Обчислення зсуву на основі bad character rule
        char = text[i + j]
        shift = j - bad_char.get(char, -1)
        i += max(shift, 1)
    
    return None


def kmp_search(text: str, pattern: str) -> Optional[int]:
    """
    Алгоритм Кнута-Морріса-Пратта для пошуку підрядка.
    Повертає позицію першого входження або None.
    """
    if not pattern:
        return 0
    if len(pattern) > len(text):
        return None
    
    # Побудова префікс-функції (failure function)
    def build_prefix_function(pattern: str) -> List[int]:
        m = len(pattern)
        prefix = [0] * m
        j = 0
        
        for i in range(1, m):
            while j > 0 and pattern[i] != pattern[j]:
                j = prefix[j - 1]
            if pattern[i] == pattern[j]:
                j += 1
            prefix[i] = j
        
        return prefix
    
    prefix = build_prefix_function(pattern)
    j = 0
    
    for i in range(len(text)):
        while j > 0 and text[i] != pattern[j]:
            j = prefix[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == len(pattern):
            return i - len(pattern) + 1
    
    return None


def rabin_karp(text: str, pattern: str) -> Optional[int]:
    """
    Алгоритм Рабіна-Карпа для пошуку підрядка.
    Повертає позицію першого входження або None.
    """
    if not pattern:
        return 0
    if len(pattern) > len(text):
        return None
    
    # Параметри хеш-функції
    base = 256
    mod = 101  # просте число для модульної арифметики
    
    def hash_string(s: str) -> int:
        h = 0
        for char in s:
            h = (h * base + ord(char)) % mod
        return h
    
    pattern_hash = hash_string(pattern)
    text_hash = hash_string(text[:len(pattern)])
    
    # Обчислення base^(len(pattern)-1) mod mod
    h = 1
    for _ in range(len(pattern) - 1):
        h = (h * base) % mod
    
    # Перевірка першого вікна
    if pattern_hash == text_hash and text[:len(pattern)] == pattern:
        return 0
    
    # Перевірка решти тексту
    for i in range(1, len(text) - len(pattern) + 1):
        # Оновлення хешу (rolling hash)
        text_hash = (base * (text_hash - ord(text[i - 1]) * h) + ord(text[i + len(pattern) - 1])) % mod
        
        # Обробка від'ємних значень
        if text_hash < 0:
            text_hash += mod
        
        # Перевірка збігу
        if pattern_hash == text_hash and text[i:i + len(pattern)] == pattern:
            return i
    
    return None


def read_file(filename: str) -> str:
    """Читає текстовий файл."""
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read()


def benchmark_algorithm(algorithm, text: str, pattern: str, number: int = 100) -> float:
    """Вимірює час виконання алгоритму."""
    return timeit.timeit(lambda: algorithm(text, pattern), number=number) / number


def main():
    # Читаємо тексти
    article1 = read_file('article1.txt')
    article2 = read_file('article2.txt')
    
    # Визначаємо підрядки для тестування
    # Для article1
    pattern1_existing = "алгоритм"
    pattern1_nonexistent = "квантовий комп'ютер"
    
    # Для article2
    pattern2_existing = "рекомендаційна система"
    pattern2_nonexistent = "нейронна мережа"
    
    algorithms = {
        'Боєра-Мура': boyer_moore,
        'Кнута-Морріса-Пратта': kmp_search,
        'Рабіна-Карпа': rabin_karp
    }
    
    results = {}
    
    print("=" * 80)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ ПОШУКУ ПІДРЯДКА")
    print("=" * 80)
    print()
    
    # Тестування на article1
    print("СТАТТЯ 1")
    print("-" * 80)
    results['article1'] = {}
    
    for alg_name, alg_func in algorithms.items():
        print(f"\nАлгоритм: {alg_name}")
        print(f"Підрядок (існуючий): '{pattern1_existing}'")
        time_existing = benchmark_algorithm(alg_func, article1, pattern1_existing, number=100)
        result_existing = alg_func(article1, pattern1_existing)
        print(f"  Час: {time_existing*1000:.6f} мс, Позиція: {result_existing}")
        
        print(f"Підрядок (неіснуючий): '{pattern1_nonexistent}'")
        time_nonexistent = benchmark_algorithm(alg_func, article1, pattern1_nonexistent, number=100)
        result_nonexistent = alg_func(article1, pattern1_nonexistent)
        print(f"  Час: {time_nonexistent*1000:.6f} мс, Позиція: {result_nonexistent}")
        
        results['article1'][alg_name] = {
            'existing': time_existing,
            'nonexistent': time_nonexistent
        }
    
    # Тестування на article2
    print("\n" + "=" * 80)
    print("СТАТТЯ 2")
    print("-" * 80)
    results['article2'] = {}
    
    for alg_name, alg_func in algorithms.items():
        print(f"\nАлгоритм: {alg_name}")
        print(f"Підрядок (існуючий): '{pattern2_existing}'")
        time_existing = benchmark_algorithm(alg_func, article2, pattern2_existing, number=100)
        result_existing = alg_func(article2, pattern2_existing)
        print(f"  Час: {time_existing*1000:.6f} мс, Позиція: {result_existing}")
        
        print(f"Підрядок (неіснуючий): '{pattern2_nonexistent}'")
        time_nonexistent = benchmark_algorithm(alg_func, article2, pattern2_nonexistent, number=100)
        result_nonexistent = alg_func(article2, pattern2_nonexistent)
        print(f"  Час: {time_nonexistent*1000:.6f} мс, Позиція: {result_nonexistent}")
        
        results['article2'][alg_name] = {
            'existing': time_existing,
            'nonexistent': time_nonexistent
        }
    
    # Визначення найшвидших алгоритмів
    print("\n" + "=" * 80)
    print("ВИСНОВКИ")
    print("=" * 80)
    
    # Для article1
    print("\nСтаття 1:")
    print("  Існуючий підрядок:")
    best1_existing = min(results['article1'].items(), key=lambda x: x[1]['existing'])
    print(f"    Найшвидший: {best1_existing[0]} ({best1_existing[1]['existing']*1000:.6f} мс)")
    
    print("  Неіснуючий підрядок:")
    best1_nonexistent = min(results['article1'].items(), key=lambda x: x[1]['nonexistent'])
    print(f"    Найшвидший: {best1_nonexistent[0]} ({best1_nonexistent[1]['nonexistent']*1000:.6f} мс)")
    
    # Для article2
    print("\nСтаття 2:")
    print("  Існуючий підрядок:")
    best2_existing = min(results['article2'].items(), key=lambda x: x[1]['existing'])
    print(f"    Найшвидший: {best2_existing[0]} ({best2_existing[1]['existing']*1000:.6f} мс)")
    
    print("  Неіснуючий підрядок:")
    best2_nonexistent = min(results['article2'].items(), key=lambda x: x[1]['nonexistent'])
    print(f"    Найшвидший: {best2_nonexistent[0]} ({best2_nonexistent[1]['nonexistent']*1000:.6f} мс)")
    
    # Загальний висновок
    print("\nЗагалом:")
    avg_times = {}
    for alg_name in algorithms.keys():
        avg = (results['article1'][alg_name]['existing'] + 
               results['article1'][alg_name]['nonexistent'] +
               results['article2'][alg_name]['existing'] + 
               results['article2'][alg_name]['nonexistent']) / 4
        avg_times[alg_name] = avg
    
    best_overall = min(avg_times.items(), key=lambda x: x[1])
    print(f"  Найшвидший алгоритм в середньому: {best_overall[0]} ({best_overall[1]*1000:.6f} мс)")
    
    # Створення markdown файлу з результатами
    create_markdown_report(results, best1_existing, best1_nonexistent, 
                          best2_existing, best2_nonexistent, best_overall,
                          pattern1_existing, pattern1_nonexistent,
                          pattern2_existing, pattern2_nonexistent)
    
    return results


def create_markdown_report(results: dict, best1_existing: tuple, best1_nonexistent: tuple,
                          best2_existing: tuple, best2_nonexistent: tuple, best_overall: tuple,
                          pattern1_existing: str, pattern1_nonexistent: str,
                          pattern2_existing: str, pattern2_nonexistent: str):
    """Створює markdown файл з результатами порівняння алгоритмів."""
    
    md_content = f"""# Порівняння ефективності алгоритмів пошуку підрядка

## Вступ

У цьому дослідженні порівнюються три алгоритми пошуку підрядка:
- **Алгоритм Боєра-Мура** (Boyer-Moore)
- **Алгоритм Кнута-Морріса-Пратта** (Knuth-Morris-Pratt, KMP)
- **Алгоритм Рабіна-Карпа** (Rabin-Karp)

Тестування проводилося на двох текстових файлах (стаття 1 та стаття 2) з використанням модуля `timeit` для вимірювання часу виконання.

## Результати тестування

### Стаття 1

#### Існуючий підрядок: "{pattern1_existing}"

| Алгоритм | Час виконання (мс) |
|----------|-------------------|
| Боєра-Мура | {results['article1']['Боєра-Мура']['existing']*1000:.6f} |
| Кнута-Морріса-Пратта | {results['article1']['Кнута-Морріса-Пратта']['existing']*1000:.6f} |
| Рабіна-Карпа | {results['article1']['Рабіна-Карпа']['existing']*1000:.6f} |

**Найшвидший алгоритм:** {best1_existing[0]} ({best1_existing[1]['existing']*1000:.6f} мс)

#### Неіснуючий підрядок: "{pattern1_nonexistent}"

| Алгоритм | Час виконання (мс) |
|----------|-------------------|
| Боєра-Мура | {results['article1']['Боєра-Мура']['nonexistent']*1000:.6f} |
| Кнута-Морріса-Пратта | {results['article1']['Кнута-Морріса-Пратта']['nonexistent']*1000:.6f} |
| Рабіна-Карпа | {results['article1']['Рабіна-Карпа']['nonexistent']*1000:.6f} |

**Найшвидший алгоритм:** {best1_nonexistent[0]} ({best1_nonexistent[1]['nonexistent']*1000:.6f} мс)

### Стаття 2

#### Існуючий підрядок: "{pattern2_existing}"

| Алгоритм | Час виконання (мс) |
|----------|-------------------|
| Боєра-Мура | {results['article2']['Боєра-Мура']['existing']*1000:.6f} |
| Кнута-Морріса-Пратта | {results['article2']['Кнута-Морріса-Пратта']['existing']*1000:.6f} |
| Рабіна-Карпа | {results['article2']['Рабіна-Карпа']['existing']*1000:.6f} |

**Найшвидший алгоритм:** {best2_existing[0]} ({best2_existing[1]['existing']*1000:.6f} мс)

#### Неіснуючий підрядок: "{pattern2_nonexistent}"

| Алгоритм | Час виконання (мс) |
|----------|-------------------|
| Боєра-Мура | {results['article2']['Боєра-Мура']['nonexistent']*1000:.6f} |
| Кнута-Морріса-Пратта | {results['article2']['Кнута-Морріса-Пратта']['nonexistent']*1000:.6f} |
| Рабіна-Карпа | {results['article2']['Рабіна-Карпа']['nonexistent']*1000:.6f} |

**Найшвидший алгоритм:** {best2_nonexistent[0]} ({best2_nonexistent[1]['nonexistent']*1000:.6f} мс)

## Висновки

### Для статті 1

- **Існуючий підрядок:** Найшвидшим алгоритмом для пошуку існуючого підрядка "{pattern1_existing}" у статті 1 є **{best1_existing[0]}** з часом виконання {best1_existing[1]['existing']*1000:.6f} мс.
- **Неіснуючий підрядок:** Найшвидшим алгоритмом для пошуку неіснуючого підрядка "{pattern1_nonexistent}" у статті 1 є **{best1_nonexistent[0]}** з часом виконання {best1_nonexistent[1]['nonexistent']*1000:.6f} мс.

### Для статті 2

- **Існуючий підрядок:** Найшвидшим алгоритмом для пошуку існуючого підрядка "{pattern2_existing}" у статті 2 є **{best2_existing[0]}** з часом виконання {best2_existing[1]['existing']*1000:.6f} мс.
- **Неіснуючий підрядок:** Найшвидшим алгоритмом для пошуку неіснуючого підрядка "{pattern2_nonexistent}" у статті 2 є **{best2_nonexistent[0]}** з часом виконання {best2_nonexistent[1]['nonexistent']*1000:.6f} мс.

### Загальний висновок

На основі середніх значень часу виконання для всіх тестів, найшвидшим алгоритмом в цілому є **{best_overall[0]}** з середнім часом виконання {best_overall[1]*1000:.6f} мс.

#### Аналіз результатів:

1. **Алгоритм Боєра-Мура** зазвичай показує хороші результати для довгих підрядків та текстів, оскільки він може "стрибати" через символи, які не збігаються, використовуючи правило bad character.

2. **Алгоритм Кнута-Морріса-Пратта** ефективний для текстів з багатьма повтореннями, оскільки він використовує префікс-функцію для уникнення повторних порівнянь.

3. **Алгоритм Рабіна-Карпа** може бути ефективним для коротких підрядків та коли потрібно знайти кілька підрядків одночасно, оскільки він використовує хешування.

Результати показують, що вибір найкращого алгоритму залежить від конкретних характеристик тексту та підрядка, що шукається.
"""
    
    with open('results.md', 'w', encoding='utf-8') as f:
        f.write(md_content)
    
    print(f"\n{'='*80}")
    print("Markdown файл з результатами створено: results.md")
    print("="*80)


if __name__ == "__main__":
    results = main()

