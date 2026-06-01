'''
八段高度截面 + 等效球截面面积统计与拟合
十六个图
(八个截面图 + 八个带拟合曲线的直方统计图)
'''

import numpy as np         
import matplotlib.pyplot as plt  
import matplotlib.cm as cm
from scipy.stats import lognorm
from scipy.stats import weibull_min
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

# 生成随机颗粒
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

# 由低到高分八段取截面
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

# 计算截面等效直径
d_sec1 = np.array([2 * s["r_sec"] for s in sections1])
d_sec2 = np.array([2 * s["r_sec"] for s in sections2])
d_sec3 = np.array([2 * s["r_sec"] for s in sections3])
d_sec4 = np.array([2 * s["r_sec"] for s in sections4])
d_sec5 = np.array([2 * s["r_sec"] for s in sections5])
d_sec6 = np.array([2 * s["r_sec"] for s in sections6])
d_sec7 = np.array([2 * s["r_sec"] for s in sections7])
d_sec8 = np.array([2 * s["r_sec"] for s in sections8])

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

# 做对数正态分布拟合
shape1, loc1, scale1 = lognorm.fit(d_sec1, floc=0)
x1 = np.linspace(d_sec1.min(), d_sec1.max(), 300)
pdf1 = lognorm.pdf(x1, shape1, loc1, scale1)

# 做Weibull_min分布拟合
shape1w, loc1w, scale1w = weibull_min.fit(d_sec1, floc=0)
pdf1w = weibull_min.pdf(x1, shape1w, loc1w, scale1w)

# 画截面直径分布图
ax1.hist(
    d_sec1, bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'skyblue', 
    edgecolor = 'gray', 
    linewidth = 0.5, 
)
ax1.set_xlabel("Equivalent Section Diameter")
ax1.set_ylabel("Probability Density")
ax1.set_title("Distribution of Section Equivalent Diameters")
ax1.grid(alpha=0.3)

# 画拟合曲线
ax1.plot(x1, pdf1, 'r-', lw = 2, label = 'lognorm')
ax1.plot(x1, pdf1w, 'y-', lw = 2, label = 'weibull_min')

# 画截面图
ax2.set_aspect('equal')
ax2.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax2.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax2.set_xlabel("X (μm)")
ax2.set_ylabel("Y (μm)")
ax2.set_title(f"Horizontal section at z = {z1:.1f} μm")

# 做对数正态分布拟合
shape2, loc2, scale2 = lognorm.fit(d_sec2, floc=0)
x2 = np.linspace(d_sec2.min(), d_sec2.max(), 300)
pdf2 = lognorm.pdf(x2, shape2, loc2, scale2)

# 做Weibull_min分布拟合
shape2w, loc2w, scale2w = weibull_min.fit(d_sec2, floc=0)
pdf2w = weibull_min.pdf(x2, shape2w, loc2w, scale2w)

# 画截面直径分布图
ax3.hist(
    d_sec2, bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'skyblue', 
    edgecolor = 'gray', 
    linewidth = 0.5, 
)
ax3.set_xlabel("Equivalent Section Diameter")
ax3.set_ylabel("Probability Density")
ax3.set_title("Distribution of Section Equivalent Diameters")
ax3.grid(alpha=0.3)

# 画拟合曲线
ax3.plot(x2, pdf2, 'r-', lw = 2, label = 'lognorm')
ax3.plot(x2, pdf2w, 'y-', lw = 2, label = 'weibull_min')

# 画截面图
ax4.set_aspect('equal')
ax4.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax4.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax4.set_xlabel("X (μm)")
ax4.set_ylabel("Y (μm)")
ax4.set_title(f"Horizontal section at z = {z2:.1f} μm")

# 做对数正态分布拟合
shape3, loc3, scale3 = lognorm.fit(d_sec3, floc=0)
x3 = np.linspace(d_sec3.min(), d_sec3.max(), 300)
pdf3 = lognorm.pdf(x3, shape3, loc3, scale3)

# 做Weibull_min分布拟合
shape3w, loc3w, scale3w = weibull_min.fit(d_sec3, floc=0)
pdf3w = weibull_min.pdf(x3, shape3w, loc3w, scale3w)

# 画截面直径分布图
ax5.hist(
    d_sec3, bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'skyblue', 
    edgecolor = 'gray', 
    linewidth = 0.5, 
)
ax5.set_xlabel("Equivalent Section Diameter")
ax5.set_ylabel("Probability Density")
ax5.set_title("Distribution of Section Equivalent Diameters")
ax5.grid(alpha=0.3)

# 画拟合曲线
ax5.plot(x3, pdf3, 'r-', lw = 2, label = 'lognorm')
ax5.plot(x3, pdf3w, 'y-', lw = 2, label = 'weibull_min')

# 画截面图
ax6.set_aspect('equal')
ax6.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax6.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax6.set_xlabel("X (μm)")
ax6.set_ylabel("Y (μm)")
ax6.set_title(f"Horizontal section at z = {z3:.1f} μm")

# 做对数正态分布拟合
shape4, loc4, scale4 = lognorm.fit(d_sec4, floc=0)
x4 = np.linspace(d_sec4.min(), d_sec4.max(), 300)
pdf4 = lognorm.pdf(x4, shape4, loc4, scale4)

# 做Weibull_min分布拟合
shape4w, loc4w, scale4w = weibull_min.fit(d_sec4, floc=0)
pdf4w = weibull_min.pdf(x4, shape4w, loc4w, scale4w)

# 画截面直径分布图
ax7.hist(
    d_sec4, bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'skyblue', 
    edgecolor = 'gray', 
    linewidth = 0.5, 
)
ax7.set_xlabel("Equivalent Section Diameter")
ax7.set_ylabel("Probability Density")
ax7.set_title("Distribution of Section Equivalent Diameters")
ax7.grid(alpha=0.3)

# 画拟合曲线
ax7.plot(x4, pdf4, 'r-', lw = 2, label = 'lognorm')
ax7.plot(x4, pdf4w, 'y-', lw = 2, label = 'weibull_min')

# 画截面图
ax8.set_aspect('equal')
ax8.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax8.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax8.set_xlabel("X (μm)")
ax8.set_ylabel("Y (μm)")
ax8.set_title(f"Horizontal section at z = {z4:.1f} μm")

# 做对数正态分布拟合
shape5, loc5, scale5 = lognorm.fit(d_sec5, floc=0)
x5 = np.linspace(d_sec5.min(), d_sec5.max(), 300)
pdf5 = lognorm.pdf(x5, shape5, loc5, scale5)

# 做Weibull_min分布拟合
shape5w, loc5w, scale5w = weibull_min.fit(d_sec5, floc=0)
pdf5w = weibull_min.pdf(x5, shape5w, loc5w, scale5w)

# 画截面直径分布图
ax9.hist(
    d_sec5, bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'skyblue', 
    edgecolor = 'gray', 
    linewidth = 0.5, 
)
ax9.set_xlabel("Equivalent Section Diameter")
ax9.set_ylabel("Probability Density")
ax9.set_title("Distribution of Section Equivalent Diameters")
ax9.grid(alpha=0.3)

# 画拟合曲线
ax9.plot(x5, pdf5, 'r-', lw = 2, label = 'lognorm')
ax9.plot(x5, pdf5w, 'y-', lw = 2, label = 'weibull_min')

# 画截面图
ax10.set_aspect('equal')
ax10.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax10.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax10.set_xlabel("X (μm)")
ax10.set_ylabel("Y (μm)")
ax10.set_title(f"Horizontal section at z = {z5:.1f} μm")

# 做对数正态分布拟合
shape6, loc6, scale6 = lognorm.fit(d_sec6, floc=0)
x6 = np.linspace(d_sec6.min(), d_sec6.max(), 300)
pdf6 = lognorm.pdf(x6, shape6, loc6, scale6)

# 做Weibull_min分布拟合
shape6w, loc6w, scale6w = weibull_min.fit(d_sec6, floc=0)
pdf6w = weibull_min.pdf(x6, shape6w, loc6w, scale6w)

# 画截面直径分布图
ax11.hist(
    d_sec6, bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'skyblue', 
    edgecolor = 'gray', 
    linewidth = 0.5, 
)
ax11.set_xlabel("Equivalent Section Diameter")
ax11.set_ylabel("Probability Density")
ax11.set_title("Distribution of Section Equivalent Diameters")
ax11.grid(alpha=0.3)

# 画拟合曲线
ax11.plot(x6, pdf6, 'r-', lw = 2, label = 'lognorm')
ax11.plot(x6, pdf6w, 'y-', lw = 2, label = 'weibull_min')

# 画截面图
ax12.set_aspect('equal')
ax12.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax12.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax12.set_xlabel("X (μm)")
ax12.set_ylabel("Y (μm)")
ax12.set_title(f"Horizontal section at z = {z6:.1f} μm")

# 做对数正态分布拟合
shape7, loc7, scale7 = lognorm.fit(d_sec7, floc=0)
x7 = np.linspace(d_sec7.min(), d_sec7.max(), 300)
pdf7 = lognorm.pdf(x7, shape7, loc7, scale7)

# 做Weibull_min分布拟合
shape7w, loc7w, scale7w = weibull_min.fit(d_sec7, floc=0)
pdf7w = weibull_min.pdf(x7, shape7w, loc7w, scale7w)

# 画截面直径分布图
ax13.hist(
    d_sec7, bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'skyblue', 
    edgecolor = 'gray', 
    linewidth = 0.5, 
)
ax13.set_xlabel("Equivalent Section Diameter")
ax13.set_ylabel("Probability Density")
ax13.set_title("Distribution of Section Equivalent Diameters")
ax13.grid(alpha=0.3)

# 画拟合曲线
ax13.plot(x7, pdf7, 'r-', lw = 2, label = 'lognorm')
ax13.plot(x7, pdf7w, 'y-', lw = 2, label = 'weibull_min')

# 画截面图
ax14.set_aspect('equal')
ax14.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax14.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax14.set_xlabel("X (μm)")
ax14.set_ylabel("Y (μm)")
ax14.set_title(f"Horizontal section at z = {z7:.1f} μm")

# 做对数正态分布拟合
shape8, loc8, scale8 = lognorm.fit(d_sec8, floc=0)
x8 = np.linspace(d_sec8.min(), d_sec8.max(), 300)
pdf8 = lognorm.pdf(x8, shape8, loc8, scale8)

# 做Weibull_min分布拟合
shape8w, loc8w, scale8w = weibull_min.fit(d_sec8, floc=0)
pdf8w = weibull_min.pdf(x8, shape8w, loc8w, scale8w)

# 画截面直径分布图
ax15.hist(
    d_sec8, bins = 30, 
    density = True, 
    alpha = 0.7, 
    color = 'skyblue', 
    edgecolor = 'gray', 
    linewidth = 0.5, 
)
ax15.set_xlabel("Equivalent Section Diameter")
ax15.set_ylabel("Probability Density")
ax15.set_title("Distribution of Section Equivalent Diameters")
ax15.grid(alpha=0.3)

# 画拟合曲线
ax15.plot(x8, pdf8, 'r-', lw = 2, label = 'lognorm')
ax15.plot(x8, pdf8w, 'y-', lw = 2, label = 'weibull_min')

# 画截面图
ax16.set_aspect('equal')
ax16.set_xlim(-CYL_RADIUS, CYL_RADIUS)
ax16.set_ylim(-CYL_RADIUS, CYL_RADIUS)
ax16.set_xlabel("X (μm)")
ax16.set_ylabel("Y (μm)")
ax16.set_title(f"Horizontal section at z = {z8:.1f} μm")

ax1.legend(fontsize=6) 
ax3.legend(fontsize=6)
ax5.legend(fontsize=6)
ax7.legend(fontsize=6)
ax9.legend(fontsize=6)
ax11.legend(fontsize=6)
ax13.legend(fontsize=6)
ax15.legend(fontsize=6)
plt.tight_layout()
plt.show()