# study-buddy - 考试复习伴侣

<div align="center">
  <h1>📚 考试复习伴侣</h1>
  <p><strong>基于艾宾浩斯记忆曲线的智能学习助手</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-1%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## 🎯 功能介绍

**study-buddy（考试复习伴侣）** 是基于艾宾浩斯记忆曲线打造的智能学习助手，帮助用户科学制定复习计划、高效管理错题本、精准把握学习进度，让备考效率提升300%。

### 核心优势

| 对比 | 其他学习工具 | study-buddy |
|:---:|:---:|:---:|
| 复习计划 | 通用建议 | 艾宾浩斯科学规划 |
| 错题管理 | 无 | 智能错题本 |
| 记忆效果 | 被动记忆 | 主动遗忘曲线 |
| 进度追踪 | 无 | 可视化追踪 |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/study-buddy \
  -H "Content-Type: application/json" \
  -d '{
    "action": "plan",
    "subject": "考研政治",
    "exam_date": "2024-12-21"
  }'
```

### 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| action | string | 是 | plan/quiz/review/progress |
| subject | string | 是 | 科目名称 |
| exam_date | string | 否 | 考试日期 |
| materials | string | 否 | 学习材料 |

### 返回示例

```json
{
  "code": 0,
  "data": {
    "title": "📚 考试复习伴侣",
    "subtitle": "为您生成艾宾浩斯复习计划",
    "plan": {
      "day_1": ["知识点A", "知识点B"],
      "day_2": ["知识点C"],
      "day_4": ["知识点A复习", "知识点D"],
      "day_7": ["知识点B复习"],
      "day_15": ["综合复习"],
      "day_30": ["冲刺复习"]
    }
  }
}
```

---

## 📊 核心功能

### 1. 艾宾浩斯复习计划
- 根据记忆规律自动生成复习时间表
- 支持第1/2/4/7/15/30天复习节点
- 遗忘曲线可视化展示

### 2. 错题本管理
- 自动收集错题并分类整理
- 错因分析（知识点/审题/计算）
- 薄弱环节统计

### 3. 知识点抽查
- 随机抽题测试
- 艾宾浩斯加权抽题
- 正确率趋势分析

### 4. 学习进度追踪
- 每日/每周/每月学习报告
- 考试倒计时
- 学习时长统计

---

## 💡 使用场景

### 场景1：考公考研
> 制定科学的政治/英语/专业课复习计划
> 
> 📈 效率提升300%

### 场景2：期末考试
> 突击复习，系统梳理知识点
> 
> 📚 7天速成攻略

### 场景3：考证备考
> 建造师/会计/教师资格证等
> 
> 🎯 针对性复习

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---:|
| 单次查询 | 1元 | 随时可用 |
| 10次套餐 | 5元 | 适合尝鲜 |
| 月卡会员 | 19元 | 无限查询 |

---

## 🔧 技术栈

- **后端**：Python Flask
- **算法**：艾宾浩斯遗忘曲线模型
- **存储**：用户学习数据持久化

---

## 📝 使用注意

1. **科学记忆**：遵循艾宾浩斯曲线，新知识24小时内必须复习
2. **错题为本**：错题是提分的关键，要重点关注
3. **坚持执行**：计划再好，不执行等于零
4. **定期复盘**：每周总结，调整复习策略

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
