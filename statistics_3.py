'''
计算八段截面的统计特性 + 可视化横向对比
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
N_TARGET = 7500   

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

# 不同高度截面数据对比
stats = []

r_sec1 = [s["r_sec"] for s in sections1]
r_sec2 = [s["r_sec"] for s in sections2]
r_sec3 = [s["r_sec"] for s in sections3]
r_sec4 = [s["r_sec"] for s in sections4]
r_sec5 = [s["r_sec"] for s in sections5]
r_sec6 = [s["r_sec"] for s in sections6]
r_sec7 = [s["r_sec"] for s in sections7]
r_sec8 = [s["r_sec"] for s in sections8]

stats.append({
    "z": z1,
    "mean": np.mean(r_sec1),
    "count": len(sections1),
    "R": R1,
    "density": lambda_density1
})

stats.append({
    "z": z2,
    "mean": np.mean(r_sec2),
    "count": len(sections2),
    "R": R2,
    "density": lambda_density2
})

stats.append({
    "z": z3,
    "mean": np.mean(r_sec3),
    "count": len(sections3),
    "R": R3,
    "density": lambda_density3
})

stats.append({
    "z": z4,
    "mean": np.mean(r_sec4),
    "count": len(sections4),
    "R": R4,
    "density": lambda_density4
})

stats.append({
    "z": z5,
    "mean": np.mean(r_sec5),
    "count": len(sections5),
    "R": R5,
    "density": lambda_density5
})

stats.append({
    "z": z6,
    "mean": np.mean(r_sec6),
    "count": len(sections6),
    "R": R6,
    "density": lambda_density6
})

stats.append({
    "z": z7,
    "mean": np.mean(r_sec7),
    "count": len(sections7),
    "R": R7,
    "density": lambda_density7
})

stats.append({
    "z": z8,
    "mean": np.mean(r_sec8),
    "count": len(sections8),
    "R": R8,
    "density": lambda_density8
})

# 绘制统计图
fig = plt.figure(figsize=(12, 10))
ax1 = fig.add_subplot(311)
ax2 = fig.add_subplot(312)
ax3 = fig.add_subplot(313)
ax1.plot([s["z"] for s in stats], [s["mean"] for s in stats], 'o-', label="mean", color="red")
ax2.plot([s["z"] for s in stats], [s["density"] for s in stats], 'o-', label="density", color="green")
ax3.plot([s["z"] for s in stats], [s["R"] for s in stats], 'o-', label="Clark-Evans", color="black")
ax1.set_xlabel("Height")
ax1.set_ylabel("Mean")
ax2.set_xlabel("Height")
ax2.set_ylabel("Density")
ax3.set_xlabel("Height")
ax3.set_ylabel("Clark-Evans")
ax1.grid(True)
ax2.grid(True)
ax3.grid(True)
ax1.legend()
ax2.legend()
ax3.legend()
plt.tight_layout()
plt.show()