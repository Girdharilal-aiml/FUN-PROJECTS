
import turtle
import math
import random


def draw_branch(t, length, depth, max_depth):
    if depth == 0 or length < 3:
        return

    # Colour gradient: cyan to purple
    progress = depth / max_depth
    r = 0.3 + (1 - progress) * 0.5
    g = 0.4 + progress * 0.4
    b = 1.0

    t.pencolor(r, g, b)
    t.pensize(max(1, depth * 0.65))

    t.forward(length)

    # Save current position and direction
    position = t.position()
    heading = t.heading()

    # Left branch
    t.left(28)
    draw_branch(t, length * 0.72, depth - 1, max_depth)

    # Right branch
    t.penup()
    t.goto(position)
    t.setheading(heading)
    t.pendown()

    t.right(28)
    draw_branch(t, length * 0.72, depth - 1, max_depth)

    # Middle branch
    t.penup()
    t.goto(position)
    t.setheading(heading)
    t.pendown()

    t.left(0)
    draw_branch(t, length * 0.62, depth - 1, max_depth)

    # Return to starting point
    t.penup()
    t.goto(position)
    t.setheading(heading - 0)
    t.backward(length)
    t.pendown()


def main():
    screen = turtle.Screen()
    screen.setup(900, 900)
    screen.bgcolor("#050510")
    screen.title("Neon Fractal Tree")
    screen.colormode(1.0)
    screen.tracer(0, 0)

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)

    # Draw a circular fractal pattern
    for i in range(12):
        t.penup()
        t.goto(0, 0)
        t.setheading(i * 30)
        t.pendown()

        draw_branch(t, 125, 7, 7)

        screen.update()

    # Centre decoration
    t.penup()
    t.goto(0, -8)
    t.dot(18, "#00e5ff")

    screen.update()
    screen.mainloop()


if __name__ == "__main__":
    main()
