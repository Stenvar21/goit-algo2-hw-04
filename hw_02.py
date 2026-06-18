from trie import Trie


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:

        if not isinstance(pattern, str):
            raise TypeError(f"Illegal argument: pattern = {pattern} must be a string")

        # Якщо шаблон порожній, за логікою суфіксів повертаємо 0
        if not pattern:
            return 0

        # Збираємо всі слова з дерева за допомогою базового методу keys()
        all_words = self.keys()

        # Рахуємо слова, які закінчуються на вказаний pattern (враховуючи регістр)
        count = sum(1 for word in all_words if word.endswith(pattern))
        return count

    def has_prefix(self, prefix) -> bool:

        if not isinstance(prefix, str):
            raise TypeError(f"Illegal argument: prefix = {prefix} must be a string")

        current = self.root

        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]

        return True


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    assert trie.count_words_with_suffix("e") == 1
    assert trie.count_words_with_suffix("ion") == 1
    assert trie.count_words_with_suffix("a") == 1
    assert trie.count_words_with_suffix("at") == 1

    # 2. Перевірка наявності префікса
    assert trie.has_prefix("app")
    assert not trie.has_prefix("bat")
    assert trie.has_prefix("ban")
    assert trie.has_prefix("ca")

    print("Усі assert-перевірки виконано успішно! Код працює.")
