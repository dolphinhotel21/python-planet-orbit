import pygame
import math
import sys

# 初期化
pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("太陽と惑星の楕円運動（軌道が残る）")
clock = pygame.time.Clock()

# 色
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
PLANET_COLORS = [(100, 200, 255), (100, 255, 100), (255, 100, 100), (100, 255, 255)]

# 太陽の軌道（楕円パラメータ）
a_sun, b_sun = 150, 80
center_x, center_y = WIDTH // 2, HEIGHT // 2

# 惑星設定（a, b, speed）
planet_settings = [
    {"a": 60,  "b": 40,  "speed": 5},
    {"a": 90,  "b": 50,  "speed": 3},
    {"a": 120, "b": 70,  "speed": 2},
    {"a": 150, "b": 90,  "speed": 1.5},
]

# 太陽と惑星の軌跡保存用
sun_path = []
planet_paths = [[] for _ in planet_settings]

t = 0

# メインループ
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t += 0.02

    # 太陽の位置（楕円軌道）
    sun_x = center_x + a_sun * math.cos(t)
    sun_y = center_y + b_sun * math.sin(t)
    sun_pos = (int(sun_x), int(sun_y))
    sun_path.append(sun_pos)

    # 惑星の描画
    for i, setting in enumerate(planet_settings):
        angle = t * setting["speed"]
        px = sun_x + setting["a"] * math.cos(angle)
        py = sun_y + setting["b"] * math.sin(angle)
        planet_pos = (int(px), int(py))
        planet_paths[i].append(planet_pos)

    # 描画
    screen.fill(BLACK)

    # 太陽の軌道
    if len(sun_path) > 1:
        pygame.draw.lines(screen, ORANGE, False, sun_path, 2)

    # 太陽本体
    pygame.draw.circle(screen, ORANGE, sun_pos, 12)

    # 惑星の軌道と本体
    for i, path in enumerate(planet_paths):
        if len(path) > 1:
            pygame.draw.lines(screen, PLANET_COLORS[i], False, path, 1)
        pygame.draw.circle(screen, PLANET_COLORS[i], path[-1], 6)

    pygame.display.flip()
    clock.tick(60)
