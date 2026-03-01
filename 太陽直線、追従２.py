import pygame
import math
import sys
import tkinter as tk
from threading import Thread
import random

# === 設定パネル ===
class ControlPanel:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("スピード調整")
        self.root.geometry("+50+50")

        self.speed_var = tk.DoubleVar(value=1.0)
        tk.Label(self.root, text="スピード倍率").pack()
        tk.Scale(self.root, from_=0.1, to=10.0, resolution=0.1,
                 orient=tk.HORIZONTAL, variable=self.speed_var).pack()

        Thread(target=self.root.mainloop, daemon=True).start()

# === メイン関数 ===
def main():
    panel = ControlPanel()

    pygame.init()
    WIDTH, HEIGHT = 1000, 600
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("太陽中心固定・非対称楕円軌道の惑星")

    clock = pygame.time.Clock()
    cx, cy = WIDTH // 2, HEIGHT // 2  # 中心

    # 色
    BLACK = (0, 0, 0)
    ORANGE = (255, 165, 0)
    COLORS = [(100, 200, 255), (100, 255, 100), (255, 100, 100), (200, 150, 255), (255, 220, 100)]

    # 星の背景
    star_count = 200
    stars = [ [random.randint(0, WIDTH), random.randint(0, HEIGHT)] for _ in range(star_count) ]

    # 惑星の設定
    num_planets = 5
    planet_trails = [[] for _ in range(num_planets)]
    base_radius = 80
    t = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        speed = panel.speed_var.get()
        t += 0.01 * speed

        # 背景
        screen.fill(BLACK)
        for star in stars:
            star[0] -= 0.5 * speed  # 星を左に流す
            if star[0] < 0:
                star[0] = WIDTH
                star[1] = random.randint(0, HEIGHT)
            pygame.draw.circle(screen, (255, 255, 255), (int(star[0]), int(star[1])), 1)

        # 太陽（見た目は中央に固定）
        pygame.draw.circle(screen, ORANGE, (cx, cy), 12)

        # 惑星描画
        for i in range(num_planets):
            period = 80 + i * 30
            angle = (2 * math.pi * (t % period)) / period

            if math.cos(angle) > 0:
                a = base_radius + i * 30
                b = 30 + i * 5
            else:
                a = (base_radius + i * 30) * 1.8
                b = (30 + i * 5) * 1.3

            x = cx + a * math.cos(angle)
            y = cy + b * math.sin(angle)

            pos = (int(x), int(y))
            planet_trails[i].append(pos)
            if len(planet_trails[i]) > 30:
                planet_trails[i].pop(0)

            if len(planet_trails[i]) > 1:
                pygame.draw.lines(screen, COLORS[i % len(COLORS)], False, planet_trails[i], 2)
            pygame.draw.circle(screen, COLORS[i % len(COLORS)], pos, 6)

        pygame.display.flip()
        clock.tick(60)

# 実行
if __name__ == "__main__":
    main()
