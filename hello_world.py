
import turtle
import math
import json
import os
import urllib.request
import random

URL = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson"
FILE = "earth_land.geojson"

if not os.path.exists(FILE):
    print("Downloading Earth map...")
    urllib.request.urlretrieve(URL, FILE)

with open(FILE, "r", encoding="utf-8") as f:
    geo_data = json.load(f)

screen = turtle.Screen()
screen.setup(width=1100, height=900)
screen.title("Binary Earth")
screen.bgcolor("black")
screen.tracer(0)

canvas = screen.getcanvas()
screen._root.update()

WIDTH = canvas.winfo_width()
HEIGHT = canvas.winfo_height()

CENTER_X = 0
CENTER_Y = 0
RADIUS = min(WIDTH, HEIGHT) * 0.43

pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.speed(0)

polygons = []

for feature in geo_data["features"]:
    geometry = feature["geometry"]

    if geometry is None:
        continue

    if geometry["type"] == "Polygon":
        polygons.extend(geometry["coordinates"])

    elif geometry["type"] == "MultiPolygon":
        for polygon in geometry["coordinates"]:
            polygons.extend(polygon)


def inside_ring(lon, lat, ring):
    inside = False
    j = len(ring) - 1

    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]

        if abs(xi - xj) > 180:
            if xi < xj:
                xi += 360
            else:
                xj += 360

        test_lon = lon

        if test_lon < 0 and max(xi, xj) > 180:
            test_lon += 360

        if (yi > lat) != (yj > lat):
            cross = (xj - xi) * (lat - yi) / (yj - yi + 0.000001) + xi

            if test_lon < cross:
                inside = not inside

        j = i

    return inside


def on_land(lon, lat):
    for polygon in polygons:
        if inside_ring(lon, lat, polygon):
            return True

    return False


points = []

for lat in range(-85, 86, 5):
    for lon in range(-180, 180, 5):
        land = on_land(lon, lat)
        points.append((lat, lon, land))


angle = 0
frame = 0

particles = []

for _ in range(35):
    particles.append({
        "x": random.randint(0, 350),
        "y": random.randint(-350, 350),
        "speed": random.uniform(2, 5),
        "char": random.choice(["--", "__"])
    })


def draw_earth():
    global angle, frame

    pen.clear()

    for lat, lon, land in points:
        rotated_lon = lon + angle

        lat_rad = math.radians(lat)
        lon_rad = math.radians(rotated_lon)

        x = RADIUS * math.cos(lat_rad) * math.sin(lon_rad)
        y = RADIUS * math.sin(lat_rad)
        z = RADIUS * math.cos(lat_rad) * math.cos(lon_rad)

        if z <= 0:
            continue

        screen_x = CENTER_X + x
        screen_y = CENTER_Y + y

        pen.color("#00ff66" if land else "#006633")

        char = "1" if (lat + lon + frame) % 2 == 0 else "0"

        pen.goto(screen_x, screen_y)
        pen.write(char, align="center", font=("Consolas", 9, "normal"))

    for particle in particles:
        particle["x"] += particle["speed"]

        if particle["x"] > 350:
            particle["x"] = 0
            particle["y"] = random.randint(-350, 350)
            particle["char"] = random.choice(["--", "__"])

        pen.color("#00aa55")
        pen.goto(CENTER_X - RADIUS - particle["x"], CENTER_Y + particle["y"])
        pen.write(particle["char"], align="center",
                  font=("Consolas", 10, "normal"))

    angle += 1.2
    frame += 1

    screen.update()
    screen.ontimer(draw_earth, 70)


draw_earth()
screen.mainloop()
