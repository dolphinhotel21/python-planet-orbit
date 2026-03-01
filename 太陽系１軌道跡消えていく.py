import pygame
import math
import sys

# 惑星数（固定値 or 入力に変更可）
num_planets = 5
trail_length = 30

# 初期化
pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("擬似3D太陽系アニメーション")
clock = pygame.time.Clock()

# 中心
cx, cy = WIDTH // 2, HEIGHT // 2

# 色
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
PLANET_COLORS = [(100, 200, 255), (100, 255, 100), (255, 100, 100), (200, 150, 255), (255, 220, 100)]

# 半径・周期
radii = [60 + i * 30 for i in range(num_planets)]
periods = [80 + i * 30 for i in range(num_planets)]

# 惑星の軌跡
planet_trails = [[] for _ in range(num_planets)]
t = 0

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t += 1
    screen.fill(BLACK)

    # 太陽
    pygame.draw.circle(screen, ORANGE, (cx, cy), 12)

    # 惑星
    for i in range(num_planets):
        angle = (2 * math.pi * (t % periods[i])) / periods[i]
        x = cx + radii[i] * math.cos(angle)
        y = cy + radii[i] * math.sin(angle)

        # 疑似3D：z軸によって惑星が上下動して見える
        z_offset = math.sin(angle * 2) * 10
        y += z_offset

        pos = (int(x), int(y))
        planet_trails[i].append(pos)
        if len(planet_trails[i]) > trail_length:
            planet_trails[i].pop(0)

        # 軌跡の描画
        if len(planet_trails[i]) > 1:
            pygame.draw.lines(screen, PLANET_COLORS[i], False, planet_trails[i], 2)

        # 惑星本体
        pygame.draw.circle(screen, PLANET_COLORS[i], pos, 6)

    pygame.display.flip()
    clock.tick(60)
