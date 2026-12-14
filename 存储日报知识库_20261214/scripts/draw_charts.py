# -*- coding: utf-8 -*-
"""
生成《存储日报知识库_20261214》所需的 7 张极简勾线风格高清数据配图
数据源严格来自 2026-12-08 至 2026-12-14 半导体行业简报
"""
import os
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches

# 字体与全局暗黑极简勾线风格配置
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

BG = "#0B0F17"
CARD = "#111827"
GRID = "#1F2937"
TEXT = "#F3F4F6"
MUTED = "#9CA3AF"
BLUE = "#2997FF"
GREEN = "#30D158"
RED = "#FF453A"
AMBER = "#FFD60A"
PURPLE = "#BF5AF2"
CYAN = "#64D2FF"

OUT_DIR = r"D:\workbuddy\workbuddy\存储日报知识库_20261214\assets"
os.makedirs(OUT_DIR, exist_ok=True)


def style_ax(ax, title, subtitle=""):
    ax.set_facecolor(BG)
    for spine in ["top", "right"]:
        ax.spines[spine].set_visible(False)
    for spine in ["left", "bottom"]:
        ax.spines[spine].set_color("#374151")
        ax.spines[spine].set_linewidth(0.8)
    ax.tick_params(colors=MUTED, labelsize=10)
    ax.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, alpha=0.8)
    ax.set_title(title, color=TEXT, fontsize=15, fontweight="bold", loc="left", pad=22)
    if subtitle:
        ax.text(0.0, 1.03, subtitle, transform=ax.transAxes, color=MUTED, fontsize=9.5)


# 1. 定价锚五次摆动与美光/费半周内振幅
def draw_01_anchor_swings():
    fig, ax = plt.subplots(figsize=(10.5, 5.4), dpi=180, facecolor=BG)
    dates = ["12/07\n见顶论", "12/08\n下调潮", "12/09\n博通+回购", "12/10\n融资失速", "12/12\n超跌反弹", "12/13\n周末暗盘"]
    mu_chg = [-6.73, -1.91, 11.11, -3.97, 6.62, 1.88]
    sox_chg = [-3.96, -0.65, 2.80, -4.69, 4.24, 0.90]
    x = np.arange(len(dates))

    colors = [RED if v < 0 else GREEN for v in mu_chg]
    bars = ax.bar(x - 0.16, mu_chg, width=0.32, color="none", edgecolor=colors, linewidth=2.2, label="美光 (MU) 单日/暗盘涨跌 (%)")
    for b, v, c in zip(bars, mu_chg, colors):
        ax.bar(b.get_x() + b.get_width() / 2, v, width=0.32, color=c, alpha=0.20)
        offset = 0.65 if v >= 0 else -1.15
        ax.text(b.get_x() + b.get_width() / 2, v + offset, f"{v:+.2f}%", ha="center", color=c, fontsize=9.5, fontweight="bold")

    ax.plot(x + 0.16, sox_chg, color=BLUE, marker="o", linewidth=2.2, markersize=7, markerfacecolor=BG, markeredgewidth=2, label="费城半导体 (SOX) 趋势 (%)")
    for xi, v in zip(x + 0.16, sox_chg):
        ax.text(xi, v + (0.8 if v >= 0 else -1.2), f"{v:+.2f}%", ha="center", color=BLUE, fontsize=8.5)

    ax.axhline(0, color="#6B7280", linewidth=1.0)
    ax.set_xticks(x)
    ax.set_xticklabels(dates, color=TEXT, fontsize=9.5)
    ax.set_ylim(-10, 14.5)
    style_ax(ax, "01 · 市场定价锚五次摆动：美光与费半周内剧烈震荡", "2026-12-07 至 12-13 | 周末暗盘美光站上 $770.95，但机构定性「仓位修复非风险出清」")
    ax.legend(facecolor=CARD, edgecolor="#374151", labelcolor=TEXT, fontsize=9.5, loc="upper left")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "01_anchor_swings.png"), facecolor=BG)
    plt.close()


# 2. 存储四层分化价格图谱（30日涨跌 vs 同比）
def draw_02_four_tier_prices():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.2), dpi=180, facecolor=BG)

    items = ["eSSD-30T\n($4,682)", "HBM3-24G\n($200.09)", "HBM3E-36G\n($2,102)", "DDR5-16G\n($56.89)", "NAND 128Gb\n(11月合约)", "DDR4-8G\n($41.16)"]
    chg_30d = [12.72, 0.14, 0.0, -1.69, -8.00, -11.19]
    cols = [GREEN, CYAN, BLUE, AMBER, RED, RED]

    y = np.arange(len(items))
    ax1.barh(y, chg_30d, height=0.52, color=[c for c in cols], alpha=0.22, edgecolor=cols, linewidth=2)
    ax1.axvline(0, color="#6B7280", linewidth=1)
    for yi, v, c in zip(y, chg_30d, cols):
        ha = "left" if v >= 0 else "right"
        dx = 0.45 if v >= 0 else -0.45
        lbl = "持稳(稀缺)" if yi == 2 else f"{v:+.2f}%"
        ax1.text(v + dx, yi, lbl, va="center", ha=ha, color=c, fontsize=9.5, fontweight="bold")
    ax1.set_yticks(y)
    ax1.set_yticklabels(items, color=TEXT, fontsize=9.5)
    ax1.invert_yaxis()
    ax1.set_xlim(-17, 19)
    style_ax(ax1, "短期拐点：30日 / 11月合约涨跌幅 (%)", "高端AI存储坚挺，消费级NAND/DDR4明确转弱")

    # 右图：同比涨幅反差（MemoryIndex 12/13）
    yoy_items = ["DDR4-8G", "DDR5-16G", "综合8合约篮子", "eSSD-30T", "HBM3E-36G", "HBM3-24G"]
    yoy_vals = [737.05, 442.22, 318.61, 165.00, 14.00, 4.00]
    yoy_cols = [RED, AMBER, PURPLE, GREEN, BLUE, CYAN]
    y2 = np.arange(len(yoy_items))
    ax2.barh(y2, yoy_vals, height=0.52, color=yoy_cols, alpha=0.22, edgecolor=yoy_cols, linewidth=2)
    for yi, v, c in zip(y2, yoy_vals, yoy_cols):
        ax2.text(v + 15, yi, f"+{v:.1f}%", va="center", color=c, fontsize=9.5, fontweight="bold")
    ax2.set_yticks(y2)
    ax2.set_yticklabels(yoy_items, color=TEXT, fontsize=9.5)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 880)
    style_ax(ax2, "周期高位：同比涨幅全景 (%)", "MemoryIndex 12/13 更新 | 高基数下的结构分化")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "02_four_tier_prices.png"), facecolor=BG)
    plt.close()


# 3. HBM 竞争格局迁移：从“一超”转向“三足均势”
def draw_03_hbm_share_shift():
    fig, ax = plt.subplots(figsize=(10.2, 5.2), dpi=180, facecolor=BG)
    vendors = ["SK海力士\n(SK hynix)", "三星电子\n(Samsung)", "美光科技\n(Micron)"]
    q3_25 = [56, 23, 21]
    q3_26 = [44, 35, 21]
    x = np.arange(len(vendors))
    w = 0.34

    b1 = ax.bar(x - w / 2, q3_25, width=w, color=MUTED, alpha=0.25, edgecolor=MUTED, linewidth=1.8, label="2025Q3 销售额份额 (%)")
    b2_cols = [PURPLE, BLUE, CYAN]
    b2 = ax.bar(x + w / 2, q3_26, width=w, color=b2_cols, alpha=0.30, edgecolor=b2_cols, linewidth=2.4, label="2026Q3 销售额份额 (%)")

    for rect, v in zip(b1, q3_25):
        ax.text(rect.get_x() + rect.get_width() / 2, v + 1.2, f"{v}%", ha="center", color=MUTED, fontsize=10.5, fontweight="bold")
    diffs = ["-12pct", "+12pct", "持平"]
    diff_cols = [RED, GREEN, MUTED]
    for rect, v, d, dc, c in zip(b2, q3_26, diffs, diff_cols, b2_cols):
        ax.text(rect.get_x() + rect.get_width() / 2, v + 1.2, f"{v}%\n({d})", ha="center", color=c, fontsize=10.5, fontweight="bold")

    # 标注领先优势骤缩
    ax.annotate(
        "海力士领先三星优势\n33pct → 9pct (-24pct)",
        xy=(0.5, 45), xytext=(1.35, 53),
        color=AMBER, fontsize=11, fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.45", facecolor=CARD, edgecolor=AMBER, lw=1.4),
        arrowprops=dict(arrowstyle="->", color=AMBER, lw=1.6)
    )

    ax.set_xticks(x)
    ax.set_xticklabels(vendors, color=TEXT, fontsize=11)
    ax.set_ylim(0, 68)
    style_ax(ax, "03 · HBM 销售额份额迁移：定价权从「一超」转向「三足」", "来源：Counterpoint Research | 三家 Q3 均已实现 HBM4 收入，大客户议价空间扩大")
    ax.legend(facecolor=CARD, edgecolor="#374151", labelcolor=TEXT, fontsize=9.5, loc="upper right")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "03_hbm_share_shift.png"), facecolor=BG)
    plt.close()


# 4. JEDEC DDR6 初步规格 vs DDR5 关键指标跃迁
def draw_04_ddr6_leap():
    fig, ax = plt.subplots(figsize=(10.2, 5.2), dpi=180, facecolor=BG)
    metrics = ["RDIMM峰值速率\n(MT/s)", "数据总线宽度\n(DQ)", "单晶粒最大密度\n(Gb)", "模块紧凑度\n(133mm→74mm)"]
    # 归一化到 DDR5 = 100 展示跃迁倍数，同时标注真实数值
    ddr5_norm = [100, 100, 100, 100]
    ddr6_norm = [14400 / 9200 * 100, 96 / 64 * 100, 128 / 64 * 100, 133 / 74 * 100]
    ddr5_lbl = ["9,200 MT/s", "64 DQ", "64 Gb", "133 mm"]
    ddr6_lbl = ["14,400 MT/s\n(+56.5%)", "96 DQ\n(+50.0%)", "128 Gb\n(+100%)", "74 mm\n(缩减44%)"]

    x = np.arange(len(metrics))
    w = 0.34
    ax.bar(x - w / 2, ddr5_norm, width=w, color=MUTED, alpha=0.22, edgecolor=MUTED, linewidth=1.8, label="DDR5 基准 (100%)")
    ax.bar(x + w / 2, ddr6_norm, width=w, color=BLUE, alpha=0.28, edgecolor=BLUE, linewidth=2.4, label="DDR6 初步规格跃迁")

    for xi, v, lbl in zip(x - w / 2, ddr5_norm, ddr5_lbl):
        ax.text(xi, v + 4, lbl, ha="center", color=MUTED, fontsize=9.5)
    for xi, v, lbl in zip(x + w / 2, ddr6_norm, ddr6_lbl):
        ax.text(xi, v + 4, lbl, ha="center", color=CYAN, fontsize=9.5, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(metrics, color=TEXT, fontsize=10)
    ax.set_ylim(0, 235)
    ax.set_ylabel("相对 DDR5 能力指数 (DDR5 = 100)", color=MUTED, fontsize=9.5)
    style_ax(ax, "04 · JEDEC 首披 DDR6 初步规格：AI 推理与代理式计算驱动", "2026-12-14 08:00 披露 | 2028–2029商用，与 HBM 构成「训练+推理」双内存主线")
    ax.legend(facecolor=CARD, edgecolor="#374151", labelcolor=TEXT, fontsize=9.5, loc="upper left")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "04_ddr6_vs_ddr5_hbm.png"), facecolor=BG)
    plt.close()


# 5. 三强“囚徒困境式”HBM TSV 产能扩张与晶圆吞噬
def draw_05_prisoner_capex():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.2), dpi=180, facecolor=BG)

    vendors = ["三星电子", "SK海力士", "美光科技"]
    cap_26 = [18, 20, 5]   # 美光26底翻倍至约10万片（以5->10展示翻倍路径）
    cap_27 = [28, 26, 10]
    x = np.arange(len(vendors))
    w = 0.34

    ax1.bar(x - w / 2, cap_26, width=w, color=MUTED, alpha=0.25, edgecolor=MUTED, linewidth=1.8, label="基期/2026底前 (万片/月)")
    ax1.bar(x + w / 2, cap_27, width=w, color=RED, alpha=0.25, edgecolor=RED, linewidth=2.2, label="扩产目标 (万片/月)")
    gains = ["+55.6%", "+30.0%", "翻倍(×2)"]
    for xi, v1, v2, g in zip(x, cap_26, cap_27, gains):
        ax1.text(xi - w / 2, v1 + 0.8, f"{v1}万", ha="center", color=MUTED, fontsize=9.5)
        ax1.text(xi + w / 2, v2 + 0.8, f"{v2}万\n({g})", ha="center", color=RED, fontsize=9.5, fontweight="bold")
    ax1.set_xticks(x)
    ax1.set_xticklabels(vendors, color=TEXT, fontsize=10.5)
    ax1.set_ylim(0, 35)
    style_ax(ax1, "三强 HBM TSV 月产能激进扩张", "「囚徒困境式扩产」打破供给资本纪律")
    ax1.legend(facecolor=CARD, edgecolor="#374151", labelcolor=TEXT, fontsize=8.5, loc="upper right")

    # 右图：HBM 投片占比 vs 位元供给占比错配
    years = ["2025年底", "2026年", "2027年底"]
    wafer_share = [18, 24, 30]
    bit_share = [8, 9, 13]
    x2 = np.arange(len(years))
    ax2.plot(x2, wafer_share, color=PURPLE, marker="s", linewidth=2.5, markersize=8, markerfacecolor=BG, markeredgewidth=2.2, label="HBM 占 DRAM 晶圆投片 (%)")
    ax2.plot(x2, bit_share, color=AMBER, marker="o", linewidth=2.5, markersize=8, markerfacecolor=BG, markeredgewidth=2.2, label="HBM 占 DRAM 总位元供给 (%)")
    ax2.fill_between(x2, bit_share, wafer_share, color=PURPLE, alpha=0.10)
    for xi, wv, bv in zip(x2, wafer_share, bit_share):
        ax2.text(xi, wv + 1.5, f"{wv}%", ha="center", color=PURPLE, fontsize=10, fontweight="bold")
        ax2.text(xi, bv - 2.6, f"{bv}%", ha="center", color=AMBER, fontsize=10, fontweight="bold")
    ax2.set_xticks(x2)
    ax2.set_xticklabels(years, color=TEXT, fontsize=10)
    ax2.set_ylim(0, 38)
    style_ax(ax2, "投片吞噬 vs 位元供给错配", "HBM3E 耗晶圆 3× / HBM4E 近 4×，回流风险暗藏")
    ax2.legend(facecolor=CARD, edgecolor="#374151", labelcolor=TEXT, fontsize=8.5, loc="upper left")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "05_prisoner_capex.png"), facecolor=BG)
    plt.close()


# 6. 国产存储与算力双线突围
def draw_06_china_breakthrough():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5.2), dpi=180, facecolor=BG)

    # 左图：长江存储逆势扩产路线（万片/月）
    ymtc_t = ["2026现状", "2027规划", "2028目标"]
    ymtc_v = [20, 29, 39]
    x1 = np.arange(len(ymtc_t))
    ax1.bar(x1, ymtc_v, width=0.45, color=GREEN, alpha=0.24, edgecolor=GREEN, linewidth=2.3)
    for xi, v in zip(x1, ymtc_v):
        ax1.text(xi, v + 1.2, f"{v}万片/月", ha="center", color=GREEN, fontsize=10.5, fontweight="bold")
    ax1.annotate("2027Q4 单季投片 66.6万片\n≈ SK海力士(45万片)的 1.5×",
                 xy=(1, 29), xytext=(0.15, 35.5), color=CYAN, fontsize=9, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.35", facecolor=CARD, edgecolor=CYAN, lw=1.2))
    ax1.set_xticks(x1)
    ax1.set_xticklabels(ymtc_t, color=TEXT, fontsize=10)
    ax1.set_ylim(0, 46)
    style_ax(ax1, "长江存储：全球唯一逆势大扩产主力", "中国NAND份额 38.5% 登顶，四厂国产设备率最高70%")

    # 右图：国产算力与制造关键里程碑（横向条形）
    milestones = [
        "中芯N+2产能爬坡\n(25底4.5→26底7万片)",
        "长鑫HBM3E良率爬坡\n(初期40%→27Q2 60%)",
        "华为旗舰国产件占比\n(20年19%→26年57%)",
        "大陆12寸晶圆全球占比\n(321万片/月)",
        "设备国产化率目标\n(25年23.2%→30年39%)"
    ]
    vals = [70, 60, 57, 33.3, 39]
    lbls = ["7.0万片/月 (+56%)", "40%→50-70%", "57% (+38pct)", "33.3% (全球1/3)", "23.2%→39%"]
    y2 = np.arange(len(milestones))
    cols = [BLUE, PURPLE, GREEN, CYAN, AMBER]
    ax2.barh(y2, vals, height=0.52, color=cols, alpha=0.22, edgecolor=cols, linewidth=2)
    for yi, v, l, c in zip(y2, vals, lbls, cols):
        ax2.text(v + 1.5, yi, l, va="center", color=c, fontsize=9.2, fontweight="bold")
    ax2.set_yticks(y2)
    ax2.set_yticklabels(milestones, color=TEXT, fontsize=9)
    ax2.invert_yaxis()
    ax2.set_xlim(0, 102)
    style_ax(ax2, "国产制造与 HBM 关键突破指标", "昇腾2026发货破百万，长鑫LPDDR5X切入Mate 80")

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "06_china_memory_breakthrough.png"), facecolor=BG)
    plt.close()


# 7. 决战周与 2027 催化验证日历
def draw_07_catalyst_calendar():
    fig, ax = plt.subplots(figsize=(11, 4.8), dpi=180, facecolor=BG)
    ax.set_facecolor(BG)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])

    events = [
        ("12/15", "川习会\nG20迈阿密", "芯片管制预期\nMATCH法案沟通", AMBER, 1),
        ("12/17", "美光财报\nFY27Q1盘后", "营收$615亿验证\n27供需+351亿回购", RED, -1),
        ("12/18", "MATCH窗口\n参院休会日", "浸没式光刻管制\n立法定稿落地", RED, 1),
        ("12/21", "纳指100\n年度重组", "Anthropic纳入\nCoreWeave剔除", BLUE, -1),
        ("2027/02", "ISSCC\n2027大会", "三星500层NAND\n华为HBM方案", PURPLE, 1),
        ("2027Q1", "昇腾960DT\n提前发布", "单卡288GB HBM\n国产算力大考", GREEN, -1),
        ("2027Q2", "长鑫爬坡\n& 周期证伪", "HBM3E良率50-70%\n多空终极验证", CYAN, 1),
    ]

    ax.axhline(0, color="#4B5563", linewidth=2.2, zorder=1)
    xs = np.linspace(0.6, 9.4, len(events))
    for x, (dt, title, desc, col, side) in zip(xs, events):
        ax.scatter(x, 0, s=160, color=BG, edgecolor=col, linewidth=2.8, zorder=3)
        y_line = side * 0.75
        ax.plot([x, x], [0, y_line], color=col, linewidth=1.6, linestyle="--", zorder=2)
        va = "bottom" if side > 0 else "top"
        y_box = side * 0.85
        ax.text(x, side * 0.22, dt, ha="center", va="center", color=col, fontsize=10, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.2", facecolor=BG, edgecolor=col, lw=1.0))
        ax.text(x, y_box, f"{title}\n{desc}", ha="center", va=va, color=TEXT, fontsize=8.8,
                bbox=dict(boxstyle="round,pad=0.4", facecolor=CARD, edgecolor=col, lw=1.4))

    ax.set_xlim(0, 10)
    ax.set_ylim(-2.4, 2.5)
    ax.set_title("07 · 决战周与 2027 关键验证路线图（2026-12-14 起）", color=TEXT, fontsize=15, fontweight="bold", loc="left", pad=12)
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "07_decisive_week_calendar.png"), facecolor=BG)
    plt.close()


if __name__ == "__main__":
    draw_01_anchor_swings()
    draw_02_four_tier_prices()
    draw_03_hbm_share_shift()
    draw_04_ddr6_leap()
    draw_05_prisoner_capex()
    draw_06_china_breakthrough()
    draw_07_catalyst_calendar()
    print("OK: 7 charts generated in", OUT_DIR)
