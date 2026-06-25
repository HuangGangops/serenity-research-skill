# Serenity 式瓶颈评分样例

这个评分用于研究优先级，不是买卖动作。先按证据强度，再按卡点控制力，最后用封顶规则防止社媒故事被打成高分。

## 评分输入

```json
{
  "ticker": "SIVE",
  "company": "Sivers Semiconductors",
  "market": "Sweden",
  "factors": {
    "demand_inflection": 4,
    "architecture_coupling": 4,
    "chokepoint_severity": 4,
    "supplier_concentration": 3,
    "expansion_difficulty": 3,
    "evidence_quality": 4,
    "valuation_disconnect": 3,
    "catalyst_timing": 4
  },
  "penalties": {
    "dilution_financing": 1,
    "governance": 0,
    "geopolitics": 0,
    "liquidity": 2,
    "hype_risk": 2,
    "accounting_quality": 1,
    "cyclicality": 1,
    "alternative_design_risk": 3
  },
  "evidence": [
    {"claim": "GF collaboration for silicon photonics reference designs", "source": "Sivers company announcement", "strength": "primary"},
    {"claim": "Jabil 1.6T LRO module uses Sivers DFB lasers", "source": "Sivers company announcement", "strength": "primary"}
  ],
  "what_could_weaken_view": [
    "Collaboration does not convert into production orders",
    "Alternate laser suppliers qualify faster",
    "Photonics revenue and margin do not improve"
  ]
}
```

## 证据强度

证据强度是 primary，因为核心证据来自公司公告和年报路径，不只是社媒。封顶规则不会因为缺少一手证据触发，但流动性、hype、会计质量和替代路线风险会拉低优先级。

## 反证

反证条件是：没有订单、没有收入转化、没有毛利率改善、客户路线改变或替代供应商认证更快。

## 优先级

合理结论应该是 Worth tracking 左右，取决于最新财报是否证明商业兑现。不能因为 CPO 叙事强就直接给 Top research priority。

