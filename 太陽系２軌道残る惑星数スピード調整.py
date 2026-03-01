import pygame
import math
import sys
import tkinter as tk
from tkinter import simpledialog
import matplotlib

# --- フォント設定：MS Gothic を使用（matplotlib依存用） ---
matplotlib.rcParams['font.family'] = 'MS Gothic'

# --- Tkinter で惑星数・スピード倍率の入力（英語表記） ---
def get_user_settings():
    root = tk.Tk()
    root.withdraw()
    num_planets = simpledialog.askinteger("Settings", "Enter number of planets (max 10):", minvalue=1, maxvalue=10)
    speed_factor = simpledialog.askfloat("Settings", "Enter speed multiplier (e.g. 1.0~10.0):", minvalue=0.1, maxvalue=10.0)
    return num_planets or 4, speed_factor or 1.0

num_planets, speed_multiplier = get_user_settings()

# --- Pygame 初期化 ---
pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Solar System Elliptical Orbits")
clock = pygame.time.Clock()

# 色
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
BASE_COLORS = [(100, 200, 255), (100, 255, 100), (255, 100, 100),
               (100, 255, 255), (255, 255, 100), (255, 100, 200),
               (200, 200, 255), (255, 180, 100), (150, 255, 180), (180, 150, 255)]
PLANET_COLORS = BASE_COLORS[:num_planets]

# 中心軌道（太陽）
a_sun, b_sun = 150, 80
center_x, center_y = WIDTH // 2, HEIGHT // 2

# 惑星の設定を自動生成（a, b, speed）
planet_settings = []
for i in range(num_planets):
    a = 60 + i * 30
    b = 40 + i * 20
    speed = (5 - i * 0.3) * speed_multiplier  # 外側ほど遅く
    planet_settings.append({"a": a, "b": b, "speed": speed})

# 軌道記録
sun_path = []
planet_paths = [[] for _ in planet_settings]

t = 0

# --- メインループ ---
try:
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                raise KeyboardInterrupt

        t += 0.02

        # 太陽の座標
        sun_x = center_x + a_sun * math.cos(t)
        sun_y = center_y + b_sun * math.sin(t)
        sun_pos = (int(sun_x), int(sun_y))
        sun_path.append(sun_pos)

        # 惑星の更新
        for i, setting in enumerate(planet_settings):
            angle = t * setting["speed"]
            px = sun_x + setting["a"] * math.cos(angle)
            py = sun_y + setting["b"] * math.sin(angle)
            pos = (int(px), int(py))
            planet_paths[i].append(pos)

        # 描画
        screen.fill(BLACK)

        if len(sun_path) > 1:
            pygame.draw.lines(screen, ORANGE, False, sun_path, 2)
        pygame.draw.circle(screen, ORANGE, sun_pos, 12)

        for i, path in enumerate(planet_paths):
            if len(path) > 1:
                pygame.draw.lines(screen, PLANET_COLORS[i], False, path, 1)
            pygame.draw.circle(screen, PLANET_COLORS[i], path[-1], 6)

        pygame.display.flip()
        clock.tick(60)

except KeyboardInterrupt:
    pygame.quit()
    sys.exit()
