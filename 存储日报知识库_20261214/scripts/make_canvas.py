# -*- coding: utf-8 -*-
"""
生成《存储周期全景.canvas》（JSON Canvas 1.0 规范）
布局：顶部三联总览（Base过滤器 + HERO核心结论 + 深度分析MD）
     中部 3x2 六大彩色分区（每区均含摘要卡 + 高清可视化配图 + 关键数据/节点卡）
     底部三大行动结论横幅
"""
import json
import os

OUT_PATH = r"D:\workbuddy\workbuddy\存储日报知识库_20261214\存储周期全景.canvas"
BASE_DIR = "存储日报知识库_20261214"

nodes = [
    # ==================== 顶部总览区 (y = -880) ====================
    {
        "id": "top-base",
        "type": "file",
        "file": f"{BASE_DIR}/存储知识库.base",
        "x": -1800,
        "y": -880,
        "width": 1080,
        "height": 740,
        "color": "5"
    },
    {
        "id": "top-hero",
        "type": "text",
        "x": -540,
        "y": -880,
        "width": 1080,
        "height": 740,
        "color": "6",
        "text": (
            "# 🧠 存储芯片周度全景（2026-12-08 ~ 12-14）\n\n"
            "> **核心总命题：两条主线成型 · 定价权再分配 · 决战周前夜**\n\n"
            "### 1. 双内存主线成型（DDR6 + HBM）\n"
            "- 12/14 JEDEC 首披 **DDR6 初步规格**：起步 **12800→14400MT/s**、总线 **96DQ (+50%)**、单晶粒 **128Gb (×2)**、长度缩至 **74mm**。\n"
            "- 与 HBM 构成 **「训练（HBM）+ 推理（DDR6）」** 双主线，非替代关系。\n\n"
            "### 2. HBM 格局从「一超」转向「三足」\n"
            "- Counterpoint 2026Q3：SK海力士 **56%→44%**、三星 **23%→35%**、美光 **21%**。\n"
            "- 海力士领先优势从 **33pct 骤缩至 9pct**，叠加三强囚徒困境扩产，定价权向寡头议价过渡。\n\n"
            "### 3. 四层价格撕裂 & 决战周定调\n"
            "- 11月 128Gb MLC NAND **-8.0%** 终结 23 月连涨；DDR4 30日 **-11.19%**；但 HBM3E ($2,102) 与 eSSD ($4,682) 坚挺。\n"
            "- **12/15 川习会 · 12/17 美光财报 · 12/18 MATCH 窗口关闭**三大硬节点决定 2027 方向。"
        )
    },
    {
        "id": "top-report",
        "type": "file",
        "file": f"{BASE_DIR}/存储周度深度分析_20261214.md",
        "x": 720,
        "y": -880,
        "width": 1080,
        "height": 740,
        "color": "4"
    },

    # ==================== 第一行：3 大核心分区 (y = 0) ====================
    # 分区 1：市场定价锚五次摆动（红 color 1）
    {
        "id": "grp-anchor",
        "type": "group",
        "label": "① 市场定价锚五次摆动 · 仓位修复非出清",
        "x": -1800,
        "y": 0,
        "width": 1080,
        "height": 1540,
        "color": "1"
    },
    {
        "id": "anchor-text",
        "type": "text",
        "x": -1760,
        "y": 50,
        "width": 1000,
        "height": 360,
        "color": "1",
        "text": (
            "## 🔴 5 交易日定价锚 5 度切换\n"
            "- **12/07-08 见顶论**：伯恩斯坦砍美光 TP 42% ($1300→$760)，费半 -3.96%\n"
            "- **12/09 业绩+回购**：博通 AI 指引 $1,250 亿 + 美光 $351.6 亿回购松绑，美光 **+11.11%**\n"
            "- **12/10 融资失速**：Nscale 暂停 $450 亿园区 + 英伟达担保敞口 **$1,180 亿**\n"
            "- **12/12-13 修复**：美光暗盘 **$770.95**，但三星+海力士占 KOSPI 跌破 45% (**44.60%**)"
        )
    },
    {
        "id": "anchor-img",
        "type": "file",
        "file": f"{BASE_DIR}/assets/01_anchor_swings.png",
        "x": -1760,
        "y": 440,
        "width": 1000,
        "height": 540
    },
    {
        "id": "anchor-sub",
        "type": "text",
        "x": -1760,
        "y": 1010,
        "width": 1000,
        "height": 480,
        "text": (
            "### 关联原子节点与外资反向信号\n"
            "- 7月以来外资净卖海力士 **44.65 万亿**、三星 **17.98 万亿**韩元\n"
            "- 彭博砍新云厂 2027-30 Capex **$5,160 亿 (-40%)**，但谷歌 26-28 Capex 仍达 1980/3200/3700 亿\n"
            "- 核心关联：[[定价锚五次摆动]] · [[AI融资失速与担保敞口]] · [[博通1250亿AI指引]]\n\n"
            "> 只要风险未传导至一线超大规模云厂商 Capex，需求端尚未证伪。"
        )
    },

    # 分区 2：存储四层价格撕裂（橙 color 2）
    {
        "id": "grp-price",
        "type": "group",
        "label": "② 存储四层价格撕裂 · 高端坚挺 vs 消费反转",
        "x": -540,
        "y": 0,
        "width": 1080,
        "height": 1540,
        "color": "2"
    },
    {
        "id": "price-text",
        "type": "text",
        "x": -500,
        "y": 50,
        "width": 1000,
        "height": 360,
        "color": "2",
        "text": (
            "## 🟠 11月 NAND 合约 23 个月首跌，四层格局定型\n"
            "- **第一层 HBM3E-36G**：$2,102 持稳（美国云厂 AI 内存库存仅 **~10 天**）\n"
            "- **第二层 eSSD-30T**：$4,682，30日 **+12.72%** / 同比 +165%\n"
            "- **第三层 通用 DRAM**：DDR5 30日 -1.69%，DDR4 30日 **-11.19%**\n"
            "- **第四层 消费 NAND**：128Gb MLC 11月合约 **$28.2 (-8.0%)** 终结 23 月连涨"
        )
    },
    {
        "id": "price-img",
        "type": "file",
        "file": f"{BASE_DIR}/assets/02_four_tier_prices.png",
        "x": -500,
        "y": 440,
        "width": 1000,
        "height": 540
    },
    {
        "id": "price-sub",
        "type": "text",
        "x": -500,
        "y": 1010,
        "width": 1000,
        "height": 480,
        "text": (
            "### 华尔街多空极端分歧\n"
            "| 阵营 | 核心观点 |\n"
            "|---|---|\n"
            "| **伯恩斯坦 / 法巴** | NAND 6月/DRAM 12月见顶；供需平衡提前至 **2027年中** |\n"
            "| **美银 / WSTS** | 2030前无下行（2030市场 $2.1万亿）；WSTS上修 2027 增速至 **50%** |\n\n"
            "- 关联节点：[[NAND合约23月首跌]] · [[存储四层分化格局]]"
        )
    },

    # 分区 3：HBM 竞争格局迁移（青 color 5）
    {
        "id": "grp-hbm",
        "type": "group",
        "label": "③ HBM 三足均势迁移 · 定价权再分配",
        "x": 720,
        "y": 0,
        "width": 1080,
        "height": 1540,
        "color": "5"
    },
    {
        "id": "hbm-text",
        "type": "text",
        "x": 760,
        "y": 50,
        "width": 1000,
        "height": 360,
        "color": "5",
        "text": (
            "## 🔵 海力士领先优势由 33pct 骤缩至 9pct\n"
            "- **SK海力士**：56% → **44% (-12pct)**；M15X 扩产 + **HBM4E 12hi 送样** + iHBM 热阻降 30%\n"
            "- **三星电子**：23% → **35% (+12pct)**；HBM4 放量 + 500层+ V11 NAND 研发成功\n"
            "- **美光科技**：维持 **21%**；12/17 财报与 $351.6 亿回购验证\n"
            "- **关键算术**：全球 HBM 销售额增速 >27.3% 海力士收入仍增，但大客户议价空间扩大"
        )
    },
    {
        "id": "hbm-img",
        "type": "file",
        "file": f"{BASE_DIR}/assets/03_hbm_share_shift.png",
        "x": 760,
        "y": 440,
        "width": 1000,
        "height": 540
    },
    {
        "id": "hbm-sub",
        "type": "text",
        "x": 760,
        "y": 1010,
        "width": 1000,
        "height": 480,
        "text": (
            "### 2026Q3 全球份额全貌（Counterpoint）\n"
            "- **DRAM 总份额**：三星 38% · SK海力士 29% · 美光 21% · **长鑫 9%**\n"
            "- **NAND 总份额**：三星 28% · 海力士 19% · 铠侠 15%（超美光）· 美光 14% · **长江存储 13%**\n"
            "- 关联节点：[[HBM三足均势迁移]] · [[三星500层NAND与HBM反击]] · [[SK海力士M15X与HBM4E]]"
        )
    },

    # ==================== 第二行：3 大结构与催化分区 (y = 1720) ====================
    # 分区 4：DDR6 技术新主线（紫 color 6）
    {
        "id": "grp-ddr6",
        "type": "group",
        "label": "④ DDR6 技术新主线 · AI 推理与降显存共振",
        "x": -1800,
        "y": 1720,
        "width": 1080,
        "height": 1540,
        "color": "6"
    },
    {
        "id": "ddr6-text",
        "type": "text",
        "x": -1760,
        "y": 1770,
        "width": 1000,
        "height": 360,
        "color": "6",
        "text": (
            "## 🟣 JEDEC 12/14 首披 DDR6 初步规格\n"
            "- **速率**：RDIMM 起步 **12,800 → 14,400 MT/s**（较 DDR5 上限 +56.5%）\n"
            "- **架构**：总线 **64 → 96 DQ (+50%)**，单晶粒 **128Gb 翻倍**，模块 **133 → 74mm**\n"
            "- **节奏**：美光 1δ 节点目标 **2027H2 爬坡**，全行业 **2028–2029 商用**\n"
            "- **协同**：MiniMax MFlashKV 全国产 SSD 方案降本 **99.4%**，推理侧寻找低成本大容量"
        )
    },
    {
        "id": "ddr6-img",
        "type": "file",
        "file": f"{BASE_DIR}/assets/04_ddr6_vs_ddr5_hbm.png",
        "x": -1760,
        "y": 2160,
        "width": 1000,
        "height": 540
    },
    {
        "id": "ddr6-sub",
        "type": "text",
        "x": -1760,
        "y": 2730,
        "width": 1000,
        "height": 480,
        "text": (
            "### 内存分工框架演进\n"
            "- **HBM**：AI 训练（极致带宽天花板，2.5D/3D 堆叠）\n"
            "- **DDR6**：AI 推理、代理式 AI、数据库（高密度低成本下限）\n"
            "- **eSSD / HBF**：上下文缓存卸载与海量向量库（SK海力士+闪迪推 HBF 标准）\n"
            "- 关联节点：[[DDR6初步规格披露]] · [[MiniMax降显存依赖99.4%]]"
        )
    },

    # 分区 5：囚徒困境扩产与供给反噬（黄 color 3）
    {
        "id": "grp-capex",
        "type": "group",
        "label": "⑤ 囚徒困境式扩产 · 供给纪律瓦解风险",
        "x": -540,
        "y": 1720,
        "width": 1080,
        "height": 1540,
        "color": "3"
    },
    {
        "id": "capex-text",
        "type": "text",
        "x": -500,
        "y": 1770,
        "width": 1000,
        "height": 360,
        "color": "3",
        "text": (
            "## 🟡 三强 HBM TSV 激进扩产与晶圆回流风险\n"
            "- **三星**：TSV 月产能 **18万 → 28万片 (+55.6%)**\n"
            "- **SK海力士**：**20万 → 26万片 (+30%)**，19万亿韩元建 P&T7 封装厂\n"
            "- **美光**：2026底翻倍至 **10万片**；收到客户保证金 **$127.5 亿**（占 Capex 41.5%）\n"
            "- **反噬链**：HBM 占 2027 投片 **30%** 但位元仅 **13%**；英伟达+谷歌占需求 **73%**"
        )
    },
    {
        "id": "capex-img",
        "type": "file",
        "file": f"{BASE_DIR}/assets/05_prisoner_capex.png",
        "x": -500,
        "y": 2160,
        "width": 1000,
        "height": 540
    },
    {
        "id": "capex-sub",
        "type": "text",
        "x": -500,
        "y": 2730,
        "width": 1000,
        "height": 480,
        "text": (
            "### 供给侧证伪触发器\n"
            "1. **单卡搭载下调**：若 Rubin Ultra 由 384GB 降至 288GB，HBM 需求骤降 **-25%**\n"
            "2. **机房交付瓶颈**：美国数据中心仅约 **72%** 按期投产\n"
            "3. **设备支出飙升**：SEMI 估 2026 DRAM 设备支出 **+39% 至 $388 亿**\n"
            "- 关联节点：[[囚徒困境式扩产]] · [[HBM反噬传导链]]"
        )
    },

    # 分区 6：国产双线突围与决战周验证（绿 color 4）
    {
        "id": "grp-china",
        "type": "group",
        "label": "⑥ 国产双线突围 & 决战周三大硬节点",
        "x": 720,
        "y": 1720,
        "width": 1080,
        "height": 1540,
        "color": "4"
    },
    {
        "id": "china-text",
        "type": "text",
        "x": 760,
        "y": 1770,
        "width": 1000,
        "height": 340,
        "color": "4",
        "text": (
            "## 🟢 国产链「软硬并进」直面地缘大考\n"
            "- **昇腾百万发货** + 中芯 N+2 良率越过 **40%**（爬向 7 万片/月）\n"
            "- **长鑫**：HBM3E 初期良率 **40%**，LPDDR5X 入 Mate 80，**惠普评估采购**\n"
            "- **长江存储**：月产能 **20万→39万片**，中国份额 **38.5%**，四厂国产设备率 70%\n"
            "- **双向博弈**：美 MATCH 法案 (12/18窗口) vs 中方 3D NAND 键合出口限制"
        )
    },
    {
        "id": "china-img",
        "type": "file",
        "file": f"{BASE_DIR}/assets/06_china_memory_breakthrough.png",
        "x": 760,
        "y": 2130,
        "width": 1000,
        "height": 520
    },
    {
        "id": "calendar-img",
        "type": "file",
        "file": f"{BASE_DIR}/assets/07_decisive_week_calendar.png",
        "x": 760,
        "y": 2680,
        "width": 1000,
        "height": 540
    },

    # ==================== 底部行动结论横幅 (y = 3420) ====================
    {
        "id": "bottom-conclusion",
        "type": "text",
        "x": -1800,
        "y": 3420,
        "width": 3600,
        "height": 380,
        "color": "4",
        "text": (
            "# ✅ 三个明确产业判断与配置纪律（2026-12-14 定调）\n\n"
            "| 维度 | 核心判断 | 关键跟踪锚 |\n"
            "|---|---|---|\n"
            "| **1. 确定性排序** | **设备与材料 > 先进封装 > 晶圆代工 > 国产 HBM > 纯消费现货模组**（DDR6 与 500层 NAND 均抬升刻蚀/沉积价值量） | SEMI $388亿 DRAM 设备支出 · 长江存储四厂 70% 国产设备率 |\n"
            "| **2. 海外链节奏** | 区分「一线超大规模云厂（博通 $1,250 亿指引）」与「二线新云厂融资失速」；**12/18 美光电话会前忌重仓赌单一叙事** | 12/17 美光 FY27Q1 2027 供需表述 & $351.6 亿回购节奏 |\n"
            "| **3. 国产链总闸门** | 需求与软件定义权已兑现（昇腾百万 + MFlashKV 降本 99.4%），下一阶段胜负手在 **中芯 N+2 与长鑫 HBM3E 良率爬坡** | 12/15 川习会 · 12/18 MATCH 定稿 · 2027Q1 昇腾 960DT (288GB HBM) |"
        )
    }
]

edges = [
    # 顶部总览向下分发
    {"id": "e1", "fromNode": "top-hero", "fromSide": "bottom", "toNode": "grp-anchor", "toSide": "top", "label": "情绪与估值映射", "color": "1"},
    {"id": "e2", "fromNode": "top-hero", "fromSide": "bottom", "toNode": "grp-price", "toSide": "top", "label": "四层价格撕裂", "color": "2"},
    {"id": "e3", "fromNode": "top-hero", "fromSide": "bottom", "toNode": "grp-hbm", "toSide": "top", "label": "HBM份额再分配", "color": "5"},
    {"id": "e4", "fromNode": "top-base", "fromSide": "right", "toNode": "top-hero", "toSide": "left", "label": "18节点实时驱动"},
    {"id": "e5", "fromNode": "top-hero", "fromSide": "right", "toNode": "top-report", "toSide": "left", "label": "深度研报全文"},

    # 第一行横向因果
    {"id": "e6", "fromNode": "grp-price", "fromSide": "left", "toNode": "grp-anchor", "toSide": "right", "label": "NAND首跌触发见顶论", "color": "1"},
    {"id": "e7", "fromNode": "grp-hbm", "fromSide": "left", "toNode": "grp-price", "toSide": "right", "label": "高端配额 vs 消费降温", "color": "2"},

    # 跨行纵向因果
    {"id": "e8", "fromNode": "grp-anchor", "fromSide": "bottom", "toNode": "grp-ddr6", "toSide": "top", "label": "寻找AI推理新成长锚", "color": "6"},
    {"id": "e9", "fromNode": "grp-price", "fromSide": "bottom", "toNode": "grp-capex", "toSide": "top", "label": "高毛利诱发激进扩产", "color": "3"},
    {"id": "e10", "fromNode": "grp-hbm", "fromSide": "bottom", "toNode": "grp-capex", "toSide": "top", "label": "三足竞争打破资本纪律", "color": "3"},
    {"id": "e11", "fromNode": "grp-hbm", "fromSide": "bottom", "toNode": "grp-china", "toSide": "top", "label": "国产HBM追赶与国际采购松动", "color": "4"},

    # 第二行横向因果
    {"id": "e12", "fromNode": "grp-ddr6", "fromSide": "right", "toNode": "grp-capex", "toSide": "left", "label": "推理分流缓解纯HBM单点依赖", "color": "6"},
    {"id": "e13", "fromNode": "grp-capex", "fromSide": "right", "toNode": "grp-china", "toSide": "left", "label": "长江存储逆势扩产改写2028供给", "color": "4"},

    # 汇聚至底部结论
    {"id": "e14", "fromNode": "grp-ddr6", "fromSide": "bottom", "toNode": "bottom-conclusion", "toSide": "top", "label": "抬升设备材料需求", "color": "6"},
    {"id": "e15", "fromNode": "grp-capex", "fromSide": "bottom", "toNode": "bottom-conclusion", "toSide": "top", "label": "警惕2027H2供给反噬", "color": "3"},
    {"id": "e16", "fromNode": "grp-china", "fromSide": "bottom", "toNode": "bottom-conclusion", "toSide": "top", "label": "决战周验证与国产替代", "color": "4"}
]

canvas_data = {"nodes": nodes, "edges": edges}

os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(canvas_data, f, ensure_ascii=False, indent=2)

print(f"OK: Canvas generated -> {OUT_PATH} ({len(nodes)} nodes, {len(edges)} edges)")
