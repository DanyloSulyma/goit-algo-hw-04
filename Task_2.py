import turtle


def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)


def draw_snowflake(order, size=300):
    window = turtle.Screen()
    window.setup(width=800, height=800)
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)  # Найвища швидкість
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    # Сніжинка — це три криві Коха
    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    t.hideturtle()
    window.mainloop()


if __name__ == "__main__":
    try:
        level = int(input("Введіть рівень рекурсії (наприклад, 0-5): "))
        draw_snowflake(level)
    except ValueError:
        print("Будь ласка, введіть ціле число.")
