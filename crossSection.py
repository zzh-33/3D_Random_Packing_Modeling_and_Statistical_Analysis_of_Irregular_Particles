'''
模拟颗粒在圆柱中的分布(彩色)和截面分析
两个图
1. 颗粒分布图
2. 截面图
'''
import numpy as np      
import matplotlib.pyplot as plt  
import matplotlib.cm as cm
from functions import *

# 选择一个连续色图
cmap = cm.get_cmap('tab10')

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
fig = plt.figure(figsize=(12, 8))
ax1 = fig.add_subplot(121, projection='3d')
ax2 = fig.add_subplot(122)

# 画颗粒
for i, p in enumerate(particles):
    color = cmap(i % cmap.N)   # 同一颗粒一个颜色

    for c, r in zip(p["sub_centers"], p["sub_radii"]):

        x, y, z = irregular_sphere(c, r, eps=0.1)

        ax1.plot_surface(
            x, y, z,
            color=color,
            alpha=0.8,
            linewidth=0,
            shade=True
        )

sections = []   # 存截面数据

z0 = np.random.uniform(0, CYL_HEIGHT)

# 计算截面
for p in particles:
    zc = p["center"][2]
    R = p["R_eff"]

    dz = abs(zc - z0)

    if dz < R:
        r_sec = np.sqrt(R**2 - dz**2)

        sections.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec,
        })

# 画圆柱体
draw_cylinder(ax1, CYL_RADIUS, CYL_HEIGHT)

# 画圆柱截面边界
theta_2d = np.linspace(0, 2*np.pi, 200)
ax2.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

# 画颗粒截面（等效圆）
for i, s in enumerate(sections):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax2.add_patch(circle)


ax1.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax1.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax1.set_zlim(0, CYL_HEIGHT)
ax1.set_xlabel("X (μm)")
ax1.set_ylabel("Y (μm)")
ax1.set_zlabel("Z (μm)")

ax2.set_aspect('equal')
ax2.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax2.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax2.set_xlabel("X (μm)")
ax2.set_ylabel("Y (μm)")
ax2.set_title(f"Horizontal section at z = {z0:.1f} μm")

ax1.view_init(elev=25, azim=45)

plt.tight_layout()
plt.show()