# financial-planner - 理财规划助手

<div align="center">
  <h1>💵 理财规划助手</h1>
  <p><strong>智能财务管理，让财富稳健增长</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-1%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## ⚠️ 重要声明

**本工具仅供参考，不构成投资建议。** 投资有风险，入市需谨慎。

---

## 🎯 功能介绍

**financial-planner（理财规划助手）** 是面向个人和家庭的智能财务管理工具，提供收支分析、预算建议、资产配置、定投策略和财务目标追踪，帮助用户实现财富稳健增长。

### 核心优势

| 对比 | 其他理财App | financial-planner |
|:---:|:---:|:---:|
| 预算制定 | 通用模板 | 智能个性化 |
| 投资建议 | 无 | 风险偏好匹配 |
| 定投策略 | 简单推荐 | 智能止盈止损 |
| 目标追踪 | 无 | 可视化进度 |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/financial-plan \
  -H "Content-Type: application/json" \
  -d '{
    "action": "allocate",
    "income": 15000,
    "expenses": "{\"房租\":2000,\"餐饮\":1500,\"交通\":500}",
    "risk_tolerance": "稳健",
    "goal": "买房"
  }'
```

### 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| action | string | 是 | budget/allocate/track |
| income | int | 否 | 月收入 |
| expenses | string | 否 | 月支出JSON |
| risk_tolerance | string | 否 | 保守/稳健/积极 |
| goal | string | 否 | 理财目标 |

### 返回示例

```json
{
  "code": 0,
  "data": {
    "title": "💵 理财规划助手",
    "subtitle": "为您制定个性化理财方案",
    "analysis": {
      "月收入": 15000,
      "月支出": 8000,
      "月结余": 7000,
      "储蓄率": "46.7%"
    },
    "allocation": {
      "银行存款": "20%",
      "债券基金": "30%",
      "指数基金": "35%",
      "股票基金": "15%"
    }
  }
}
```

---

## 📊 核心功能

### 1. 收支分析与预算
- 收入结构分析
- 支出分类统计
- 月度预算制定
- 节省建议推荐

### 2. 资产配置方案
- 风险偏好测评
- 股债平衡建议
- 基金组合推荐
- 定期再平衡提醒

### 3. 基金/股票基本面速查
- 基金持仓分析
- 股票估值指标
- 历史业绩对比

### 4. 定投策略建议
- 定投品种推荐
- 止盈止损策略
- 周/月定投对比

### 5. 财务目标追踪
- 储蓄目标设定
- 买房/买车/旅游基金
- 进度可视化

---

## 💡 使用场景

### 场景1：月光族
> 制定预算，摆脱月光
> 
> 💰 月存5000+，1年存6万

### 场景2：存钱买房
> 设定目标，规划储蓄
> 
> 🏠 3年攒够首付

### 场景3：投资新手
> 了解基金定投和资产配置
> 
> 📈 稳健起步，复利增长

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---:|
| 单次查询 | 1元 | 随时可用 |
| 10次套餐 | 5元 | 适合尝鲜 |
| 月卡会员 | 19元 | 无限查询 |

---

## ⚠️ 风险提示

1. 本工具仅供参考，不构成任何投资建议
2. 投资有风险，入市需谨慎
3. 基金/股票投资存在本金亏损可能
4. 历史业绩不代表未来表现
5. 理财决策请咨询专业理财顾问

---

## 🔧 技术栈

- **后端**：Python Flask
- **财务模型**：复利/定投计算
- **风控**：风险偏好评估模型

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
