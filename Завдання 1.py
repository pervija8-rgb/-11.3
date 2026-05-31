import tkinter as tk
import winsound  # Модуль для роботи зі звуком у Windows

def play_sound():
    """Функція для відтворення аудіофайлу у форматі .wav"""
    try:
        # Прапорець SND_ASYNC дозволяє відтворювати звук у фоновому режимі,
        # завдяки чому графічний інтерфейс програми не зависає.
        winsound.PlaySound('apple.wav', winsound.SND_FILENAME | winsound.SND_ASYNC)
    except FileNotFoundError:
        print("Помилка: Файл 'apple.wav' не знайдено у директорії з програмою.")

# Створення головного вікна програми
root = tk.Tk()
root.title("Learning English")
root.geometry("300x200")

# Інформаційний текстовий напис
label = tk.Label(root, text="Слово: Apple\nПереклад: Яблуко", font=("Arial", 14), justify="center")
label.pack(pady=25)

# Кнопка для активації звукового супроводу
btn = tk.Button(root, text="🔊 Слухати вимову", command=play_sound, bg="#d4edda", font=("Arial", 12))
btn.pack(pady=10)

# Запуск головного циклу обробки подій
root.mainloop()
