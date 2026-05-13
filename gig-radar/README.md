# gig-radar - 副业接单雷达

<div align="center">
  <h1>🤖 副业接单雷达</h1>
  <p><strong>自动扫描全网AI兼职单，给真实可接的赚钱机会</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-2.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-1%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## 🎯 功能介绍

**gig-radar（副业接单雷达）** 是支付宝AI收服务的杀手级功能，自动扫描闲鱼、猪八戒、豆瓣、Freelancer等平台的最新AI兼职/外包单，直接给您真实可接的赚钱机会。

### 核心优势

| 对比 | 其他AI助手 | gig-radar |
|:---:|:---:|:---:|
| 给什么 | 给建议 | **给真实单子** |
| 时效性 | 知识截止 | **实时搜索** |
| 可操作性 | 理论指导 | **直接可接** |
| 变现速度 | 慢 | **快** |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v1/gig-radar
```

### 返回示例

```json
{
  "code": 0,
  "data": {
    "title": "🤖 AI副业接单雷达",
    "subtitle": "为您找到 5 条最新兼职机会",
    "update_time": "2024-01-15 14:30",
    "gigs": [
      {
        "标题": "ChatGPT代问服务",
        "平台": "闲鱼",
        "预算": "5-50元/次",
        "链接": "https://2.taobao.com/...",
        "难度": "低",
        "预计耗时": "10-30分钟"
      }
    ]
  }
}
```

---

## 📊 支持平台

| 平台 | 类型 | 适合的单子 |
|:---:|:---:|:---:|
| 闲鱼 | 二手交易平台 | AI代问、头像定制、文案代写 |
| 淘宝 | 电商平台 | 设计单、编程单、服务类 |
| 猪八戒 | 众包平台 | UI设计、软件开发、文案撰写 |
| 豆瓣 | 社区 | 各种兼职信息 |
| Freelancer | 国际平台 | 远程工作、翻译、设计 |

---

## 💡 使用场景

### 场景1：下班后兼职
> 每天花1-2小时做AI代问/文案
> 
> 💰 月入500-2000元

### 场景2：周末赚外快
> 周末接几单设计/编程外包
> 
> 💰 月入1000-3000元

### 场景3：学生党赚钱
> 零门槛的AI兼职单
> 
> 💰 月入300-1000元

### 场景4：尝试副业
> 低成本试水，看自己适不适合
> 
> 💰 盈亏平衡+经验积累

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---:|
| 单次查询 | 1元 | 随时可用 |
| 10次套餐 | 5元 | 适合尝鲜 |
| 25次套餐 | 10元 | 适合兼职 |
| 月卡会员 | 29元 | 无限查询 |

---

## 🔧 技术栈

- **后端**：Python Flask
- **数据源**：search_web实时搜索
- **筛选**：零成本资质匹配算法
- **缓存**：热门单子缓存1小时

---

## 📝 使用注意

1. **真实性**：所有单子来自真实平台，可直接联系
2. **时效性**：数据每天更新，建议早晚各查一次
3. **防骗**：遇到押金/垫资要求的单子请谨慎
4. **好评**：完成订单后记得要好评，积累信誉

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
