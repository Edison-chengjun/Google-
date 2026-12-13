# -*- coding: utf-8 -*-
"""生成 Obsidian Canvas（JSON Canvas 1.0 规范）"""
import json, os

FOLDER = "存储日报知识库_20261203"   # 放入 vault 根目录后的相对路径前缀
A = f"{FOLDER}/assets"
OUT = os.path.join(os.path.dirname(__file__), "..", "存储周期全景.canvas")

nodes, edges = [], []


def text(id_, x, y, w, h, t, color=None):
    n = {"id": id_, "type": "text", "x": x, "y": y, "width": w, "height": h, "text": t}
    if color:
        n["color"] = color
    nodes.append(n)


def file(id_, x, y, w, h, path, color=None):
    n = {"id": id_, "type": "file", "x": x, "y": y, "width": w, "height": h, "file": path}
    if color:
        n["color"] = color
    nodes.append(n)


def group(id_, x, y, w, h, label, color):
    nodes.append({"id": id_, "type": "group", "x": x, "y": y, "width": w, "height": h, "label": label, "color": color})


def edge(id_, a, b, fs="bottom", ts="top", label=None, color=None):
    e = {"id": id_, "fromNode": a, "fromSide": fs, "toNode": b, "toSide": ts, "toEnd": "arrow"}
    if label:
        e["label"] = label
    if color:
        e["color"] = color
    edges.append(e)


# ===== 顶部：核心结论 + 主文档 =====
text("hero", 1040, -900, 1600, 420,
     "# 🧠 存储周期全景 · Memory Cycle Map\n\n"
     "## 缺到 2030 ≠ 涨到 2030\n\n"
     "**量**被长协锁死 → **价**的边际调整挤压到现货与下一轮谈判。\n"
     "高端（HBM / 服务器 DDR5 / eSSD）紧缺制度化，消费级被牺牲为燃料。\n\n"
     "> 数据区间 2026-11-18 ~ 12-03 · 27 份日报交叉核验", "1")
file("doc", 2720, -900, 760, 420, f"{FOLDER}/存储周期深度分析_20261203.md")
file("base", -120, -900, 1080, 420, f"{FOLDER}/存储知识库.base")

GW, GH, GAP = 1080, 1540, 120
IW = GW - 80

# 每个分区：(id, 标题, 颜色, 摘要, 主图, 副内容(图 或 文本))
SECTIONS = [
    ("g_price", "① 价格双轨 · Price Dual-Track", "1",
     "### 💵 合约在庆功，现货在退烧\n"
     "- DDR5 16Gb **59.00** 美元，跌破 59（−0.73%）\n"
     "- DDR4 8Gb 窗口内 **−9.3%**，DDR4 对 DDR5 溢价约 26.9%\n"
     "- NAND 现货**三周跌超 20%**，11 月合约 **−8%**（23 个月来第一次）\n\n"
     "**机制**：现货是边际出清价，通常领先合约转负 1–2 个季度",
     f"{A}/01_spot_price.png",
     ("text", "| 日报日期 | DDR5 | DDR4 16G | DDR4 8G |\n|---|---|---|---|\n"
              "| 11/26 | 60.767 | 77.750 | 43.214 |\n| 11/28 | 60.333 | 76.625 | 42.714 |\n"
              "| 12/01 | 60.000 | 76.125 | 42.429 |\n| 12/02 晚 | **59.000** | **74.875** | **41.571** |\n\n"
              "来源：TrendForce 18:10 晚盘")),
    ("g_supply", "② 供给黑洞 · HBM Black Hole", "6",
     "### 🕳️ HBM 吞噬与计划性短缺\n"
     "- HBM 每 bit 耗晶圆约 **3 倍**，良率 50–70%\n"
     "- 投片 **22% → 30%**，容量只有 **9% → 13%**\n"
     "- 库存 **< 10 天**，DRAM 满足率 50–60%\n"
     "- 三星投资增加 2.9 倍，bit 只增加 1.5 倍",
     f"{A}/04_hbm_scissors.png",
     ("text", "### 📜 计划性短缺的三个表现\n1. **长约锁死**：三星五年期覆盖 70%；SK 到 2029 年售罄\n"
              "2. **挤出消费级**：美光退出 Crucial 和移动 NAND\n3. **成本转嫁**：手机 BOM +100 美元；LPDDR 合约 +40%\n\n"
              "> 不是造不出来，而是每一片都名花有主")),
    ("g_comp", "③ 竞争格局 · Competitive Landscape", "5",
     "### 🏆 Q3 DRAM 营收 1,926 亿美元（+24.5%）\n"
     "- 三星 **37.8%**（728 亿美元），HBM4 占 HBM 销售额 60%\n"
     "- SK 海力士 **28.7%**，环比 **+43.4%**，ASP 涨幅第一\n"
     "- 美光 **20.6%**，产能锁定 75%，押金 320 亿美元\n"
     "- 南亚科毛利率 86%，但 11/25 跌停",
     f"{A}/03_dram_share.png",
     ("text", "### ⚠️ 获利创新高 ≠ 股价安全\n台股 11/25 单日跌 **1,926 点（−4.8%）**，南亚科、华邦电、旺宏全部跌停。\n\n"
              "市场交易的是**涨幅收敛**，不是当期利润：估值弹性先于盈利见顶。")),
    ("g_time", "④ 时间轴 · Volume vs Price", "2",
     "### ⏳ 缺到 2030 ≠ 涨到 2030\n"
     "- AMD：部分供应商判断短缺**可能持续到 2030 年**\n"
     "- AMD：2027 年 PC 出货**环比下滑**，给服务器腾出内存\n"
     "- 合约斜率：Q1 +93~98% → **27Q1E +3~8%**\n\n"
     "**量的拐点在 2030 年前后，价的拐点在 27Q1**",
     f"{A}/06_divergence.png",
     ("file", f"{A}/02_contract_slope.png")),
    ("g_china", "⑤ 中国视角 · China Memory", "4",
     "### 🇨🇳 份额翻倍，三道窄门\n"
     "- 长鑫 DRAM **5% → 10%**，年底产能 35 万片/月\n"
     "- 长存 NAND **11% → 14%**，年底产能 20 万片/月\n"
     "- 中芯 N+2 缺口 **160 万颗**；HBM3 良率约 25%\n"
     "- 确定性排序：设备材料 > 封装 > 代工 > HBM",
     f"{A}/05_china_share.png",
     ("text", "### 🛡️ MATCH 法案\n管制可能扩到浸润式 DUV、低温刻蚀和**维保**；荷兰抵制。\n\n"
              "对国产设备是**净利好**，但真空阀门交期 16–18 个月 → **有订单不等于有收入**\n\n"
              "设备国产化率：21% → 26% → 43%")),
    ("g_watch", "⑥ 验证与风险 · Catalysts & Risks", "3",
     "### 🎯 未来 30 天要验证的事\n"
     "- **12/9–10 美光 FY27Q1**：毛利率 < 86% 视为裂缝\n"
     "- **DDR5 能否收回 60**：12 月中旬前\n"
     "- **12 月中旬 NDAA**：MATCH 是否纳入\n"
     "- 12/11 台积电营收 · 12/16 IEDM · 12/18 A150",
     f"{A}/07_catalyst_calendar.png",
     ("text", "### 🚨 风险矩阵\n| 风险 | 概率 | 影响 |\n|---|---|---|\n| 口径风险 | 高 | 中 |\n"
              "| 利率（10 年期美债约 5.06%） | 高 | 高 |\n| 需求反噬 | 中 | 高 |\n| 2028 年供给释放 | 中 | 高 |\n| 管制升级 | 中 | 中 |")),
]

for i, (gid, label, color, summary, img, extra) in enumerate(SECTIONS):
    col, row = i % 3, i // 3
    gx = col * (GW + GAP)
    gy = row * (GH + GAP)
    group(gid, gx, gy, GW, GH, label, color)
    text(f"{gid}_sum", gx + 40, gy + 50, IW, 360, summary, color)
    file(f"{gid}_img", gx + 40, gy + 430, IW, 560, img)
    if extra[0] == "file":
        file(f"{gid}_ext", gx + 40, gy + 1010, IW, 490, extra[1])
    else:
        text(f"{gid}_ext", gx + 40, gy + 1010, IW, 490, extra[1], color)

# ===== 底部：结论 =====
by = 2 * (GH + GAP) + 40
text("conclusion", 0, by, 3 * GW + 2 * GAP, 420,
     "# ✅ 三个明确判断 · Takeaways\n\n"
     "1. **不要拿\"缺货到 2030\"去追高存储股**：它是量的判断，靠牺牲消费级来维持\n"
     "2. **NAND 已进入绝对价格下跌**：杀伤顺序是模组厂 → 主控 → 原厂\n"
     "3. **国产算力进入供应分配阶段**：胜负取决于产能、良率、HBM，不取决于需求\n\n"
     "> 2027H2 是高端紧缺和消费级降温的收敛窗口", "4")

# ===== 连线：因果逻辑 =====
edge("e1", "hero", "g_comp", "bottom", "top", "总览")
edge("e2", "hero", "g_price", "left", "top", "价格面", "1")
edge("e3", "hero", "g_supply", "bottom", "top", "供给面", "6")
edge("e4", "base", "g_price", "bottom", "top", "节点管理")
edge("e5", "doc", "hero", "left", "right", "母文档")
edge("e6", "g_supply", "g_price", "left", "right", "HBM 挤出 → 消费级降温", "6")
edge("e7", "g_supply", "g_comp", "right", "left", "高端紧缺 → 原厂获利", "5")
edge("e8", "g_price", "g_time", "bottom", "top", "现货领先合约", "2")
edge("e9", "g_comp", "g_watch", "bottom", "top", "美光财报验证", "3")
edge("e10", "g_supply", "g_china", "bottom", "top", "HBM 是国产短板", "4")
edge("e11", "g_time", "g_china", "right", "left", "长鑫扩产加速再平衡")
edge("e12", "g_china", "g_watch", "right", "left", "MATCH 表决", "3")
edge("e13", "g_time", "conclusion", "bottom", "top", "量价背离", "2")
edge("e14", "g_china", "conclusion", "bottom", "top")
edge("e15", "g_watch", "conclusion", "bottom", "top")

with open(OUT, "w", encoding="utf-8") as f:
    json.dump({"nodes": nodes, "edges": edges}, f, ensure_ascii=False, indent="\t")
print("nodes", len(nodes), "edges", len(edges))
