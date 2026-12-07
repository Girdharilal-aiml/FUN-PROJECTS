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

STARS = []
for _ in range(180):
    STARS.append({
        "x": random.uniform(-490, 490),
        "y": random.uniform(-200, 410),
        "size": random.uniform(0.6, 2.2),
        "brightness": random.uniform(0.3, 1.0),
        "color": random.choice(["#ffffff", "#a7f3d0", "#bae6fd", "#fbcfe8", "#fef08a"])
    })

METEORS = []
def spawn_meteor():
    return {
        "x": random.uniform(-300, 450),
        "y": random.uniform(150, 380),
        "dx": random.uniform(-6, -3),
        "dy": random.uniform(-4, -2),
        "length": random.uniform(30, 70),
        "life": 1.0,
        "decay": random.uniform(0.02, 0.04)
    }

for _ in range(3):
    METEORS.append(spawn_meteor())

NUM_CONSTELLATION_STARS = 42
HEART_NODES = []

for i in range(NUM_CONSTELLATION_STARS):
    t = (i / NUM_CONSTELLATION_STARS) * 2 * math.pi
    scale = 13.0
    # Parametric heart coordinate
    hx = scale * (16 * (math.sin(t) ** 3))
    hy = scale * (13 * math.cos(t) - 5 * math.cos(2*t) - 2 * math.cos(3*t) - math.cos(4*t)) + 90
    HEART_NODES.append({
        "x": hx,
        "y": hy,
        "base_x": hx,
        "base_y": hy,
        "pulse_offset": random.uniform(0, math.pi * 2)
    })

def draw_mountains():
    mountain_pen.clear()
    
    # Far mountain range
    mountain_pen.penup()
    mountain_pen.goto(-500, -420)
    mountain_pen.color("#0a0f24")
    mountain_pen.begin_fill()
    
    mountain_peaks = [
        (-500, -180), (-380, -110), (-260, -190), (-140, -120), 
        (0, -210), (120, -100), (250, -180), (380, -130), (500, -220), (500, -420)
    ]
    for x, y in mountain_peaks:
        mountain_pen.goto(x, y)
    mountain_pen.end_fill()

    # Foreground dark ridge
    mountain_pen.penup()
    mountain_pen.goto(-500, -420)
    mountain_pen.color("#050714")
    mountain_pen.begin_fill()
    
    fore_peaks = [
        (-500, -260), (-320, -190), (-180, -270), (-30, -180), 
        (110, -250), (280, -170), (420, -240), (500, -200), (500, -420)
    ]
    for x, y in fore_peaks:
        mountain_pen.goto(x, y)
    mountain_pen.end_fill()

draw_mountains()

def render_sky(frame):
    bg_pen.clear()
    
    # 1. Draw twinkling ambient stars
    for idx, star in enumerate(STARS):
        twinkle = (math.sin(frame * 0.08 + idx * 0.5) + 1) / 2
        sz = star["size"] * (0.6 + 0.4 * twinkle)
        bg_pen.penup()
        bg_pen.goto(star["x"], star["y"])
        bg_pen.color(star["color"])
        bg_pen.dot(sz)

    # 2. Update and draw shooting meteors
    for m in METEORS:
        if m["life"] > 0:
            bg_pen.penup()
            bg_pen.goto(m["x"], m["y"])
            bg_pen.pendown()
            
            # Tail glow
            tail_x = m["x"] - m["dx"] * (m["length"] / 10)
            tail_y = m["y"] - m["dy"] * (m["length"] / 10)
            
            bg_pen.pensize(2)
            bg_pen.color("#ffffff")
            bg_pen.goto(tail_x, tail_y)
            
            # Move meteor forward
            m["x"] += m["dx"]
            m["y"] += m["dy"]
            m["life"] -= m["decay"]
        else:
            # Respawn meteor
            if random.random() < 0.03:
                m.update(spawn_meteor())

AURORA_PALETTE = ["#10b981", "#06b6d4", "#8b5cf6", "#ec4899", "#34d399"]
