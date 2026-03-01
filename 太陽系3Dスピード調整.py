import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation
import tkinter as tk
from tkinter import simpledialog

# GUIで入力（惑星数とスピード）
def get_parameters():
    root = tk.Tk()
    root.withdraw()
    num = simpledialog.askinteger("設定", "惑星の数を入力してください（最大10）：", minvalue=1, maxvalue=10)
    speed = simpledialog.askfloat("設定", "アニメーションスピード倍率を入力（例：1〜10）", minvalue=0.1, maxvalue=10.0)
    return min(num or 1, 10), speed or 1.0

# パラメータ取得
num_planets, speed_factor = get_parameters()

# 惑星ごとの軌道半径・公転周期・色
base_radii = np.linspace(5, 20, num_planets)
base_periods = np.linspace(60, 200, num_planets)
base_colors = ["deepskyblue", "lime", "tomato", "violet", "gold",
               "orchid", "turquoise", "coral", "chocolate", "slateblue"][:num_planets]

# 描画設定
fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection='3d')
ax.set_facecolor('black')
ax.set_xlim(-30, 30)
ax.set_ylim(-30, 30)
ax.set_zlim(-10, 10)
ax.set_title("3D 太陽系モデル（速度倍率付き）", color='white', fontsize=16)
ax.tick_params(colors='white')

# 太陽
sun, = ax.plot([0], [0], [0], 'o', color='orange', markersize=16)

# 惑星と軌道
planets = [ax.plot([], [], [], 'o', color=base_colors[i], markersize=8)[0] for i in range(num_planets)]
planet_trails = [[] for _ in range(num_planets)]
planet_lines = [ax.plot([], [], [], color=base_colors[i], linewidth=2, alpha=0.8)[0] for i in range(num_planets)]

trail_length = 30  # 約1秒分

# アニメーション更新関数
def update(frame):
    angle = frame * 0.1 * speed_factor  # ← スピード倍率をここに適用！
    for i in range(num_planets):
        theta = 2 * np.pi * angle / base_periods[i]
        x = base_radii[i] * np.cos(theta)
        y = base_radii[i] * np.sin(theta)
        z = np.sin(theta * 2) * 1.5

        planets[i].set_data([x], [y])
        planets[i].set_3d_properties([z])

        planet_trails[i].append((x, y, z))
        if len(planet_trails[i]) > trail_length:
            planet_trails[i].pop(0)

        trail_x, trail_y, trail_z = zip(*planet_trails[i])
        planet_lines[i].set_data(trail_x, trail_y)
        planet_lines[i].set_3d_properties(trail_z)

    return planets + planet_lines

# アニメーション開始
ani = FuncAnimation(fig, update, frames=1000, interval=33, blit=False)
plt.show()
