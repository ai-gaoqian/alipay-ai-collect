# biz-email-writer - 外贸邮件助手

<div align="center">
  <h1>📧 外贸邮件助手</h1>
  <p><strong>专业外贸邮件生成，支持多语言多类型，让跨境沟通更高效</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-1%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## 🎯 功能介绍

**外贸邮件助手** 是支付宝AI收服务的跨境商务沟通神器，专业生成各类外贸邮件，支持询盘回复、报价单文案、跟进邮件序列，多语言输出。

### 核心优势

| 对比 | 手动编写 | 外贸邮件助手 |
|:---:|:---:|:---:|
| 耗时 | 30分钟 | **1分钟** |
| 专业度 | 依赖经验 | **专业模板** |
| 语言支持 | 单一语言 | **7种语言** |
| 语气把控 | 难以把握 | **精准控制** |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/biz-email \
  -H "Content-Type: application/json" \
  -d '{
    "type": "reply",
    "context": "客户询价我们的太阳能板，询问MOQ和FOB价格",
    "language": "en",
    "tone": "formal"
  }'
```

### 返回示例

```json
{
  "code": 0,
  "data": {
    "type": "reply",
    "subject": "Re: Inquiry for Solar Panels",
    "body": "Dear Mr. Johnson,\n\nThank you for your inquiry regarding our solar panels...",
    "language": "en",
    "tone": "formal",
    "tips": ["建议48小时内回复", "可附上产品目录"]
  }
}
```

---

## 📧 邮件类型

| 类型 | 说明 | 适用场景 |
|:---:|:---:|:---:|
| inquiry | 开发信 | 主动联系潜在客户 |
| reply | 询盘回复 | 回复客户询价 |
| quotation | 报价单 | 发送产品报价 |
| follow-up | 跟进邮件 | 持续跟进客户 |
| thank-you | 感谢邮件 | 成交感谢、节假问候 |

---

## 🌐 支持语言

| 语言 | 代码 | 适用市场 |
|:---:|:---:|:---:|
| 英语 | en | 全球通用 |
| 日语 | ja | 日本市场 |
| 韩语 | ko | 韩国市场 |
| 德语 | de | 德国及德语区 |
| 法语 | fr | 法国及法语区 |
| 西班牙语 | es | 西班牙及拉美 |
| 中文 | zh | 华人客户 |

---

## 💡 使用场景

### 场景1：外贸新人学习
> 新人不知道如何写专业邮件
> 
> 💡 使用邮件助手，参考专业模板快速学习

### 场景2：批量处理询盘
> 每天收到大量询盘需要回复
> 
> 💡 批量生成回复，效率提升10倍

### 场景3：多语言市场开拓
> 想开拓日本/德国/西班牙市场
> 
> 💡 一键生成对应语言的专业邮件

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---:|
| 单次查询 | 1元 | 随时可用 |
| 10次套餐 | 5元 | 适合日常使用 |
| 月卡会员 | 19元 | 无限使用 |

---

## 🔧 技术栈

- **后端**：Python Flask + GPT-4
- **邮件生成**：外贸专业Prompt工程
- **多语言**：翻译模型优化
- **模板库**：多年外贸经验积累

---

## 📝 使用注意

1. **信息完整**：提供越详细的背景信息，邮件越精准
2. **个性化调整**：建议根据实际情况微调邮件
3. **文化差异**：注意不同国家的商务文化差异
4. **附件建议**：可根据提示添加相关附件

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
