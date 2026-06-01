'''函数库'''

import numpy as np          # 数学 & 随机

CYL_RADIUS = 500      # 圆柱半径 μm
CYL_HEIGHT = 2000     # 圆柱高度 μm
R_MIN = 15            # 颗粒最小半径
R_MAX = 45            # 颗粒最大半径

# 生成一个等效球
def generate_particle():
    r = np.random.uniform(R_MIN, R_MAX)
    x = np.random.uniform(-CYL_RADIUS, CYL_RADIUS)
    y = np.random.uniform(-CYL_RADIUS, CYL_RADIUS)
    z = np.random.uniform(0, CYL_HEIGHT)
    return {"center": np.array([x, y, z]), "radius": r}

# 生成一个聚簇颗粒
def generate_clump_particle(center, R_eff, n_sub=5):
    sub_centers = [center]
    sub_radii = [0.5*R_eff]

    for _ in range(n_sub):
        # 子球半径
        r = np.random.uniform(0.4*R_eff, 0.6*R_eff)

        # 随机偏移
        direction = np.random.normal(0, 1, 3)
        direction /= np.linalg.norm(direction)
        offset = direction * np.random.uniform(0.4*R_eff, 0.6*R_eff)

        sub_centers.append(center + offset)
        sub_radii.append(r)

    return {
        "center": center,
        "sub_centers": sub_centers,
        "sub_radii": sub_radii,
        "R_eff": R_eff
    }

# 判断一个颗粒是否在圆柱内
def inside_cylinder(p):
    x, y, z = p["center"]
    r = p["R_eff"]
    return ((x**2 + y**2)**0.5 + r <= CYL_RADIUS) and (r <= z <= CYL_HEIGHT - r)

# 判断两个颗粒是否重合
def overlap_clump(p1, p2):
    for c1, r1 in zip(p1["sub_centers"], p1["sub_radii"]):
        for c2, r2 in zip(p2["sub_centers"], p2["sub_radii"]):
            if np.linalg.norm(c1 - c2) < (r1 + r2):
                return True
    return False

# 判断一个颗粒是否与其他颗粒重合
def overlap_any(p, particles):
    for q in particles:
        if overlap_clump(p, q):
            return True
    return False

# 画圆柱
def draw_cylinder(ax, R, H, n_theta=50, n_z=50):
    theta = np.linspace(0, 2*np.pi, n_theta)
    z = np.linspace(0, H, n_z)
    theta, z = np.meshgrid(theta, z)

    x = R * np.cos(theta)
    y = R * np.sin(theta)

    ax.plot_surface(
        x, y, z,
        alpha=0.25,       # 半透明
        color='gray',
        edgecolor='none'
    )

# 生成球面扰动
def irregular_sphere(center, R, eps=0.2):
    theta, phi = np.mgrid[0:2*np.pi:10j, 0:np.pi:10j]

    noise = np.random.normal(0, 1, size=theta.shape)
    r = R * (1 + eps * noise)

    x = center[0] + r * np.sin(phi) * np.cos(theta)
    y = center[1] + r * np.sin(phi) * np.sin(theta)
    z = center[2] + r * np.cos(phi)

    return x, y, z