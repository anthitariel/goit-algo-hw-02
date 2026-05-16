from collections import deque

def is_palindrome(input_string):
    # Очищення рядка від пробілів та приведення до нижнього регістру
    cleaned_string = "".join(input_string.split()).lower()
    
    # Додавання всіх символів до двосторонньої черги
    char_deque = deque(cleaned_string)
    
    # Порівняння символів з обох кінців
    while len(char_deque) > 1:
        # popleft() бере елемент зліва, pop() — справа
        if char_deque.popleft() != char_deque.pop():
            return False
            
    return True

# Тестування функції
if __name__ == "__main__":
    test_strings = [
        "А роза упала на лапу Азора",
        "Козак з казок",
        "Python",
        "Racecar",
        "Непарний",
        "   "
    ]
    
    print("Результати перевірки на паліндром:")
    for s in test_strings:
        result = is_palindrome(s)
        print(f"'{s}' -> {result}")