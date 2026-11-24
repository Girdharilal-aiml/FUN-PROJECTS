import turtle
import math
import random

screen = turtle.Screen()
screen.setup(width=900, height=900)
screen.title("Glow heart")
screen.bgcolor("#030305")
screen.tracer(1)
t = turtle.Turtle()
t.hideturtle()
t.speed(0)
vortex_t = turtle.Turtle()
vortex_t.hideturtle()
vortex_t.speed(0)
particles = []
for _ in range(150):
    particles.append({
        'angle': random.uniform(0, 2 * math.pi),
        'radius': random.uniform(50, 400),
        'speed': random.uniform(0.01, 0.03),
        'size': random.randint(1, 3),
        'color': random.choice(["#ff0055", "#00f0ff",
         "#7000ff", "#00ffcc", "#ffcc00"])
    })
