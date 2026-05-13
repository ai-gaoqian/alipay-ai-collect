# competitor-radar - 竞品监控雷达

<div align="center">
  <h1>🎯 竞品监控雷达</h1>
  <p><strong>实时追踪竞品动态，自动生成SWOT分析和周报</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-2%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## 🎯 功能介绍

**竞品监控雷达** 是支付宝AI收服务的市场情报神器，实时追踪竞品动态，自动监控价格/功能/营销变化，进行用户评价情感分析，生成SWOT分析和周报。

### 核心优势

| 对比 | 人工监控 | 竞品雷达 |
|:---:|:---:|:---:|
| 覆盖范围 | 有限 | **全面** |
| 时效性 | 滞后 | **实时** |
| 分析深度 | 浅层 | **深度** |
| 报告产出 | 耗时 | **一键生成** |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/competitor-radar \
  -H "Content-Type: application/json" \
  -d '{
    "company": "竞品名称",
    "aspect": "all",
    "industry": "SaaS",
    "include_swot": true,
    "report_type": "snapshot"
  }'
```

### 返回示例

```json
{
  "code": 0,
  "data": {
    "competitor": "某竞品",
    "update_time": "2024-01-15",
    "monitoring": {
      "pricing": {"status": "稳定", "changes": []},
      "features": {"updates": ["新增AI助手"]},
      "marketing": {"active": true}
    },
    "sentiment_analysis": {
      "overall_score": 4.2,
      "positive_rate": "65%"
    },
    "swot": {
      "strengths": ["品牌知名"],
      "weaknesses": ["价格偏高"],
      "opportunities": ["海外市场"],
      "threats": ["新进入者"]
    }
  }
}
```

---

## 📊 监控维度

| 维度 | 监控内容 | 数据来源 |
|:---:|:---:|:---:|
| 价格 | 定价、优惠、套餐 | 官网、电商平台 |
| 功能 | 新功能、版本更新 | 官网、App Store |
| 营销 | 活动、广告投放 | 社交媒体、广告平台 |

---

## 💡 使用场景

### 场景1：创业公司竞争情报
> 创业公司需要实时掌握竞品动态
> 
> 💡 竞品雷达帮你快速了解竞品动向

### 场景2：产品经理迭代参考
> 产品更新需要参考竞品功能
> 
> 💡 自动分析竞品优劣势，辅助决策

### 场景3：企业战略规划
> 年终战略规划需要竞品分析
> 
> 💡 SWOT分析一键生成，节省大量时间

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---:|
| 单次查询 | 2元 | 随时可用 |
| 10次套餐 | 10元 | 适合日常使用 |
| 月卡会员 | 39元 | 无限使用+周报订阅 |

---

## 🔧 技术栈

- **后端**：Python Flask + 数据爬虫
- **情感分析**：NLP模型
- **数据源**：官网、电商、社交媒体、应用商店
- **监控**：定时任务+实时告警

---

## 📝 使用注意

1. **竞品识别**：确保输入正确的竞品名称
2. **行业分类**：准确的行业信息有助于更精准分析
3. **数据时效**：数据来源于公开渠道，有一定延迟
4. **策略参考**：分析结果仅供参考，需结合实际情况

---

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

---

<div align="center">
  <p>Made with ❤️ by <a href="https://github.com/ai-gaoqian">ai-gaoqian</a></p>
  <p>Powered by <a href="https://api.ai-gaoqian.xyz">支付宝AI收服务</a></p>
</div>
