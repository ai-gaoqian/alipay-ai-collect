# meeting-minutes-pro - 智能会议纪要助手

<div align="center">
  <h1>📝 智能会议纪要助手</h1>
  <p><strong>自动提取关键决策，生成待办事项清单，让会议纪要不再繁琐</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-1%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## 🎯 功能介绍

**智能会议纪要助手** 是支付宝AI收服务的效率办公神器，自动从会议内容中提取关键决策、生成待办事项清单、标注责任人与截止日期，支持多平台格式导出。

### 核心优势

| 对比 | 手动整理 | 会议纪要助手 |
|:---:|:---:|:---:|
| 耗时 | 30-60分钟 | **1分钟** |
| 完整性 | 易遗漏 | **自动提取** |
| 责任标注 | 易混淆 | **明确到人** |
| 导出格式 | 需手动改 | **一键导出** |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/meeting-minutes \
  -H "Content-Type: application/json" \
  -d '{
    "content": "会议内容...",
    "format": "standard",
    "participants": ["张三", "李四"],
    "export_format": "feishu"
  }'
```

### 返回示例

```json
{
  "code": 0,
  "data": {
    "meeting_info": {
      "topic": "Q2产品规划会议",
      "time": "2024-01-15 14:00-15:30",
      "participants": ["张三", "李四", "王五"]
    },
    "summary": "本次会议讨论了Q2产品重点方向...",
    "decisions": [
      {
        "content": "Q2重点开发AI助手功能",
        "priority": "高"
      }
    ],
    "action_items": [
      {
        "task": "完成AI模块技术方案",
        "assignee": "李四",
        "deadline": "2024-01-20",
        "priority": "高"
      }
    ],
    "export_content": "飞书格式的完整内容..."
  }
}
```

---

## 📋 输出格式

| 格式 | 适用场景 | 输出内容 |
|:---:|:---:|:---:|
| standard | 完整纪要 | 摘要+决策+待办 |
| action-items | 任务跟踪 | 仅待办清单 |
| decision-only | 决策复盘 | 仅关键决策 |

---

## 📤 导出格式

| 平台 | 导出内容 | 适用场景 |
|:---:|:---:|:---:|
| Markdown | 通用格式 | 所有场景 |
| 飞书 | 文档/多维表格 | 飞书办公 |
| 钉钉 | 任务/日程 | 钉钉办公 |
| 企业微信 | 日程/任务 | 企业微信 |

---

## 💡 使用场景

### 场景1：周会快速整理
> 每周一开周会，需要整理上周总结和本周计划
> 
> 💡 粘贴会议录音，1分钟生成完整纪要

### 场景2：项目启动会
> 项目启动，需要明确分工和时间节点
> 
> 💡 自动提取待办，责任人+截止日期

### 场景3：客户商务会议
> 与客户沟通后，需要快速发送会议纪要
> 
> 💡 一键导出飞书格式，直接发给客户

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---:|
| 单次查询 | 1元 | 随时可用 |
| 10次套餐 | 5元 | 适合日常使用 |
| 月卡会员 | 19元 | 无限使用 |

---

## 🔧 技术栈

- **后端**：Python Flask + NLP语义分析
- **实体识别**：人名/日期/任务自动提取
- **格式转换**：多平台API对接
- **模板引擎**：自定义输出格式

---

## 📝 使用注意

1. **内容完整**：粘贴越完整的会议内容，提取越准确
2. **人名识别**：建议明确标注发言人
3. **时间确认**：自动识别的截止日期需人工确认
4. **责任归属**：确保责任人名称准确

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
