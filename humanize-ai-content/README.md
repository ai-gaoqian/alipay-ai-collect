# humanize-ai-content - AI内容去味器

<div align="center">
  <h1>✨ AI内容去味器</h1>
  <p><strong>一键检测AI概率，智能润色去除机器感</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-1%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/downloads-17.7K-green" alt="downloads">
    <img src="https://img.shields.io/badge/rating-4.8-orange" alt="rating">
  </p>
</div>

---

## 🎯 功能介绍

**AI内容去味器** 专为解决AI生成内容"味道太重"问题而设计，一键检测AI概率并智能润色，让内容更自然、更有温度。

### 核心功能

| 功能 | 说明 |
|:---:|:---|
| AI检测 | 准确识别AI生成概率百分比 |
| 智能去味 | 去除"首先、其次、综上所述"等AI味 |
| 风格切换 | 口语化/专业/活泼三种风格 |
| 强度可调 | 1-5级去味强度自由选择 |
| 保留原意 | 润色不改变核心观点 |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/humanize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "随着科技的不断发展，AI技术已经广泛应用于各个领域",
    "style": "casual",
    "strength": 3
  }'
```

### 返回示例

```json
{
  "code": 0,
  "data": {
    "ai_probability": 85,
    "original_text": "随着科技的不断发展，AI技术已经...",
    "humanized_text": "现在AI太火了，到处都在用！",
    "style_applied": "casual",
    "changes": [
      {"type": "词汇替换", "from": "不断发展", "to": "太火了"},
      {"type": "句式简化", "from": "广泛应用", "to": "到处都在用"}
    ]
  }
}
```

---

## 📖 使用指南

### 风格选择

| 风格 | 适用场景 | 示例 |
|:---:|:---|:---|
| casual | 朋友圈、小红书、社交媒体 | "这个超好用的！" |
| professional | 商务邮件、工作报告 | "本报告旨在阐述..." |
| lively | 种草笔记、娱乐内容 | "姐妹们冲鸭！" |

### 强度选择

| 强度 | 改动幅度 | 推荐场景 |
|:---:|:---:|:---|
| 1-2 | 小改动 | 想保留原文风格 |
| 3 | 中等改动 | 日常使用（默认） |
| 4-5 | 大改动 | 需要彻底去味 |

---

## 💡 使用场景

### 场景1：社交媒体发帖
> AI写的文案太生硬？
> 
> 一键去味，立刻变自然

### 场景2：工作汇报优化
> 周报/月报用AI生成太套路？
> 
> 润色后更像真人写的

### 场景3：自媒体创作提效
> 用AI辅助写作担心被认出？
> 
> 去味后保持高质量同时更自然

### 场景4：求职简历个性化
> AI写简历千篇一律？
> 
> 去味后更像定制款

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---|
| 单次查询 | 1元 | 随时可用 |
| 10次套餐 | 5元 | 适合尝鲜 |
| 月卡会员 | 19元 | 无限使用 |

---

## 📊 竞品对比

| 对比项 | 其他润色工具 | AI内容去味器 |
|:---:|:---:|:---:|
| AI检测 | ❌ | ✅ |
| 去味强度 | ❌ | ✅ |
| 风格选择 | ❌ | ✅ |
| 保留原意 | 一般 | **智能匹配** |
| 操作便捷 | 手动修改 | **一键搞定** |

---

## 🔧 技术栈

- **后端**：Python Flask
- **AI检测**：Transformer模型
- **润色算法**：同义词替换 + 句式重组
- **缓存**：常用表达缓存加速

---

## 📝 使用注意

1. **保留核心**：去味不会改变原文核心观点
2. **选择风格**：根据发布场景选择合适风格
3. **调整强度**：敏感内容建议先用低强度测试
4. **批量处理**：多次使用可用月卡更划算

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
