import pygame
import math
import sys

# 初期設定
num_planets = 5
trail_length = 30

# Pygame 初期化
pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("惑星の楕円軌道（中心に太陽）")
clock = pygame.time.Clock()

# 中心位置（太陽固定）
cx, cy = WIDTH // 2, HEIGHT // 2

# 色設定
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
PLANET_COLORS = [(100, 200, 255), (100, 255, 100), (255, 100, 100), (200, 150, 255), (255, 220, 100)]

# 楕円軌道の長軸・短軸（惑星の軌道に適用）
a_vals = [100 + i * 20 for i in range(num_planets)]  # 長軸
b_vals = [60 + i * 15 for i in range(num_planets)]   # 短軸
speeds = [1 + i * 0.2 for i in range(num_planets)]

# 惑星の軌跡記録
planet_trails = [[] for _ in range(num_planets)]

t = 0

# メインループ
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t += 1
    screen.fill(BLACK)

    # 太陽（固定）
    pygame.draw.circle(screen, ORANGE, (cx, cy), 12)

    # 各惑星の描画
    for i in range(num_planets):
        angle = (t * speeds[i]) * math.pi / 180
        x = cx + a_vals[i] * math.cos(angle)
        y = cy + b_vals[i] * math.sin(angle)

        # 疑似Z軸（浮き沈み）
        y += math.sin(angle * 2) * 10

        pos = (int(x), int(y))
        planet_trails[i].append(pos)
        if len(planet_trails[i]) > trail_length:
            planet_trails[i].pop(0)

        # 軌跡描画
        if len(planet_trails[i]) > 1:
            pygame.draw.lines(screen, PLANET_COLORS[i], False, planet_trails[i], 2)

        # 惑星本体
        pygame.draw.circle(screen, PLANET_COLORS[i], pos, 6)

    pygame.display.flip()
    clock.tick(60)
