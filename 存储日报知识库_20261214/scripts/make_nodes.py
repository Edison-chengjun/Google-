# -*- coding: utf-8 -*-
"""
批量生成《存储日报知识库_20261214》的 18 个 Obsidian 原子节点笔记
每个节点均含标准化 YAML Frontmatter，直接被《存储知识库.base》数据库过滤器读取
"""
import os

OUT_DIR = r"D:\workbuddy\workbuddy\存储日报知识库_20261214\节点"
os.makedirs(OUT_DIR, exist_ok=True)

NODES = [
    {
        "filename": "DDR6初步规格披露.md",
        "type": "技术",
        "track": "DRAM",
        "signal": "利多",
        "importance": 5,
        "value": "12800-14400MT/s · 96DQ · 128Gb · 74mm",
        "threshold": "2027H2美光1δ量产爬坡与规范定稿",
        "status": "跟踪中",
        "next_check": "2027-06-30",
        "image": "assets/04_ddr6_vs_ddr5_hbm.png",
        "tags": ["存储", "DRAM", "DDR6", "AI推理"],
        "summary": "2026年12月14日08:00，JEDEC 首次披露 DDR6 初步规格：RDIMM 起步 12800MT/s、延伸至 14400MT/s，数据总线从 64DQ 拓宽至 96DQ（+50%），单晶粒密度翻倍至 128Gb，模块长度由 133mm 压缩至 74mm。",
        "mechanism": "DDR6 并非替代 HBM，而是与 HBM 构成「训练（HBM）+ 推理/代理式 AI（DDR6）」双内存主线。商用窗口落在 2028–2029 年，通用 DRAM 正式步入 AI 定义的新周期。",
        "links": ["[[HBM三足均势迁移]]", "[[美光FY27Q1财报决战]]", "[[存储周度深度分析_20261214]]"]
    },
    {
        "filename": "HBM三足均势迁移.md",
        "type": "机制",
        "track": "HBM",
        "signal": "中性",
        "importance": 5,
        "value": "海力士44%(-12) / 三星35%(+12) / 美光21%",
        "threshold": "海力士领先优势跌破10pct（现9pct）",
        "status": "已触发",
        "next_check": "2026-12-18",
        "image": "assets/03_hbm_share_shift.png",
        "tags": ["存储", "HBM", "竞争格局", "定价权"],
        "summary": "Counterpoint Research 最新数据显示，全球 HBM 销售额份额由 2025Q3 到 2026Q3 发生剧烈迁移：SK海力士 56%→44%，三星 23%→35%，美光维持 21%，海力士领先三星优势从 33pct 骤缩至 9pct。",
        "mechanism": "份额下降不等于收入下降（全球 HBM 营收增速超 27.3% 即可对冲），但标志 HBM 正由「一超卖方配额市场」转向「三足寡头议价市场」，大客户议价空间扩大。",
        "links": ["[[囚徒困境式扩产]]", "[[SK海力士M15X与HBM4E]]", "[[三星500层NAND与HBM反击]]"]
    },
    {
        "filename": "美光FY27Q1财报决战.md",
        "type": "事件",
        "track": "财报",
        "signal": "中性",
        "importance": 5,
        "value": "指引营收$615亿±15亿 · GM 86.25% · EPS $38.15",
        "threshold": "2027供需表述 + HBM4锁价 + 351.6亿回购节奏",
        "status": "待验证",
        "next_check": "2026-12-18",
        "image": "assets/07_decisive_week_calendar.png",
        "tags": ["存储", "美光", "财报", "决战周"],
        "summary": "美东 12/17 盘后（北京 12/18 05:30 电话会），美光发布 FY27Q1 财报。市场一致预期营收约 618–619.8 亿美元（同比+354%），高增长几成明牌，真正定价变量在 2027 年供需指引与 NAND 首跌回应。",
        "mechanism": "若管理层继续上调 2027 指引，意味着 AI 服务器对 DRAM 的挤出仍在；若对下半年价格转向谨慎，将强化伯恩斯坦「6–12个月见顶」预期。",
        "links": ["[[美光351亿回购松绑]]", "[[NAND合约23月首跌]]", "[[定价锚五次摆动]]"]
    },
    {
        "filename": "NAND合约23月首跌.md",
        "type": "指标",
        "track": "NAND",
        "signal": "利空",
        "importance": 5,
        "value": "128Gb MLC 11月合约 $28.2 (-8.0% MoM)",
        "threshold": "2027Q1整体合约价是否跌超 -5%",
        "status": "已触发",
        "next_check": "2026-12-31",
        "image": "assets/02_four_tier_prices.png",
        "tags": ["存储", "NAND", "价格拐点", "利空"],
        "summary": "DRAMeXchange 显示，2026年11月主流 128Gb MLC NAND 合约价环比下跌 8.0%（$30.61→$28.17/$28.2），终结自 2024 年 12 月以来连续 23 个月上涨；消费级 TLC-512G 现货日跌超 8%。",
        "mechanism": "消费级 NAND 率先进入价格反转，但企业级 eSSD-30T 仍报 $4,682（30日+12.72%、同比+165%），印证行业是「消费降温 vs AI 高端坚挺」的结构撕裂。",
        "links": ["[[存储四层分化格局]]", "[[长江存储逆势扩产39万片]]"]
    },
    {
        "filename": "存储四层分化格局.md",
        "type": "机制",
        "track": "价格",
        "signal": "中性",
        "importance": 4,
        "value": "HBM3E $2,102 / eSSD $4,682 / DDR5 $56.89 / DDR4 $41.16",
        "threshold": "eSSD 30日涨幅转负或 HBM 现货跌破 $2,000",
        "status": "跟踪中",
        "next_check": "2026-12-25",
        "image": "assets/02_four_tier_prices.png",
        "tags": ["存储", "价格", "分化", "MemoryIndex"],
        "summary": "MemoryIndex 12/13 综合 8 合约篮子 30 日 +3.49%、同比 +318.61%，但内部清晰裂变为四层：① HBM3E 紧平衡；② eSSD 偏紧；③ DDR5/DDR4 通用走弱（DDR4 30日-11.19%）；④ 消费 NAND 明确下跌。",
        "mechanism": "美国大型云厂商 AI 内存库存仅约 10 天，支撑前两层高位；而消费电子需求乏力与年末去库压制后两层。纯现货模组厂盈利承压最直接。",
        "links": ["[[NAND合约23月首跌]]", "[[HBM反噬传导链]]"]
    },
    {
        "filename": "定价锚五次摆动.md",
        "type": "机制",
        "track": "市场",
        "signal": "中性",
        "importance": 4,
        "value": "12/07-12/13 5交易日定价锚5度切换",
        "threshold": "三星+海力士占KOSPI比重重回45%上方",
        "status": "跟踪中",
        "next_check": "2026-12-18",
        "image": "assets/01_anchor_swings.png",
        "tags": ["存储", "市场情绪", "估值", "KOSPI"],
        "summary": "本周存储股定价逻辑在 5 个交易日内剧烈迁移：见顶时点（伯恩斯坦）→ AI Capex ROI（彭博/美银）→ 业绩与回购（博通+美光+11.11%）→ 融资失速（Nscale/英伟达担保）→ 供给纪律瓦解（囚徒困境扩产）。",
        "mechanism": "截至 12/11，三星与海力士合计市值占 KOSPI 比重跌破 45%（44.596%，7个月新低），7月以来外资合计净卖出超 62.6 万亿韩元。周末暗盘反弹被机构定性为「仓位修复而非风险出清」。",
        "links": ["[[AI融资失速与担保敞口]]", "[[博通1250亿AI指引]]", "[[美光FY27Q1财报决战]]"]
    },
    {
        "filename": "囚徒困境式扩产.md",
        "type": "机制",
        "track": "供给",
        "signal": "利空",
        "importance": 5,
        "value": "三星TSV +55.6% / 海力士 +30% / 美光翻倍",
        "threshold": "2027年DRAM设备支出是否继续上修超$388亿",
        "status": "预警中",
        "next_check": "2027-01-31",
        "image": "assets/05_prisoner_capex.png",
        "tags": ["存储", "供给", "扩产", "利空"],
        "summary": "三大原厂在长协预付款（美光收到127.5亿保证金占Capex 41.5%、英伟达供应承诺半年飙至3900亿）助推下启动激进扩产：三星 HBM TSV 18万→28万片，海力士 20万→26万片，美光翻倍至 10万片。",
        "mechanism": "单体理性导致集体非理性：当三家在 2027–2028 年同步释放产能且均能大批量交付 HBM4 时，供给侧资本纪律瓦解将率先在价格与毛利率上兑现。",
        "links": ["[[HBM三足均势迁移]]", "[[HBM反噬传导链]]"]
    },
    {
        "filename": "HBM反噬传导链.md",
        "type": "机制",
        "track": "HBM",
        "signal": "利空",
        "importance": 4,
        "value": "HBM耗晶圆3x-4x · 投片占30% vs 位元仅13%",
        "threshold": "Rubin Ultra单卡HBM是否由384GB降至288GB(-25%)",
        "status": "跟踪中",
        "next_check": "2027-03-31",
        "image": "assets/05_prisoner_capex.png",
        "tags": ["存储", "HBM", "供给反噬", "利空"],
        "summary": "HBM3E 耗 12 寸晶圆为通用 DDR 的 3 倍、HBM4E 近 4 倍；到 2027 年底 HBM 占 DRAM 投片达 30%，但仅占总位元供给 13%。同时英伟达（42%）+谷歌（31%）占 2027 全球 HBM 需求 73%。",
        "mechanism": "一旦大客户单卡配置下调或美国数据中心交付延迟（仅约72%按期投产）导致 HBM 增速低于产能释放，兼容晶圆将回流通用 DRAM，引发二次价格反噬。",
        "links": ["[[囚徒困境式扩产]]", "[[AI融资失速与担保敞口]]"]
    },
    {
        "filename": "AI融资失速与担保敞口.md",
        "type": "事件",
        "track": "宏观",
        "signal": "利空",
        "importance": 5,
        "value": "Nscale暂停$450亿园区 · 英伟达担保敞口$1,180亿",
        "threshold": "超大规模云厂商2027 Capex指引是否下修",
        "status": "预警中",
        "next_check": "2027-01-30",
        "image": "assets/01_anchor_swings.png",
        "tags": ["存储", "AI融资", "风险", "利空"],
        "summary": "Nscale 因项目融资未足额到位暂停 450 亿美元 Anthropic 算力园区；英伟达 10-Q 披露担保项下最大潜在敞口升至 1,180 亿美元；彭博下调新云厂商 2027–2030 Capex 预测 5,160 亿美元（-40%）。",
        "mechanism": "高盛称此为「供应商背书式 AI 融资失速的首个可见信号」。但需区分二线新云厂商与一线超大规模云厂商（谷歌 2026–28 Capex 仍达 1980/3200/3700 亿美元）。",
        "links": ["[[博通1250亿AI指引]]", "[[定价锚五次摆动]]"]
    },
    {
        "filename": "博通1250亿AI指引.md",
        "type": "事件",
        "track": "AI算力",
        "signal": "利多",
        "importance": 4,
        "value": "全年AI收入指引上调至$1,250亿 · Q1同比+200%+",
        "threshold": "ASIC大客户订单持续性",
        "status": "已验证",
        "next_check": "2027-03-05",
        "image": "assets/01_anchor_swings.png",
        "tags": ["存储", "博通", "AI算力", "利多"],
        "summary": "博通 Q4 AI 半导体收入 223 亿美元（+245%），Q1 指引 260 亿美元（+200%+），全年 AI 收入指引由 1,150 亿上调至 1,250 亿美元，直接证伪「头部 AI 资本开支全面崩塌」的极端悲观叙事。",
        "mechanism": "谷歌 TPU 等定制 ASIC 需求爆发，是 2027 年全球 HBM 需求第二大支柱（谷歌占比 31%），直接对冲新云厂商融资放缓冲击。",
        "links": ["[[AI融资失速与担保敞口]]", "[[HBM反噬传导链]]"]
    },
    {
        "filename": "美光351亿回购松绑.md",
        "type": "公司",
        "track": "公司",
        "signal": "利多",
        "importance": 4,
        "value": "授权提至$351.6亿 · 上季FCF $332亿",
        "threshold": "FY27Q1电话会披露首季实际回购金额",
        "status": "待验证",
        "next_check": "2026-12-18",
        "image": "assets/07_decisive_week_calendar.png",
        "tags": ["存储", "美光", "回购", "利多"],
        "summary": "12月9日美光《芯片法案》补贴协议满两周年，前两年回购禁令到期。董事会将回购授权提高至 351.6 亿美元并与 FCF 挂钩（上季调整后 FCF 高达 332 亿美元）。",
        "mechanism": "强自由现金流叠加巨额回购（Melius 估 FY27 潜在空间 910–1300 亿美元），在存储估值跌至 3–4x Forward EPS 时构筑强劲的股东回报底部。",
        "links": ["[[美光FY27Q1财报决战]]"]
    },
    {
        "filename": "三星500层NAND与HBM反击.md",
        "type": "公司",
        "track": "公司",
        "signal": "利多",
        "importance": 4,
        "value": "HBM份额35%(+12pct) · 500层+ V11 NAND研发成功",
        "threshold": "ISSCC 2027展示V11细节与HBM4长协比例达60-70%",
        "status": "跟踪中",
        "next_check": "2027-02-15",
        "image": "assets/03_hbm_share_shift.png",
        "tags": ["存储", "三星", "HBM4", "NAND"],
        "summary": "三星 Q3 HBM 份额暴增 12pct 至 35%，Q3 DRAM 总份额 38% 居首；同时研发成功 500 层+ V11 3D NAND（单颗 1.5Tb、密度 42Gb/mm²、理论成本降 33%），并将 DDR6 列为下一代服务器主线。",
        "mechanism": "三星在 HBM4 追平进度与超高层 NAND 密度竞赛双线发力，是打破海力士垄断溢价的核心变量。",
        "links": ["[[HBM三足均势迁移]]", "[[DDR6初步规格披露]]"]
    },
    {
        "filename": "SK海力士M15X与HBM4E.md",
        "type": "公司",
        "track": "公司",
        "signal": "中性",
        "importance": 4,
        "value": "HBM4E 12hi送样 · M15X扩产 · Q3营收104.6万亿韩元",
        "threshold": "HBM4E客户验证通过与2027H1单价($19/GB)兑现",
        "status": "跟踪中",
        "next_check": "2027-01-25",
        "image": "assets/03_hbm_share_shift.png",
        "tags": ["存储", "SK海力士", "HBM4E", "封装"],
        "summary": "SK海力士 12/13 公告清州 M15X 扩大 HBM 产能、M17 推进建设，并已将 12 层堆叠 HBM4E 样品交主要客户测试；同步推进 19 万亿韩元 P&T7 封装厂、iHBM（热阻降30%+）与 375 层 4D NAND。",
        "mechanism": "尽管 Q3 HBM 份额回落至 44%，但通过 HBM4E 先发、iHBM 散热创新与 50%+ 长期锁单，试图以代际技术差守住毛利率护城河。",
        "links": ["[[HBM三足均势迁移]]", "[[囚徒困境式扩产]]"]
    },
    {
        "filename": "长鑫HBM3E与LPDDR5X破局.md",
        "type": "公司",
        "track": "国产",
        "signal": "利多",
        "importance": 5,
        "value": "Q3份额9% · HBM3E良率40% · LPDDR5X入Mate 80",
        "threshold": "2027Q2 HBM3E良率爬升至50%-70%及惠普LTA落地",
        "status": "跟踪中",
        "next_check": "2027-04-30",
        "image": "assets/06_china_memory_breakthrough.png",
        "tags": ["存储", "国产", "长鑫科技", "HBM3E"],
        "summary": "长鑫科技 Q3 营收 1187.14 亿元（+613%）、毛利率 89.53%，全球 DRAM 份额 9%；HBM3E 已量产且大摩口径初期良率约 40%（超预期）；LPDDR5X 首次大规模进入华为 Mate 80 Pro Max，惠普正评估采购中国内存。",
        "mechanism": "长鑫既是国产 AI 算力的 HBM 总闸门（2027 本土供给估支撑约 80 万颗 AI 芯片），也是国际 PC/服务器大厂多元化采购的边际变量。",
        "links": ["[[华为昇腾百万发货与产能瓶颈]]", "[[长江存储逆势扩产39万片]]"]
    },
    {
        "filename": "长江存储逆势扩产39万片.md",
        "type": "公司",
        "track": "国产",
        "signal": "利多",
        "importance": 4,
        "value": "月产能20万→39万片 · 中国NAND份额38.5%登顶",
        "threshold": "武汉三厂2027量产与四厂300层+国产设备率70%",
        "status": "跟踪中",
        "next_check": "2027-06-30",
        "image": "assets/06_china_memory_breakthrough.png",
        "tags": ["存储", "国产", "长江存储", "NAND"],
        "summary": "长江存储是目前全球唯一逆势大规模扩产 NAND 的主力：月产能由 20 万片向 2027 年 29 万片、2028 年 39 万片迈进，2027Q4 单季投片 66.6 万片约为 SK 海力士的 1.5 倍；武汉四厂国产设备比重最高达 70%。",
        "mechanism": "中国 NAND 份额已达 38.5% 居首，2028 年大规模产出释放将成为全球通用 NAND 价格中枢的决定性供给变量。",
        "links": ["[[NAND合约23月首跌]]", "[[MATCH法案与3DNAND反制]]"]
    },
    {
        "filename": "华为昇腾百万发货与产能瓶颈.md",
        "type": "事件",
        "track": "国产",
        "signal": "利多",
        "importance": 5,
        "value": "2026发货破百万 · 中芯N+2良率>40%爬向7万片",
        "threshold": "2027Q1昇腾960DT(288GB HBM)准时交付",
        "status": "跟踪中",
        "next_check": "2027-03-31",
        "image": "assets/06_china_memory_breakthrough.png",
        "tags": ["存储", "国产", "昇腾", "中芯国际"],
        "summary": "华为徐直军披露 2026 年昇腾发货量破百万、未来 5 年有望 10 倍增长，中电信千亿 MoE 模型跑通万卡超节点；中芯 N+2 良率跨过 40% 盈亏平衡线、产能爬向 7 万片/月（华为占 43%）。",
        "mechanism": "需求侧硬兑现已成立，但徐直军与余承东均明言「供应不足是主要短板」——手机与昇腾争夺同一 DUV 先进产能，国产 HBM 与先进封装仍是规模化总闸门。",
        "links": ["[[长鑫HBM3E与LPDDR5X破局]]", "[[MiniMax降显存依赖99.4%]]"]
    },
    {
        "filename": "MiniMax降显存依赖99.4%.md",
        "type": "技术",
        "track": "AI算力",
        "signal": "中性",
        "importance": 4,
        "value": "MFlashKV全国产SSD方案降本99.4% · KV缓存缩至1/4",
        "threshold": "主流大模型厂商推理框架是否广泛采纳SSD卸载",
        "status": "跟踪中",
        "next_check": "2027-03-15",
        "image": "assets/04_ddr6_vs_ddr5_hbm.png",
        "tags": ["存储", "国产", "eSSD", "软件优化"],
        "summary": "MiniMax 开源 MFlashKV 方案，在 M4 实验中全国产 SSD 方案达到与全显存方案一致的性能、成本降低约 99.4%；并与昇腾协同优化将每词元上下文缓存缩至约四分之一。",
        "mechanism": "国产链以「软件+架构创新」缓解 HBM 硬件短板，在降低对昂贵 HBM 依赖的同时，结构性抬升高性能企业级 SSD（如中科曙光 FlashNexus）在推理集群中的战略地位。",
        "links": ["[[华为昇腾百万发货与产能瓶颈]]", "[[DDR6初步规格披露]]"]
    },
    {
        "filename": "MATCH法案与3DNAND反制.md",
        "type": "事件",
        "track": "地缘",
        "signal": "利空",
        "importance": 5,
        "value": "NDAA纳入MATCH(12/18窗口) · 中方拟限3D NAND键合出口",
        "threshold": "12/15川习会定调 & 12/18参院休会前NDAA定稿",
        "status": "待验证",
        "next_check": "2026-12-18",
        "image": "assets/07_decisive_week_calendar.png",
        "tags": ["存储", "国产", "地缘", "MATCH法案", "利空"],
        "summary": "12/9 美国 NDAA 草案纳入 MATCH 法案（浸没式光刻全线被禁、收紧维保），12/18 参院休会窗口关闭（注：12/13 另有口径称已省略，须以定稿为准）；荷兰总理 G20 当面反对。同周中方将 3D NAND 键合技术列入出口限制征求意见稿。",
        "mechanism": "地缘博弈进入「美方封锁光刻机+维保 vs 中方卡位超高层 NAND 键合技术」的双向制衡阶段，强化国产设备材料（确定性最高）的长期替代逻辑。",
        "links": ["[[长江存储逆势扩产39万片]]", "[[美光FY27Q1财报决战]]"]
    }
]


def main():
    for n in NODES:
        tags_str = "[" + ", ".join(n["tags"]) + "]"
        links_str = " · ".join(n["links"])
        md = f"""---
title: {n['filename'][:-3]}
type: 存储节点
节点类型: {n['type']}
赛道: {n['track']}
信号: {n['signal']}
重要度: {n['importance']}
核心数值: "{n['value']}"
阈值: "{n['threshold']}"
状态: {n['status']}
下次验证: {n['next_check']}
配图: {n['image']}
更新日期: 2026-12-14
tags: {tags_str}
---

# {n['filename'][:-3]}

> [!info] 核心指标与状态
> - **赛道 / 类型**：`{n['track']}` · `{n['type']}`
> - **多空信号**：`{n['signal']}`（重要度：{"★" * n['importance']}）
> - **核心数值**：**{n['value']}**
> - **观察阈值**：{n['threshold']}
> - **当前状态**：`{n['status']}` ｜ **下次验证**：`{n['next_check']}`

## 事实摘录
{n['summary']}

## 传导机制与产业含义
{n['mechanism']}

## 可视化配图
![[{n['image']}]]

## 关联节点
{links_str}
"""
        with open(os.path.join(OUT_DIR, n["filename"]), "w", encoding="utf-8") as f:
            f.write(md)
    print(f"OK: {len(NODES)} atomic nodes generated in {OUT_DIR}")


if __name__ == "__main__":
    main()
