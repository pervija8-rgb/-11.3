import tkinter as tk

root = tk.Tk()
root.title("Завдання 3.1 — Графічні фігури")

# Налаштування полотна для малювання фігур
canvas = tk.Canvas(root, width=500, height=300, bg="#f8f9fa")
canvas.pack()

# 1. Побудова кола (Circle)
# Метод create_oval приймає координати уявного прямокутника, в який вписується еліпс.
# Задаємо координати лівого верхнього (60, 60) та правого нижнього кутів (180, 180).
canvas.create_oval(60, 60, 180, 180, fill="#3498db", outline="black", width=2)
# Додавання підпису під фігурою
canvas.create_text(120, 210, text="Круг", font=("Arial", 12, "bold"), fill="black")

# 2. Побудова прямокутника (Rectangle)
# Метод create_rectangle приймає координати лівого верхнього та правого нижнього кутів.
canvas.create_rectangle(280, 80, 440, 160, fill="#2ecc71", outline="black", width=2)
# Додавання підпису під фігурою
canvas.create_text(360, 210, text="Прямокутник", font=("Arial", 12, "bold"), fill="black")

root.mainloop()
