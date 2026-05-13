# xiaohongshu-viral-analyzer - 小红书爆款分析助手

<div align="center">
  <h1>📕 小红书爆款分析助手</h1>
  <p><strong>深度拆解爆款笔记，预测热门趋势，让你的笔记更容易出圈</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-2%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/downloads-5K-green" alt="downloads">
    <img src="https://img.shields.io/badge/platform-小红书-orange" alt="platform">
  </p>
</div>

---

## 🎯 功能介绍

**小红书爆款分析助手** 是专为小红书博主打造的内容分析工具，深度拆解爆款笔记规律，预测热门趋势，让你的笔记更容易出圈、涨粉、变现。

### 核心功能

| 功能 | 说明 |
|:---:|:---|
| 爆款拆解 | 分析10万+爆款笔记的结构和套路 |
| 趋势预测 | 提前预判下一个热门话题 |
| 标题优化 | 提供多个高点击率标题方案 |
| 标签推荐 | 精准匹配流量池 |
| 竞品对比 | 与同类爆款对比找出差距 |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/xhs-analyze \
  -H "Content-Type: application/json" \
  -d '{
    "keyword": "露营",
    "category": "旅行"
  }'
```

### 返回示例

```json
{
  "code": 0,
  "data": {
    "analysis_type": "keyword",
    "keyword": "露营",
    "viral_patterns": {
      "structure": "问题引入+解决方案+个人体验+互动引导",
      "hot_points": ["装备清单", "省钱攻略", "拍照技巧"],
      "emotion_tags": ["向往", "治愈", "自由"]
    },
    "trend_prediction": {
      "rising_topics": ["周末露营", "低成本露营", "亲子露营"],
      "peak_time": "未来7天"
    },
    "title_suggestions": [
      "人均200！杭州周边这个小众露营地太绝了",
      "露营新手必看！这些装备一步到位"
    ],
    "hashtag_recommendations": [
      "#小众露营地",
      "#杭州周边游",
      "#露营装备",
      "#周末去哪玩"
    ]
  }
}
```

---

## 📖 使用指南

### 分析方式

| 方式 | 输入 | 适用场景 |
|:---:|:---|:---|
| 笔记分析 | note_url | 学习某个爆款 |
| 关键词分析 | keyword | 找选题方向 |
| 分类浏览 | category | 探索热门领域 |

### 支持分类
- 美妆 💄
- 穿搭 👗
- 美食 🍜
- 旅行 ✈️
- 职场 💼
- 学习 📚

---

## 💡 使用场景

### 场景1：新手博主起步
> 刚做小红书不知道发什么？
> 
> 分析热门领域，找到适合自己的赛道

### 场景2：爆款笔记拆解
> 看到别人的爆款想学习？
> 
> 一键拆解爆款公式，应用到自己笔记

### 场景3：选题策划
> 不知道下周发什么？
> 
> 提前预判趋势，抢占流量先机

### 场景4：标题封面优化
> 笔记内容不错但数据差？
> 
> 优化标题封面，提升点击率

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---|
| 单次查询 | 2元 | 随时可用 |
| 10次套餐 | 10元 | 适合博主 |
| 月卡会员 | 39元 | 无限使用 |

---

## 📊 爆款公式

### 热门笔记结构
```
开头：痛点/共鸣（引发兴趣）
中间：干货/解决方案（提供价值）
结尾：个人体验+互动引导（促进行动）
```

### 爆款标题公式
| 公式 | 示例 |
|:---|:---|
| 数字+感叹 | "人均200！这个露营地太绝了" |
| 问题+答案 | "新手露营去哪？看这篇就够了" |
| 对比反差 | "别去挤西湖了！杭州周边这个小众地" |
| 情绪共鸣 | "露营，是我对抗内卷的方式" |

---

## 🔧 技术栈

- **后端**：Python Flask
- **数据源**：小红书公开数据
- **分析模型**：NLP结构分析 + 热度预测
- **标签库**：10万+ 小红书标签词库

---

## 📝 使用注意

1. **数据来源**：基于公开数据分析，仅供参考
2. **趋势预测**：预测有不确定性，建议结合实操
3. **原创为王**：学习爆款≠抄袭，内容质量是核心
4. **持续优化**：根据数据反馈不断调整策略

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
