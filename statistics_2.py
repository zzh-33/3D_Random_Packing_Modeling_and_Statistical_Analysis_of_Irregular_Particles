'''
八段高度截面 + 等效球截面空间分布分析
十六个图
(八个截面图 + 八个最邻近距离统计直方图)
会分别计算八段截面的Clark-Evans指数(1.3)
'''

import numpy as np       
import matplotlib.pyplot as plt  
import matplotlib.cm as cm
from scipy.spatial import distance_matrix
from functions import *

# 选择一个连续色图
cmap = cm.get_cmap('tab10') 

CYL_RADIUS = 500      # 圆柱半径 μm
CYL_HEIGHT = 2000     # 圆柱高度 μm
R_MIN = 15            # 颗粒最小半径
R_MAX = 45            # 颗粒最大半径

particles = []
N_TARGET = 3000   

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
fig = plt.figure(figsize=(10, 10))
ax1 = fig.add_subplot(441)
ax2 = fig.add_subplot(442)
ax3 = fig.add_subplot(443)
ax4 = fig.add_subplot(444)
ax5 = fig.add_subplot(445)
ax6 = fig.add_subplot(446)
ax7 = fig.add_subplot(447)
ax8 = fig.add_subplot(448)
ax9 = fig.add_subplot(449)
ax10 = fig.add_subplot(4,4,10)
ax11 = fig.add_subplot(4,4,11)
ax12 = fig.add_subplot(4,4,12)
ax13 = fig.add_subplot(4,4,13)
ax14 = fig.add_subplot(4,4,14)
ax15 = fig.add_subplot(4,4,15)
ax16 = fig.add_subplot(4,4,16)

sections1 = []   # 存截面数据
sections2 = []
sections3 = []
sections4 = []
sections5 = []
sections6 = []
sections7 = []
sections8 = []

z1 = np.random.uniform(0, 0.125*CYL_HEIGHT)
z2 = np.random.uniform(0.125*CYL_HEIGHT, 0.25*CYL_HEIGHT)
z3 = np.random.uniform(0.25*CYL_HEIGHT, 0.375*CYL_HEIGHT)
z4 = np.random.uniform(0.375*CYL_HEIGHT, 0.5*CYL_HEIGHT)
z5 = np.random.uniform(0.5*CYL_HEIGHT, 0.625*CYL_HEIGHT)
z6 = np.random.uniform(0.625*CYL_HEIGHT, 0.75*CYL_HEIGHT)
z7 = np.random.uniform(0.75*CYL_HEIGHT, 0.875*CYL_HEIGHT)
z8 = np.random.uniform(0.875*CYL_HEIGHT, CYL_HEIGHT)

# 计算截面
for p in particles:
    zc = p["center"][2]
    R = p["R_eff"]

    dz1 = abs(zc - z1)
    dz2 = abs(zc - z2)
    dz3 = abs(zc - z3)
    dz4 = abs(zc - z4)
    dz5 = abs(zc - z5)
    dz6 = abs(zc - z6)
    dz7 = abs(zc - z7)
    dz8 = abs(zc - z8)

    if dz1 < R:
        r_sec1 = np.sqrt(R**2 - dz1**2)

        sections1.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec1,
        })

    if dz2 < R:
        r_sec2 = np.sqrt(R**2 - dz2**2)

        sections2.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec2,
        })

    if dz3 < R:
        r_sec3 = np.sqrt(R**2 - dz3**2)

        sections3.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec3,
        })

    if dz4 < R:
        r_sec4 = np.sqrt(R**2 - dz4**2)

        sections4.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec4,
        })

    if dz5 < R:
        r_sec5 = np.sqrt(R**2 - dz5**2)

        sections5.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec5,
        })

    if dz6 < R:
        r_sec6 = np.sqrt(R**2 - dz6**2)

        sections6.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec6,
        })

    if dz7 < R:
        r_sec7 = np.sqrt(R**2 - dz7**2)

        sections7.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec7,
        })

    if dz8 < R:
        r_sec8 = np.sqrt(R**2 - dz8**2)

        sections8.append({
            "center_2d": p["center"][:2],  # (x, y)
            "r_sec": r_sec8,
        })

# 获取截面中心坐标
points1 = np.array([s["center_2d"] for s in sections1])
points2 = np.array([s["center_2d"] for s in sections2])
points3 = np.array([s["center_2d"] for s in sections3])
points4 = np.array([s["center_2d"] for s in sections4])
points5 = np.array([s["center_2d"] for s in sections5])
points6 = np.array([s["center_2d"] for s in sections6])
points7 = np.array([s["center_2d"] for s in sections7])
points8 = np.array([s["center_2d"] for s in sections8])

# 画圆柱截面边界
theta_2d = np.linspace(0, 2*np.pi, 200)
ax2.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

ax4.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

ax6.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

ax8.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

ax10.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

ax12.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

ax14.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

ax16.plot(
    CYL_RADIUS*np.cos(theta_2d),
    CYL_RADIUS*np.sin(theta_2d),
    'k-', linewidth=2
)

# 画颗粒截面（等效圆）
for i, s in enumerate(sections1):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax2.add_patch(circle)

for i, s in enumerate(sections2):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax4.add_patch(circle)

for i, s in enumerate(sections3):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax6.add_patch(circle)

for i, s in enumerate(sections4):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax8.add_patch(circle)

for i, s in enumerate(sections5):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax10.add_patch(circle)

for i, s in enumerate(sections6):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax12.add_patch(circle)

for i, s in enumerate(sections7):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax14.add_patch(circle)

for i, s in enumerate(sections8):
    color_2d = cmap(i % cmap.N)   # 同一颗粒一个颜色
    
    circle = plt.Circle(
        s["center_2d"],
        s["r_sec"],
        color=color_2d,
        alpha=0.7
    )
    ax16.add_patch(circle)

#计算最邻近距离
D1 = distance_matrix(points1, points1)
np.fill_diagonal(D1, np.inf)
nearest_dist1 = D1.min(axis=1)

#计算Clark-Evans指数
N1 = len(points1)
A = np.pi * CYL_RADIUS**2
lambda_density1 = N1 / A

d_obs1 = nearest_dist1.mean()
d_csr1 = 1 / (2 * np.sqrt(lambda_density1))

R1 = d_obs1 / d_csr1
print(f"Clark-Evans指数1: {R1:.2f}")

# 画最邻近距离分布
ax1.hist(
    nearest_dist1,
    bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'green', 
    edgecolor = 'gray', 
    linewidth = 0.5
)
ax1.set_xlabel("Nearest Neighbor Distance")
ax1.set_ylabel("Probability Density")
ax1.set_title("Nearest Neighbor Distance Distribution")
ax1.grid(alpha=0.3)

# 画截面图
ax2.set_aspect('equal')
ax2.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax2.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax2.set_xlabel("X (μm)")
ax2.set_ylabel("Y (μm)")
ax2.set_title(f"Horizontal section at z = {z1:.1f} μm")

# 计算最邻近距离
D2 = distance_matrix(points2, points2)
np.fill_diagonal(D2, np.inf)
nearest_dist2 = D2.min(axis=1)

# 计算Clark-Evans指数
N2 = len(points2)
lambda_density2 = N2 / A

d_obs2 = nearest_dist2.mean()
d_csr2 = 1 / (2 * np.sqrt(lambda_density2))

R2 = d_obs2 / d_csr2
print(f"Clark-Evans指数2: {R2:.2f}")

# 画最邻近距离分布
ax3.hist(
    nearest_dist2, 
    bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'green', 
    edgecolor = 'gray', 
    linewidth = 0.5
)
ax3.set_xlabel("Nearest Neighbor Distance")
ax3.set_ylabel("Probability Density")
ax3.set_title("Nearest Neighbor Distance Distribution")
ax3.grid(alpha=0.3)

# 画截面图
ax4.set_aspect('equal')
ax4.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax4.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax4.set_xlabel("X (μm)")
ax4.set_ylabel("Y (μm)")
ax4.set_title(f"Horizontal section at z = {z2:.1f} μm")

# 计算最邻近距离
D3 = distance_matrix(points3, points3)
np.fill_diagonal(D3, np.inf)
nearest_dist3 = D3.min(axis=1)

# 计算Clark-Evans指数
N3 = len(points3)
lambda_density3 = N3 / A

d_obs3 = nearest_dist3.mean()
d_csr3 = 1 / (2 * np.sqrt(lambda_density3))

R3 = d_obs3 / d_csr3
print(f"Clark-Evans指数3: {R3:.2f}")

# 画最邻近距离分布
ax5.hist(
    nearest_dist3,
    bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'green', 
    edgecolor = 'gray', 
    linewidth = 0.5
)
ax5.set_xlabel("Nearest Neighbor Distance")
ax5.set_ylabel("Probability Density")
ax5.set_title("Nearest Neighbor Distance Distribution")
ax5.grid(alpha=0.3)

# 画截面图
ax6.set_aspect('equal')
ax6.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax6.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax6.set_xlabel("X (μm)")
ax6.set_ylabel("Y (μm)")
ax6.set_title(f"Horizontal section at z = {z3:.1f} μm")

# 计算最邻近距离
D4 = distance_matrix(points4, points4)
np.fill_diagonal(D4, np.inf)
nearest_dist4 = D4.min(axis=1)

# 计算Clark-Evans指数
N4 = len(points4)
lambda_density4 = N4 / A

d_obs4 = nearest_dist4.mean()
d_csr4 = 1 / (2 * np.sqrt(lambda_density4))

R4 = d_obs4 / d_csr4
print(f"Clark-Evans指数4: {R4:.2f}")

# 画最邻近距离分布
ax7.hist(
    nearest_dist4, 
    bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'green', 
    edgecolor = 'gray', 
    linewidth = 0.5
)
ax7.set_xlabel("Nearest Neighbor Distance")
ax7.set_ylabel("Probability Density")
ax7.set_title("Nearest Neighbor Distance Distribution")
ax7.grid(alpha=0.3)

# 画截面图
ax8.set_aspect('equal')
ax8.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax8.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax8.set_xlabel("X (μm)")
ax8.set_ylabel("Y (μm)")
ax8.set_title(f"Horizontal section at z = {z4:.1f} μm")

# 计算最邻近距离
D5 = distance_matrix(points5, points5)
np.fill_diagonal(D5, np.inf)
nearest_dist5 = D5.min(axis=1)

# 计算Clark-Evans指数
N5 = len(points5)
lambda_density5 = N5 / A

d_obs5 = nearest_dist5.mean()
d_csr5 = 1 / (2 * np.sqrt(lambda_density5))

R5 = d_obs5 / d_csr5
print(f"Clark-Evans指数5: {R5:.2f}")

# 画最邻近距离分布
ax9.hist(
    nearest_dist5, 
    bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'green', 
    edgecolor = 'gray', 
    linewidth = 0.5
)
ax9.set_xlabel("Nearest Neighbor Distance")
ax9.set_ylabel("Probability Density")
ax9.set_title("Nearest Neighbor Distance Distribution")
ax9.grid(alpha=0.3)

# 画截面图
ax10.set_aspect('equal')
ax10.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax10.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax10.set_xlabel("X (μm)")
ax10.set_ylabel("Y (μm)")
ax10.set_title(f"Horizontal section at z = {z5:.1f} μm")

# 计算最邻近距离
D6 = distance_matrix(points6, points6)
np.fill_diagonal(D6, np.inf)
nearest_dist6 = D6.min(axis=1)

# 计算Clark-Evans指数
N6 = len(points6)
lambda_density6 = N6 / A

d_obs6 = nearest_dist6.mean()
d_csr6 = 1 / (2 * np.sqrt(lambda_density6))

R6 = d_obs6 / d_csr6
print(f"Clark-Evans指数6: {R6:.2f}")

# 画最邻近距离分布
ax11.hist(
    nearest_dist6, 
    bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'green', 
    edgecolor = 'gray', 
    linewidth = 0.5
)
ax11.set_xlabel("Nearest Neighbor Distance")
ax11.set_ylabel("Probability Density")
ax11.set_title("Nearest Neighbor Distance Distribution")
ax11.grid(alpha=0.3)

# 画截面图
ax12.set_aspect('equal')
ax12.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax12.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax12.set_xlabel("X (μm)")
ax12.set_ylabel("Y (μm)")
ax12.set_title(f"Horizontal section at z = {z6:.1f} μm")

# 计算最邻近距离
D7 = distance_matrix(points7, points7)
np.fill_diagonal(D7, np.inf)
nearest_dist7 = D7.min(axis=1)

# 计算Clark-Evans指数
N7 = len(points7)
lambda_density7 = N7 / A

d_obs7 = nearest_dist7.mean()
d_csr7 = 1 / (2 * np.sqrt(lambda_density7))

R7 = d_obs7 / d_csr7
print(f"Clark-Evans指数7: {R7:.2f}")

# 画最邻近距离分布
ax13.hist(
    nearest_dist7, 
    bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'green', 
    edgecolor = 'gray', 
    linewidth = 0.5
)
ax13.set_xlabel("Nearest Neighbor Distance")
ax13.set_ylabel("Probability Density")
ax13.set_title("Nearest Neighbor Distance Distribution")
ax13.grid(alpha=0.3)

# 画截面图
ax14.set_aspect('equal')
ax14.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax14.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax14.set_xlabel("X (μm)")
ax14.set_ylabel("Y (μm)")
ax14.set_title(f"Horizontal section at z = {z7:.1f} μm")

# 计算最邻近距离
D8 = distance_matrix(points8, points8)
np.fill_diagonal(D8, np.inf)
nearest_dist8 = D8.min(axis=1)

# 计算Clark-Evans指数
N8 = len(points8)
lambda_density8 = N8 / A

d_obs8 = nearest_dist8.mean()
d_csr8 = 1 / (2 * np.sqrt(lambda_density8))

R8 = d_obs8 / d_csr8
print(f"Clark-Evans指数8: {R8:.2f}")

# 画最邻近距离分布
ax15.hist(
    nearest_dist8, 
    bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'green', 
    edgecolor = 'gray', 
    linewidth = 0.5
)
ax15.set_xlabel("Nearest Neighbor Distance")
ax15.set_ylabel("Probability Density")
ax15.set_title("Nearest Neighbor Distance Distribution")
ax15.grid(alpha=0.3)

# 画截面图
ax16.set_aspect('equal')
ax16.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax16.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax16.set_xlabel("X (μm)")
ax16.set_ylabel("Y (μm)")
ax16.set_title(f"Horizontal section at z = {z8:.1f} μm")

plt.legend() 
plt.tight_layout()
plt.show()