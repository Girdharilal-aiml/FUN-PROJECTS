import turtle
import math
import random
import time

screen = turtle.Screen()
screen.setup(width=1000, height=850)
screen.bgcolor("#02010a")  # Polar arctic midnight void
screen.title("Aurora Borealis Celestial Heart — Python Arctic Masterpiece")
screen.tracer(0)  # Manual buffer for silky smooth 60 FPS animation

bg_pen = turtle.Turtle()          # Starfield and shooting meteors
mountain_pen = turtle.Turtle()    # Silhouetted polar ice mountains
aurora_pen = turtle.Turtle()      # Liquid flowing Northern Lights ribbons
constellation_pen = turtle.Turtle()# Shimmering starlight heart constellation
text_pen = turtle.Turtle()        # Typography banner overlay

all_pens = [bg_pen, mountain_pen, aurora_pen, constellation_pen, text_pen]
for pen in all_pens:
    pen.hideturtle()
    pen.speed(0)
