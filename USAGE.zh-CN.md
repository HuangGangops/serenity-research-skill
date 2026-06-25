# Serenity Research Skill 详细使用说明

## 1. 它是什么

Serenity Research Skill 是一个投研辅助 Skill，用来把一个市场热点拆成：

```text
市场故事 -> 系统变化 -> 必要零部件 -> 产业链层级 -> 供应链卡点 -> 候选公司 -> 证据 -> 风险和反证
```

它适合做三类事：

- 从热点里找更值得优先研究的产业链层级和公司。
- 挑战某个股票是不是“真卡点”，还是只是在蹭主题。
- 把一个 thesis 做成可复盘的证据链，而不是只听社媒叙事。

它不是自动交易器，也不是保证收益的选股器。输出应理解为“研究优先级”和“下一步核验路径”。

## 2. 本地路径

源仓库路径：

```text
C:\Users\Administrator\serenity-research-skill
```

本机 Agent Skills 安装路径：

```text
C:\Users\Administrator\.agents\skills\serenity-research-skill
```

运行时安装包只需要这些内容：

```text
SKILL.md
LICENSE
references/
assets/
scripts/
examples/
agents/
```

仓库里的 `README*`、`evals/`、`.github/`、`USAGE.zh-CN.md` 主要用于维护和测试，不是 Skill 运行必需。

## 3. 什么时候会触发

可以直接点名：

```text
用 serenity-research-skill 深度调研 A 股 AI 半导体产业链。
```

也可以用自然语言触发：

```text
用 Serenity 的方式看一下 CPO 产业链。
```

常见触发词：

```text
Serenity
深度调研
产业链
供应链卡点
瓶颈
CPO
硅光
先进封装
HBM
机器人
AI 电力
半导体设备
challenge this thesis
rank candidates
```

## 4. 推荐使用方式

### 4.1 主题扫描

适合问题：

```text
用 serenity-research-skill 深度调研现在 A 股 AI 半导体产业链。
先排产业链层级，再找 5 个最值得优先研究的标的。
说明卡住的环节、产业链位置、证据、排序理由和主要风险。
```

期望输出：

```text
1. 先排产业链层级
2. 建候选池
3. 给优先研究名单
4. 降级热门但不够卡点的方向
5. 写反证条件
6. 给下一步核验资料
```

适合的主题：

```text
A 股 AI 半导体
美股 AI 电力链
港股机器人
CPO/硅光
HBM/内存互连
先进封装
半导体设备材料
数据中心电力和液冷
```

### 4.2 单公司挑战

适合问题：

```text
用 serenity-research-skill 挑战 Sivers Semiconductors 是不是 CPO 核心供应商。
它到底卡在哪一层？
证据够不够？
市场可能高估了什么？
什么情况说明这个判断应该降级？
```

期望输出：

```text
直接判断
价值链位置
证据表
市场可能误解的地方
缺什么证据
降级条件
下一步核验路径
```

### 4.3 多公司比较

适合问题：

```text
用 serenity-research-skill 比较 A、B、C 三家公司，谁的上涨逻辑更清楚？
不要直接说买谁，按产业链卡点、证据强度、风险和下一步核验排序。
```

建议让输出包含：

```text
标的 / 产业链卡点 / 卡住什么 / 证据强度 / 缺什么证据 / 主要风险 / 下一步核验
```

### 4.4 学习模式

适合问题：

```text
带我训练 Serenity 式产业链研究方法，每次只问我一个问题。
```

Skill 会按这个顺序带你拆：

```text
需求浪潮 -> 系统变化 -> 最先变紧的层级 -> 候选公司 -> 证据 -> 反证条件
```

### 4.5 复盘模式

适合问题：

```text
用 serenity-research-skill 复盘我之前对 SIVE 的 thesis。
当时的证据是什么？
后来是基本面验证、情绪推动，还是判断错了？
```

可使用模板：

```text
assets/thesis-retrospective-template.md
```

## 5. 行业 Playbook

Skill 内置了 6 个细分 playbook。

| 主题 | 文件 | 适合问题 |
|---|---|---|
| CPO/硅光 | `references/cpo-silicon-photonics-playbook.md` | SIVE、POET、Ayar、GF、1.6T、LPO/CPO |
| 先进封装 | `references/advanced-packaging-playbook.md` | CoWoS、chiplet、HBM integration、bonding、substrate |
| AI 电力 | `references/ai-power-infrastructure-playbook.md` | 变压器、开关柜、UPS、数据中心电力 |
| HBM/内存 | `references/hbm-memory-playbook.md` | HBM、DDR5、MRDIMM、CXL、企业 SSD |
| 机器人 | `references/robotics-playbook.md` | 执行器、减速器、丝杠、力触觉、灵巧手 |
| 半导体设备材料 | `references/semicap-equipment-playbook.md` | 刻蚀、CMP、清洗、沉积、耗材、量检测 |

用法示例：

```text
用 serenity-research-skill 和 CPO playbook 挑战 SIVE。
```

```text
用 serenity-research-skill 和机器人 playbook 扫一遍人形机器人上游卡点。
```

## 6. 证据分级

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

使用原则：

```text
社媒只能做线索，不能单独支撑高优先级结论。
强结论必须回到公告、财报、客户验证、订单、产能、毛利率和现金流。
```

## 7. 本地评分脚本

进入仓库：

```powershell
cd C:\Users\Administrator\serenity-research-skill
```

生成评分模板：

```powershell
python scripts\serenity_scorecard.py --template > my-company.json
```

查看 0-5 分评分锚点：

```powershell
python scripts\serenity_scorecard.py --anchors
```

运行评分：

```powershell
python scripts\serenity_scorecard.py --format md my-company.json
```

评分项：

```text
demand_inflection        需求拐点
architecture_coupling    是否绑定系统架构变化
chokepoint_severity      卡点强度
supplier_concentration   供应商集中度
expansion_difficulty     扩产难度
evidence_quality         证据质量
valuation_disconnect     市场可能没看清的地方
catalyst_timing          近期验证窗口
```

风险扣分：

```text
dilution_financing       融资/稀释
governance               治理
geopolitics              地缘/监管
liquidity                流动性
hype_risk                社媒拥挤
accounting_quality       财务质量
cyclicality              周期性
alternative_design_risk  替代技术路线
```

封顶规则：

```text
没有 primary 或 medium 证据：最高 54
没有 primary 证据：最高 69
hype_risk >= 4：最高 70
liquidity >= 4：最高 70
dilution_financing >= 4：最高 75
accounting_quality >= 4：最高 75
```

## 8. 常用 Prompt 模板

### A 股半导体

```text
用 serenity-research-skill 深度调研现在 A 股 AI 半导体产业链。
请联网查公告、财报、问询函、互动易、招投标、环评/能评、专利、客户认证和财务质量。
先排产业链层级，再找 5 个最值得优先研究的标的。
并说明卡住的环节、产业链位置、证据、排序理由、主要风险和下一步核验。
```

### CPO/硅光

```text
用 serenity-research-skill 按 CPO/硅光 playbook 挑战 [公司/代码]。
它到底是在激光、PIC、光引擎、DSP、封装测试、模块还是系统层？
证据是量产订单、reference design、样品、合作公告，还是社媒线索？
什么情况说明这个判断应该降级？
```

### 机器人

```text
用 serenity-research-skill 扫描机器人产业链。
先排层级，再给候选方向。
重点看执行器、减速器、丝杠、力触觉、灵巧手、量产测试。
降级整机和 AI 大脑叙事，并说明反证条件。
```

### 单公司打假

```text
用 serenity-research-skill 挑战 [公司/代码] 的 thesis。
它到底卡在哪一层？
证据够不够？
市场可能误解了什么？
如果哪些事实出现，我应该降低研究优先级？
```

### 多公司排序

```text
用 serenity-research-skill 比较 [A]、[B]、[C]。
不要直接给买卖建议，只按研究优先级排序。
输出：产业链卡点、证据强度、缺失证据、主要风险、下一步核验。
```

### 复盘

```text
用 serenity-research-skill 复盘我之前对 [公司/代码] 的判断。
请区分：原始 thesis、当时证据、后续事件、股价/基本面归因、判断哪里对、哪里错、下次怎么改。
```

## 9. 如何读输出

优先看 5 个位置：

```text
1. 它先排的是产业链层级，还是直接给股票？
2. 它有没有说清楚公司到底卡住什么？
3. 证据是强、中、弱哪一类？
4. 它有没有写“什么情况说明判断错了”？
5. 下一步核验是不是具体到文件、指标、客户、订单、毛利率、现金流？
```

如果输出只是在说：

```text
AI 很强
产业趋势很好
公司有布局
市场空间巨大
```

但没有：

```text
卡点层级
客户验证
订单/产能/收入
财务质量
替代路线
反证条件
```

那这份输出应该降级为“初步线索”。

## 10. 实战工作流

### 快速初筛

```text
1. 给一个主题
2. 让 Skill 先排层级
3. 挑 3-7 个候选
4. 标记证据强度
5. 列下一步核验
```

适合 10-20 分钟内了解一个方向。

### 深度研究

```text
1. 明确市场和时间窗口
2. 建 20+ 公司候选池
3. 查 25+ 来源
4. 分层级排序
5. 对 top candidates 做证据表
6. 用 scorecard 打分
7. 写反证条件
8. 保存 thesis，后续复盘
```

适合做真正研究备忘录。

### 单票挑战

```text
1. 明确公司所在层级
2. 查强证据
3. 查财务兑现
4. 查替代供应商
5. 查融资和流动性风险
6. 输出降级条件
```

适合避免被热门股票叙事带着跑。

## 11. 维护和测试

验证 Skill 结构：

```powershell
python scripts\validate_skill.py .
```

运行 eval：

```powershell
python scripts\run_evals.py
```

运行实战响应 eval：

```powershell
python scripts\run_evals.py --response-dir evals\responses
```

更新完整性清单后应确认：

```text
SHA256.txt 覆盖所有当前文件
```

## 12. 注意事项

- 不要把输出当成买卖指令。
- 不要让社媒观点直接变成高优先级结论。
- 不要只看公司有没有“AI/CPO/机器人”字样，要看它是否控制真实卡点。
- 小盘、低流动性、融资压力大的股票要额外谨慎。
- 当前事实必须联网核验，尤其是价格、市值、订单、财报、客户关系、融资和监管事项。
- 如果没有查到强证据，应明确写成“线索”，不要写成“确定机会”。


