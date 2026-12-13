# -*- coding: utf-8 -*-
"""存储日报知识库配图生成：勾线风格、深色背景、单色自身透明度渐变"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Wedge

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
os.makedirs(OUT, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Noto Sans SC"]
plt.rcParams["axes.unicode_minus"] = False

BG = "#0b0b10"
FG = "#e5e7eb"
MUTED = "#6b7280"
CYAN, VIOLET, AMBER, EMERALD, ROSE = "#22d3ee", "#a78bfa", "#f59e0b", "#34d399", "#fb7185"


def base_fig(w=10, h=5.6):
    fig, ax = plt.subplots(figsize=(w, h), dpi=150)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(colors=MUTED, labelsize=10)
    ax.grid(axis="y", color="#1f2937", linewidth=0.6)
    return fig, ax


def title(fig, cn, en):
    fig.text(0.06, 0.93, cn, color=FG, fontsize=20, fontweight="bold")
    fig.text(0.06, 0.885, en, color=MUTED, fontsize=10)


def gradient_fill(ax, x, y, color, ymin):
    """单色自身透明度渐变（不与其它颜色混合）"""
    for i, a in enumerate(np.linspace(0.28, 0.0, 14)):
        lvl = y - (y - ymin) * (i + 1) / 14
        ax.fill_between(x, y - (y - ymin) * i / 14, lvl, color=color, alpha=a * 0.6, linewidth=0)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), facecolor=BG, bbox_inches="tight", pad_inches=0.3)
    plt.close(fig)
    print("saved", name)


# 1. 现货价格走势（TrendForce 晚盘，按日报日期）
def chart_spot():
    dates = ["11/19", "11/26", "11/27", "11/28", "12/01", "12/02早", "12/02晚"]
    ddr5 = [60.44, 60.767, 60.767, 60.333, 60.00, 59.433, 59.00]
    ddr4_16 = [None, 77.75, 77.50, 76.625, 76.125, 75.75, 74.875]
    ddr4_8 = [45.85, 43.214, 43.125, 42.714, 42.429, 42.064, 41.571]
    fig, axes = plt.subplots(1, 3, figsize=(13, 4.8), dpi=150)
    fig.patch.set_facecolor(BG)
    series = [("DDR5 16Gb", ddr5, CYAN), ("DDR4 16Gb", ddr4_16, VIOLET), ("DDR4 8Gb", ddr4_8, AMBER)]
    for ax, (name, ys, c) in zip(axes, series):
        ax.set_facecolor(BG)
        for s in ax.spines.values():
            s.set_visible(False)
        xs = [i for i, v in enumerate(ys) if v is not None]
        vs = [v for v in ys if v is not None]
        x, y = np.array(xs), np.array(vs)
        lo = min(vs) - (max(vs) - min(vs)) * 0.4
        gradient_fill(ax, x, y, c, lo)
        ax.plot(x, y, color=c, lw=2)
        ax.scatter(x, y, s=28, facecolor=BG, edgecolor=c, lw=1.6, zorder=3)
        ax.set_ylim(lo, max(vs) + (max(vs) - min(vs)) * 0.75)
        ax.set_xticks(range(len(dates)))
        ax.set_xticklabels(dates, rotation=30, fontsize=8, color=MUTED)
        ax.tick_params(colors=MUTED, labelsize=8)
        ax.grid(axis="y", color="#1f2937", lw=0.6)
        chg = (vs[-1] / vs[0] - 1) * 100
        ax.text(0.03, 0.92, name, transform=ax.transAxes, color=FG, fontsize=12, fontweight="bold")
        ax.text(0.03, 0.80, f"${vs[-1]:.2f}  {chg:+.1f}%", transform=ax.transAxes, color=c, fontsize=16, fontweight="bold")
    fig.text(0.02, 1.02, "DRAM 现货：连续回落，DDR5 跌破 59", color=FG, fontsize=18, fontweight="bold")
    fig.text(0.02, 0.97, "SPOT PRICE · TrendForce 18:10 close · USD", color=MUTED, fontsize=10)
    save(fig, "01_spot_price.png")


# 2. 合约价斜率断崖
def chart_slope():
    fig, ax = base_fig()
    title(fig, "合约价斜率：四连降后进入 +3~8% 区间", "CONTRACT PRICE QoQ · General DRAM · TrendForce / CFi")
    labels = ["26Q1", "26Q2", "26Q3", "26Q4E", "27Q1E"]
    lo = np.array([93, 58, 13, 10, 3])
    hi = np.array([98, 63, 18, 15, 8])
    mid = (lo + hi) / 2
    colors = [CYAN, CYAN, CYAN, CYAN, AMBER]
    for i, (l, h, c) in enumerate(zip(lo, hi, colors)):
        ax.add_patch(FancyBboxPatch((i - 0.28, 0), 0.56, h, boxstyle="round,pad=0,rounding_size=0.06",
                                    fc=c, alpha=0.10, ec=c, lw=1.4))
        ax.add_patch(FancyBboxPatch((i - 0.28, l), 0.56, h - l, boxstyle="square,pad=0", fc=c, alpha=0.45, ec="none"))
        ax.text(i, h + 3, f"+{l}~{h}%", ha="center", color=c, fontsize=13, fontweight="bold")
    ax.plot(range(5), mid, color=FG, lw=1, ls="--", alpha=0.5)
    ax.set_xlim(-0.6, 4.6)
    ax.set_ylim(0, 112)
    ax.set_xticks(range(5))
    ax.set_xticklabels(labels, color=FG, fontsize=11)
    ax.set_yticks([])
    ax.text(3.5, 60, "长协价格上限\n把涨幅“压平”", color=AMBER, fontsize=12, ha="center")
    fig.subplots_adjust(top=0.82)
    save(fig, "02_contract_slope.png")


# 3. Q3 DRAM 营收份额
def chart_share():
    fig, ax = plt.subplots(figsize=(10, 5.6), dpi=150)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    ax.set_aspect("equal")
    ax.axis("off")
    title(fig, "2026Q3 全球 DRAM 营收 1,926 亿美元", "DRAM REVENUE SHARE · QoQ +24.5% · TrendForce")
    data = [("三星 Samsung", 37.8, 728, "+19.4%", CYAN), ("SK 海力士", 28.7, 553.4, "+43.4%", VIOLET),
            ("美光 Micron", 20.6, 397.5, "+10.4%", EMERALD), ("其他", 12.9, 247, "—", MUTED)]
    start = 90
    for name, pct, rev, qoq, c in data:
        ang = pct * 3.6
        ax.add_patch(Wedge((0, 0), 1.0, start - ang, start, width=0.22, fc=c, alpha=0.35, ec=c, lw=1.5))
        start -= ang
    ax.text(0, 0.08, "1,926", ha="center", color=FG, fontsize=30, fontweight="bold")
    ax.text(0, -0.2, "亿美元 · USD 100M", ha="center", color=MUTED, fontsize=10)
    for i, (name, pct, rev, qoq, c) in enumerate(data):
        y = 0.75 - i * 0.48
        ax.text(1.45, y, f"{pct}%", color=c, fontsize=24, fontweight="bold")
        ax.text(2.35, y + 0.06, name, color=FG, fontsize=12, fontweight="bold")
        ax.text(2.35, y - 0.12, f"{rev} 亿美元  QoQ {qoq}", color=MUTED, fontsize=9)
    ax.set_xlim(-1.3, 3.8)
    ax.set_ylim(-1.2, 1.2)
    save(fig, "03_dram_share.png")


# 4. HBM 吞噬效应剪刀差
def chart_hbm():
    fig, ax = base_fig()
    title(fig, "HBM 吞噬效应：投片 30% 仅换容量 13%", "WAFER vs BIT SCISSORS · TrendForce / Goldman Sachs")
    years = [0, 1]
    wafer = [22, 30]
    bit = [9, 13]
    ax.plot(years, wafer, color=VIOLET, lw=2.5, marker="o", mfc=BG, mec=VIOLET, ms=10, mew=2)
    ax.plot(years, bit, color=CYAN, lw=2.5, marker="o", mfc=BG, mec=CYAN, ms=10, mew=2)
    ax.fill_between(years, bit, wafer, color=VIOLET, alpha=0.10)
    for x, w, b in zip(years, wafer, bit):
        ax.text(x, w + 2, f"{w}%", ha="center", color=VIOLET, fontsize=18, fontweight="bold")
        ax.text(x, b - 4.5, f"{b}%", ha="center", color=CYAN, fontsize=18, fontweight="bold")
    ax.text(1.08, 30, "HBM 投片占比", color=VIOLET, fontsize=11, va="center")
    ax.text(1.08, 13, "HBM 容量占比", color=CYAN, fontsize=11, va="center")
    ax.text(0.5, 20.5, "≈3× 晶圆消耗\n良率 50–70%", ha="center", color=FG, fontsize=11)
    ax.set_xticks(years)
    ax.set_xticklabels(["2026", "2027E"], color=FG, fontsize=12)
    ax.set_xlim(-0.3, 1.45)
    ax.set_ylim(0, 38)
    ax.set_yticks([])
    fig.subplots_adjust(top=0.82)
    save(fig, "04_hbm_scissors.png")


# 5. 国产存储份额与产能
def chart_china():
    fig, ax = base_fig()
    title(fig, "国产存储：份额一年翻倍", "CHINA MEMORY SHARE · Nomura · 2025Q2 → 2026Q2")
    items = [("长鑫 CXMT · DRAM", 5, 10, "35 万片/月", EMERALD), ("长存 YMTC · NAND", 11, 14, "20 万片/月", CYAN)]
    for i, (name, a, b, cap, c) in enumerate(items):
        y = 1 - i
        ax.plot([0, 18], [y, y], color="#1f2937", lw=10, solid_capstyle="round")
        ax.plot([0, b], [y, y], color=c, lw=10, alpha=0.35, solid_capstyle="round")
        ax.plot([0, a], [y, y], color=c, lw=10, alpha=0.85, solid_capstyle="round")
        ax.text(0, y + 0.22, name, color=FG, fontsize=13, fontweight="bold")
        ax.text(b + 0.4, y, f"{a}% → {b}%", color=c, fontsize=18, fontweight="bold", va="center")
        ax.text(18, y + 0.22, f"2026 年底产能 {cap}", color=MUTED, fontsize=10, ha="right")
    ax.set_xlim(-0.5, 19)
    ax.set_ylim(-0.6, 1.6)
    ax.set_yticks([])
    ax.set_xticks([])
    ax.grid(False)
    fig.subplots_adjust(top=0.80)
    save(fig, "05_china_share.png")


# 6. 量价背离（概念图）
def chart_divergence():
    fig, ax = base_fig()
    title(fig, "量价背离：缺到 2030 ≠ 涨到 2030", "VOLUME SHORTAGE vs PRICE SLOPE · conceptual")
    x = np.linspace(2026, 2030.5, 200)
    vol = 0.9 - 0.08 * (x - 2026) + 0.05 * np.sin((x - 2026) * 1.3)
    price = 1.0 * np.exp(-(x - 2026) * 1.3) + 0.02
    ax.plot(x, vol, color=VIOLET, lw=2.4)
    gradient_fill(ax, x, vol, VIOLET, 0)
    ax.plot(x, price, color=AMBER, lw=2.4)
    ax.axvspan(2027.5, 2028.0, color=ROSE, alpha=0.08)
    ax.text(2027.75, 1.02, "2027H2 收敛窗口", color=ROSE, fontsize=11, ha="center")
    ax.text(2029.4, 0.68, "量的紧缺 · 高端 bit", color=VIOLET, fontsize=12, fontweight="bold")
    ax.text(2028.6, 0.08, "价的斜率 · 合约涨幅", color=AMBER, fontsize=12, fontweight="bold")
    ax.set_xlim(2026, 2030.6)
    ax.set_ylim(0, 1.1)
    ax.set_yticks([])
    ax.set_xticks([2026, 2027, 2028, 2029, 2030])
    ax.set_xticklabels(["2026", "2027", "2028", "2029", "2030"], color=FG)
    fig.subplots_adjust(top=0.82)
    save(fig, "06_divergence.png")


# 7. 验证日历
def chart_calendar():
    fig, ax = base_fig(11, 4.8)
    ax.grid(False)
    title(fig, "未来 30 天验证日历", "CATALYST TIMELINE · Dec 2026")
    events = [(3, "黄仁勋\n参议院听证", ROSE), (9.5, "美光 FY27Q1\n财报", CYAN), (11, "台积电\n11 月营收", EMERALD),
              (11.2, "", EMERALD), (15, "NDAA\nMATCH 表决", AMBER), (16, "IEDM\n千层 NAND", VIOLET), (18, "富时 A150\n调整生效", EMERALD)]
    ax.plot([1, 20], [0, 0], color=MUTED, lw=1)
    for i, (d, lbl, c) in enumerate(events):
        if not lbl:
            continue
        up = 1 if i % 2 == 0 else -1
        ax.plot([d, d], [0, 0.55 * up], color=c, lw=1.2)
        ax.scatter([d], [0], s=70, facecolor=BG, edgecolor=c, lw=2, zorder=3)
        ax.text(d, 0.62 * up + (0.12 if up > 0 else -0.42), {9.5: "12/9-10", 15: "12月中旬"}.get(d, f"12/{int(d)}"),
                ha="center", color=c, fontsize=12, fontweight="bold")
        ax.text(d, 0.62 * up + (0.42 if up > 0 else -0.82), lbl, ha="center", color=FG, fontsize=9.5)
    ax.set_xlim(0, 21)
    ax.set_ylim(-1.5, 1.5)
    ax.set_xticks([])
    ax.set_yticks([])
    fig.subplots_adjust(top=0.78)
    save(fig, "07_catalyst_calendar.png")


if __name__ == "__main__":
    chart_spot()
    chart_slope()
    chart_share()
    chart_hbm()
    chart_china()
    chart_divergence()
    chart_calendar()

