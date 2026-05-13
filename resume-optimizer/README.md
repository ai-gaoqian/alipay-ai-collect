# resume-optimizer - 简历智能优化器

<div align="center">
  <h1>📄 简历智能优化器</h1>
  <p><strong>JD精准匹配 + ATS友好检测 + 量化成果表达</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-2%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/downloads-6K-green" alt="downloads">
    <img src="https://img.shields.io/badge/rating-4.7-orange" alt="rating">
  </p>
</div>

---

## 🎯 功能介绍

**简历智能优化器** 是求职者的必备工具，深度分析简历与JD的匹配度，检测ATS系统友好度，量化成果表达，让简历脱颖而出。

### 核心功能

| 功能 | 说明 |
|:---:|:---|
| JD关键词分析 | 提取核心关键词，分析匹配度 |
| ATS友好度检测 | 确保简历通过机器人筛选 |
| 量化成果建议 | 将工作描述转化为数据成果 |
| 多版本生成 | 针对不同岗位定制简历 |
| 面试准备指导 | 基于简历亮点提供面试建议 |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/resume-optimize \
  -H "Content-Type: application/json" \
  -d '{
    "resume": "负责用户运营工作\n策划多次活动\n提升用户活跃度",
    "jd": "岗位：用户运营\n要求：3年以上经验，熟悉用户增长，有数据思维",
    "target_role": "用户运营",
    "industry": "互联网"
  }'
```

### 返回示例

```json
{
  "code": 0,
  "data": {
    "match_analysis": {
      "overall_score": 75,
      "skill_match": 80,
      "experience_match": 70,
      "keyword_coverage": 65,
      "missing_keywords": ["A/B测试", "用户增长"],
      "suggestions": ["建议增加数据分析相关描述"]
    },
    "ats_check": {
      "score": 85,
      "issues": [],
      "warnings": ["缺少量化数据"]
    },
    "optimized_descriptions": [
      {
        "original": "负责用户运营工作",
        "optimized": "主导10万+用户运营体系搭建，通过活动策划实现月活提升25%"
      }
    ],
    "interview_prep": {
      "strengths": ["用户增长经验", "数据分析能力"],
      "potential_questions": ["如何提升用户留存？"]
    }
  }
}
```

---

## 📖 核心功能详解

### JD关键词分析

```
输入JD → 提取关键词 → 分析匹配度

核心关键词：必备技能（必须覆盖）
加分关键词：额外优势（增加竞争力）
隐藏需求：JD中未明说的重要能力
```

### ATS友好度检测

| 检测项 | 说明 |
|:---:|:---|
| 格式兼容性 | 是否使用可被解析的格式 |
| 关键词密度 | 核心词出现频率是否合适 |
| 结构标准化 | 是否符合ATS抓取习惯 |
| 常见陷阱 | 避开导致淘汰的错误 |

### 量化成果表达

| 原描述 | 量化建议 |
|:---|:---|
| "负责项目推进" | "主导5人团队完成XX项目，提前2周交付" |
| "提升了用户体验" | "优化核心流程，转化率提升30%" |
| "工作认真负责" | ❌ 删除，改为具体成果 |

---

## 💡 使用场景

### 场景1：海投优化
> 投了很多简历没回音？
> 
> 分析JD关键词，提升匹配度
> 
> 🎯 从30%提升到80%+

### 场景2：转行准备
> 想转行不知道如何写简历？
> 
> 挖掘可迁移技能，重新包装
> 
> 🔄 找到新旧的连接点

### 场景3：简历升级
> 工作几年想跳槽？
> 
> 量化成果，提升简历质量
> 
> ⬆️ 让HR眼前一亮

### 场景4：面试准备
> 简历通过约了面试？
> 
> 基于简历亮点准备面试回答
> 
> 💪 有备无患

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---|
| 单次优化 | 2元 | 随时可用 |
| 10次套餐 | 10元 | 适合求职季 |
| 月卡会员 | 29元 | 无限使用+多版本生成 |

---

## 📊 效率对比

| 对比项 | 自己修改 | 智能优化器 |
|:---:|:---:|:---:|
| JD分析 | 手动对比 | **自动提取** |
| ATS通过率 | 不确定 | **有保障** |
| 量化表达 | 靠经验 | **模板参考** |
| 多版本 | 重复修改 | **一键生成** |
| 面试准备 | 无 | **有建议** |

---

## 🔧 技术栈

- **后端**：Python Flask
- **NLP引擎**：关键词提取 + 语义分析
- **ATS模拟**：主流ATS系统规则库
- **量化模型**：成果数据化模板库

---

## 📝 使用技巧

1. **输入完整简历**：内容越完整，分析越准确
2. **提供目标JD**：匹配度分析必须有JD
3. **关注缺失关键词**：优先补充核心关键词
4. **参考量化建议**：数据化表达更有说服力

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
