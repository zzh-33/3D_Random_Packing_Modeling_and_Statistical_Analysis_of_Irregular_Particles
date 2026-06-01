'''
模拟颗粒在圆柱体内堆叠
四个图：
ax1:正面仿真灰褐色
ax2:正面易分辨彩色
ax3:俯视仿真灰褐色
ax4:俯视易分辨彩色
'''

import numpy as np       
import matplotlib.pyplot as plt 
import matplotlib.cm as cm
from functions import *

# 选择一个连续色图
cmap = cm.get_cmap('tab10') 
COLOR_POOL = ['#8B7355', '#A67C52', '#9A826A', '#7D6B5C', '#6F5E4E']

CYL_RADIUS = 500      # 圆柱半径 μm
CYL_HEIGHT = 2000     # 圆柱高度 μm
R_MIN = 15            # 颗粒最小半径
R_MAX = 45            # 颗粒最大半径

particles = []
N_TARGET = 7500   

MAX_TRIALS = 100000
trials = 0

# 生成颗粒
while len(particles) < N_TARGET and trials < MAX_TRIALS:
    p0 = generate_particle()
    p = generate_clump_particle(p0["center"], p0["radius"])
    trials += 1
    
    if not inside_cylinder(p):
        continue
    
    if overlap_any(p, particles):
        continue
    
    particles.append(p)
    print(len(particles))

print(f"Generated {len(particles)} particles in {trials} trials")

# 确定画幅
fig = plt.figure(figsize=(12, 16))
ax1 = fig.add_subplot(221, projection='3d')
ax2 = fig.add_subplot(222, projection='3d')
ax3 = fig.add_subplot(223, projection='3d')
ax4 = fig.add_subplot(224, projection='3d')

# 画颗粒
for i, p in enumerate(particles):
    color = cmap(i % cmap.N)   # 同一颗粒一个颜色

    for c, r in zip(p["sub_centers"], p["sub_radii"]):

        x, y, z = irregular_sphere(c, r, eps=0.1)

        chosen_color = COLOR_POOL[np.random.choice(len(COLOR_POOL))]

        ax1.plot_surface(
            x, y, z,
            color=chosen_color,
            alpha=0.8,
            linewidth=0,
            shade=True
        )

        ax3.plot_surface(
            x, y, z,
            color=chosen_color,
            alpha=0.8,
            linewidth=0,
            shade=True
        )

        ax2.plot_surface(
            x, y, z,
            color=color,
            alpha=0.8,
            linewidth=0,
            shade=True
        )

        ax4.plot_surface(
            x, y, z,
            color=color,
            alpha=0.8,
            linewidth=0,
            shade=True
        )

# 画圆柱体
draw_cylinder(ax1, CYL_RADIUS, CYL_HEIGHT)
draw_cylinder(ax2, CYL_RADIUS, CYL_HEIGHT)
draw_cylinder(ax3, CYL_RADIUS, CYL_HEIGHT)
draw_cylinder(ax4, CYL_RADIUS, CYL_HEIGHT)

ax1.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax1.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax1.set_zlim(0, CYL_HEIGHT)

ax2.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax2.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax2.set_zlim(0, CYL_HEIGHT)

ax3.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax3.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax3.set_zlim(0, CYL_HEIGHT)

ax4.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax4.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax4.set_zlim(0, CYL_HEIGHT)

ax1.set_xlabel("X (μm)")
ax1.set_ylabel("Y (μm)")
ax1.set_zlabel("Z (μm)")

ax2.set_xlabel("X (μm)")
ax2.set_ylabel("Y (μm)")
ax2.set_zlabel("Z (μm)")

ax3.set_label("X (μm)")
ax3.set_ylabel("Y (μm)")
ax3.set_zlabel("Z (μm)")

ax4.set_label("X (μm)")
ax4.set_ylabel("Y (μm)")
ax4.set_zlabel("Z (μm)")

ax1.view_init(elev=25, azim=45)
ax2.view_init(elev=25, azim=45)
ax3.view_init(elev=90, azim=45)
ax4.view_init(elev=90, azim=45)

plt.tight_layout()
plt.show()