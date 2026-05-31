import tkinter as tk

root = tk.Tk()
root.title("Анімація руху об'єкта")

# Створення полотна (Canvas) для графічних елементів
canvas = tk.Canvas(root, width=600, height=300, bg="white")
canvas.pack()

try:
    # Завантаження графічного файлу у форматі .png
    car_img = tk.PhotoImage(file="car.png")
    # Розміщення зображення на полотні (початкові координати)
    obj = canvas.create_image(50, 150, image=car_img, anchor="w")
    has_image = True
except Exception:
    # Резервний варіант (геометрична фігура), якщо файл зображення відсутній у папці
    obj = canvas.create_rectangle(50, 130, 150, 170, fill="red", outline="black")
    has_image = False

def animate():
    """Функція для зміщення об'єкта та оновлення екрана"""
    # Рух об'єкта на 5 пікселів вправо по осі X
    canvas.move(obj, 5, 0)
    
    # Отримання поточних координат для перевірки межі екрана
    coords = canvas.coords(obj)
    current_x = coords[0] if has_image else coords[2]
    
    # Якщо об'єкт повністю перетнув праву межу (600 пікселів),
    # він повертається на початкову позицію зліва
    if current_x > 600:
        if has_image:
            canvas.coords(obj, -50, 150)
        else:
            canvas.coords(obj, -100, 130, 0, 170)
            
    # Рекурсивний виклик функції через 20 мілісекунд (контроль швидкості)
    root.after(20, animate)

# Запуск процесу анімації
animate()

root.mainloop()
