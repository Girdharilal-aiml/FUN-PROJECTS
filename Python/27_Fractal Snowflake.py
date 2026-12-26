import turtle
import colorsys

def setup_environment():
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.title("Fractal Snowflake")
    screen.tracer(5)
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    return screen, t

def draw_fractal(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            draw_fractal(t, order - 1, size / 3)
            t.left(angle)
