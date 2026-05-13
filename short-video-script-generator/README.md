# short-video-script-generator - 短视频脚本生成器

<div align="center">
  <h1>🎬 短视频脚本生成器</h1>
  <p><strong>输入主题，自动生成完整可拍摄的短视频脚本</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-2%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## 🎯 功能介绍

**短视频脚本生成器** 是支付宝AI收服务的内容创作神器，输入视频主题即可自动生成完整的短视频脚本，包含分镜画面描述、字幕文案、AI生图/生视频提示词。

### 核心优势

| 对比 | 手动写脚本 | 脚本生成器 |
|:---:|:---:|:---:|
| 耗时 | 1-2小时 | **1分钟** |
| 完整性 | 易遗漏 | **结构完整** |
| AI提示词 | 需另找 | **一键生成** |
| 多平台 | 需改写 | **自动适配** |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/video-script \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "ChatGPT使用技巧",
    "platform": "douyin",
    "duration": "60s",
    "style": "知识"
  }'
```

### 返回示例

```json
{
  "code": 0,
  "data": {
    "title": "ChatGPT使用技巧",
    "platform": "douyin",
    "duration": "60s",
    "script": {
      "镜头1": {
        "画面": "特写手机屏幕，展示ChatGPT界面",
        "字幕": "还在用ChatGPT问天气？",
        "配音": "（惊讶语气）",
        "时长": "3秒"
      }
    },
    "ai_prompts": {
      "images": ["close-up smartphone screen showing ChatGPT..."],
      "videos": ["person holding phone, excited expression..."]
    }
  }
}
```

---

## 📱 支持平台

| 平台 | 风格特点 | 适用内容 |
|:---:|:---:|:---:|
| 抖音 | 节奏快、爆点前置 | 搞笑、知识、种草 |
| B站 | 内容深度、系列化 | 知识教程、剧情 |
| 视频号 | 情感共鸣、正能量 | 情感、故事 |
| 快手 | 接地气、真人出镜 | 日常、搞笑 |

---

## 🎨 支持风格

| 风格 | 适用场景 | 示例 |
|:---:|:---:|:---:|
| 搞笑 | 娱乐、吸睛 | 反转剧情、段子合集 |
| 知识 | 干货、教程 | 使用技巧、科普 |
| 情感 | 共鸣、传播 | 人生感悟、故事 |
| 种草 | 带货、测评 | 产品推荐、开箱 |
| 剧情 | 连续内容 | 人物故事、系列 |

---

## 💡 使用场景

### 场景1：自媒体博主日更
> 每天需要发布1-2条视频
> 
> 💡 用脚本生成器，1分钟产出脚本

### 场景2：企业营销批量生产
> 每周制作10条产品宣传视频
> 
> 💡 批量生成，统一风格

### 场景3：知识博主系列课
> 制作一门30集的教程
> 
> 💡 生成全套脚本，保证内容连贯

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---:|
| 单次查询 | 2元 | 随时可用 |
| 10次套餐 | 10元 | 适合日常使用 |
| 月卡会员 | 29元 | 无限使用 |

---

## 🔧 技术栈

- **后端**：Python Flask + GPT-4
- **脚本生成**：结构化Prompt工程
- **AI提示词**：专用图像/视频生成模型
- **平台适配**：平台特性模板库

---

## 📝 使用注意

1. **版权**：AI生成内容建议二次创作
2. **平台规则**：注意各平台的内容规范
3. **真实拍摄**：脚本仅供参考，需实际拍摄
4. **效果优化**：根据数据反馈调整脚本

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
