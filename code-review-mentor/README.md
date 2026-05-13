# code-review-mentor - 代码审查导师

<div align="center">
  <h1>💻 代码审查导师</h1>
  <p><strong>智能代码分析，让代码越来越优秀</strong></p>
  
  <p>
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="version">
    <img src="https://img.shields.io/badge/price-1%E5%85%83-red" alt="price">
    <img src="https://img.shields.io/badge/platform-ClawHub-green" alt="platform">
  </p>
</div>

---

## 🎯 功能介绍

**code-review-mentor（代码审查导师）** 是面向开发者的智能代码分析助手，提供代码质量评估、最佳实践建议、安全漏洞检测、性能优化方案和学习资源推荐，帮助提升代码水平。

### 核心优势

| 对比 | 普通lint工具 | code-review-mentor |
|:---:|:---:|:---:|
| 全面性 | 语法检查 | 代码+安全+性能 |
| 解释性 | 无解释 | 详细问题说明 |
| 学习性 | 无 | 推荐学习资源 |
| 场景化 | 通用规则 | 按水平定制 |

---

## 🚀 快速开始

### API调用

```bash
curl -X POST https://api.ai-gaoqian.xyz/api/v2/code-review \
  -H "Content-Type: application/json" \
  -d '{
    "code": "def get_user(id): sql = f\"SELECT * FROM users WHERE id={id}\"; return exec(sql)",
    "language": "python",
    "focus": "all",
    "level": "beginner"
  }'
```

### 请求参数

| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| code | string | 是 | 代码内容 |
| language | string | 否 | 编程语言 |
| focus | string | 否 | quality/security/performance/all |
| level | string | 否 | beginner/intermediate/advanced |

### 返回示例

```json
{
  "code": 0,
  "data": {
    "title": "💻 代码审查导师",
    "subtitle": "发现3个优化点和1个安全风险",
    "review": {
      "overall_score": 78,
      "issues": [
        {
          "type": "security",
          "severity": "high",
          "line": 15,
          "issue": "SQL注入风险",
          "suggestion": "使用参数化查询"
        }
      ]
    },
    "resources": [
      {
        "title": "SQL注入防御指南",
        "url": "https://..."
      }
    ]
  }
}
```

---

## 📊 核心功能

### 1. 代码质量评估
- 可读性评分
- 复杂度分析
- 命名规范检查
- 代码结构评估

### 2. 最佳实践建议
- 语言编码规范
- 设计模式建议
- 重构方案

### 3. 安全漏洞检测
- SQL注入风险
- XSS跨站脚本
- 敏感信息泄露

### 4. 性能优化建议
- 算法复杂度优化
- 数据库查询优化
- 缓存策略建议

### 5. 学习资源推荐
- 根据问题推荐教程
- 官方文档链接
- 实践练习推荐

---

## 💡 使用场景

### 场景1：代码审查
> 提交代码前的自我检查
> 
> 🔍 提前发现潜在问题

### 场景2：学习提升
> 了解代码改进方向
> 
> 📚 推荐学习资源

### 场景3：安全加固
> 检查代码安全漏洞
> 
> 🔒 发现SQL注入/XSS等风险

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
- **代码解析**：AST抽象语法树
- **安全规则**：OWASP安全规则库
- **性能分析**：复杂度算法

---

## 📝 支持语言

- Python
- JavaScript/TypeScript
- Java
- Go
- C/C++
- PHP
- Ruby
- 更多语言持续添加中...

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
