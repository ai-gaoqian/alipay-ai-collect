# legal-doc-assistant - 法律文书助手

<div align="center">
  <h1>⚖️ 法律文书助手</h1>
  <p><strong>智能合同生成与审查，让法律文书不再难懂</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-3%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## ⚠️ 重要声明

**本工具仅供参考，不构成法律建议。** 如涉及重大法律事项，请咨询专业律师。

---

## 🎯 功能介绍

**legal-doc-assistant（法律文书助手）** 是面向个人和中小企业的智能合同生成与审查工具，提供劳动合同、租赁合同、合作协议、保密协议等常用合同模板，支持条款解读、风险提示和修订建议。

### 核心优势

| 对比 | 网上模板 | legal-doc |
|:---:|:---:|:---:|
| 风险识别 | 无 | AI智能识别 |
| 个性化 | 固定模板 | 智能填充 |
| 条款解读 | 无 | 逐条解释 |
| 修订建议 | 无 | 专业建议 |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/legal-doc \
  -H "Content-Type: application/json" \
  -d '{
    "type": "contract",
    "content": "生成一份劳动合同，甲方为XX公司，乙方为员工，合同期限1年",
    "doc_type": "labor"
  }'
```

### 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| type | string | 是 | contract/review/risk/template |
| content | string | 是 | 文书内容或需求描述 |
| doc_type | string | 否 | labor/rental/partnership/nda/other |

### 返回示例

```json
{
  "code": 0,
  "data": {
    "title": "⚖️ 法律文书助手",
    "subtitle": "为您生成标准劳动合同",
    "document": {
      "类型": "劳动合同",
      "版本": "标准版"
    },
    "risk_points": [
      {
        "条款": "第七条 保密条款",
        "风险": "中",
        "说明": "建议明确保密范围和违约责任"
      }
    ]
  }
}
```

---

## 📊 核心功能

### 1. 合同模板库
- 劳动合同（正式/兼职/实习）
- 租赁合同（房屋/商铺/设备）
- 合作协议（合伙/投资/项目）
- 保密协议（NDA）

### 2. 合同生成
- 输入需求自动生成
- 关键条款智能填充
- 标准格式排版

### 3. 条款解读
- 逐条解释法律术语
- 标注重点条款
- 提供案例说明

### 4. 风险点识别
- 高亮显示风险条款
- 风险等级评估
- 防范建议

---

## 💡 使用场景

### 场景1：创业公司
> 需要制定员工合同、合作协议
> 
> 📄 快速生成标准合同

### 场景2：租房签合同
> 房东/租客房租签合同防坑
> 
> ⚠️ 风险提示避免纠纷

### 场景3：商务合作
> 投资、合伙、项目合作
> 
> ✏️ 专业修订建议

---

## 💰 定价

| 类型 | 价格 | 说明 |
|:---:|:---:|:---:|
| 单次查询 | 3元 | 随时可用 |
| 10次套餐 | 15元 | 适合尝鲜 |
| 月卡会员 | 49元 | 无限查询 |

---

## ⚠️ 法律声明

1. 本工具生成的合同模板仅供参考使用
2. 不构成任何形式的法律建议或律师代理
3. 如涉及重大权益或复杂法律关系，请咨询专业律师
4. 工具不对合同的法律效力承担责任

---

## 🔧 技术栈

- **后端**：Python Flask
- **模板库**：常见合同标准模板
- **NLP**：法律术语识别与解读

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
