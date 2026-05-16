import queue
import time
import random

# Створення черги заявок
request_queue = queue.Queue()
request_id = 1

def generate_request():
    global request_id
    # Імітуємо випадкову генерацію (не кожну ітерацію з'являється заявка)
    if random.choice([True, False]):
        new_request = f"Заявка №{request_id}"
        request_queue.put(new_request)
        print(f"[ГЕНЕРАЦІЯ] Додано: {new_request}")
        request_id += 1

def process_request():
    if not request_queue.empty():
        current_request = request_queue.get()
        print(f"[ОБРОБКА] У процесі: {current_request}")
        # Імітація часу на обробку
        time.sleep(0.5) 
    else:
        print("[ЧЕРГА] Черга порожня. Нових заявок немає.")

def main():
    print("Програма імітації сервісного центру запущена.")
    print("Для виходу натисніть Ctrl + C\n")
    
    try:
        while True:
            generate_request()
            process_request()
            time.sleep(1)  # Затримка між ітераціями циклу
    except KeyboardInterrupt:
        print("\nПрограму завершено користувачем.")

if __name__ == "__main__":
    main()