import pygame
import math
import sys
import tkinter as tk
from threading import Thread

# Tkinter側の設定パネル
class ControlPanel:
    def __init__(self, start_pygame_callback):
        self.root = tk.Tk()
        self.root.title("設定パネル")
        self.root.geometry("+50+100")

        self.num_var = tk.IntVar(value=5)
        self.speed_var = tk.DoubleVar(value=1.0)

        tk.Label(self.root, text="惑星の数（1～10）").pack()
        tk.Scale(self.root, from_=1, to=10, orient=tk.HORIZONTAL, variable=self.num_var).pack()

        tk.Label(self.root, text="スピード倍率（0.1～5.0）").pack()
        tk.Scale(self.root, from_=0.1, to=5.0, resolution=0.1, orient=tk.HORIZONTAL, variable=self.speed_var).pack()

        # pygameを別スレッドで起動
        Thread(target=start_pygame_callback, args=(self,), daemon=True).start()

        self.root.mainloop()

# pygameのメイン処理
def run_pygame(panel):
    pygame.init()
    WIDTH, HEIGHT = 800, 800
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("太陽と惑星の楕円運動")
    clock = pygame.time.Clock()

    cx, cy = WIDTH // 2, HEIGHT // 2

    BLACK = (0, 0, 0)
    ORANGE = (255, 165, 0)
    PLANET_COLORS = [
        (100, 200, 255), (100, 255, 100), (255, 100, 100),
        (200, 150, 255), (255, 220, 100), (255, 180, 200),
        (180, 255, 255), (255, 255, 180), (150, 255, 180), (200, 200, 255)
    ]

    trail_length = 60
    t = 0
    sun_trail = []
    planet_trails = [[] for _ in range(10)]  # 最大10個分

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        num_planets = panel.num_var.get()
        speed_factor = panel.speed_var.get()

        radii = [60 + i * 30 for i in range(num_planets)]
        periods = [80 + i * 30 for i in range(num_planets)]

        screen.fill(BLACK)

        # 太陽の楕円軌道移動
        t += 0.02 * speed_factor
        sun_x = cx + 100 * math.cos(t)
        sun_y = cy + 60 * math.sin(t)
        sun_pos = (int(sun_x), int(sun_y))
        sun_trail.append(sun_pos)
        if len(sun_trail) > trail_length:
            sun_trail.pop(0)

        # 太陽描画
        if len(sun_trail) >= 2:
            pygame.draw.lines(screen, ORANGE, False, sun_trail, 2)
        pygame.draw.circle(screen, ORANGE, sun_pos, 12)

        for i in range(num_planets):
            angle = (2 * math.pi * (t % periods[i])) / periods[i]
            px = sun_x + radii[i] * math.cos(angle)
            py = sun_y + (radii[i] // 1.5) * math.sin(angle)
            py += math.sin(angle * 2) * 10  # 疑似Z軸

            pos = (int(px), int(py))
            planet_trails[i].append(pos)
            if len(planet_trails[i]) > trail_length:
                planet_trails[i].pop(0)

            if len(planet_trails[i]) > 1:
                pygame.draw.lines(screen, PLANET_COLORS[i], False, planet_trails[i], 2)
            pygame.draw.circle(screen, PLANET_COLORS[i], pos, 6)

        pygame.display.flip()
        clock.tick(60)

# 実行
if __name__ == "__main__":
    ControlPanel(run_pygame)
