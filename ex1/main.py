class HashTable:

    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        key_hash = self.hash_function(key)
        key_value = [key, value]

        for pair in self.table[key_hash]:
            if pair[0] == key:
                pair[1] = value
                return True
        self.table[key_hash].append(key_value)
        return True

    def get(self, key):
        key_hash = self.hash_function(key)
        for pair in self.table[key_hash]:
            if pair[0] == key:
                return pair[1]
        return None

    def delete(self, key) -> bool:
        key_hash = self.hash_function(key)
        for i in range(len(self.table[key_hash])):
            if self.table[key_hash][i][0] == key:
                self.table[key_hash].pop(i)
                return True
        return False


# Тестуємо
ht = HashTable(7)
ht.insert("dog", 100)
ht.insert("cat", 200)
ht.insert("bird", 300)
ht.insert("fish", 400)

print(ht.get("dog"))   # Виведе: 100
print(ht.get("cat"))   # Виведе: 200
print(ht.get("bird"))  # Виведе: 300
print(ht.get("fish"))  # Виведе: 400

# Тестуємо оновлення значення для існуючого ключа:
ht.insert("dog", 150)
print(ht.get("dog"))   # Виведе: 150 (оновлене значення)

# Тестуємо видалення:
print(ht.delete("cat"))   # Виведе: True
print(ht.get("cat"))      # Виведе: None, бо "cat" було видалено
print(ht.get("bird"))     # Виведе: 300 (залишилось)

# Тестуємо видалення неіснуючого ключа:
print(ht.delete("lion"))  # Виведе: False, бо "lion" немає в таблиці

# Перевіряємо, що інші значення не постраждали:
print(ht.get("dog"))   # Виведе: 150
print(ht.get("fish"))  # Виведе: 400
