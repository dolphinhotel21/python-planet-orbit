import pygame
import math
import sys
import random
import tkinter as tk
from threading import Thread

# === TkinterスライダーUI ===
class ControlPanel:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("スピード調整")
        self.root.geometry("+50+50")

        self.speed_var = tk.DoubleVar(value=5.0)
        tk.Label(self.root, text="スピード倍率").pack()
        tk.Scale(self.root, from_=0.1, to=50.0, resolution=0.1,
                 orient=tk.HORIZONTAL, variable=self.speed_var).pack()

        Thread(target=self.root.mainloop, daemon=True).start()

# === Pygameアニメーション ===
def run_simulation():
    panel = ControlPanel()

    pygame.init()
    WIDTH, HEIGHT = 1000, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("非対称楕円軌道 - 太陽固定")
    clock = pygame.time.Clock()

    cx, cy = WIDTH // 2, HEIGHT // 2
    BLACK = (0, 0, 0)
    ORANGE = (255, 165, 0)
    COLORS = [(100, 200, 255), (100, 255, 100), (255, 100, 100),
              (200, 150, 255), (255, 220, 100), (255, 180, 200),
              (180, 255, 255), (255, 255, 180), (150, 255, 180), (200, 200, 255)]

    stars = [[random.randint(0, WIDTH), random.randint(0, HEIGHT)] for _ in range(200)]

    num_planets = 5
    base_radius = 80
    trail_length = 40
    planet_trails = [[] for _ in range(num_planets)]
    angles = [0 for _ in range(num_planets)]

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        speed = panel.speed_var.get()

        # 背景星の描画（左→右に流れる）
        screen.fill(BLACK)
        for star in stars:
            star[0] += 0.5 * speed
            if star[0] > WIDTH:
                star[0] = 0
                star[1] = random.randint(0, HEIGHT)
            pygame.draw.circle(screen, (255, 255, 255), (int(star[0]), int(star[1])), 1)

        # 太陽（画面中央に固定）
        pygame.draw.circle(screen, ORANGE, (cx, cy), 12)

        for i in range(num_planets):
            radius = base_radius + i * 30
            minor_axis = 30 + i * 5

            # 非対称楕円軌道：右側（追い越し）では速く、左側（近づき）では遅く
            # cos(θ)が正：右側、負：左側
            speed_factor = 1.5 if math.cos(angles[i]) > 0 else 0.5
            angles[i] += 0.01 * speed * speed_factor

            x = cx + radius * math.cos(angles[i])
            y = cy + minor_axis * math.sin(angles[i])
            y += math.sin(angles[i] * 2) * 10

            pos = (int(x), int(y))
            planet_trails[i].append(pos)
            if len(planet_trails[i]) > trail_length:
                planet_trails[i].pop(0)

            if len(planet_trails[i]) > 1:
                pygame.draw.lines(screen, COLORS[i % len(COLORS)], False, planet_trails[i], 2)
            pygame.draw.circle(screen, COLORS[i % len(COLORS)], pos, 6)

        pygame.display.flip()
        clock.tick(60)

run_simulation()

