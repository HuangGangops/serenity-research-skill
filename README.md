<div align="center">

# Serenity Research Skill

### 让投资研究 Agent 像供应链瓶颈猎人一样工作

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-black)](SKILL.md)
[![中文说明](https://img.shields.io/badge/Guide-%E4%B8%AD%E6%96%87-red)](USAGE.zh-CN.md)
[![English](https://img.shields.io/badge/English-README.en.md-lightgrey)](README.en.md)

</div>

Serenity Research Skill 是一个面向投资研究 Agent 的 Agent Skill。它把公开可观察到的 Serenity / @aleabitoreddit 式研究路径做成可复用工作流：从一个市场热点出发，拆产业链，找供应链卡点，筛候选公司，再用公告、财报、客户、产能、订单和风险去验证。

它的目标不是替你下单，而是把“这个方向很火”变成一份能继续深挖的研究优先级清单。

```text
市场故事 -> 系统变化 -> 必要零部件 -> 产业链层级
-> 供应链卡点 -> 候选公司 -> 证据强度 -> 风险和反证 -> 下一步核验
```

> Research support only. 本项目只做研究、排序和推理；最终买卖决策由用户自己负责。

## 适合谁

- 每天看到 AI 半导体、CPO、机器人、电力设备、HBM、先进封装等热点，但不知道该从哪条产业链下手的人。
- 想判断一家公司是真正卡住产业链，还是只是在蹭概念的人。
- 想让 Agent 帮自己建立固定投研流程，而不是只输出热门股票列表的人。
- 想把 thesis 做成可复盘证据链的研究者。

## 它怎么工作

Serenity Research Skill 强制 Agent 先研究系统，再讨论股票。

1. **先看需求来自哪里**  
   例如 AI 集群、数据中心、机器人量产、先进封装扩产。

2. **再看系统变化**  
   哪个旧设计开始吃紧：带宽、功耗、散热、良率、材料纯度、认证周期、产能爬坡。

3. **然后拆产业链层级**  
   下游需求、系统集成、模块、芯片/器件、设备、材料、测试、基础设施。

4. **找真正的供应链卡点**  
   低供应商数量、长验证周期、难扩产、客户认证严格、材料/工艺门槛高。

5. **最后回到候选公司**  
   给出研究优先级、证据强度、缺失证据、主要风险、反证条件和下一步核验。

## 内置 Playbooks

| 方向 | 适合研究的问题 |
|---|---|
| CPO / 硅光 | CPO、LPO、硅光、外部光源、DFB/CW laser、800G/1.6T |
| 先进封装 | Chiplet、CoWoS-like capacity、HBM integration、bonding、substrate |
| AI 电力基础设施 | 数据中心电力、变压器、开关柜、UPS、grid connection |
| HBM / 内存基础设施 | HBM、DDR5、MRDIMM、CXL、PCIe Retimer、enterprise SSD |
| 机器人 | 执行器、减速器、丝杠、力/触觉、灵巧手、量产测试 |
| 半导体设备材料 | 刻蚀、CMP、减薄、清洗、沉积、耗材、量检测 |

## 典型用法

### 主题扫描

```text
用 serenity-research-skill 深度调研现在 A 股 AI 半导体产业链。
请联网查公告、财报、问询函、互动易、招投标、环评/能评、专利、客户认证和财务质量。
先排产业链层级，再找 5 个最值得优先研究的标的。
说明卡住的环节、产业链位置、证据、排序理由、主要风险和下一步核验。
```

### 单公司挑战

```text
用 serenity-research-skill 挑战 Sivers Semiconductors 是不是 CPO 核心供应商。
它到底卡在哪一层？
证据够不够？
市场可能高估了什么？
什么情况说明这个判断应该降级？
```

### 多公司比较

```text
用 serenity-research-skill 比较 A、B、C 三家公司。
不要直接给买卖建议，只按研究优先级排序。
输出：产业链卡点、证据强度、缺失证据、主要风险、下一步核验。
```

### 学习方法

```text
带我训练 Serenity 式产业链研究方法，每次只问我一个问题。
```

更多模板见：[USAGE.zh-CN.md](USAGE.zh-CN.md) 和 [assets/research-prompt-pack.md](assets/research-prompt-pack.md)。

## 输出长什么样

一个好的输出应该先排层级，再排公司：

```text
先排产业链层级，再排公司。我会优先看三层：
1. 光源 / laser array
2. 硅光平台 / reference design
3. 封装与可靠性测试

原因是这些环节更接近真实扩产约束。整模块和热门整机叙事可以继续跟踪，
但如果缺少客户认证、量产订单和收入结构变化，就不能排在最前。
```

公司 ranking 通常包含：

```text
标的 / 代码 / 产业链卡点 / 卡住什么 / 证据强度 / 缺什么证据 / 主要风险 / 下一步核验
```

## 证据标准

强证据：

```text
年报、季报、交易所公告、SEC/HKEX/SSE/SZSE 文件、电话会、官方订单、专利、标准、监管项目文件
```

中等证据：

```text
可信媒体、行业媒体、协会数据、公司官网、专家研究、上下游公开交叉验证
```

弱证据：

```text
X/Twitter、Reddit、KOL 帖子、截图、论坛、传闻、单纯股价异动
```

核心原则：社媒只能做线索，不能单独支撑高优先级结论。

## 本地评分

生成评分模板：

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

评分脚本会根据证据和风险触发封顶：

```text
没有 primary 或 medium 证据：最高 54
没有 primary 证据：最高 69
hype_risk >= 4：最高 70
liquidity >= 4：最高 70
dilution_financing >= 4：最高 75
accounting_quality >= 4：最高 75
```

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

### 其他 AgentSkills-compatible 客户端

把以下内容放进对应客户端的 `serenity-research-skill/` 目录即可：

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

校验 Skill 结构：

```bash
python scripts/validate_skill.py .
```

运行 eval：

```bash
python scripts/run_evals.py
```

运行保存的实战响应 eval：

```bash
python scripts/run_evals.py --response-dir evals/responses
```

## 仓库结构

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

## 研究边界

Serenity Research Skill 是独立的公开方法论项目，灵感来自 [Serenity / @aleabitoreddit](https://x.com/aleabitoreddit) 公开内容中可观察到的研究范式。它只处理公开信息，帮助做研究、排序、证据核验和风险拆解。

它不会：

- 执行交易；
- 管理账户；
- 给出收益承诺；
- 使用非公开重大信息；
- 把社媒传闻当成事实。

## Attribution

This project is inspired by publicly observable research patterns associated with Serenity / @aleabitoreddit. It is an independent methodology and tooling project, not an official product from Serenity.

## License

MIT
