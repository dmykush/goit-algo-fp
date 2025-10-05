import turtle
import math

# --- Параметри ---
LEVEL = int(input("Введіть рівень рекурсії для дерева Піфагора (наприклад, 7): "))

# --- Рекурсивна функція малювання фрактала ---
def draw_pythagoras_tree(t, length, level):
    if level == 0:
        t.forward(length)
        t.backward(length)
        return

    # Побудова стовбура
    t.forward(length)

    # Ліва гілка
    t.left(45)
    draw_pythagoras_tree(t, length * math.sqrt(2) / 2, level - 1)
    t.right(45)

    # Права гілка
    t.right(45)
    draw_pythagoras_tree(t, length * math.sqrt(2) / 2, level - 1)
    t.left(45)

    t.backward(length)

# --- Ініціалізація Turtle ---
screen = turtle.Screen()
screen.title("Фрактал дерево Піфагора")
t = turtle.Turtle()
t.speed('fastest')
t.hideturtle()
t.left(90)    # вертикально вгору
t.up()
t.goto(0, -200)   # перенести початок донизу екрана
t.down()

# --- Малюємо фрактал ---
draw_pythagoras_tree(t, 80, LEVEL)

# --- Показати результат ---
turtle.done()