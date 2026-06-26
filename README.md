<div align="center">

# Serenity Research Skill

### 一个给投资研究 Agent 用的供应链卡点研究包

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-black)](SKILL.md)
[![中文说明](https://img.shields.io/badge/Guide-%E4%B8%AD%E6%96%87-red)](USAGE.zh-CN.md)
[![English](https://img.shields.io/badge/English-README.en.md-lightgrey)](README.en.md)

</div>

有些市场热点看起来很热，但一问“到底卡在哪里”，答案就开始发虚。

AI 半导体、CPO、机器人、HBM、数据中心电力、先进封装，这些方向每天都有新闻、截图、KOL 观点和股价异动。麻烦在于热度经常混在一起：谁只是受益，谁真的卡住扩产，哪些证据已经落到公告和财报里，哪些还只是社媒线索。

Serenity Research Skill 做的就是这件事。它借鉴 Serenity / @aleabitoreddit 公开内容里可观察到的研究路径，把一个 Agent 训练成更偏供应链视角的研究助手：少一点热门票列表，多一点产业链位置、证据强度和反证条件。

它不会告诉你“买什么”。它更适合用来回答：

- 这个方向应该先看哪几层产业链？
- 这家公司到底卡住什么，还是只是在蹭主题？
- 证据是订单、财报、客户认证，还是只是合作公告和社媒讨论？
- 如果判断错了，最先会从哪里暴露出来？

## 一个典型问题

```text
用 serenity-research-skill 挑战 Sivers Semiconductors 是不是 CPO 核心供应商。
它到底卡在哪一层？
证据够不够？
市场可能高估了什么？
什么情况说明这个判断应该降级？
```

理想回答不会直接把 Sivers 贴成“CPO 核心”。它应该先把位置说清楚：Sivers 更接近 InP DFB/CW laser array / external light source 这一层。GF、Jabil、Ayar 这类合作是有价值的线索，但 reference design、样品、合作公告和量产订单不是一回事。

这就是这个 Skill 想固定下来的研究习惯。

## 它会逼 Agent 做什么

普通的热点分析很容易从故事跳到股票。这个 Skill 会把中间几步补上：

```text
需求变化
系统哪里开始吃紧
产业链分成哪些层
哪一层最难扩产或替代
哪些公司靠近这层
证据是什么
缺什么证据
什么情况说明判断要降级
```

这个顺序能拦住很多套话，尤其是那种一上来就给“热门标的 + 大空间 + 高景气”的回答。

## 内置的几个研究入口

| Playbook | 适合拿来查什么 |
|---|---|
| CPO / 硅光 | 外部光源、DFB/CW laser、硅光平台、800G/1.6T、LPO/CPO |
| 先进封装 | chiplet、HBM integration、bonding、substrate、CoWoS-like capacity |
| AI 电力基础设施 | 数据中心电力、变压器、开关柜、UPS、grid connection |
| HBM / 内存基础设施 | HBM、DDR5、MRDIMM、CXL、PCIe Retimer、enterprise SSD |
| 机器人 | 执行器、减速器、丝杠、力/触觉、灵巧手、量产测试 |
| 半导体设备材料 | 刻蚀、CMP、减薄、清洗、沉积、耗材、量检测 |

这些文件都在 `references/` 里。它们不是行业报告，只是给 Agent 用的检查清单：这个主题应该拆哪些层，哪些证据更硬，哪些说法最容易误导。

## 适合怎么问

### 扫一个主题

```text
用 serenity-research-skill 深度调研现在 A 股 AI 半导体产业链。
请联网查公告、财报、问询函、互动易、招投标、环评/能评、专利、客户认证和财务质量。
先排产业链层级，再找 5 个最值得优先研究的标的。
说明卡住的环节、产业链位置、证据、排序理由、主要风险和下一步核验。
```

### 挑战一家公司

```text
用 serenity-research-skill 挑战这家公司“CPO 核心供应商”的说法。
它到底卡在哪一层？
证据是量产订单、reference design、样品、合作公告，还是社媒线索？
什么情况说明这个判断应该降级？
```

### 比较几个候选

```text
用 serenity-research-skill 比较 A、B、C 三家公司。
不要直接给买卖建议，只按研究优先级排序。
输出：产业链卡点、证据强度、缺失证据、主要风险、下一步核验。
```

### 学方法

```text
带我训练 Serenity 式产业链研究方法，每次只问我一个问题。
```

更多中文用法写在 [USAGE.zh-CN.md](USAGE.zh-CN.md)。

## 输出应该长什么样

我希望它先给层级判断，再给公司名单。比如：

```text
我会先看三层：外部光源、硅光平台、封装与可靠性测试。

光源层排前面，是因为 CPO/LPO 要解决功耗、密度和可靠性问题时，
激光阵列的认证、稳定性和供货能力会变得很敏感。

某家公司如果只有合作公告，还不能直接算量产赢家。
要继续查客户样品、订单、收入占比、毛利率和是否存在第二供应商。
```

公司表可以很朴素：

```text
标的 / 代码 / 产业链卡点 / 卡住什么 / 证据强度 / 缺什么证据 / 主要风险 / 下一步核验
```

## 证据怎么分

强证据一般来自：

```text
年报、季报、交易所公告、SEC/HKEX/SSE/SZSE 文件、电话会、官方订单、专利、标准、监管项目文件
```

中等证据一般来自：

```text
可信媒体、行业媒体、协会数据、公司官网、专家研究、上下游公开交叉验证
```

弱证据包括：

```text
X/Twitter、Reddit、KOL 帖子、截图、论坛、传闻、单纯股价异动
```

社媒内容可以拿来找线索，但不应该单独支撑高优先级结论。这个规则看起来啰嗦，但对小盘股尤其重要。

## 本地评分脚本

仓库里带了一个很小的 Python 脚本，用来把 thesis 打成研究优先级分数。它不是估值模型，只是帮你避免“故事很顺，所以分很高”。

生成模板：

```bash
python scripts/serenity_scorecard.py --template > my-company.json
```

查看评分锚点：

```bash
python scripts/serenity_scorecard.py --anchors
```

运行评分：

```bash
python scripts/serenity_scorecard.py --format md my-company.json
```

脚本里有几个封顶规则：

```text
没有 primary 或 medium 证据：最高 54
没有 primary 证据：最高 69
hype_risk >= 4：最高 70
liquidity >= 4：最高 70
dilution_financing >= 4：最高 75
accounting_quality >= 4：最高 75
```

换句话说，一个只有 X 帖子和股价异动支撑的想法，即使故事再漂亮，也不该被打成 top priority。

## 安装

### Codex / OpenAI Agent Skills / 通用 Agent Skills 客户端

用户级安装：

```bash
SKILL_DIR="$HOME/.agents/skills/serenity-research-skill"
mkdir -p "$SKILL_DIR"
cp -R SKILL.md LICENSE references assets scripts examples agents "$SKILL_DIR"/
```

项目级安装：

```bash
SKILL_DIR=".agents/skills/serenity-research-skill"
mkdir -p "$SKILL_DIR"
cp -R SKILL.md LICENSE references assets scripts examples agents "$SKILL_DIR"/
```

### Claude Code

```bash
SKILL_DIR="$HOME/.claude/skills/serenity-research-skill"
mkdir -p "$SKILL_DIR"
cp -R SKILL.md LICENSE references assets scripts examples agents "$SKILL_DIR"/
```

其他兼容 Agent Skills 的客户端，只要把下面这些放进 `serenity-research-skill/` 目录即可：

```text
SKILL.md
LICENSE
references/
assets/
scripts/
examples/
agents/
```

## 验证

```bash
python scripts/validate_skill.py .
python scripts/run_evals.py
python scripts/run_evals.py --response-dir evals/responses
```

`evals/forward-test-report.md` 里放了一轮实战测评记录，包括 Sivers CPO 挑战和机器人产业链扫描。

## 目录

```text
serenity-research-skill/
├── SKILL.md
├── README.md
├── USAGE.zh-CN.md
├── references/
│   ├── output-contract.md
│   ├── scorecard-rubric.md
│   ├── cpo-silicon-photonics-playbook.md
│   ├── advanced-packaging-playbook.md
│   ├── ai-power-infrastructure-playbook.md
│   ├── hbm-memory-playbook.md
│   ├── robotics-playbook.md
│   └── semicap-equipment-playbook.md
├── assets/
│   ├── bottleneck-scorecard.json
│   ├── research-prompt-pack.md
│   ├── thesis-template.md
│   └── thesis-retrospective-template.md
├── scripts/
│   ├── serenity_scorecard.py
│   ├── run_evals.py
│   └── validate_skill.py
└── evals/
    ├── cases.jsonl
    ├── responses/
    └── forward-test-report.md
```

## 边界

这是一个公开方法论项目，灵感来自 Serenity / @aleabitoreddit 公开内容里可观察到的研究范式。它不是 Serenity 官方产品，也不代表 Serenity 本人。

它只处理公开信息，帮助做研究、排序、证据核验和风险拆解。它不执行交易，不管理账户，不承诺收益，也不应该把非公开信息或社媒传闻当成事实。

## License

MIT
