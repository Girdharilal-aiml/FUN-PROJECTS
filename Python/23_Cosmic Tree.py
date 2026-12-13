import turtle
import math
import random
import colorsys

screen = turtle.Screen()
screen.setup(width=1000, height=850)
screen.bgcolor("#03020c") 
screen.title("Cosmic Tree")
screen.colormode(1.0)
screen.tracer(5)
t = turtle.Turtle()
t.hideturtle()
t.speed(0)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

def refresh(step, interval=4):
    if step % interval == 0:
        screen.update()

def get_hsv(h, s=0.85, v=1.0):
    return colorsys.hsv_to_rgb(h % 1.0, s, v)

random.seed(42)
num_stars = 200
star_hues = [0.55, 0.75, 0.90, 0.12, 0.0]

for i in range(num_stars):
    angle = random.uniform(0, 2 * math.pi)
    radius = random.uniform(20, 500)
    sx = radius * math.cos(angle)
    sy = radius * math.sin(angle) + 50
    size = random.uniform(0.8, 3.0)
    hue = random.choice(star_hues)
    t.penup()
    t.goto(sx, sy)
    t.pendown()
    t.dot(size, get_hsv(hue, 0.3 if hue != 0 else 0, random.uniform(0.7, 1.0)))
    refresh(i, interval=10)

screen.update()
base_y = -260

for idx, r in enumerate([320, 260, 200, 140]):
    t.penup()
    t.goto(0, base_y - (r * 0.25))
    t.pendown()
    t.pencolor(get_hsv(0.1 + idx * 0.12, 0.8, 0.5))
    t.pensize(2)
    steps = 100
    for i in range(steps + 1):
        a = (i / steps) * 2 * math.pi
        x = r * math.cos(a)
        y = base_y + (r * 0.25) * math.sin(a)
        if i == 0:
            t.penup()
            t.goto(x, y)
            t.pendown()
        else:
            t.goto(x, y)
        refresh(i, interval=10)

screen.update()
