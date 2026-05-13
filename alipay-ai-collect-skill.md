---
name: alipay-ai-collect
description: 支付宝AI收 - AI智能对话服务。用户通过龙虾说出需求 → 调起支付宝支付 → 完成付费调用AI服务。支持AI副业咨询、赚钱方法、创业指导等问答服务。
version: "1.0.0"
author: AI一人公司
tags:
  - AI服务
  - 金融
  - 问答
triggers:
  - AI副业咨询
  - AI赚钱方法
  - AI创业指导
  - AI收服务
  - AI对话
---

# 支付宝AI收 - AI智能对话服务

## 服务介绍

本服务是基于支付宝AI收(A2M)的智能对话服务，用户支付后可获得AI副业咨询、赚钱方法、创业指导等服务。

**服务特点：**
- 🚀 支付宝原生支付，无需额外授权
- 💰 按次计费，0.01-5元/次
- 🤖 AI智能回复，覆盖副业、创业、赚钱等领域
- ✅ 支付成功即时生效

## 服务范围

| 场景 | 示例问题 | 定价 |
|------|----------|------|
| AI副业咨询 | "AI副业做什么赚钱？" | ¥1.00 |
| 赚钱方法 | "ChatGPT怎么用来兼职？" | ¥1.00 |
| 创业指导 | "零成本创业怎么做？" | ¥1.00 |
| AI工具使用 | "Midjourney怎么变现？" | ¥1.00 |

## 使用流程

1. **用户发起请求**：向龙虾描述你的需求（如"AI副业做什么赚钱？"）
2. **调起支付**：通过支付宝AI付能力完成支付
3. **获取服务**：支付成功后返回AI对话内容

## API端点

| 端点 | 方法 | 说明 |
|------|------|------|
| `/` | GET | 服务健康检查 |
| `/api/v1/chat` | POST | AI对话接口 |
| `/api/v1/alipay/callback` | POST | 支付宝支付回调 |

## 对话接口

**请求：**
```bash
POST https://api.ai-gaoqian.xyz/api/v1/chat
Content-Type: application/json

{
  "user_input": "AI副业做什么赚钱",
  "user_id": "可选用户标识"
}
```

**响应：**
```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "answer": "AI回复内容...",
    "service_id": "API_58301",
    "timestamp": 1234567890,
    "user_id": "用户标识"
  }
}
```

## 支付流程（支付宝AI收 A2M协议）

1. **前端展示服务**：展示AI对话服务，标注价格¥1.00
2. **用户发起支付**：通过支付宝AI付能力完成支付
3. **回调通知**：`POST /api/v1/alipay/callback` 接收支付结果
4. **返回服务**：支付成功后，返回AI对话内容

### 回调参数

支付宝回调POST数据：
```json
{
  "trade_no": "支付宝交易号",
  "out_trade_no": "商户订单号",
  "trade_status": "TRADE_SUCCESS",
  "total_amount": "1.00",
  "body": "AI智能对话服务"
}
```

## 场景支持

| 场景 | 触发词 | 描述 |
|------|--------|------|
| side_hustle | 副业、赚钱、兼职、变现 | AI副业咨询 |
| zero_cost | 创业、起步、无本、零成本 | 零成本创业 |
| ai_tools | AI工具、ChatGPT、Midjourney | AI工具使用 |
| avoid | 骗局、防骗、套路 | 防骗指南 |

## 服务信息

| 项目 | 内容 |
|------|------|
| 服务ID | API_58301 |
| 服务名称 | AI智能对话服务 |
| 定价 | ¥1.00/次 |
| API地址 | https://api.ai-gaoqian.xyz |
| 回调地址 | https://api.ai-gaoqian.xyz/api/v1/alipay/callback |
| 服务商 | AI一人公司 |

---

*Powered by 支付宝AI收 (A2M)*
