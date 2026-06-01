'''
模拟单个粒子在圆柱体内的生成和可视化(三个角度)
'''

import matplotlib.pyplot as plt  
import matplotlib.cm as cm
from functions import *

# 选择一个连续色图
cmap = cm.get_cmap('tab20')   # 非常适合离散对象

CYL_RADIUS = 500      # 圆柱半径 μm
CYL_HEIGHT = 2000     # 圆柱高度 μm
R_MIN = 15            # 颗粒最小半径
R_MAX = 45            # 颗粒最大半径

particles = []
N_TARGET = 1   

MAX_TRIALS = 100000
trials = 0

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

fig = plt.figure(figsize=(21, 10))
ax1 = fig.add_subplot(131, projection='3d')
ax2 = fig.add_subplot(132, projection='3d')
ax3 = fig.add_subplot(133, projection='3d')

# 画颗粒
for i, p in enumerate(particles):
    color = cmap(i % cmap.N + 1)   # 同一颗粒一个颜色

    for c, r in zip(p["sub_centers"], p["sub_radii"]):
        x, y, z = irregular_sphere(c, r, eps=0.08)

        ax1.plot_surface(
            x, y, z,
            color=color,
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

        ax3.plot_surface(
            x, y, z,
            color=color,
            alpha=0.8,
            linewidth=0,
            shade=True
        )

ax1.set_xlim(-1.2*R_MAX, 1.2*R_MAX)
ax1.set_ylim(-1.2*R_MAX, 1.2*R_MAX)
ax1.set_zlim(0, 1.5*R_MAX)

ax2.set_xlim(-1.2*R_MAX, 1.2*R_MAX)
ax2.set_ylim(-1.2*R_MAX, 1.2*R_MAX)
ax2.set_zlim(0, 1.5*R_MAX)

ax3.set_xlim(-1.2*R_MAX, 1.2*R_MAX)
ax3.set_ylim(-1.2*R_MAX, 1.2*R_MAX)
ax3.set_zlim(0, 1.5*R_MAX)

ax1.set_xlabel("X (μm)")
ax1.set_ylabel("Y (μm)")
ax1.set_zlabel("Z (μm)")

ax2.set_xlabel("X (μm)")
ax2.set_ylabel("Y (μm)")
ax2.set_zlabel("Z (μm)")

ax3.set_xlabel("X (μm)")
ax3.set_ylabel("Y (μm)")
ax3.set_zlabel("Z (μm)")

ax1.view_init(elev=20, azim=45)
ax2.view_init(elev=20, azim=225)
ax3.view_init(elev=20, azim=135)

plt.tight_layout()
plt.show()