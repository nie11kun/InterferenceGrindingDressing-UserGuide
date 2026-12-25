# -*- coding: utf-8 -*-
"""
Rebuild and add 7 high-DPI parameter schematic diagrams strictly aligned with
InterferenceGrindingDressing v3.24.2 source code and live canvas orientation:
  - Arch peak points UP (+Y) for standard thread/wheel profiles
  - "右侧" (Right) corresponds to X < 0; "左侧" (Left) corresponds to X >= 0
  - Clean layout, zero overlapping text, consistent Microsoft YaHei typography.
"""
import math
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, FancyArrowPatch

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from build_images import (
    C_DARK, C_SLATE, C_MUTED, C_LIGHT, C_PANEL, C_BORDER,
    C_BLUE, C_NAVY, C_RED, C_GREEN, C_ORANGE, C_PURPLE, C_GOLD,
    C_FIX_TEAL, C_ARC_BLUE, save_fig, dim_arrow
)

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def style_ax(ax, title="", xlabel="", ylabel=""):
    ax.set_facecolor("#fbfcfe")
    for sp in ax.spines.values():
        sp.set_color("#dbe3ec")
        sp.set_linewidth(1.0)
    ax.tick_params(colors=C_SLATE, labelsize=8.0)
    ax.grid(True, ls="--", alpha=0.35, color="#cbd5e1")
    if title:
        ax.set_title(title, fontsize=9.8, fontweight="bold", color=C_DARK, pad=9)
    if xlabel:
        ax.set_xlabel(xlabel, fontsize=8.5, color=C_SLATE)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=8.5, color=C_SLATE)


# ---------------------------------------------------------------------------
# 1. param_distance_vs_diameter_mode.png (3-panel: Internal / External / Whirlwind)
# ---------------------------------------------------------------------------
def build_distance_vs_diameter():
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.4), facecolor="white")

    # (a) Internal thread
    ax = axes[0]
    style_ax(ax, "① 内螺纹（e ≤ $d_2$/2）")
    ax.set_aspect("equal")
    R_work = 8.6
    ax.add_patch(Circle((0, 0), R_work, fill=False, ec=C_DARK, lw=2.0, label="工件中径 $d_2$/2"))
    # New wheel (larger D, smaller e)
    r_new, e_new = 6.2, 2.4
    r_old, e_old = 4.6, 4.0
    ax.add_patch(Circle((e_new, 0), r_new, fc="#dbeafe", ec=C_BLUE, lw=1.8, alpha=0.62, label="新砂轮 (D大 → e小)"))
    ax.add_patch(Circle((e_old, 0), r_old, fc="#fee2e2", ec=C_RED, lw=1.8, ls="--", alpha=0.58, label="旧砂轮 (D小 → e大)"))
    ax.plot(0, 0, "k+", ms=9, mew=1.8)
    ax.plot(e_new, 0, "o", color=C_BLUE, ms=5.5)
    ax.plot(e_old, 0, "o", color=C_RED, ms=5.5)
    dim_arrow(ax, (0, -1.8), (e_new, -1.8), "e_min", color=C_BLUE, text_offset=(0, -1.1), fontsize=8.0)
    dim_arrow(ax, (0, -4.4), (e_old, -4.4), "e_max", color=C_RED, text_offset=(0, -1.15), fontsize=8.0)
    ax.text(0.5, 0.03, "e = $d_2$/2 + ymax − D/2\n偏移越大，越易撞孔壁（需校核最大偏移）",
            transform=ax.transAxes, ha="center", va="bottom", fontsize=7.6, color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.3", fc="#eff6ff", ec=C_BLUE, lw=0.8, alpha=0.95))
    ax.set_xlim(-10.2, 10.2)
    ax.set_ylim(-10.8, 10.5)
    ax.legend(loc="upper left", fontsize=7.2, framealpha=0.92)

    # (b) External thread - normal wheel
    ax = axes[1]
    style_ax(ax, "② 外螺纹 · 普通砂轮（e ≥ $d_2$/2）")
    ax.set_aspect("equal")
    R_w = 2.6
    r_w_new, r_w_old = 5.4, 3.8
    xc_w = -5.6
    ax.add_patch(Circle((xc_w, 0), R_w, fc="#e2e8f0", ec=C_DARK, lw=2.0, label="工件外螺纹"))
    ax.add_patch(Circle((xc_w + R_w + r_w_new, 0), r_w_new, fc="#dbeafe", ec=C_BLUE, lw=1.8, alpha=0.58, label="新砂轮 (D大 → e大)"))
    ax.add_patch(Circle((xc_w + R_w + r_w_old, 0), r_w_old, fc="#fee2e2", ec=C_RED, lw=1.8, ls="--", alpha=0.60, label="旧砂轮 (D小 → e小)"))
    ax.plot(xc_w, 0, "k+", ms=8, mew=1.6)
    ax.plot(xc_w + R_w + r_w_old, 0, "o", color=C_RED, ms=5)
    ax.plot(xc_w + R_w + r_w_new, 0, "o", color=C_BLUE, ms=5)
    dim_arrow(ax, (xc_w, -3.5), (xc_w + R_w + r_w_old, -3.5), "e_min", color=C_RED, text_offset=(0, -1.0), fontsize=8.0)
    dim_arrow(ax, (xc_w, -6.1), (xc_w + R_w + r_w_new, -6.1), "e_max", color=C_BLUE, text_offset=(0, -1.0), fontsize=8.0)
    ax.text(0.5, 0.03, "e = $d_2$/2 − ymax + D/2\n偏移越大，对应砂轮外径越大",
            transform=ax.transAxes, ha="center", va="bottom", fontsize=7.6, color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.3", fc="#eff6ff", ec=C_BLUE, lw=0.8, alpha=0.95))
    ax.set_xlim(-9.6, 9.0)
    ax.set_ylim(-10.0, 9.5)
    ax.legend(loc="upper left", fontsize=7.2, framealpha=0.92)

    # (c) External thread - internal whirlwind milling
    ax = axes[2]
    style_ax(ax, "③ 外螺纹 · 内旋风铣（刀盘套切）")
    ax.set_aspect("equal")
    R_work2 = 4.6
    R_cut_big, e_big = 8.4, 3.8
    R_cut_sml, e_sml = 6.6, 2.0
    ax.add_patch(Circle((e_big, 0), R_cut_big, fill=False, ec=C_BLUE, lw=2.1, label="大刀盘内径 (D大 → e大)"))
    ax.add_patch(Circle((e_sml, 0), R_cut_sml, fill=False, ec=C_RED, lw=1.9, ls="--", label="小刀盘内径 (D小 → e小)"))
    ax.add_patch(Circle((0, 0), R_work2, fc="#e2e8f0", ec=C_DARK, lw=2.0, label="工件外螺纹"))
    ax.plot(0, 0, "k+", ms=8, mew=1.6)
    ax.plot(e_sml, 0, "o", color=C_RED, ms=5)
    ax.plot(e_big, 0, "o", color=C_BLUE, ms=5)
    dim_arrow(ax, (0, -1.7), (e_sml, -1.7), "e_min", color=C_RED, text_offset=(0, -1.05), fontsize=7.9)
    dim_arrow(ax, (0, -4.4), (e_big, -4.4), "e_max", color=C_BLUE, text_offset=(0, -1.05), fontsize=7.9)
    ax.text(0.5, 0.03, "e = D/2 + ymax − $d_2$/2\n偏移越大，对应刀盘内径越大",
            transform=ax.transAxes, ha="center", va="bottom", fontsize=7.6, color=C_PURPLE,
            bbox=dict(boxstyle="round,pad=0.3", fc="#faf5ff", ec=C_PURPLE, lw=0.8, alpha=0.95))
    ax.set_xlim(-6.2, 13.0)
    ax.set_ylim(-10.5, 10.2)
    ax.legend(loc="upper left", fontsize=7.1, framealpha=0.92)

    plt.tight_layout(w_pad=1.6)
    save_fig(fig, "param_distance_vs_diameter_mode.png", dpi=170)


# ---------------------------------------------------------------------------
# 2. param_dresser_and_root_radius.png (Arch UP, Right = X < 0, Left = X >= 0)
# ---------------------------------------------------------------------------
def build_dresser_and_root_radius():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.4), facecolor="white")

    # Left subplot: arch UP wheel profile with dresser rollers offset OUTSIDE (above)
    style_ax(ax1, "【滚轮圆弧半径】刀心等距偏置（拱顶朝上 +Y）", "轮廓 X (mm)   [右侧 X < 0 | 左侧 X ≥ 0]", "轮廓 Y (mm)")
    x = np.linspace(-3.4, 3.4, 240)
    y = 2.6 * np.cos(0.42 * x)
    dx = np.gradient(x)
    dy = np.gradient(y)
    norm = np.hypot(dx, dy)
    # Outward normal pointing UP (+Y) for arch peak at Y_max
    nx = -dy / norm
    ny = dx / norm
    r_d = 0.62
    xo = x + nx * r_d
    yo = y + ny * r_d

    ax1.axvline(0, color=C_MUTED, ls=":", lw=1.1, alpha=0.8)
    ax1.plot(x, y, color=C_BLUE, lw=2.5, label="砂轮理论工作轮廓")
    ax1.plot(xo, yo, color=C_RED, lw=2.2, ls="--", label="滚轮中心轨迹（CNC 编程）")

    # Right roller at X < 0
    idx_r = 65
    ax1.add_patch(Circle((xo[idx_r], yo[idx_r]), r_d, fc="#fde68a", ec=C_ORANGE, lw=1.9, alpha=0.72, zorder=4))
    ax1.plot(xo[idx_r], yo[idx_r], "o", color=C_RED, ms=4.5, zorder=5)
    ax1.plot([xo[idx_r], x[idx_r]], [yo[idx_r], y[idx_r]], color=C_RED, lw=1.4, zorder=5)
    ax1.text(xo[idx_r] - 0.1, yo[idx_r] + 0.85, "右侧滚轮 R_R\n(对应 X < 0)",
             ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=C_RED,
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_RED, lw=0.8, alpha=0.92))

    # Left roller at X >= 0
    idx_l = 175
    ax1.add_patch(Circle((xo[idx_l], yo[idx_l]), r_d, fc="#bfdbfe", ec=C_NAVY, lw=1.9, alpha=0.65, zorder=4))
    ax1.plot(xo[idx_l], yo[idx_l], "o", color=C_NAVY, ms=4.5, zorder=5)
    ax1.plot([xo[idx_l], x[idx_l]], [yo[idx_l], y[idx_l]], color=C_NAVY, lw=1.4, zorder=5)
    ax1.text(xo[idx_l] + 0.1, yo[idx_l] + 0.85, "左侧滚轮 R_L\n(对应 X ≥ 0)",
             ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=C_NAVY,
             bbox=dict(boxstyle="round,pad=0.22", fc="white", ec=C_NAVY, lw=0.8, alpha=0.92))

    ax1.text(0.5, 0.04, "单滚轮：左右填同值  |  双滚轮：分别填写  |  设为 0：不做偏置补偿",
             transform=ax1.transAxes, ha="center", va="bottom", fontsize=7.6, color=C_DARK,
             bbox=dict(boxstyle="round,pad=0.25", fc="#f1f5f9", ec=C_BORDER, lw=0.8))
    ax1.set_xlim(-4.5, 4.5)
    ax1.set_ylim(0.0, 4.4)
    ax1.set_aspect("equal")
    ax1.legend(loc="lower center", bbox_to_anchor=(0.5, 0.14), fontsize=7.6, framealpha=0.95)

    # Right subplot: root arc radius clamping at bottom corner (arch flank meeting horizontal extend)
    style_ax(ax2, "【齿根倒圆半径】自动防过切钳制", "轮廓 X (mm) [局部放大：左侧底角 X ≥ 0]", "轮廓 Y (mm)")
    # Flank descending to y = 0 at x = 1.6, horizontal extend to x = 3.2
    ax2.plot([0.3, 1.6, 3.2], [2.1, 0.3, 0.3], color=C_MUTED, lw=1.9, ls=":", label="未倒圆尖角（滚轮无法修出）")
    # Compute true fillet tangent circle of radius R = 0.70 between flank and y = 0.3
    vx, vy = 1.6, 0.3
    # Flank direction pointing UP-LEFT from vertex:
    ux, uy = -1.3, 1.8
    ul = math.hypot(ux, uy)
    ux, uy = ux / ul, uy / ul
    # Angle between flank and +X horizontal line (1, 0)
    cos_a = ux
    alpha = math.acos(cos_a)  # obtuse interior angle
    R = 0.70
    t_dist = R / math.tan(alpha / 2.0)
    # Tangent points
    p_flank = (vx + ux * t_dist, vy + uy * t_dist)
    p_horiz = (vx + t_dist, vy)
    cx, cy = vx + t_dist, vy + R
    # Draw wheel segments outside fillet
    ax2.plot([0.3, p_flank[0]], [2.1, p_flank[1]], color=C_BLUE, lw=2.6, label="有效侧边 + 延长线")
    ax2.plot([p_horiz[0], 3.2], [0.3, 0.3], color=C_BLUE, lw=2.6)
    # Arc from flank tangent to horizontal tangent (-90 deg)
    ang1 = math.atan2(p_flank[1] - cy, p_flank[0] - cx)
    ang2 = -math.pi / 2.0
    if ang2 > ang1:
        ang1 += 2 * math.pi
    thetas = np.linspace(ang1, ang2, 80)
    ax2.plot(cx + R * np.cos(thetas), cy + R * np.sin(thetas), color=C_RED, lw=2.9, label="实际倒圆 R_root = max(输入, R_滚轮)")
    # Show roller sitting tangent in the fillet
    ax2.add_patch(Circle((cx, cy), R, fc="#fee2e2", ec=C_RED, lw=1.4, ls="--", alpha=0.55))
    ax2.plot(cx, cy, "o", color=C_RED, ms=4.5)
    ax2.annotate("若输入值 < 同侧滚轮半径，\n或开启“水平延长”且填 0，\n自动提升至滚轮半径以防干涉",
                 xy=(cx + R * 0.65, cy + R * 0.55), xytext=(2.15, 1.58),
                 fontsize=7.6, color=C_RED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.2),
                 bbox=dict(boxstyle="round,pad=0.3", fc="#fef2f2", ec=C_RED, lw=0.9))
    ax2.set_xlim(0.2, 3.55)
    ax2.set_ylim(-0.05, 2.4)
    ax2.set_aspect("equal")
    ax2.legend(loc="lower left", fontsize=7.3, framealpha=0.95)

    plt.tight_layout(w_pad=2.2)
    save_fig(fig, "param_dresser_and_root_radius.png", dpi=170)


# ---------------------------------------------------------------------------
# 3. param_tooth_and_horizontal_extend.png (Arch UP orientation)
# ---------------------------------------------------------------------------
def build_tooth_and_horizontal_extend():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.4, 4.5), facecolor="white")

    # Left subplot: arch UP flank correction & tooth height extend
    style_ax(ax1, "【齿高延长】与【侧边修正】机理（拱顶朝上）", "轮廓 X (mm) [示出左侧 X ≥ 0 半侧]", "轮廓 Y (mm)")
    x_base = np.linspace(0, 2.0, 120)
    y_base = 2.6 * np.cos(0.55 * x_base)
    ax1.plot(x_base, y_base, color=C_BLUE, lw=2.5, label="理论接触包络段")

    y_bot = y_base[-1] - 1.15
    # Mode 0: keep current (no trim, tangent)
    ax1.plot([2.0, 2.68], [y_base[-1], y_bot], color=C_MUTED, lw=2.0, ls="--", label="保持现状（不截断，贴近切线）")
    # Mode 1: balance
    x_t1 = 1.72
    y_t1 = 2.6 * np.cos(0.55 * x_t1)
    ax1.plot([x_t1, 2.18], [y_t1, y_bot], color=C_PURPLE, lw=2.2, label="均衡过切和残留（适度截断肩部）")
    # Mode 2: zero overcut
    x_t2 = 1.46
    y_t2 = 2.6 * np.cos(0.55 * x_t2)
    ax1.plot([x_t2, 1.82], [y_t2, y_bot], color=C_RED, lw=2.4, label="绝对禁止过切（最小截断消除过切）")

    ax1.scatter([2.0, x_t1, x_t2], [y_base[-1], y_t1, y_t2], color=[C_MUTED, C_PURPLE, C_RED], s=38, zorder=5)
    dim_arrow(ax1, (2.92, y_bot), (2.92, y_base[-1]), "齿高延长\n(投影高度)", color=C_DARK, text_offset=(0.62, 0.0), fontsize=7.6)
    ax1.axvline(x_t2, color=C_RED, ls=":", lw=1.0, alpha=0.6)
    ax1.axvline(2.0, color=C_MUTED, ls=":", lw=1.0, alpha=0.6)
    dim_arrow(ax1, (x_t2, 0.90), (2.0, 0.90), "肩部截断量 t", color=C_RED, text_offset=(-0.2, 0.30), fontsize=7.6)

    ax1.text(0.03, 0.96, "· 齿高延长 = 0：仍补齐干涉缩短量\n· 正值继续向下延长（单侧切线 ≤ 5.0 mm）\n· 侧边角最大 90° 垂直，绝不倒扣\n· 转子模式自动跳过侧边修正",
             transform=ax1.transAxes, ha="left", va="top", fontsize=7.2, color=C_NAVY,
             bbox=dict(boxstyle="round,pad=0.3", fc="#eff6ff", ec=C_BLUE, lw=0.8, alpha=0.95))
    ax1.set_xlim(-0.15, 4.15)
    ax1.set_ylim(-0.45, 3.15)
    ax1.legend(loc="lower right", bbox_to_anchor=(0.99, 0.01), fontsize=7.0, framealpha=0.95)

    # Right subplot: horizontal extend & extension angle
    style_ax(ax2, "【水平延长】、【砂轮宽度】与【延长线角度】", "轮廓 X (mm) [以 X = 0 对称]", "轮廓 Y (mm)")
    tx = np.linspace(-2.0, 2.0, 140)
    ty = 2.4 * np.cos(0.62 * tx)
    ax2.axvline(0, color=C_MUTED, ls=":", lw=1.0, alpha=0.7)
    ax2.plot(tx, ty, color=C_BLUE, lw=2.6, label="工作齿形区")
    ax2.plot([-3.8, -2.0], [ty[0], ty[0]], color=C_GREEN, lw=2.1, ls="--", label="延长线角度 = 0°（纯水平）")
    ax2.plot([2.0, 3.8], [ty[-1], ty[-1]], color=C_GREEN, lw=2.1, ls="--")
    ax2.plot([-3.8, -2.0], [ty[0] - 0.65, ty[0]], color=C_RED, lw=2.5, label="延长线角度 > 0°（向下倾斜避空）")
    ax2.plot([2.0, 3.8], [ty[-1], ty[-1] - 0.65], color=C_RED, lw=2.5)
    ax2.axvline(-3.8, color=C_NAVY, ls=":", lw=1.1, alpha=0.7)
    ax2.axvline(3.8, color=C_NAVY, ls=":", lw=1.1, alpha=0.7)
    dim_arrow(ax2, (-3.8, -0.32), (3.8, -0.32), "砂轮宽度（延伸至 ±宽度/2）", color=C_NAVY, text_offset=(0, 0.30), fontsize=7.9)
    ax2.annotate("有效范围 [0°, 90°)\n端点仍对齐 ±宽度/2", xy=(3.0, ty[-1] - 0.36), xytext=(1.55, 1.85),
                 fontsize=7.3, color=C_RED, fontweight="bold",
                 arrowprops=dict(arrowstyle="->", color=C_RED, lw=1.1),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#fef2f2", ec=C_RED, lw=0.8))
    ax2.set_xlim(-4.35, 4.35)
    ax2.set_ylim(-0.68, 3.05)
    ax2.legend(loc="upper left", bbox_to_anchor=(0.01, 0.99), fontsize=7.0, framealpha=0.95)

    plt.tight_layout(w_pad=2.2)
    save_fig(fig, "param_tooth_and_horizontal_extend.png", dpi=170)


# ---------------------------------------------------------------------------
# 4. param_step_diameter_intervals.png (Arch UP + updated recommended steps)
# ---------------------------------------------------------------------------
def build_step_diameter_intervals():
    fig, ax = plt.subplots(figsize=(9.6, 4.3), facecolor="white")
    style_ax(ax, "【砂轮直径间隔】与多直径分段修整轮廓簇", "轮廓 X (mm)  [右侧 X < 0  |  左侧 X ≥ 0]", "轮廓 Y (mm)")

    x = np.linspace(-3.9, 3.9, 200)
    styles = [
        (0.00, "#0f3d68", "$D_0$ = 33.5 mm（新砂轮）"),
        (0.22, "#1f77b4", "$D_1$ = 32.5 mm"),
        (0.44, "#38bdf8", "$D_2$ = 31.5 mm"),
        (0.66, "#f59e0b", "$D_3$ = 30.5 mm"),
        (0.88, "#d62728", "$D_4$ = 29.5 mm（旧砂轮）"),
    ]
    for dy, col, lab in styles:
        y = (2.65 - dy * 0.42) * np.cos(0.37 * x) - dy * 0.55
        ax.plot(x, y, color=col, lw=2.2, label=lab)

    # Gap callout
    ax.annotate("", xy=(2.7, (2.65 - 0.88 * 0.42) * np.cos(0.37 * 2.7) - 0.88 * 0.55),
                xytext=(2.7, 2.65 * np.cos(0.37 * 2.7)),
                arrowprops=dict(arrowstyle="<->", color=C_RED, lw=1.7))
    ax.text(3.05, 1.05, "相邻直径轮廓变化量\n（在“间隔变化”视图查看）", fontsize=7.6, color=C_RED, fontweight="bold",
            va="center", bbox=dict(boxstyle="round,pad=0.25", fc="#fef2f2", ec=C_RED, lw=0.8))

    # Info card with updated step recommendations
    ax.text(0.02, 0.05,
            "步距换算：偏心距步长 = 直径间隔 / 2\n"
            "• 内螺纹建议：0.05 ~ 0.2 mm（曲率敏感）\n"
            "• 外螺纹建议：10 ~ 50 mm（干涉较弱）\n"
            "• 最小=最大时，“间隔变化”按钮自动置灰",
            transform=ax.transAxes, ha="left", va="bottom", fontsize=7.6, color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.35", fc="#eff6ff", ec=C_BLUE, lw=0.9, alpha=0.96))

    ax.set_xlim(-4.3, 5.1)
    ax.set_ylim(-0.75, 3.35)
    ax.legend(loc="upper right", fontsize=7.6, framealpha=0.95)
    plt.tight_layout()
    save_fig(fig, "param_step_diameter_intervals.png", dpi=170)


# ---------------------------------------------------------------------------
# 5. draw_double_arc_geometry.png (Arch UP, Right = X < 0, Left = X >= 0, exact formulas)
# ---------------------------------------------------------------------------
def build_double_arc_geometry():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.7), facecolor="white", gridspec_kw={"width_ratios": [1.15, 1.0]})

    # Left: gothic arch UP (like internal thread nut groove in IGD)
    style_ax(ax1, "【双圆弧】哥特式滚道几何模型（拱顶朝上）", "轮廓 X (mm)  [右侧 X < 0  |  左侧 X ≥ 0]", "轮廓 Y (mm)")
    Dw = 7.938
    k = 1.08
    alpha_deg = 45.0
    alpha = math.radians(alpha_deg)
    R = (Dw / 2.0) * k
    dx = (R - Dw / 2.0) * math.sin(alpha)
    dy = (R - Dw / 2.0) * math.cos(alpha)

    # Centers placed slightly below Y = 0 (vertical offset = dy)
    # Right arc (X < 0) has center at (+dx, -dy) so its upper-left flank lies in X < 0
    # Left arc (X >= 0) has center at (-dx, -dy) so its upper-right flank lies in X >= 0
    cx_r, cy_r = +dx, -dy
    cx_l, cy_l = -dx, -dy

    # Right arc (X <= 0)
    ang_r_top = math.atan2(math.sqrt(R * R - cx_r * cx_r), -cx_r)
    ang_r_end = math.radians(168)
    tr = np.linspace(ang_r_top, ang_r_end, 120)
    ax1.plot(cx_r + R * np.cos(tr), cy_r + R * np.sin(tr), color=C_RED, lw=2.8, label=f"右圆弧 (X < 0)  R={R:.3f}")

    # Left arc (X >= 0)
    ang_l_top = math.atan2(math.sqrt(R * R - cx_l * cx_l), -cx_l)
    ang_l_end = math.radians(12)
    tl = np.linspace(ang_l_end, ang_l_top, 120)
    ax1.plot(cx_l + R * np.cos(tl), cy_l + R * np.sin(tl), color=C_BLUE, lw=2.8, label=f"左圆弧 (X ≥ 0)  R={R:.3f}")

    # Ball centered at (0, 0)
    tb = np.linspace(math.radians(-10), math.radians(190), 160)
    ax1.fill_between((Dw / 2) * np.cos(tb), (Dw / 2) * np.sin(tb), -0.35, color="#e0f2fe", alpha=0.55)
    ax1.plot((Dw / 2) * np.cos(tb), (Dw / 2) * np.sin(tb), color=C_ARC_BLUE, lw=1.7, ls="--", label=f"钢球 Dw={Dw}")

    # Contact line on right flank (X < 0) at 45 deg
    px = -(Dw / 2) * math.sin(alpha)
    py = (Dw / 2) * math.cos(alpha)
    ax1.plot([cx_r, px], [cy_r, py], color=C_ORANGE, lw=1.8, ls="-.", label=f"接触角 α={alpha_deg:.0f}° 法线")
    ax1.plot([0, 0], [-0.4, 4.35], color=C_MUTED, lw=1.0, ls=":")
    ax1.axhline(0, color=C_DARK, lw=0.9, ls="--", alpha=0.45)

    # Centers
    ax1.scatter([cx_r, cx_l], [cy_r, cy_l], color=[C_RED, C_BLUE], s=32, zorder=6)
    ax1.text(cx_r + 0.25, cy_r - 0.12, "右弧圆心", fontsize=7.0, color=C_RED, va="top")
    ax1.text(cx_l - 0.25, cy_l - 0.12, "左弧圆心", fontsize=7.0, color=C_BLUE, ha="right", va="top")
    ax1.text(-2.7, 3.25, "α=45°", fontsize=7.8, color=C_ORANGE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.14", fc="white", ec=C_ORANGE, lw=0.6, alpha=0.9))
    ax1.text(0.0, 0.35, "X = 0", fontsize=7.2, color=C_SLATE, ha="center")

    # Truncation callout
    ax1.text(0.5, 0.03, "截断高度 = |中径 − 小径(内螺纹) / 大径(外螺纹)| / 2",
             transform=ax1.transAxes, ha="center", va="bottom", fontsize=7.4, color=C_ORANGE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.25", fc="#fffbeb", ec=C_ORANGE, lw=0.9))

    ax1.set_xlim(-4.75, 4.75)
    ax1.set_ylim(-1.15, 4.85)
    ax1.set_aspect("equal")
    ax1.legend(loc="upper right", fontsize=7.1, framealpha=0.94)

    # Right: Positive / Reverse calculation workflow & verified formulas
    ax2.set_facecolor("white")
    ax2.axis("off")
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.set_title("正向【计算】与逆向【反算】及源码公式", fontsize=9.8, fontweight="bold", color=C_DARK, pad=9)

    box_a = FancyBboxPatch((0.5, 6.7), 9.0, 2.5, boxstyle="round,pad=0.2,rounding_size=0.35",
                           fc="#f8fafc", ec=C_NAVY, lw=1.6)
    ax2.add_patch(box_a)
    ax2.text(5.0, 8.6, "顶部输入组（白底框）", ha="center", va="center", fontsize=8.8, fontweight="bold", color=C_NAVY)
    ax2.text(5.0, 7.65, "圆弧计算系数 k（默认 1.11 / 1.08）\n钢球直径 Dw (mm)  ·  接触角 α (°)", ha="center", va="center",
             fontsize=8.1, color=C_DARK, linespacing=1.45)

    # Down arrow (positive calc)
    ax2.annotate("", xy=(3.0, 4.15), xytext=(3.0, 6.5),
                 arrowprops=dict(arrowstyle="-|>", color=C_BLUE, lw=2.3, mutation_scale=15))
    ax2.text(2.8, 5.35, "点击【计算】\n正向推导", ha="right", va="center", fontsize=8.0, fontweight="bold", color=C_BLUE)

    # Up arrow (reverse calc)
    ax2.annotate("", xy=(7.0, 6.5), xytext=(7.0, 4.15),
                 arrowprops=dict(arrowstyle="-|>", color=C_RED, lw=2.3, mutation_scale=15))
    ax2.text(7.2, 5.35, "点击【反算】\n(依据 k + 右R + 右dx)", ha="left", va="center", fontsize=7.8, fontweight="bold", color=C_RED)

    box_b = FancyBboxPatch((0.5, 1.4), 9.0, 2.55, boxstyle="round,pad=0.2,rounding_size=0.35",
                           fc="#edf4f7", ec=C_ARC_BLUE, lw=1.8)
    ax2.add_patch(box_b)
    ax2.text(5.0, 3.4, "中部输入/输出组（蓝灰框 + 绿底微调框）", ha="center", va="center", fontsize=8.5, fontweight="bold", color=C_NAVY)
    ax2.text(5.0, 2.35, "右/左圆弧半径 R   ·   水平偏移 dx   ·   垂直偏移 dy\n(偏移均填正数，程序自动按左右侧赋正负号)", ha="center", va="center",
             fontsize=7.9, color=C_DARK, linespacing=1.45)

    # Formula bar at bottom
    box_f = FancyBboxPatch((0.5, 0.15), 9.0, 0.95, boxstyle="round,pad=0.12,rounding_size=0.22",
                           fc="#fffbeb", ec=C_ORANGE, lw=1.1)
    ax2.add_patch(box_f)
    ax2.text(5.0, 0.62, "R = (Dw/2)·k   |   dx = (R − Dw/2)·sin(α)   |   dy = (R − Dw/2)·cos(α)",
             ha="center", va="center", fontsize=7.9, fontweight="bold", color=C_DARK)

    plt.tight_layout(w_pad=1.8)
    save_fig(fig, "draw_double_arc_geometry.png", dpi=170)


# ---------------------------------------------------------------------------
# 6. NEW: param_dxf_coord_and_info_flow.png
# ---------------------------------------------------------------------------
def build_dxf_coord_and_info_flow():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.35), facecolor="white", gridspec_kw={"width_ratios": [1.18, 1.0]})

    # Left: coordinate system comparison
    style_ax(ax1, "DXF 截面坐标系规范（法向 / 轴向 vs 端面）", "X (mm)", "Y (mm)")
    x_t = np.linspace(-2.6, 2.6, 120)
    # Internal groove (Y >= 0)
    y_in = 2.0 * np.cos(0.58 * x_t)
    # External groove (Y <= 0)
    y_ex = -2.0 * np.cos(0.58 * x_t)
    ax1.axhline(0, color=C_DARK, lw=1.4, ls="-", alpha=0.75)
    ax1.axvline(0, color=C_MUTED, lw=1.2, ls=":", alpha=0.85)
    ax1.plot(x_t, y_in, color=C_BLUE, lw=2.5, label="内螺纹滚道（Y ≥ 0）")
    ax1.plot(x_t, y_ex, color=C_ORANGE, lw=2.5, ls="--", label="外螺纹滚道（Y ≤ 0）")
    ax1.text(2.72, 0.18, "Y = 0\n(中径线)", fontsize=7.5, fontweight="bold", color=C_DARK, va="bottom")
    ax1.text(0.08, 2.18, "X = 0（槽中心）", fontsize=7.3, color=C_SLATE, ha="left")
    ax1.text(-2.7, 1.55, "右(X<0)", fontsize=7.3, color=C_RED, fontweight="bold")
    ax1.text(1.75, 1.55, "左(X≥0)", fontsize=7.3, color=C_NAVY, fontweight="bold")

    # Inset callout for end-face coordinates
    ax1.text(0.5, 0.03, "注：端面(左) 截面（如转子 / 齿轮 / 蜗杆）以工件轴心 (0, 0) 为原点，不叠加 ±$d_2$/2",
             transform=ax1.transAxes, ha="center", va="bottom", fontsize=7.3, color=C_PURPLE, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.25", fc="#faf5ff", ec=C_PURPLE, lw=0.85))
    ax1.set_xlim(-3.2, 3.65)
    ax1.set_ylim(-2.65, 2.75)
    ax1.legend(loc="upper left", fontsize=7.3, framealpha=0.94)

    # Right: *-info.txt automatic backfill flow
    ax2.set_facecolor("white")
    ax2.axis("off")
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 10)
    ax2.set_title("伴随文件 *-info.txt 自动回填数据流", fontsize=9.8, fontweight="bold", color=C_DARK, pad=9)

    def draw_card(x, y, w, h, title, body, fc, ec, title_c=C_DARK):
        ax2.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.15,rounding_size=0.28",
                                     fc=fc, ec=ec, lw=1.4))
        ax2.text(x + w / 2, y + h - 0.55, title, ha="center", va="center", fontsize=8.3, fontweight="bold", color=title_c)
        ax2.text(x + w / 2, y + (h - 0.65) / 2, body, ha="center", va="center", fontsize=7.5, color=C_DARK, linespacing=1.4)

    draw_card(0.4, 3.3, 3.2, 4.4, "同名伴随文件\nxxx-info.txt",
              "· 工件中径\n· 导程（或螺距×头数）\n· 螺纹旋向\n· 钢球直径（双圆弧）",
              "#eff6ff", C_BLUE, C_NAVY)

    # Arrows out
    targets = [
        (5.1, 7.2, "基本参数", "自动回填中径 / 导程 / 旋向\n重算理论螺旋升角", "#f0fdf4", C_GREEN, C_GREEN),
        (5.1, 4.7, "曲线转换 / 车刀计算", "自动回填中径 / 导程 / 旋向\n缺失项保持原值不变", "#fffbeb", C_ORANGE, "#b45309"),
        (5.1, 2.2, "模拟计算视图 / 报告", "自动叠加钢球半圆、接触线\n实际接触角与钢球中心径", "#faf5ff", C_PURPLE, C_PURPLE),
    ]
    for tx, ty, ttitle, tbody, tfc, tec, ttc in targets:
        draw_card(tx, ty, 4.4, 1.85, ttitle, tbody, tfc, tec, ttc)
        ax2.annotate("", xy=(tx - 0.08, ty + 0.92), xytext=(3.68, 5.5),
                     arrowprops=dict(arrowstyle="-|>", color=tec, lw=1.8, mutation_scale=12, connectionstyle="arc3,rad=0.0"))

    ax2.text(5.0, 0.75, "提示：由“绘图工具”生成 DXF 时自动同步创建 *-info.txt；\n若某字段在 info 中不存在，软件不会覆盖当前已填数值。",
             ha="center", va="center", fontsize=7.4, color=C_SLATE,
             bbox=dict(boxstyle="round,pad=0.28", fc="#f8fafc", ec=C_BORDER, lw=0.8))

    plt.tight_layout(w_pad=1.6)
    save_fig(fig, "param_dxf_coord_and_info_flow.png", dpi=170)


# ---------------------------------------------------------------------------
# 7. NEW: tool_dxf_sort_and_transform.png
# ---------------------------------------------------------------------------
def build_dxf_sort_and_transform():
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 4.25), facecolor="white")

    # (1) 6 curve sort directions
    ax = axes[0]
    ax.set_facecolor("#fbfcfe")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_title("① 6 种【曲线方向】排序策略", fontsize=9.6, fontweight="bold", color=C_DARK, pad=8)

    items = [
        (8.3, "顺 / 逆时针 - X正向", "从 +X 极角排序，适合闭合环路", C_BLUE),
        (6.4, "升序 - X轴", "左 → 右单调排列（常规齿形）", C_GREEN),
        (4.5, "降序 - X轴", "右 → 左单调排列", C_ORANGE),
        (2.6, "Y轴分割", "从 X=0 分两段向两侧展开（可出双程序）", C_PURPLE),
        (0.7, "自动识别", "最近邻拓扑追踪（复杂 / 回折 / 闭合）", C_RED),
    ]
    for y, title, desc, col in items:
        ax.add_patch(FancyBboxPatch((0.25, y), 9.5, 1.45, boxstyle="round,pad=0.1,rounding_size=0.22",
                                    fc="white", ec=col, lw=1.35))
        ax.text(0.6, y + 0.92, title, fontsize=8.0, fontweight="bold", color=col, va="center")
        ax.text(0.6, y + 0.38, desc, fontsize=7.2, color=C_SLATE, va="center")

    # (2) Equidistant offset direction
    ax = axes[1]
    style_ax(ax, "②【DXF 等距线】内外偏置方向", "轮廓 X（先按 X 升序：左 → 右）", "轮廓 Y (mm)")
    x = np.linspace(-3.0, 3.0, 160)
    y = 2.0 * np.cos(0.55 * x)
    dx, dy = np.gradient(x), np.gradient(y)
    n = np.hypot(dx, dy)
    nx, ny = -dy / n, dx / n  # left of travel direction (+X) = UP
    ax.plot(x, y, color=C_DARK, lw=2.3, label="原始曲线（左 → 右）")
    ax.plot(x + 0.55 * nx, y + 0.55 * ny, color=C_BLUE, lw=2.0, ls="--", label="外部（前进方向左侧 / 上扩）")
    ax.plot(x - 0.55 * nx, y - 0.55 * ny, color=C_RED, lw=2.0, ls="-.", label="内部（前进方向右侧 / 下缩）")
    ax.annotate("", xy=(0.85, 2.0 * np.cos(0.55 * 0.85)), xytext=(-0.85, 2.0 * np.cos(0.55 * -0.85)),
                arrowprops=dict(arrowstyle="-|>", color=C_DARK, lw=1.5))
    ax.annotate("外部", xy=(0.0, 2.55), xytext=(0.0, 3.0), ha="center", fontsize=7.8, fontweight="bold", color=C_BLUE,
                arrowprops=dict(arrowstyle="<-", color=C_BLUE, lw=1.2))
    ax.annotate("内部", xy=(0.0, 1.45), xytext=(0.0, 0.85), ha="center", fontsize=7.8, fontweight="bold", color=C_RED,
                arrowprops=dict(arrowstyle="<-", color=C_RED, lw=1.2))
    ax.text(0.5, 0.03, "外凸尖角处自动以圆弧平滑过渡", transform=ax.transAxes, ha="center", va="bottom",
            fontsize=7.3, color=C_SLATE, bbox=dict(boxstyle="round,pad=0.22", fc="#f1f5f9", ec=C_BORDER, lw=0.8))
    ax.set_xlim(-3.7, 3.7)
    ax.set_ylim(-1.1, 3.45)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 0.11), fontsize=7.0, framealpha=0.95)

    # (3) DXF transform fixed pipeline
    ax = axes[2]
    ax.set_facecolor("#fbfcfe")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_title("③【DXF 变换】固定执行顺序", fontsize=9.6, fontweight="bold", color=C_DARK, pad=8)

    steps = [
        (7.1, "第一步：缩放（Scale）", "绕“缩放基准”按 X/Y 比例缩放\n（1 不变；支持 X/Y 非等比）", "#eff6ff", C_BLUE),
        (4.1, "第二步：旋转（Rotate）", "绕“旋转基准”旋转\n（正值顺时针，负值逆时针）", "#fffbeb", C_ORANGE),
        (1.1, "第三步：平移（Translate）", "沿 X、Y 轴平移指定距离\n（正值向右 / 向上）", "#f0fdf4", C_GREEN),
    ]
    for y, title, desc, fc, col in steps:
        ax.add_patch(FancyBboxPatch((0.6, y), 8.8, 2.0, boxstyle="round,pad=0.14,rounding_size=0.28",
                                    fc=fc, ec=col, lw=1.6))
        ax.text(5.0, y + 1.42, title, ha="center", va="center", fontsize=8.4, fontweight="bold", color=col)
        ax.text(5.0, y + 0.58, desc, ha="center", va="center", fontsize=7.5, color=C_DARK, linespacing=1.35)

    ax.annotate("", xy=(5.0, 6.22), xytext=(5.0, 6.98), arrowprops=dict(arrowstyle="-|>", color=C_SLATE, lw=2.0))
    ax.annotate("", xy=(5.0, 3.22), xytext=(5.0, 3.98), arrowprops=dict(arrowstyle="-|>", color=C_SLATE, lw=2.0))
    ax.text(5.0, 0.35, "注意：顺序固定不可调换，避免中心偏移", ha="center", va="center",
            fontsize=7.3, fontweight="bold", color=C_RED)

    plt.tight_layout(w_pad=1.6)
    save_fig(fig, "tool_dxf_sort_and_transform.png", dpi=170)


def main():
    build_distance_vs_diameter()
    build_dresser_and_root_radius()
    build_tooth_and_horizontal_extend()
    build_step_diameter_intervals()
    build_double_arc_geometry()
    build_dxf_coord_and_info_flow()
    build_dxf_sort_and_transform()
    print("All 7 parameter diagrams generated successfully.")


if __name__ == "__main__":
    main()
