import turtle
import colorsys
import math

def setup():
    screen = turtle.Screen()
    screen.bgcolor("black")
    screen.setup(width=1000, height=1000)
    screen.tracer(100)
    return screen

def draw_galactic_bloom():  
    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    iterations = 240
    spin = 137.508 
    
