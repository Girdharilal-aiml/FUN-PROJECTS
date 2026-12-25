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
