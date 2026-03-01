import pygame
import math
import sys

# 画面設定
pygame.init()
WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("太陽と惑星の楕円運動")
clock = pygame.time.Clock()

# 色
BLACK = (0, 0, 0)
ORANGE = (255, 165, 0)
PLANET_COLORS = [(100, 200, 255), (100, 255, 100), (255, 100, 100), (100, 255, 255)]

# 太陽の楕円軌道
a_sun, b_sun = 150, 80  # 視認性を考慮して大きめに
center_x, center_y = WIDTH // 2, HEIGHT // 2

# 惑星のパラメータ
planet_settings = [
    {"a": 60,  "b": 40,  "speed": 5},
    {"a": 90,  "b": 50,  "speed": 3},
    {"a": 120, "b": 70,  "speed": 2},
    {"a": 150, "b": 90,  "speed": 1.5},
]

# 軌跡保存用
sun_trail = []
planet_trails = [[] for _ in planet_settings]
keep_frames = 30  # おおよそ1秒分

t = 0

# メインループ
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    t += 0.02
    screen.fill(BLACK)

    # 太陽の位置
    sun_x = center_x + a_sun * math.cos(t)
    sun_y = center_y + b_sun * math.sin(t)
    sun_pos = (int(sun_x), int(sun_y))
    sun_trail.append(sun_pos)
    if len(sun_trail) > keep_frames:
        sun_trail.pop(0)

    # 太陽の軌跡
    if len(sun_trail) > 1:
        pygame.draw.lines(screen, ORANGE, False, sun_trail, 2)

    # 太陽本体
    pygame.draw.circle(screen, ORANGE, sun_pos, 12)

    # 惑星の更新と描画
    for i, setting in enumerate(planet_settings):
        angle = t * setting["speed"]
        px = sun_x + setting["a"] * math.cos(angle)
        py = sun_y + setting["b"] * math.sin(angle)
        planet_pos = (int(px), int(py))

        planet_trails[i].append(planet_pos)
        if len(planet_trails[i]) > keep_frames:
            planet_trails[i].pop(0)

        # 惑星の軌跡
        if len(planet_trails[i]) > 1:
            pygame.draw.lines(screen, PLANET_COLORS[i], False, planet_trails[i], 1)

        # 惑星本体
        pygame.draw.circle(screen, PLANET_COLORS[i], planet_pos, 6)

    pygame.display.flip()
    clock.tick(60)
