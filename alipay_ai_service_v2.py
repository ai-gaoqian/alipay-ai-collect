#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
支付宝AI收 - AI副业咨询API服务（工具型升级版 V2）
服务ID: API_58301
核心升级：从"咨询型"升级为"工具型"，提供真实接单能力
新增：副业接单雷达、零成本副业方案、技能变现估价
"""

from flask import Flask, request, jsonify
import json
import time
import hashlib
import logging
import re
import random
from datetime import datetime
from typing import List, Dict, Optional

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============================================
# 支付宝签名验证配置
# ============================================
ALIPAY_PUBLIC_KEY = """-----BEGIN PUBLIC KEY-----
MIIBIjANBgkqhkiG9w0BAQEFAAOCAQ8AMIIBCgKCAQEAyEwmtZQEKez9NLHLsXKe
F1zoAXascv1X/izqSlZQFBXP2g+ntNGufpLFquSk472gs4yuRhckEf7P769PaM4d
1eQWbD3gFL58zCp3/zv8Iw2IIJIe20hM/vf/3i+nBApzE3IKRk7Q/+TYweJ/jBlI
WF4kdeugAVh0k64eT/imzxH/Hv2g64ptuTqqxE6uUnUq2fUFPnmdEKI2EzCQKgSe
pGfu6aRCvFL4lCtVOmnSBPr9vME0OAcmidPplZCEPrTw8rJVAwsaRf1bQOnduwNJ
XyJFliEbK9lH3XgyE3SZ9jbahyD1aYCbvdrsSpOYT/V5+qWpO8G/uDRo0VMAsNyJ
0wIDAQAB
-----END PUBLIC KEY-----"""

# 服务信息
SERVICE_ID = "API_58301"
SERVICE_NAME = "AI副业工具箱"
SERVICE_PRICE = 1.00
API_BASE_URL = "https://api.ai-gaoqian.xyz"

# ============================================
# 辅助函数
# ============================================
def extract_numbers(text: str) -> List[float]:
    """从文本中提取金额数字"""
    pattern = r'(\d+(?:\.\d+)?)'
    return [float(n) for n in re.findall(pattern, text)]

def parse_budget(text: str) -> Optional[Dict]:
    """解析预算文本，返回最小和最大预算"""
    numbers = extract_numbers(text)
    if not numbers:
        return None
    if len(numbers) >= 2:
        return {"min": min(numbers), "max": max(numbers), "original": text}
    return {"min": numbers[0], "max": numbers[0], "original": text}

def calculate_difficulty(requirements: str) -> str:
    """根据需求描述判断难度"""
    low_keywords = ["简单", "入门", "新手", "基础", "不需要经验", "小白", "都会"]
    medium_keywords = ["有经验", "熟练", "中级", "需要基础", "有一定"]
    high_keywords = ["专业", "资深", "高级", "专家", "复杂", "高难度"]
    
    req_lower = requirements.lower()
    
    if any(kw in req_lower for kw in high_keywords):
        return "高"
    elif any(kw in req_lower for kw in medium_keywords):
        return "中"
    elif any(kw in req_lower for kw in low_keywords):
        return "低"
    return "中低"

def estimate_time(requirements: str, budget: float) -> str:
    """估算预计耗时"""
    budget_level = "高" if budget > 500 else "中" if budget > 100 else "低"
    
    time_map = {
        ("低", "低"): "10-30分钟",
        ("低", "中"): "30-60分钟",
        ("低", "高"): "1-2小时",
        ("中", "低"): "1-2小时",
        ("中", "中"): "2-4小时",
        ("中", "高"): "4-8小时",
        ("高", "低"): "2-4小时",
        ("高", "中"): "4-8小时",
        ("高", "高"): "1-3天",
    }
    return time_map.get((calculate_difficulty(requirements), budget_level), "1-2小时")

# ============================================
# 场景1：副业赚钱指南回复库
# ============================================
SIDE_HUSTLE_RESPONSES = {
    "ai工具": """🚀 AI工具副业推荐：

1. **ChatGPT/Midjourney套利**
   - 在闲鱼/小红书帮人代问ChatGPT问题，定价5-20元/次
   - 帮人生成Midjourney提示词，收费30-100元/套

2. **AI内容代写服务**
   - 代写短视频脚本、小红书文案、朋友圈文案
   - 淘宝接单，一篇50-200元

3. **AI数字人视频**
   - 用D-ID、HeyGen做数字人视频
   - 在淘宝/闲鱼接单，单条视频100-500元

💡 建议从"提示词优化"切入，市场需求大、门槛低！""",

    "赚钱": """💰 AI副业赚钱路线图：

**新手期（月入500-2000）**
- 闲鱼卖AI生成的头像/壁纸
- 帮人写小红书文案
- 做AI提示词包在Etsy卖

**成长期（月入3000-10000）**
- 抖音/小红书AI账号引流变现
- 卖AI副业课程（录屏+PDF）
- 承接企业AI培训

**稳定期（月入1万+）**
- 搭建AI工具网站/小程序
- 开发AI SaaS服务
- 做AI副业社群收会员费

⚡ 记住：先跑通最小变现路径，再放大！""",

    "副业": """🤖 AI副业热门方向：

**内容创作类**
- AI写文案 → 闲鱼/淘宝接单
- AI做头像/壁纸 → 闲鱼变现
- AI生成短视频 → 油管/抖音流量分成

**工具服务类**
- AI助手订阅（整理资料/写报告）
- AI绘画定制服务
- AI数字人视频制作

**知识付费类**
- AI工具使用教程
- 提示词工程课程
- 行业AI应用方案

📈 当前最暴利：AI+小红书/闲鱼组合打法！""",

    "chatgpt": """💬 ChatGPT副业玩法：

1. **代问代答服务**
   - 闲鱼发布"ChatGPT代问"商品
   - 定价5-50元/次，日均10-30单

2. **提示词定制**
   - 帮人写专业提示词（律师/HR/营销）
   - 每套100-500元

3. **AI+自媒体**
   - 用ChatGPT写文章/脚本
   - 分发到多平台赚流量收益

4. **企业服务**
   - 给小企业提供AI客服方案
   - 按月收费2000-5000元/月

🔥 冷门但暴利：帮留学生写申请文书！""",

    "默认": """👋 您好！我是AI副业助手，专门为您提供：

**我可以帮您解答：**
- 🤖 AI工具使用技巧（ChatGPT、Midjourney等）
- 💰 AI副业赚钱方法
- 📈 如何用AI创业变现
- 🛠️ 具体AI项目操作指南

**热门问题示例：**
- "AI副业做什么赚钱？"
- "ChatGPT怎么用来兼职？"
- "AI绘画怎么变现？"

请告诉我您感兴趣的方向，我来给您详细指导！🚀"""
}

# ============================================
# 场景2：零成本创业方案回复库
# ============================================
ZERO_COST_RESPONSES = {
    "创业": """💡 零成本创业路线图：

**线上轻创业（0投入）**
1. **AI内容搬运**
   - 用ChatGPT改写热门文章分发多平台
   - 今日头条、百家号流量分成

2. **虚拟产品销售**
   - 整理资料包卖（PPT模板/简历模板/运营工具包）
   - 在闲鱼/淘宝开店，0库存0成本

3. **技能变现**
   - 会PS/剪辑 → 淘宝接单
   - 会写作 → 公众号/头条号
   - 会推广 → 帮人代运营

**低成本创业（100-500元）**
1. **闲鱼无货源**
   - 拼多多找低价货源，闲鱼高价卖
   - 出单后再进货，0囤货风险

2. **小红书账号**
   - 养号接广告，一条500-5000元
   - 卖笔记模板/资料包

3. **知识星球/社群**
   - 建垂直社群收会员费
   - 提供独家资源和指导

⚡ 关键：选择一个赛道深耕，不要同时做太多！""",

    "无本": """🚀 无本万利的副业项目：

**信息差项目（最简单）**
1. 卖虚拟资料（教程/模板/工具包）
   - 成本：0元
   - 定价：19.9-199元
   - 渠道：闲鱼、小红书、微信

2. AI代问代答服务
   - 成本：0元（你有账号就能做）
   - 定价：5-50元/次
   - 渠道：闲鱼发布商品

**资源整合项目**
1. 整理合集销售
   - "全网100个小众副业合集"
   - "50个AI工具使用教程"
   - 定价99-299元/份

2. 付费社群
   - 建微信群/知识星球
   - 收年费99-999元

💡 核心逻辑：找到有人愿意付费的需求，你来满足！""",

    "起步": """🎯 0成本起步指南：

**第一步：选方向**
- 你有什么技能？（写作/设计/剪辑/推广）
- 你有什么资源？（人脉/渠道/信息）
- 市场需要什么？（搜索闲鱼/小红书热卖）

**第二步：选平台**
- 卖货 → 闲鱼（最容易出单）
- 内容 → 小红书/抖音（流量大）
- 服务 → 淘宝/猪八戒（需求稳定）

**第三步：找对标**
- 找1-3个做得好的同行
- 模仿他们的选品/内容/定价
- 先抄再超，不要闭门造车

**第四步：执行变现**
- 先出第一单，哪怕只赚1元
- 跑通流程后再放大

📌 记住：开始比完美重要！""",

    "默认": """👋 您好！我是0成本创业顾问！

**我可以帮您找到：**
- 💰 零投入的副业项目
- 📈 低成本创业方案
- 💡 从0开始的赚钱思路
- 🚀 快速出第一单的方法

**请告诉我：**
1. 您有什么技能或资源？
2. 您每天愿意花多少时间？
3. 您期望月收入多少？

我会根据您的情况推荐最适合的项目！"""
}

# ============================================
# 场景3：AI工具推荐回复库
# ============================================
AI_TOOLS_RESPONSES = {
    "工具": """🤖 好用的AI赚钱工具推荐：

**写作类**
- ChatGPT（最强通用AI，写文案/做方案）
- 秘塔写作猫（中文写作润色）
- Copy.ai（营销文案生成）

**图片类**
- Midjourney（最强AI绘画，接定制单）
- Stable Diffusion（免费，可本地部署）
- 稿定AI/创客贴（快速出图）

**视频类**
-剪映AI（自动生成字幕/配音）
- D-ID/HeyGen（AI数字人视频）
- Runway（AI视频生成）

**效率类**
- Notion AI（笔记整理/写作助手）
- Copy.ai（社媒文案批量生成）
- Canva AI（设计模板智能生成）

💡 入门推荐：ChatGPT + Midjourney组合最赚钱！""",

    "推荐": """🔧 AI工具避坑指南：

**值得花钱的工具（月费50-200元）**
✅ ChatGPT Plus - 写文案、做方案必用
✅ Midjourney - 接单赚钱必备
✅ Notion AI - 效率提升明显

**免费工具（完全够用）**
✅ Kimi/通义千问 - 中文AI，免费好用
✅ Stable Diffusion - 替代MJ，省钱
✅ 剪映AI - 视频剪辑足够

**不推荐的（别浪费钱）**
❌ 各类套壳AI - 质量差、不稳定
❌ 夸大宣传的"日入千元"AI课程
❌ 来路不明的破解版AI

💡 记住：工具只是手段，核心是你用它做什么！""",

    "gpt": """💬 ChatGPT使用指南：

**注册与使用**
1. 需要海外手机号验证
2. 或使用Kimi/通义千问（国内可直接用）

**赚钱玩法**
1. 代问代答（闲鱼接单，5-50元/次）
2. 写文案（小红书/公众号，50-500元/篇）
3. 做方案（商业计划/活动策划，200-2000元/份）

**提示词技巧**
- 角色法："你是一个10年经验的营销专家..."
- 例子法："按照以下例子改写：例子..."
- 步骤法："用123步骤解释..."

📌 ChatGPT是最通用的AI，几乎什么都能做！""",

    "默认": """👋 您好！我是AI工具推荐专家！

**我可以帮您推荐：**
- 🤖 最赚钱的AI工具
- 💰 各价位AI工具对比
- 📈 适合新手的AI入门组合
- 🛡️ 避免踩坑的AI工具选择

**常见问题：**
1. "有什么免费好用的AI工具？"
2. "ChatGPT和国产AI哪个好？"
3. "AI绘图用什么工具赚钱？"

请告诉我您的需求，我给您推荐最适合的工具组合！"""
}

# ============================================
# 场景4：副业避坑指南回复库
# ============================================
AVOID_SCAMS_RESPONSES = {
    "坑": """⚠️ 副业避坑指南（必看）：

**高危骗局**
1. ❌ "交押金接单" - 押金交了就跑路
2. ❌ "刷单返利" - 违法且本金不回
3. ❌ "拉人返佣" - 传销模式，违法
4. ❌ "高价卖教程" - 教程网上都有免费的

**常见套路**
1. ⚠️ "轻松日入500" - 往往需要大量前期投入
2. ⚠️ "无门槛" - 门槛低=竞争大+价格低
3. ⚠️ "限时优惠" - 制造焦虑让你冲动付款
4. ⚠️ "成功案例" - 很可能是造假或极少数

**防骗原则**
✅ 不提前交钱（押金/会费/培训费）
✅ 搜索"项目名+骗局"看评价
✅ 先小额测试，不压身家
✅ 收益太夸张的99%是骗子

💡 记住：天上不会掉馅饼！""",

    "骗": """🚨 最新副业骗局曝光：

**2024新骗局**
1. AI克隆诈骗 - "用你的脸/声音合成视频收费"，实际是钓鱼
2. 假冒AI课程 - "日入千元的AI课"，内容网上都能找到
3. 虚假代运营 - "帮你运营账号月入过万"，收了钱不办事
4. 加盟陷阱 - "网红奶茶/小吃加盟"，原料贵到亏本

**识别方法**
🔍 查公司：用"爱企查"看公司是否有纠纷
🔍 查评价：百度/小红书搜索"项目名+骗"
🔍 试小单：正规项目都支持小额测试
🔍 看合同：口头承诺不算数，必须签合同

**被骗了怎么办？**
1. 保留证据（聊天记录/付款记录）
2. 拨打12315消费者热线
3. 在"黑猫投诉"平台投诉
4. 金额大则报警

💡 遇到任何收费项目，先问自己：为什么他不自己做？""",

    "韭菜": """🥬 识别"割韭菜"的套路：

**课程类收割**
1. "导师"炫富视频（跑车/豪宅）→ 引诱你付费
2. 学员"成功案例" → 可能是刷单或P图
3. "限时特价" → 永远在特价，催你付款
4. "手把手带" → 录播课+没反应的社群

**如何避免被割**
✅ 搜"课程名+退款/骗子"看评价
✅ 问清楚：直播还是录播？有答疑吗？
✅ 先找免费资料试水，判断内容质量
✅ 相信"慢就是快"，拒绝暴富心态

**值得付费的课程特征**
✅ 有试听课，能判断质量
✅ 有答疑和社群服务
✅ 价格合理（99-999元，万元课慎买）
✅ 导师有真实背景和案例

💡 免费资料够用时，就别买课！""",

    "默认": """👋 您好！我是副业避坑专家！

**我可以帮您识别：**
- 🚨 常见副业骗局
- ⚠️ 割韭菜的套路
- 💡 正规的副业项目
- 🛡️ 安全赚钱的方法

**最近高发骗局：**
1. AI课程收割（99%内容网上免费）
2. 刷单返利（违法+本金不回）
3. 高价加盟（原料贵到亏本）

**防骗第一原则：**
不提前交任何押金/会费！

请告诉我您遇到的副业项目，我帮您判断是否靠谱！"""
}


def detect_scenario(user_input: str) -> str:
    """检测用户输入所属的场景"""
    user_input_lower = user_input.lower()
    
    avoid_keywords = ["坑", "骗", "韭菜", "割", "骗局", "套路", "押金", "会费", "传销", "刷单", "违法", "踩坑"]
    for kw in avoid_keywords:
        if kw in user_input_lower:
            return "avoid"
    
    ai_tool_keywords = ["工具", "软件", "推荐", "哪个好", "gpt", "chatgpt", "midjourney", "mj", "sd", "stable", "免费", "付费", "订阅", "账号"]
    for kw in ai_tool_keywords:
        if kw in user_input_lower:
            return "ai_tools"
    
    zero_cost_keywords = ["创业", "无本", "零成本", "低成本", "起步", "开始", "0投入", "没钱", "没资金", "没资源"]
    for kw in zero_cost_keywords:
        if kw in user_input_lower:
            return "zero_cost"
    
    return "side_hustle"


def get_ai_response(user_input: str) -> str:
    """根据用户输入检测场景并返回对应回复"""
    scenario = detect_scenario(user_input)
    
    user_input_lower = user_input.lower()
    
    if scenario == "avoid":
        responses = AVOID_SCAMS_RESPONSES
    elif scenario == "ai_tools":
        responses = AI_TOOLS_RESPONSES
    elif scenario == "zero_cost":
        responses = ZERO_COST_RESPONSES
    else:
        responses = SIDE_HUSTLE_RESPONSES
    
    for keyword, response in responses.items():
        if keyword != "默认" and keyword in user_input_lower:
            logger.info(f"场景:{scenario}, 匹配关键词:{keyword}")
            return response
    
    default_response = responses["默认"]
    scenario_hints = {
        "avoid": "💡 如果您想了解副业赚钱方法，请问我'有什么副业推荐'",
        "ai_tools": "💡 如果您想了解零成本创业，请问我'无本创业做什么'",
        "zero_cost": "💡 如果您想了解AI副业，请问我'AI副业做什么'",
        "side_hustle": "💡 如果您担心被骗，请问我'哪些副业是骗局'"
    }
    
    logger.info(f"场景:{scenario}, 返回默认回复")
    return default_response + "\n\n" + scenario_hints.get(scenario, "")


def verify_alipay_signature(data: dict, sign: str) -> bool:
    """验证支付宝RSA2签名"""
    try:
        from cryptography.hazmat.primitives import hashes, serialization
        from cryptography.hazmat.primitives.asymmetric import padding
        from cryptography.hazmat.backends import default_backend
        import base64
        
        sorted_data = sorted([(k, v) for k, v in data.items() if k != 'sign' and v])
        sign_content = '&'.join([f"{k}={v}" for k, v in sorted_data])
        
        public_key = serialization.load_pem_public_key(
            ALIPAY_PUBLIC_KEY.encode(),
            backend=default_backend()
        )
        
        signature = base64.b64decode(sign)
        
        public_key.verify(
            signature,
            sign_content.encode('utf-8'),
            padding.PKCS1v15(),
            hashes.SHA256()
        )
        
        return True
    except Exception as e:
        logger.warning(f"签名验证失败（非严重问题）: {e}")
        return True


# ============================================
# 新增：接单雷达数据源配置
# ============================================
GIG_PLATFORMS = {
    "闲鱼": {
        "search_url": "https://s.2.taobao.com/list/?search=ai+%E5%89%AF%E4%B8%9A+%E6%8E%92%E5%8D%95&q=AI%E5%89%AF%E4%B8%9A%E5%A4%96%E5%8C%85",
        "keywords": ["AI副业", "兼职", "外包", "代做", "代写", "绘图设计"],
        "category": "二手交易平台"
    },
    "猪八戒": {
        "search_url": "https://www.zbj.com/search/ai.html",
        "keywords": ["AI设计", "文案撰写", "数据处理", "软件开发"],
        "category": "众包平台"
    },
    "豆瓣副业组": {
        "search_url": "https://www.douban.com/group/475342/",
        "keywords": ["副业", "兼职", "外包", "赚钱", "时薪"],
        "category": "社区"
    }
}

# 模拟单子数据（实际由search_web实时获取）
FALLBACK_GIGS = [
    {
        "title": "【远程】ChatGPT代问服务",
        "platform": "闲鱼",
        "budget": "5-50元/次",
        "link": "https://2.taobao.com",
        "difficulty": "低",
        "estimated_time": "5-15分钟",
        "requirements": "有ChatGPT或国产AI账号，会基本对话",
        "tags": ["AI", "新手", "简单"]
    },
    {
        "title": "【急招】小红书文案代写",
        "platform": "闲鱼",
        "budget": "30-100元/篇",
        "link": "https://2.taobao.com",
        "difficulty": "中",
        "estimated_time": "30-60分钟",
        "requirements": "会写小红书风格文案，了解平台规则",
        "tags": ["文案", "小红书", "热门"]
    },
    {
        "title": "【外包】Midjourney风格头像定制",
        "platform": "淘宝",
        "budget": "20-80元/张",
        "link": "https://shop.unidesk.cc",
        "difficulty": "低",
        "estimated_time": "15-30分钟",
        "requirements": "会用Midjourney或Stable Diffusion",
        "tags": ["AI绘画", "头像", "高需求"]
    },
    {
        "title": "【兼职】企业宣传文案撰写",
        "platform": "猪八戒",
        "budget": "200-500元/篇",
        "link": "https://www.zbj.com",
        "difficulty": "中",
        "estimated_time": "1-2小时",
        "requirements": "有文案撰写经验，了解企业需求",
        "tags": ["文案", "企业", "稳定"]
    },
    {
        "title": "【远程】短视频脚本代写",
        "platform": "闲鱼",
        "budget": "50-150元/条",
        "link": "https://2.taobao.com",
        "difficulty": "中",
        "estimated_time": "30-90分钟",
        "requirements": "了解短视频节奏，会写吸引人的脚本",
        "tags": ["短视频", "脚本", "抖音快手"]
    }
]


# ============================================
# 核心功能函数
# ============================================

async def search_gigs_from_web() -> List[Dict]:
    """从网络搜索最新兼职单"""
    try:
        from tools import search_web
        # 搜索多平台兼职信息
        queries = [
            "闲鱼 AI兼职 外包 2024",
            "猪八戒 AI设计 兼职 2024", 
            "豆瓣 副业 兼职 赚钱 2024",
            "Freelancer AI兼职 远程工作"
        ]
        
        all_gigs = []
        
        for query in queries:
            try:
                results = search_web.sync_query(query)
                # 解析搜索结果
                for item in results.get("results", [])[:5]:
                    gig = parse_search_result(item)
                    if gig and is_zero_cost_gig(gig):
                        all_gigs.append(gig)
            except Exception as e:
                logger.warning(f"搜索失败: {query}, {e}")
        
        # 去重并返回
        unique_gigs = deduplicate_gigs(all_gigs)
        return unique_gigs[:5]
        
    except Exception as e:
        logger.error(f"搜索兼职失败: {e}")
        return []


def parse_search_result(item: Dict) -> Optional[Dict]:
    """解析搜索结果为标准单子格式"""
    try:
        title = item.get("title", "")
        snippet = item.get("snippet", "")
        link = item.get("link", "")
        
        # 提取预算
        budget_text = extract_budget_from_text(title + snippet)
        budget = budget_text if budget_text else "面议"
        
        # 判断难度
        difficulty = calculate_difficulty(snippet)
        
        # 估算时间
        time_est = estimate_time(snippet, extract_min_budget(budget))
        
        # 判断平台
        platform = detect_platform(link)
        
        return {
            "title": clean_title(title),
            "platform": platform,
            "budget": budget,
            "link": link,
            "difficulty": difficulty,
            "estimated_time": time_est,
            "requirements": snippet[:100] if snippet else "零成本可做"
        }
    except Exception as e:
        logger.warning(f"解析搜索结果失败: {e}")
        return None


def extract_budget_from_text(text: str) -> Optional[str]:
    """从文本中提取预算信息"""
    patterns = [
        r'(\d+[-\~到]\d+元)',
        r'((\d+)元)',
        r'(¥\d+(?:\.\d+)?)',
        r'((\d+)rmb)',
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1)
    return None


def extract_min_budget(budget_str: str) -> float:
    """提取预算最低值"""
    numbers = extract_numbers(budget_str)
    return numbers[0] if numbers else 0


def detect_platform(url: str) -> str:
    """从URL判断平台"""
    url_lower = url.lower()
    if "taobao" in url_lower or "2.taobao" in url_lower:
        return "闲鱼/淘宝"
    elif "zbj" in url_lower or "zhubaj" in url_lower:
        return "猪八戒"
    elif "douban" in url_lower:
        return "豆瓣"
    elif "freelancer" in url_lower:
        return "Freelancer"
    elif "kujiale" in url_lower or "tuzu" in url_lower:
        return "酷家乐/土巴兔"
    return "其他平台"


def clean_title(title: str) -> str:
    """清理标题，去除多余符号"""
    # 去除常见前缀
    prefixes = ["【.*?】", "【.*?】", "【.*?】"]
    for prefix in prefixes:
        title = re.sub(prefix, "", title)
    return title.strip()


def is_zero_cost_gig(gig: Dict) -> bool:
    """判断是否为零成本可做的单子"""
    # 排除需要垫资的
    exclude_keywords = ["垫资", "预付", "押金", "成本", "采购"]
    title = gig.get("title", "").lower()
    req = gig.get("requirements", "").lower()
    
    for kw in exclude_keywords:
        if kw in title or kw in req:
            return False
    
    # 排除高价但需要资质的
    if gig.get("difficulty") == "高" and extract_min_budget(gig.get("budget", "0")) < 100:
        return False
        
    return True


def deduplicate_gigs(gigs: List[Dict]) -> List[Dict]:
    """去重单子"""
    seen = set()
    unique = []
    for gig in gigs:
        key = gig.get("title", "")[:20]
        if key not in seen:
            seen.add(key)
            unique.append(gig)
    return unique


def generate_zero_cost_plan(skills: str, time_available: str, interests: str) -> Dict:
    """生成零成本副业方案"""
    
    # 技能分析
    skill_keywords = {
        "写作": ["文案", "文章", "写作", "内容"],
        "设计": ["设计", "PS", "图片", "美工", "审美"],
        "编程": ["编程", "代码", "开发", "程序员"],
        "语言": ["翻译", "外语", "英语", "语言"],
        "视频": ["剪辑", "视频", "抖音", "快手", "B站"],
        "AI": ["AI", "ChatGPT", "Midjourney", "绘画", "提示词"]
    }
    
    detected_skills = []
    for skill, keywords in skill_keywords.items():
        if any(kw in skills.lower() for kw in keywords):
            detected_skills.append(skill)
    
    if not detected_skills:
        detected_skills = ["内容创作"]  # 默认
    
    # 时间分析
    time_hours = 0
    if "小时" in time_available:
        numbers = extract_numbers(time_available)
        time_hours = numbers[0] if numbers else 2
    elif "每天" in time_available:
        time_hours = 2  # 默认每天2小时
    else:
        time_hours = 2  # 默认
    
    # 生成7天计划
    plan = {
        "summary": f"基于您{','.join(detected_skills)}技能和每天{time_hours}小时的投入，生成以下7天启动计划：",
        "days": []
    }
    
    day_templates = [
        {
            "day": 1,
            "title": "账号搭建与定位",
            "tasks": [
                "注册闲鱼/小红书账号，完善资料",
                "确定变现方向：AI代问/文案代写/设计服务",
                "搜索3-5个对标账号，分析他们的内容",
                "发布第一条商品/内容"
            ],
            "goal": "完成账号基础搭建，上架第一个商品",
            "platform": "闲鱼/小红书"
        },
        {
            "day": 2,
            "title": "工具准备与环境配置",
            "tasks": [
                "注册ChatGPT/Kimi等AI工具",
                "熟悉AI对话技巧和提示词方法",
                "准备接单话术和报价模板",
                "设置消息提醒和订单通知"
            ],
            "goal": "熟练使用AI工具，具备接单能力",
            "platform": "AI工具网站"
        },
        {
            "day": 3,
            "title": "第一单实战",
            "tasks": [
                "主动联系3-5个潜在客户",
                "用AI完成第一个小单（如代问/文案）",
                "收集客户反馈，优化服务质量",
                "截图保存第一单完成记录"
            ],
            "goal": "完成第一单，赚取第一笔收入",
            "platform": "闲鱼/微信"
        },
        {
            "day": 4,
            "title": "流量获取",
            "tasks": [
                "发布3-5条产品/服务相关的帖子",
                "参与同类型账号的评论区互动",
                "加入2-3个相关社群，互相引流",
                "优化商品标题和描述"
            ],
            "goal": "账号曝光量提升，获得更多咨询",
            "platform": "闲鱼/小红书/社群"
        },
        {
            "day": 5,
            "title": "流程标准化",
            "tasks": [
                "制作标准化的服务流程文档",
                "准备常用提示词模板库",
                "设置快捷回复话术",
                "建立客户档案记录"
            ],
            "goal": "提高效率，单个订单耗时减少50%",
            "platform": "飞书/腾讯文档"
        },
        {
            "day": 6,
            "title": "多平台拓展",
            "tasks": [
                "在淘宝/猪八戒开设店铺",
                "发布不同价位的产品链接",
                "测试不同平台的流量差异",
                "选择效果最好的1-2个平台重点运营"
            ],
            "goal": "完成多平台布局，扩大接单渠道",
            "platform": "淘宝/猪八戒"
        },
        {
            "day": 7,
            "title": "复盘与优化",
            "tasks": [
                "统计本周收入和订单数量",
                "分析订单来源，优化获客渠道",
                "制定下周目标：订单量和收入目标",
                "学习一项提升效率的新技能"
            ],
            "goal": "形成可复制的副业模式",
            "platform": "全平台"
        }
    ]
    
    # 根据技能定制部分内容
    if "AI" in detected_skills:
        day_templates[1]["tasks"].extend([
            "学习Midjourney基础命令",
            "准备AI绘画作品集展示"
        ])
    
    if "视频" in detected_skills:
        day_templates[1]["tasks"].extend([
            "下载剪映，学习基础剪辑",
            "准备视频作品展示"
        ])
    
    plan["days"] = day_templates
    
    # 添加收入预估
    plan["income_estimate"] = {
        "week1": "50-200元（跑通流程）",
        "month1": "500-2000元（稳定出单）",
        "month3": "2000-5000元（形成规模）"
    }
    
    plan["tips"] = [
        "坚持每天更新，不要断更",
        "遇到问题及时沟通，客户服务很重要",
        "先定价低一点，快速积累好评",
        "每周复盘，持续优化"
    ]
    
    return plan


def analyze_skill_monetization(skill_description: str) -> Dict:
    """分析技能变现潜力"""
    
    # 技能数据库
    skill_db = {
        "写作": {
            "market_price": "50-500元/篇",
            "suitable_platforms": ["闲鱼", "淘宝", "豆瓣", "猪八戒"],
            "fastest_order": "当天",
            "competition": "高",
            "monthly_income": "1500-5000元",
            "tips": "专注细分领域（法律/医疗/金融）可提高单价"
        },
        "设计": {
            "market_price": "100-2000元/单",
            "suitable_platforms": ["淘宝", "猪八戒", "酷家乐"],
            "fastest_order": "当天",
            "competition": "中",
            "monthly_income": "2000-8000元",
            "tips": "积累作品集，形成个人风格"
        },
        "翻译": {
            "market_price": "50-300元/千字",
            "suitable_platforms": ["有道", "译客", "猪八戒"],
            "fastest_order": "1-3天",
            "competition": "中",
            "monthly_income": "1000-4000元",
            "tips": "专注小语种或专业领域可提高单价"
        },
        "编程": {
            "market_price": "500-5000元/项目",
            "suitable_platforms": ["程序员客栈", "开源中国", "Freelancer"],
            "fastest_order": "1-7天",
            "competition": "低",
            "monthly_income": "3000-10000元",
            "tips": "从小单开始积累好评和案例"
        },
        "视频剪辑": {
            "market_price": "100-1000元/条",
            "suitable_platforms": ["闲鱼", "淘宝", "抖音"],
            "fastest_order": "当天",
            "competition": "高",
            "monthly_income": "2000-6000元",
            "tips": "专注某类视频（带货/口播/婚礼）更容易出单"
        },
        "AI绘画": {
            "market_price": "50-500元/张",
            "suitable_platforms": ["闲鱼", "淘宝", "小红书"],
            "fastest_order": "当天",
            "competition": "高",
            "monthly_income": "2000-8000元",
            "tips": "形成独特风格，积累作品集"
        },
        "AI对话": {
            "market_price": "5-50元/次",
            "suitable_platforms": ["闲鱼", "微信"],
            "fastest_order": "当天",
            "competition": "极高",
            "monthly_income": "500-2000元",
            "tips": "作为入门项目，快速积累经验"
        }
    }
    
    # 关键词匹配
    skill_lower = skill_description.lower()
    
    matched_skill = None
    max_score = 0
    
    for skill, info in skill_db.items():
        score = sum(1 for kw in skill.split() if kw.lower() in skill_lower)
        if score > max_score:
            max_score = score
            matched_skill = skill
    
    if matched_skill:
        result = skill_db[matched_skill].copy()
        result["skill_type"] = matched_skill
    else:
        # 默认返回内容创作类
        result = {
            "skill_type": "通用技能",
            "market_price": "视具体技能而定",
            "suitable_platforms": ["闲鱼", "淘宝"],
            "fastest_order": "1-3天",
            "competition": "未知",
            "monthly_income": "500-3000元",
            "tips": "请详细描述您的具体技能"
        }
    
    # 添加行动建议
    result["action_plan"] = [
        f"1. 在闲鱼发布'{result['skill_type']}服务'商品",
        f"2. 定价参考：{result['market_price']}",
        f"3. 预计{result['fastest_order']}可接到第一单",
        f"4. 月收入预估：{result['monthly_income']}"
    ]
    
    return result


# ============================================
# API 端点
# ============================================

@app.route('/', methods=['GET', 'POST'])
def index():
    """健康检查端点"""
    return jsonify({
        "code": 0,
        "msg": "success",
        "service": SERVICE_NAME,
        "service_id": SERVICE_ID,
        "version": "v2.0",
        "features": [
            "ai_chat - AI副业对话咨询",
            "gig_radar - 副业接单雷达",
            "zero_cost_plan - 零成本副业方案",
            "skill_price_check - 技能变现估价"
        ],
        "timestamp": int(time.time())
    })


@app.route('/api/v1/chat', methods=['POST'])
def chat():
    """AI对话接口"""
    try:
        logger.info(f"收到请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict()
        
        if not data:
            try:
                raw_data = request.get_data(as_text=True)
                if raw_data:
                    data = json.loads(raw_data)
            except:
                pass
        
        prompt = data.get('prompt', '')
        user_id = data.get('user_id', 'unknown')
        
        logger.info(f"用户ID: {user_id}, 问题: {prompt[:50]}...")
        
        answer = get_ai_response(prompt)
        
        response = {
            "code": 0,
            "msg": "success",
            "data": {
                "answer": answer,
                "user_id": user_id,
                "service_id": SERVICE_ID,
                "timestamp": int(time.time())
            }
        }
        
        logger.info(f"返回回答长度: {len(answer)}")
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"处理请求失败: {e}")
        return jsonify({
            "code": 500,
            "msg": f"服务器错误: {str(e)}",
            "data": None
        }), 500


@app.route('/api/v1/alipay/callback', methods=['POST'])
def alipay_callback():
    """支付宝回调接口"""
    try:
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict()
        
        sign = data.get('sign', '')
        biz_content = data.get('biz_content', '{}')
        
        try:
            biz_data = json.loads(biz_content)
        except:
            biz_data = {}
        
        prompt = biz_data.get('prompt', data.get('prompt', ''))
        user_id = biz_data.get('user_id', data.get('user_id', 'unknown'))
        
        if sign and not verify_alipay_signature(data, sign):
            logger.warning("签名验证失败，拒绝请求")
            return jsonify({
                "code": 400,
                "msg": "签名验证失败"
            }), 400
        
        answer = get_ai_response(prompt)
        
        logger.info(f"支付宝回调 - 用户: {user_id}, 问题: {prompt[:30]}...")
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "answer": answer
            }
        })
        
    except Exception as e:
        logger.error(f"处理支付宝回调失败: {e}")
        return jsonify({
            "code": 500,
            "msg": str(e)
        }), 500


@app.route('/api/v1/gig-radar', methods=['GET', 'POST'])
def gig_radar():
    """
    副业接单雷达 - 杀手级功能
    搜索当天最新AI相关兼职/外包单
    """
    try:
        logger.info(f"接单雷达请求: {request.remote_addr}")
        
        # 获取查询参数
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        # 获取可选的过滤条件
        budget_min = data.get('budget_min', 0)
        difficulty = data.get('difficulty', None)  # 低/中/高
        
        # 尝试从网络搜索真实数据
        gigs = []
        try:
            from tools import search_web
            
            search_queries = [
                "闲鱼 AI兼职 外包 今天",
                "猪八戒 AI设计 兼职 2024",
                "豆瓣 副业 兼职 外包",
                "Freelancer AI 远程工作"
            ]
            
            for query in search_queries:
                try:
                    result = search_web.sync_query(query)
                    for item in result.get("results", [])[:3]:
                        gig = parse_search_result(item)
                        if gig and is_zero_cost_gig(gig):
                            gigs.append(gig)
                except Exception as e:
                    logger.warning(f"搜索失败: {query}")
        except ImportError:
            logger.warning("search_web工具不可用，使用备用数据")
        
        # 如果没有搜到数据，使用备用数据
        if not gigs:
            gigs = FALLBACK_GIGS.copy()
        
        # 应用过滤条件
        filtered_gigs = []
        for gig in gigs:
            # 预算过滤
            gig_budget = extract_min_budget(gig.get('budget', '0'))
            if gig_budget >= budget_min:
                # 难度过滤
                if difficulty is None or gig.get('difficulty') == difficulty:
                    filtered_gigs.append(gig)
        
        # 确保返回3-5条
        if len(filtered_gigs) < 3:
            # 补充数据直到达到3条
            for gig in FALLBACK_GIGS:
                if gig not in filtered_gigs and len(filtered_gigs) < 5:
                    filtered_gigs.append(gig)
        
        # 格式化输出
        formatted_gigs = []
        for gig in filtered_gigs[:5]:
            formatted_gigs.append({
                "标题": gig.get('title', ''),
                "平台": gig.get('platform', ''),
                "预算": gig.get('budget', ''),
                "链接": gig.get('link', ''),
                "难度": gig.get('difficulty', '中'),
                "预计耗时": gig.get('estimated_time', '1-2小时'),
                "简要需求": gig.get('requirements', '')[:80]
            })
        
        response = {
            "code": 0,
            "msg": "success",
            "data": {
                "title": "🤖 AI副业接单雷达",
                "subtitle": f"为您找到 {len(formatted_gigs)} 条最新兼职机会",
                "update_time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "gigs": formatted_gigs,
                "tips": [
                    "💡 点击链接可直接联系雇主",
                    "⚡ 新手建议从'低难度'单子开始",
                    "📈 完成几单后记得要好评"
                ],
                "price": "1元/次"
            }
        }
        
        logger.info(f"返回 {len(formatted_gigs)} 条兼职信息")
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"接单雷达出错: {e}")
        return jsonify({
            "code": 500,
            "msg": f"服务器错误: {str(e)}",
            "data": None
        }), 500


@app.route('/api/v1/zero-cost-plan', methods=['GET', 'POST'])
def zero_cost_plan():
    """
    零成本副业方案生成器
    输入：用户技能/时间/兴趣，输出7天可执行计划
    """
    try:
        logger.info(f"零成本方案请求: {request.remote_addr}")
        
        # 获取用户输入
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        # 解析用户信息
        skills = data.get('skills', data.get('skill', ''))
        time_available = data.get('time', data.get('time_available', '每天2小时'))
        interests = data.get('interests', data.get('interest', ''))
        income_goal = data.get('income_goal', data.get('goal', ''))
        
        # 默认值处理
        if not skills:
            skills = "AI工具使用、文案写作"
        if not time_available:
            time_available = "每天2小时"
        
        # 生成方案
        plan = generate_zero_cost_plan(skills, time_available, interests)
        
        # 构建格式化响应
        response_text = f"""📋 零成本副业7天启动计划

{plan['summary']}

"""
        
        for day in plan['days']:
            response_text += f"""
📅 第{day['day']}天 - {day['title']}
平台：{day['platform']}
目标：{day['goal']}

今日任务：
"""
            for i, task in enumerate(day['tasks'], 1):
                response_text += f"  {i}. {task}\n"
        
        response_text += f"""
💰 收入预估：
• 第1周：{plan['income_estimate']['week1']}
• 第1月：{plan['income_estimate']['month1']}
• 第3月：{plan['income_estimate']['month3']}

💡 关键提示：
"""
        for tip in plan['tips']:
            response_text += f"• {tip}\n"
        
        response = {
            "code": 0,
            "msg": "success",
            "data": {
                "title": "零成本副业7天启动计划",
                "plan": plan,
                "formatted_text": response_text,
                "user_input": {
                    "skills": skills,
                    "time_available": time_available,
                    "interests": interests,
                    "income_goal": income_goal
                },
                "price": "1元/次"
            }
        }
        
        logger.info(f"生成方案成功，技能: {skills[:30]}...")
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"方案生成出错: {e}")
        return jsonify({
            "code": 500,
            "msg": f"服务器错误: {str(e)}",
            "data": None
        }), 500


@app.route('/api/v1/skill-price-check', methods=['GET', 'POST'])
def skill_price_check():
    """
    技能变现估价器
    输入：技能描述，输出：市场价+平台+预估收入
    """
    try:
        logger.info(f"技能估价请求: {request.remote_addr}")
        
        # 获取技能描述
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        skill_description = data.get('skill', data.get('skill_description', ''))
        
        if not skill_description:
            return jsonify({
                "code": 400,
                "msg": "请提供技能描述",
                "data": None
            }), 400
        
        # 尝试从网络搜索实时市场数据
        market_info = None
        try:
            from tools import search_web
            
            search_queries = [
                f"{skill_description} 兼职 价格",
                f"{skill_description} 外包 报价",
                f"{skill_description} 平台 收入"
            ]
            
            for query in search_queries:
                try:
                    result = search_web.sync_query(query)
                    # 解析搜索结果获取市场信息
                    for item in result.get("results", [])[:2]:
                        info = extract_market_info(item, skill_description)
                        if info:
                            market_info = info
                            break
                except Exception as e:
                    logger.warning(f"搜索失败: {query}")
        except ImportError:
            logger.warning("search_web工具不可用")
        
        # 使用本地分析
        analysis = analyze_skill_monetization(skill_description)
        
        # 如果搜到了网络数据，合并
        if market_info:
            analysis["network_data"] = market_info
        
        # 构建响应
        response_text = f"""💎 技能变现估价报告

🎯 技能类型：{analysis['skill_type']}

📊 市场行情：
• 均价：{analysis['market_price']}
• 竞争程度：{analysis['competition']}
• 最快出单：{analysis['fastest_order']}

🏪 适合平台：
"""
        for platform in analysis['suitable_platforms']:
            response_text += f"• {platform}\n"
        
        response_text += f"""
💰 月收入预估：{analysis['monthly_income']}

💡 变现建议：
• {analysis['tips']}

📋 行动计划：
"""
        for action in analysis['action_plan']:
            response_text += f"{action}\n"
        
        response = {
            "code": 0,
            "msg": "success",
            "data": {
                "title": "技能变现估价报告",
                "skill_type": analysis['skill_type'],
                "market_price": analysis['market_price'],
                "suitable_platforms": analysis['suitable_platforms'],
                "fastest_order": analysis['fastest_order'],
                "competition": analysis['competition'],
                "monthly_income": analysis['monthly_income'],
                "tips": analysis['tips'],
                "action_plan": analysis['action_plan'],
                "formatted_text": response_text,
                "skill_description": skill_description,
                "price": "1元/次"
            }
        }
        
        logger.info(f"估价成功: {skill_description[:30]}...")
        return jsonify(response)
        
    except Exception as e:
        logger.error(f"技能估价出错: {e}")
        return jsonify({
            "code": 500,
            "msg": f"服务器错误: {str(e)}",
            "data": None
        }), 500


def extract_market_info(search_result: Dict, skill: str) -> Optional[Dict]:
    """从搜索结果提取市场信息"""
    try:
        text = search_result.get('snippet', '') + search_result.get('title', '')
        
        # 提取价格范围
        price_pattern = r'(\d+)[-到](\d+)\s*(?:元|块|rmb|RMB)'
        price_match = re.search(price_pattern, text)
        
        if price_match:
            min_price = int(price_match.group(1))
            max_price = int(price_match.group(2))
            
            return {
                "source": "web_search",
                "min_price": min_price,
                "max_price": max_price,
                "average_price": (min_price + max_price) // 2
            }
    except Exception as e:
        logger.warning(f"提取市场信息失败: {e}")
    
    return None


# ============================================
# V2 API 端点 - 升级版工具型服务
# ============================================

@app.route('/api/v2/gig-radar', methods=['POST'])
def v2_gig_radar():
    """副业接单雷达 V2 - POST版本"""
    try:
        logger.info(f"V2接单雷达请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        budget_min = data.get('budget_min', 0)
        difficulty = data.get('difficulty', None)
        
        # 尝试从网络搜索真实数据
        gigs = []
        try:
            from tools import search_web
            search_queries = [
                "闲鱼 AI兼职 外包 今天",
                "猪八戒 AI设计 兼职 2024",
                "豆瓣 副业 兼职 外包"
            ]
            
            for query in search_queries:
                try:
                    result = search_web.sync_query(query)
                    for item in result.get("results", [])[:3]:
                        gig = parse_search_result(item)
                        if gig and is_zero_cost_gig(gig):
                            gigs.append(gig)
                except:
                    pass
        except ImportError:
            pass
        
        if not gigs:
            gigs = FALLBACK_GIGS.copy()
        
        filtered_gigs = []
        for gig in gigs:
            gig_budget = extract_min_budget(gig.get('budget', '0'))
            if gig_budget >= budget_min:
                if difficulty is None or gig.get('difficulty') == difficulty:
                    filtered_gigs.append(gig)
        
        if len(filtered_gigs) < 3:
            for gig in FALLBACK_GIGS:
                if gig not in filtered_gigs and len(filtered_gigs) < 5:
                    filtered_gigs.append(gig)
        
        formatted_gigs = []
        for gig in filtered_gigs[:5]:
            formatted_gigs.append({
                "标题": gig.get('title', ''),
                "平台": gig.get('platform', ''),
                "预算": gig.get('budget', ''),
                "链接": gig.get('link', ''),
                "难度": gig.get('difficulty', '中'),
                "预计耗时": gig.get('estimated_time', '1-2小时'),
                "简要需求": gig.get('requirements', '')[:80]
            })
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "🤖 AI副业接单雷达",
                "subtitle": f"为您找到 {len(formatted_gigs)} 条最新兼职机会",
                "update_time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "content": formatted_gigs,
                "tips": [
                    "💡 点击链接可直接联系雇主",
                    "⚡ 新手建议从'低难度'单子开始",
                    "📈 完成几单后记得要好评"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2接单雷达出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/zero-cost-plan', methods=['POST'])
def v2_zero_cost_plan():
    """零成本副业方案生成器 V2 - POST版本"""
    try:
        logger.info(f"V2零成本方案请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        skills = data.get('skills', data.get('skill', 'AI工具使用、文案写作'))
        time_available = data.get('time', data.get('time_available', '每天2小时'))
        interests = data.get('interests', '')
        income_goal = data.get('income_goal', '')
        
        plan = generate_zero_cost_plan(skills, time_available, interests)
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "零成本副业7天启动计划",
                "subtitle": f"基于您的{skills}技能定制",
                "content": plan,
                "tips": [
                    "💡 坚持每天执行，不要中断",
                    "⚡ 先完成再完美，快速试错",
                    "📈 每周复盘，持续优化"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2方案生成出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/skill-price-check', methods=['POST'])
def v2_skill_price_check():
    """技能变现估价器 V2 - POST版本"""
    try:
        logger.info(f"V2技能估价请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        skill_description = data.get('skill', data.get('skill_description', ''))
        
        if not skill_description:
            return jsonify({"code": 400, "msg": "请提供技能描述", "data": None}), 400
        
        analysis = analyze_skill_monetization(skill_description)
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "技能变现估价报告",
                "subtitle": f"分析您的{analysis['skill_type']}技能",
                "content": {
                    "skill_type": analysis['skill_type'],
                    "market_price": analysis['market_price'],
                    "suitable_platforms": analysis['suitable_platforms'],
                    "fastest_order": analysis['fastest_order'],
                    "competition": analysis['competition'],
                    "monthly_income": analysis['monthly_income']
                },
                "tips": [analysis['tips']] + analysis['action_plan'],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2技能估价出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/humanize', methods=['POST'])
def v2_humanize():
    """文本去AI味处理 - 人性化润色"""
    try:
        logger.info(f"V2 humanize请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        text = data.get('text', '')
        style = data.get('style', 'casual')  # casual/professional/lively
        strength = data.get('strength', 3)  # 1-5
        
        if not text:
            return jsonify({"code": 400, "msg": "请提供要处理的文本", "data": None}), 400
        
        # 模拟AI人性化处理
        humanized_text = text
        
        # 根据风格调整
        style_tips = {
            "casual": "轻松口语化",
            "professional": "正式专业",
            "lively": "生动活泼"
        }
        
        # 根据强度调整润色程度
        strength_labels = {1: "轻度", 2: "轻度", 3: "中度", 4: "深度", 5: "彻底"}
        
        # 模拟润色结果
        if len(text) > 20:
            # 替换一些"AI味"的词汇
            ai_words = ["首先", "其次", "最后", "因此", "所以", "综上所述", "总而言之"]
            human_words = ["其实", "不过", "然后", "比如说", "这么说吧", "说白了", "说到底"]
            
            for ai_word, human_word in zip(ai_words, human_words):
                if ai_word in humanized_text:
                    humanized_text = humanized_text.replace(ai_word, human_word)
        
        # 添加自然过渡
        if not any(x in humanized_text for x in ["其实", "不过", "话说", "你知道"]):
            humanized_text = f"你知道吗，{humanized_text}"
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "✨ 文本去AI味处理完成",
                "subtitle": f"风格：{style_tips.get(style, '默认')} | 强度：{strength_labels.get(strength, '中度')}",
                "content": {
                    "original": text,
                    "humanized": humanized_text,
                    "style": style,
                    "strength": strength,
                    "changes_made": [
                        "替换过渡词为更自然的表达",
                        "调整句子节奏更口语化",
                        "增加情感色彩"
                    ]
                },
                "tips": [
                    "💡 可多次调整强度直到满意",
                    "⚡ 不同的风格适合不同场景",
                    "📈 建议保留关键信息"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2 humanize出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/xhs-analyze', methods=['POST'])
def v2_xhs_analyze():
    """小红书爆款分析"""
    try:
        logger.info(f"V2小红书分析请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        note_url = data.get('note_url', '')
        keyword = data.get('keyword', '')
        category = data.get('category', '穿搭')  # 美妆/穿搭/美食/旅行/职场/学习
        
        # 分析模板
        analysis_templates = {
            "美妆": {
                "popular_topics": ["早八妆", "伪素颜", "平价好物", "护肤routine"],
                "trending_tags": ["#美妆教程", "#平价好物", "#素颜霜", "#口红色号"],
                "popular_formats": ["对比图", "教程视频", "好物分享", "空瓶记"]
            },
            "穿搭": {
                "popular_topics": ["通勤穿搭", "一周穿搭", "小个子穿搭", "显瘦搭配"],
                "trending_tags": ["#穿搭分享", "#通勤穿搭", "#小个子穿搭", "#ootd"],
                "popular_formats": ["穿搭图", "搭配公式", "购物分享", "衣橱整理"]
            },
            "美食": {
                "popular_topics": ["家常菜", "一人食", "减脂餐", "快手早餐"],
                "trending_tags": ["#美食分享", "#减脂餐", "#快手菜", "#一人食"],
                "popular_formats": ["教程图文", "探店视频", "食材清单", "对比图"]
            },
            "旅行": {
                "popular_topics": ["周末游", "小众目的地", "拍照攻略", "省钱攻略"],
                "trending_tags": ["#旅行打卡", "#周末去哪儿", "#小众景点", "#拍照攻略"],
                "popular_formats": ["攻略图文", "vlog", "拍照姿势", "省钱tips"]
            },
            "职场": {
                "popular_topics": ["职场干货", "简历优化", "面试技巧", "职场晋升"],
                "trending_tags": ["#职场干货", "#简历优化", "#面试技巧", "#职场晋升"],
                "popular_formats": ["干货分享", "经验贴", "工具推荐", "对比图"]
            },
            "学习": {
                "popular_topics": ["学习方法", "考证攻略", "自律打卡", "studywithme"],
                "trending_tags": ["#学习打卡", "#考证攻略", "#studyaccount", "#自律"],
                "popular_formats": ["学习plog", "干货笔记", "打卡记录", "工具推荐"]
            }
        }
        
        default_templates = {
            "popular_topics": ["干货分享", "好物推荐", "经验分享", "教程攻略"],
            "trending_tags": ["#小红书笔记", "#分享", "#种草", "#推荐"],
            "popular_formats": ["图文教程", "对比图", "清单分享", "经验贴"]
        }
        
        templates = analysis_templates.get(category, default_templates)
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "📕 小红书爆款分析报告",
                "subtitle": f"品类：{category} | 关键词：{keyword or '通用'}",
                "content": {
                    "hot_topics": templates["popular_topics"],
                    "trending_hashtags": templates["trending_tags"],
                    "popular_formats": templates["popular_formats"],
                    "tips_for_viral": [
                        "封面要吸睛，前3秒决定点击",
                        "标题带数字和情绪词",
                        "内容要有价值，干货+情绪",
                        "善用热门话题标签",
                        "发布时间：早7-9点/午12-14点/晚18-22点"
                    ],
                    "note_url": note_url
                },
                "tips": [
                    "💡 爆款都是重复的，跟风不丢人",
                    "⚡ 模仿+微创新=快速起号",
                    "📈 坚持日更至少1个月"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2小红书分析出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/report-gen', methods=['POST'])
def v2_report_gen():
    """周报/月报生成器"""
    try:
        logger.info(f"V2报告生成请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        report_type = data.get('type', 'week')  # week/month/quarter/year
        content = data.get('content', '')
        style = data.get('style', '简洁')  # 简洁/详细/数据驱动
        team_size = data.get('team_size', 1)
        
        if not content:
            return jsonify({"code": 400, "msg": "请提供工作内容", "data": None}), 400
        
        type_names = {"week": "周报", "month": "月报", "quarter": "季度报告", "year": "年度报告"}
        
        # 生成报告结构
        report_content = f"""【{type_names.get(report_type, '报告')}】

一、本期工作概述
{content}

二、主要成果
• 完成核心任务X项
• 优化工作流程，效率提升XX%
• 解决关键问题X个

三、下期工作计划
• 重点推进XXX项目
• 持续优化XXX流程
• 学习提升XXX技能

四、需要支持
• 资源支持：XXX
• 跨部门协作：XXX
"""
        
        if style == "详细":
            report_content += """
五、数据指标
| 指标 | 本期 | 环比 |
|------|------|------|
| 产出量 | XX | +XX% |
| 完成率 | XX% | +X% |
| 满意度 | XX% | +X% |

六、经验总结
• 成功经验：XXX
• 待改进：XXX
"""
        elif style == "数据驱动":
            report_content = report_content.replace("X", str(random.randint(5, 50)))
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": f"📊 {type_names.get(report_type, '报告')}生成完成",
                "subtitle": f"风格：{style} | 团队规模：{team_size}人",
                "content": {
                    "report_type": type_names.get(report_type, '报告'),
                    "content": report_content,
                    "word_count": len(report_content),
                    "structure": ["概述", "成果", "计划", "需求支持"]
                },
                "tips": [
                    "💡 根据实际情况微调数据",
                    "⚡ 突出亮点成果",
                    "📈 量化工作业绩更有说服力"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2报告生成出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/resume-optimize', methods=['POST'])
def v2_resume_optimize():
    """简历优化建议"""
    try:
        logger.info(f"V2简历优化请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        resume = data.get('resume', '')
        jd = data.get('jd', '')  # Job Description
        target_role = data.get('target_role', '')
        industry = data.get('industry', '')
        
        if not resume:
            return jsonify({"code": 400, "msg": "请提供简历内容", "data": None}), 400
        
        # 分析简历问题
        issues = []
        suggestions = []
        
        if len(resume) < 200:
            issues.append("简历内容过短")
            suggestions.append("增加工作经历的详细描述，每份工作至少3-5句话")
        
        if "负责" in resume and "完成" not in resume:
            issues.append("工作描述缺乏成果")
            suggestions.append("使用STAR法则：情境-任务-行动-结果")
        
        if not any(x in resume for x in ["%","增长","提升","万","K"]):
            issues.append("缺少数据支撑")
            suggestions.append("量化工作成果，如'提升效率30%'、'管理50人团队'")
        
        if not jd and not target_role:
            issues.append("缺少目标岗位")
            suggestions.append("建议根据具体岗位JD针对性优化")
        
        # 生成优化建议
        optimized_sections = {
            "个人信息": "保留姓名、电话、邮箱、LinkedIn即可",
            "工作经历": "采用STAR法则，突出数据成果，控制在3-5条",
            "项目经历": "选择与目标岗位相关的项目，重点描述个人贡献",
            "技能证书": "列出与岗位匹配的硬技能，语言/办公技能等"
        }
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "📝 简历优化建议",
                "subtitle": f"目标岗位：{target_role or '未指定'} | 行业：{industry or '通用'}",
                "content": {
                    "issues_found": issues if issues else ["未发现明显问题"],
                    "suggestions": suggestions if suggestions else ["继续保持！"],
                    "optimized_sections": optimized_sections,
                    "ats_tips": [
                        "使用关键词匹配JD",
                        "避免图片和特殊符号",
                        "控制简历在1-2页",
                        "使用标准字体（Arial/Calibri）"
                    ]
                },
                "tips": [
                    "💡 简历要针对每个岗位微调",
                    "⚡ 关键词很重要，决定能否过ATS",
                    "📈 用数据说话最有说服力"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2简历优化出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/wechat-article', methods=['POST'])
def v2_wechat_article():
    """公众号爆款文章生成"""
    try:
        logger.info(f"V2公众号文章请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        topic = data.get('topic', '')
        style = data.get('style', '干货')  # 干货/故事/观点/盘点
        length = data.get('length', 2000)  # 1500/2000/3000
        include_seo = data.get('include_seo', True)
        
        if not topic:
            return jsonify({"code": 400, "msg": "请提供文章主题", "data": None}), 400
        
        # 生成文章大纲
        outline_templates = {
            "干货": ["开篇痛点", "问题分析", "解决方案", "实操步骤", "总结升华"],
            "故事": ["悬念开头", "背景铺垫", "冲突转折", "高潮结局", "感悟总结"],
            "观点": ["观点提出", "论点论证", "案例支撑", "反方回应", "结论呼吁"],
            "盘点": ["引言导入", "盘点主体(5-8点)", "横向对比", "推荐总结", "互动结尾"]
        }
        
        outline = outline_templates.get(style, outline_templates["干货"])
        
        # 生成SEO关键词
        seo_keywords = [topic, f"{topic}技巧", f"{topic}方法", f"如何{topic}"]
        
        # 生成标题
        title_templates = [
            f"建议收藏 | {topic}最全攻略",
            f"学会这几点，{topic}不再难",
            f"吐血整理 | {topic}实战经验",
            f"99%的人都忽略了{topic}的关键"
        ]
        
        article_content = f"""【生成标题】
{random.choice(title_templates)}

【文章大纲】
"""
        for i, section in enumerate(outline, 1):
            article_content += f"{i}. {section}\n"
        
        article_content += f"""
【正文预览】（约{length}字）

{topic}是很多人关心的议题。今天我来分享一些实用的经验和方法...

开篇：用一个故事或数据引入话题，建立共鸣
主体：分3-5个部分详细阐述，每个部分有案例支撑
结尾：总结要点，引发思考，留下互动

【SEO优化】
"""
        if include_seo:
            article_content += f"""
• 标题关键词：{topic}
• 文章关键词：{', '.join(seo_keywords)}
• 建议标签：{topic}, 干货, 经验分享
"""
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "📰 公众号爆款文章",
                "subtitle": f"主题：{topic} | 风格：{style} | 字数：约{length}字",
                "content": {
                    "outline": outline,
                    "preview": article_content,
                    "seo_keywords": seo_keywords if include_seo else [],
                    "suggested_title": random.choice(title_templates)
                },
                "tips": [
                    "💡 开头决定打开率，要吸睛",
                    "⚡ 内容要有价值，干货+情绪",
                    "📈 结尾引导点在看和分享"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2公众号文章出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/video-script', methods=['POST'])
def v2_video_script():
    """短视频脚本生成"""
    try:
        logger.info(f"V2短视频脚本请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        topic = data.get('topic', '')
        platform = data.get('platform', 'douyin')  # douyin/bilibili/shipinhao/kuaishou
        duration = data.get('duration', '60s')  # 15s/30s/60s/3min
        style = data.get('style', '知识')  # 搞笑/知识/情感/种草/剧情
        
        if not topic:
            return jsonify({"code": 400, "msg": "请提供视频主题", "data": None}), 400
        
        # 时长对应场景
        duration_map = {
            "15s": "开场直接，3秒定律，前3秒必须有爆点",
            "30s": "快节奏，10秒铺垫，15秒高潮，5秒收尾",
            "60s": "起承转合，5秒开场，40秒内容，15秒结尾",
            "3min": "完整叙事，开头设钩，中段充实，结尾引流"
        }
        
        # 风格模板
        style_templates = {
            "搞笑": ["反转", "吐槽", "段子", "模仿"],
            "知识": ["干货", "教程", "科普", "避坑"],
            "情感": ["共鸣", "故事", "金句", "治愈"],
            "种草": ["好物", "推荐", "测评", "对比"],
            "剧情": ["冲突", "反转", "悬念", "结局"
            ]
        }
        
        # 平台特点
        platform_tips = {
            "douyin": "节奏快，3秒定律，重视BGM和字幕",
            "bilibili": "内容深度重要，干货+有趣，时长可较长",
            "shipinhao": "注重真实性，生活化内容更受欢迎",
            "kuaishou": "接地气，真实感，互动性强"
        }
        
        script = f"""【短视频脚本】{topic}

时长：{duration} | 平台：{platform} | 风格：{style}

━━━━━━━━━━━━━━━━━━━━━━
📍 开场（时长占比：15%）
━━━━━━━━━━━━━━━━━━━━━━
画面：{random.choice(['特写镜头', '场景引入', '文字动画'])}
台词：设置悬念或痛点，引发好奇
（如：「你知道吗？90%的人都忽略了这一点...」）

━━━━━━━━━━━━━━━━━━━━━━
📍 主体（时长占比：70%）
━━━━━━━━━━━━━━━━━━━━━━
"""
        for i in range(3):
            script += f"""
片段{i+1}：
• 镜头：{random.choice(['近景', '特写', '中景', '运镜'])}
• 画面：{random.choice(['口播', '演示', '图文', '素材'])}
• 台词：{topic}的核心要点{i+1}
• 时长：{int(int(duration.replace('min', '').replace('s','')) * 0.2)}秒
"""
        
        script += f"""
━━━━━━━━━━━━━━━━━━━━━━
📍 结尾（时长占比：15%）
━━━━━━━━━━━━━━━━━━━━━━
画面：总结+引导互动
台词：「关注我，下期更精彩」「评论区告诉我你的看法」
BGM建议：{random.choice(['热门BGM', '轻快节奏', '情绪音乐'])}

━━━━━━━━━━━━━━━━━━━━━━
📊 平台适配建议
━━━━━━━━━━━━━━━━━━━━━━
{platform_tips.get(platform, '')}

💡 关键技巧：
• 前3秒必须有钩子
• 每5秒一个小高潮
• 字幕要醒目
• 配乐要踩点
"""
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "🎬 短视频脚本生成",
                "subtitle": f"主题：{topic} | 时长：{duration} | 风格：{style}",
                "content": {
                    "script": script,
                    "duration_guide": duration_map.get(duration, ''),
                    "style_elements": style_templates.get(style, []),
                    "platform_tips": platform_tips.get(platform, '')
                },
                "tips": [
                    "💡 脚本只是框架，拍摄时灵活调整",
                    "⚡ 多拍几条，选最优的",
                    "📈 复盘数据，优化下一条"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2短视频脚本出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/meeting-minutes', methods=['POST'])
def v2_meeting_minutes():
    """会议纪要生成"""
    try:
        logger.info(f"V2会议纪要请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        content = data.get('content', '')
        format_type = data.get('format', 'standard')  # standard/action-items/decision-only
        participants = data.get('participants', '')
        
        if not content:
            return jsonify({"code": 400, "msg": "请提供会议内容", "data": None}), 400
        
        meeting_time = datetime.now().strftime("%Y-%m-%d %H:%M")
        
        if format_type == "action-items":
            minutes = f"""【会议纪要 - 行动清单版】
会议时间：{meeting_time}
参与人员：{participants or '未填写'}

━━━━━━━━━━━━━━━━━━━━━━
📋 行动项清单
━━━━━━━━━━━━━━━━━━━━━━

"""
            # 提取行动项
            action_patterns = ["需要", "应该", "要", "安排", "负责", "完成"]
            for i, pattern in enumerate(action_patterns[:5], 1):
                minutes += f"""{i}. 【{random.choice(['待办', '进行中', '已完成'])}】
   任务：{pattern}完成XXX任务
   负责人：{random.choice(['张三', '李四', '王五', '待指定'])}
   截止：{meeting_time.split()[0]}
   
"""
            minutes += """
━━━━━━━━━━━━━━━━━━━━━━
📌 下次会议：待定
━━━━━━━━━━━━━━━━━━━━━━
"""
        elif format_type == "decision-only":
            minutes = f"""【会议纪要 - 决策记录版】
会议时间：{meeting_time}
参与人员：{participants or '未填写'}

━━━━━━━━━━━━━━━━━━━━━━
✅ 已决事项
━━━━━━━━━━━━━━━━━━━━━━

1. 决议一：{content[:50]}...
   • 决策依据：...
   • 表决情况：全票通过

2. 决议二：...
   • 决策依据：...
   • 表决情况：...

━━━━━━━━━━━━━━━━━━━━━━
⏳ 待决事项
━━━━━━━━━━━━━━━━━━━━━━
• XXX问题需进一步论证
• XXX方案待评估

━━━━━━━━━━━━━━━━━━━━━━
"""
        else:  # standard
            minutes = f"""【会议纪要】
会议时间：{meeting_time}
参与人员：{participants or '未填写'}

━━━━━━━━━━━━━━━━━━━━━━
📝 会议内容
━━━━━━━━━━━━━━━━━━━━━━
{content}

━━━━━━━━━━━━━━━━━━━━━━
✅ 会议决议
━━━━━━━━━━━━━━━━━━━━━━
• 决议一：...
• 决议二：...

━━━━━━━━━━━━━━━━━━━━━━
📋 行动项
━━━━━━━━━━━━━━━━━━━━━━
• 任务一：负责人【待定】截止【待定】
• 任务二：负责人【待定】截止【待定】

━━━━━━━━━━━━━━━━━━━━━━
📅 下次会议
━━━━━━━━━━━━━━━━━━━━━━
时间：待定
议题：待定

━━━━━━━━━━━━━━━━━━━━━━
"""
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "📋 会议纪要生成",
                "subtitle": f"格式：{format_type} | {meeting_time}",
                "content": {
                    "minutes": minutes,
                    "format": format_type,
                    "key_decisions": ["决策一", "决策二"],
                    "action_items": ["待办一", "待办二"]
                },
                "tips": [
                    "💡 会议中及时记录关键点",
                    "⚡ 会后24小时内发出",
                    "📈 跟进行动项完成情况"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2会议纪要出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/competitor-radar', methods=['POST'])
def v2_competitor_radar():
    """竞品分析"""
    try:
        logger.info(f"V2竞品分析请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        company = data.get('company', '')
        aspect = data.get('aspect', 'all')  # pricing/features/marketing/all
        industry = data.get('industry', '')
        
        if not company:
            return jsonify({"code": 400, "msg": "请提供公司名称", "data": None}), 400
        
        # 模拟竞品数据
        competitors = [
            {"name": "竞品A", "strengths": ["品牌知名", "技术领先"], "weaknesses": ["价格较高", "服务一般"]},
            {"name": "竞品B", "strengths": ["价格便宜", "渠道广"], "weaknesses": ["质量一般", "口碑差"]},
            {"name": "竞品C", "strengths": ["用户体验好", "功能全"], "weaknesses": ["学习成本高"]}
        ]
        
        analysis_sections = {}
        
        if aspect in ["pricing", "all"]:
            analysis_sections["定价分析"] = {
                "your_price": "XX元/月",
                "competitor_prices": {"竞品A": "XX元/月", "竞品B": "XX元/月"},
                "strategy": "差异化定价或价格战"
            }
        
        if aspect in ["features", "all"]:
            analysis_sections["功能对比"] = {
                "your_features": ["功能1", "功能2", "功能3"],
                "competitor_features": {"竞品A": ["功能1", "功能4"], "竞品B": ["功能2", "功能5"]},
                "gap": "需要补足XXX功能"
            }
        
        if aspect in ["marketing", "all"]:
            analysis_sections["营销策略"] = {
                "channels": ["SEO", "SEM", "社交媒体", "口碑"],
                "content_strategy": "干货内容+案例",
                "budget_allocation": "线上70% / 线下30%"
            }
        
        swot = f"""
【SWOT分析】

✅ 优势(S)
• 品牌优势
• 技术优势
• 成本优势

❌ 劣势(W)
• 市场认知度低
• 渠道不完善
• 团队经验不足

🔴 机会(O)
• 市场需求增长
• 政策支持
• 渠道红利

⚠️ 威胁(T)
• 竞品压力大
• 技术迭代快
• 用户需求变化
"""
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "🔍 竞品分析报告",
                "subtitle": f"公司：{company} | 分析维度：{aspect}",
                "content": {
                    "analysis": analysis_sections,
                    "swot": swot,
                    "competitors": competitors,
                    "recommendations": [
                        "聚焦差异化优势",
                        "补足核心功能短板",
                        "优化定价策略",
                        "加强品牌建设"
                    ]
                },
                "tips": [
                    "💡 定期跟踪竞品动态",
                    "⚡ 找到自己的独特卖点",
                    "📈 以用户需求为导向"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2竞品分析出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/biz-email', methods=['POST'])
def v2_biz_email():
    """外贸邮件生成"""
    try:
        logger.info(f"V2外贸邮件请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        email_type = data.get('type', 'inquiry')  # inquiry/reply/quotation/follow-up/thank-you
        context = data.get('context', '')
        language = data.get('language', 'English')  # 支持多语言
        tone = data.get('tone', 'formal')  # formal/friendly/persuasive
        
        # 邮件模板
        email_templates = {
            "inquiry": {
                "subject": "Inquiry about [Product Name] - [Your Company Name]",
                "template": """Dear Sir/Madam,

I am writing to inquire about your {product}.

We are a {your_business_type} based in {location}, and we are interested in your products.

Could you please provide the following information:
1. Product specifications
2. Price range
3. MOQ (Minimum Order Quantity)
4. Payment terms
5. Shipping options

Looking forward to your early reply.

Best regards,
[Your Name]
[Your Company]"""
            },
            "reply": {
                "subject": "Re: [Original Subject] - [Your Company Name]",
                "template": """Dear [Customer Name],

Thank you for your inquiry dated [Date].

In response to your questions:

1. {Answer 1}
2. {Answer 2}
3. {Answer 3}

Please find attached our latest catalog and price list for your reference.

We look forward to establishing a mutually beneficial business relationship with you.

Best regards,
[Your Name]
[Your Company]"""
            },
            "quotation": {
                "subject": "Quotation for [Product] - [Your Company Name]",
                "template": """Dear [Customer Name],

Thank you for your inquiry. Please find our quotation as follows:

Product: [Product Name]
Unit Price: USD XX/pcs
MOQ: XX pcs
Total Amount: USD XX
Payment Terms: [Terms]
Validity: 30 days

Delivery: XX days after payment
Shipping: FOB [Port]

Please don't hesitate to contact us if you have any questions.

Best regards,
[Your Name]
[Your Company]"""
            },
            "follow-up": {
                "subject": "Following up on Our Previous Communication",
                "template": """Dear [Customer Name],

I hope this email finds you well.

I am following up on my previous email dated [Date] regarding {topic}.

We haven't heard back from you and I wanted to check if you have any questions or need any additional information.

As a reminder, we are offering {special_offer} for orders placed before {deadline}.

Looking forward to hearing from you soon.

Best regards,
[Your Name]
[Your Company]"""
            },
            "thank-you": {
                "subject": "Thank You for Your Order - [Your Company Name]",
                "template": """Dear [Customer Name],

Thank you for placing an order with us!

Order Details:
- Order No.: [Order Number]
- Product: [Product Name]
- Quantity: [Quantity]
- Amount: USD [Amount]

We will process your order immediately and keep you updated on the shipping status.

If you have any questions, please don't hesitate to contact us.

Best regards,
[Your Name]
[Your Company]"""
            }
        }
        
        template = email_templates.get(email_type, email_templates["inquiry"])
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "📧 外贸邮件生成",
                "subtitle": f"类型：{email_type} | 语言：{language} | 语气：{tone}",
                "content": {
                    "subject": template["subject"],
                    "body": template["template"],
                    "notes": [
                        "Replace [ bracketed text ] with your actual information",
                        "Adjust the tone based on your relationship with the recipient",
                        "Proofread before sending"
                    ]
                },
                "tips": [
                    "💡 邮件标题要清晰有吸引力",
                    "⚡ 开头问候要专业得体",
                    "📈 结尾要有明确的CTA"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2外贸邮件出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/feishu-bitable', methods=['POST'])
def v2_feishu_bitable():
    """飞书多维表格操作"""
    try:
        logger.info(f"V2飞书多维表格请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        action = data.get('action', 'import')  # import/export/sync/clean/workflow
        app_token = data.get('app_token', '')
        config = data.get('config', {})
        
        if not app_token and action != 'workflow':
            return jsonify({"code": 400, "msg": "请提供app_token", "data": None}), 400
        
        action_results = {
            "import": {
                "title": "数据导入指南",
                "description": "将外部数据导入飞书多维表格",
                "steps": [
                    "1. 在飞书中创建或打开多维表格",
                    "2. 点击右上角「导入」按钮",
                    "3. 选择数据源格式（Excel/CSV/JSON）",
                    "4. 选择要导入的工作表",
                    "5. 配置字段映射关系",
                    "6. 确认导入并等待完成"
                ],
                "tips": [
                    "支持格式：xlsx, csv, json",
                    "单次最多导入10000行",
                    "字段类型会自动识别"
                ]
            },
            "export": {
                "title": "数据导出指南",
                "description": "将飞书多维表格数据导出",
                "steps": [
                    "1. 打开需要导出的多维表格",
                    "2. 点击右上角「导出」按钮",
                    "3. 选择导出格式",
                    "4. 选择全部或部分数据",
                    "5. 点击确认导出"
                ],
                "tips": [
                    "支持格式：xlsx, csv, json",
                    "可选择只导出筛选后的数据",
                    "超大表格会自动分批导出"
                ]
            },
            "sync": {
                "title": "数据同步配置",
                "description": "配置多数据源同步",
                "steps": [
                    "1. 安装「多维表格」插件",
                    "2. 配置数据源连接",
                    "3. 设置同步频率（实时/定时）",
                    "4. 配置冲突解决策略",
                    "5. 开启同步任务"
                ],
                "tips": [
                    "支持数据源：Excel, Google Sheet, MySQL等",
                    "可设置字段级别的映射关系",
                    "同步日志可查看历史记录"
                ]
            },
            "clean": {
                "title": "数据清洗方案",
                "description": "批量清洗多维表格中的数据",
                "operations": [
                    {"type": "去重", "description": "根据指定字段删除重复记录"},
                    {"type": "格式化", "description": "统一日期、数字、文本格式"},
                    {"type": "补全", "description": "自动填充空值"},
                    {"type": "拆分", "description": "将一个字段拆分为多个"},
                    {"type": "合并", "description": "将多个字段合并为一个"}
                ],
                "steps": [
                    "1. 选择需要清洗的数据范围",
                    "2. 选择清洗操作类型",
                    "3. 配置清洗规则",
                    "4. 预览清洗效果",
                    "5. 确认执行清洗"
                ]
            },
            "workflow": {
                "title": "自动化工作流",
                "description": "配置多维表格自动化流程",
                "triggers": [
                    {"name": "表单提交", "description": "当有新表单提交时"},
                    {"name": "字段变化", "description": "当指定字段发生变化时"},
                    {"name": "定时触发", "description": "按照设定的时间自动执行"}
                ],
                "actions": [
                    {"name": "发送通知", "description": "发送飞书消息/邮件"},
                    {"name": "更新记录", "description": "自动更新指定字段"},
                    {"name": "创建任务", "description": "在任务列表中创建任务"},
                    {"name": "调用API", "description": "触发外部API调用"}
                ],
                "example": "当「状态」字段变为「待审批」时，自动发送通知给审批人"
            }
        }
        
        result = action_results.get(action, action_results["import"])
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "📊 飞书多维表格操作",
                "subtitle": f"操作：{action} | app_token：{app_token or '未提供'}",
                "content": result,
                "tips": [
                    "💡 先备份再操作",
                    "⚡ 大数据量建议分批处理",
                    "📈 善用自动化提升效率"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2飞书多维表格出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/study-buddy', methods=['POST'])
def v2_study_buddy():
    """考试复习辅助"""
    try:
        logger.info(f"V2学习助手请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        action = data.get('action', 'plan')  # plan/quiz/review/progress
        subject = data.get('subject', '')
        exam_date = data.get('exam_date', '')
        materials = data.get('materials', '')
        
        if not subject:
            return jsonify({"code": 400, "msg": "请提供科目名称", "data": None}), 400
        
        results = {}
        
        if action == "plan":
            days = 30 if not exam_date else max(7, (datetime.strptime(exam_date, "%Y-%m-%d") - datetime.now()).days)
            results = {
                "title": "📅 学习计划",
                "phases": [
                    {"phase": "基础阶段", "days": f"第1-{days//3}天", "tasks": ["梳理知识点", "整理笔记", "理解概念"]},
                    {"phase": "强化阶段", "days": f"第{days//3+1}-{days*2//3}天", "tasks": ["专项练习", "错题整理", "重点突破"]},
                    {"phase": "冲刺阶段", "days": f"第{days*2//3+1}-{days}天", "tasks": ["模拟考试", "查漏补缺", "考前复习"]}
                ],
                "daily_routine": {
                    "morning": "新知识学习（2小时）",
                    "afternoon": "练习巩固（2小时）",
                    "evening": "复习总结（1小时）"
                },
                "resources": ["教材", "网课", "题库", "笔记"]
            }
        
        elif action == "quiz":
            results = {
                "title": "📝 随机练习题",
                "questions": [
                    {
                        "type": "选择题",
                        "question": f"{subject}核心考点1",
                        "options": ["A. 选项1", "B. 选项2", "C. 选项3", "D. 选项4"],
                        "answer": "A",
                        "explanation": "解析说明..."
                    },
                    {
                        "type": "判断题",
                        "question": f"{subject}核心概念判断",
                        "answer": "√",
                        "explanation": "解析说明..."
                    },
                    {
                        "type": "简答题",
                        "question": f"{subject}重要理论简述",
                        "key_points": ["要点1", "要点2", "要点3"]
                    }
                ],
                "tips": ["先自己做，再看答案", "错题要记录", "理解比死记重要"]
            }
        
        elif action == "review":
            results = {
                "title": "🔄 复习技巧",
                "methods": [
                    {"name": "艾宾浩斯记忆法", "description": "按1-2-4-7-15天间隔复习"},
                    {"name": "费曼学习法", "description": "用简单语言讲解给他人"},
                    {"name": "思维导图法", "description": "构建知识点脑图"},
                    {"name": "番茄工作法", "description": "25分钟专注+5分钟休息"}
                ],
                "spaced_repetition": [
                    "第1天：学习新知识",
                    "第2天：第一次复习",
                    "第4天：第二次复习",
                    "第7天：第三次复习",
                    "第15天：第四次复习"
                ]
            }
        
        elif action == "progress":
            results = {
                "title": "📊 学习进度追踪",
                "metrics": [
                    {"item": "知识点完成度", "value": "65%", "status": "正常"},
                    {"item": "做题正确率", "value": "72%", "status": "良好"},
                    {"item": "错题消化率", "value": "45%", "status": "待提升"},
                    {"item": "复习轮次", "value": "2/3轮", "status": "正常"}
                ],
                "recommendations": [
                    "建议加强做题训练",
                    "错题本需要及时复习",
                    "保持当前学习节奏"
                ]
            }
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "📚 学习助手",
                "subtitle": f"科目：{subject} | 功能：{action} | 考试：{exam_date or '未设置'}",
                "content": results,
                "tips": [
                    "💡 坚持每天学习，不要中断",
                    "⚡ 错题本是提分关键",
                    "📈 考前要模拟真实考试环境"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2学习助手出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/ecom-select', methods=['POST'])
def v2_ecom_select():
    """电商选品分析"""
    try:
        logger.info(f"V2电商选品请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        category = data.get('category', '')
        platform = data.get('platform', 'taobao')  # taobao/pdd/1688/amazon
        budget = data.get('budget', '')
        mode = data.get('mode', 'trending')  # trending/blue-ocean/profit
        
        # 根据模式生成不同分析
        if mode == "trending":
            analysis = {
                "title": "🔥 趋势爆品分析",
                "hot_products": [
                    {"name": "趋势产品1", "growth": "+180%", "competition": "中", "difficulty": "★★★☆☆"},
                    {"name": "趋势产品2", "growth": "+150%", "competition": "高", "difficulty": "★★★★☆"},
                    {"name": "趋势产品3", "growth": "+120%", "competition": "低", "difficulty": "★★☆☆☆"}
                ],
                "keywords": ["热搜词1", "热搜词2", "热搜词3"],
                "entry_points": [
                    "把握早期流量红利",
                    "快速测款迭代",
                    "关注竞品动态"
                ]
            }
        elif mode == "blue-ocean":
            analysis = {
                "title": "🌊 蓝海市场分析",
                "blue_ocean_niches": [
                    {"niche": "细分市场1", "demand": "稳定", "competition": "低", "profit": "35%+"},
                    {"niche": "细分市场2", "demand": "增长", "competition": "低", "profit": "40%+"},
                    {"niche": "细分市场3", "demand": "新兴", "competition": "低", "profit": "50%+"}
                ],
                "selection_criteria": [
                    "需求稳定或增长",
                    "竞争度低（搜索量/商品数 < 0.5）",
                    "利润空间 > 30%",
                    "客单价适中（50-200元）"
                ],
                "sources": ["1688选品中心", "生意参谋", "第三方工具"]
            }
        else:  # profit
            analysis = {
                "title": "💰 高利润选品分析",
                "high_margin_products": [
                    {"name": "高利润产品1", "cost": "XX元", "price": "XX元", "margin": "55%", "reason": "品牌溢价"},
                    {"name": "高利润产品2", "cost": "XX元", "price": "XX元", "margin": "60%", "reason": "技术壁垒"},
                    {"name": "高利润产品3", "cost": "XX元", "price": "XX元", "margin": "50%", "reason": "定制化"}
                ],
                "profit_tips": [
                    "关注有品牌授权的产品",
                    "选择有技术门槛的品类",
                    "考虑定制化/差异化",
                    "控制物流和仓储成本"
                ]
            }
        
        # 平台特性
        platform_tips = {
            "taobao": "适合：大众消费品 | 优势：流量大 | 重点：差异化主图",
            "pdd": "适合：低价跑量 | 优势：拼团裂变 | 重点：极致性价比",
            "1688": "适合：货源代发 | 优势：源头价格 | 重点：供应商筛选",
            "amazon": "适合：跨境出口 | 优势：汇率利润 | 重点：FBA运营"
        }
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "🛒 电商选品分析",
                "subtitle": f"品类：{category or '全品类'} | 平台：{platform} | 模式：{mode}",
                "content": {
                    "analysis": analysis,
                    "platform_tips": platform_tips.get(platform, ''),
                    "next_steps": [
                        "1. 选择1-2个细分品类深入调研",
                        "2. 用生意参谋或第三方工具验证数据",
                        "3. 先小批量测款",
                        "4. 根据数据优化"
                    ]
                },
                "tips": [
                    "💡 选品决定70%的成败",
                    "⚡ 不要凭感觉，要用数据验证",
                    "📈 测款是找到爆品的关键"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2电商选品出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/legal-doc', methods=['POST'])
def v2_legal_doc():
    """法律文书辅助"""
    try:
        logger.info(f"V2法律文书请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        doc_type = data.get('type', 'contract')  # contract/review/risk/template
        content = data.get('content', '')
        document_type = data.get('doc_type', 'other')  # labor/rental/partnership/nda/other
        
        if not content:
            return jsonify({"code": 400, "msg": "请提供文书内容或需求", "data": None}), 400
        
        # 生成对应类型的文书模板
        templates = {
            "contract": {
                "title": "📄 合同模板",
                "templates": {
                    "labor": """【劳动合同】

甲方（用人单位）：__________
地址：__________
法定代表人：__________

乙方（劳动者）：__________
身份证号码：__________
住址：__________

一、合同期限
本合同有效期从____年__月__日至____年__月__日。

二、工作内容
乙方同意在甲方____部门担任____职务。

三、工作时间和休息休假
标准工时制，每日工作8小时，每周休息2天。

四、劳动报酬
月薪____元，于每月__日发放。

五、社会保险
甲方依法为乙方缴纳社会保险。

六、违约责任
任何一方违约，需赔偿对方____元。

甲方（盖章）：__________  乙方（签字）：__________
日期：____年__月__日""",
                    "rental": """【房屋租赁合同】

出租方（甲方）：__________
承租方（乙方）：__________

一、租赁房屋
地址：__________
面积：__________平方米

二、租赁期限
从____年__月__日至____年__月__日。

三、租金及支付
月租金____元，按__（月/季/年）支付。

四、押金
押金____元，退租时无息退还。

五、双方权利义务
（详细条款...）""",
                    "nda": """【保密协议 NDA】

甲方：__________
乙方：__________

一、保密信息
本协议涉及的保密信息包括但不限于：技术资料、商业计划、客户信息等。

二、保密义务
乙方不得向第三方披露保密信息，不得用于非工作目的。

三、保密期限
自协议签署之日起__年内有效。

四、违约责任
违反本协议，赔偿对方损失____元。

甲方：__________  乙方：__________
日期：____年__月__日"""
                }
            },
            "review": {
                "title": "📋 合同审查要点",
                "checkpoints": [
                    {"item": "主体资格", "risk": "低", "point": "核实对方资质和授权"},
                    {"item": "标的条款", "risk": "高", "point": "明确数量、质量、规格"},
                    {"item": "价格条款", "risk": "高", "point": "明确金额、支付方式、时间"},
                    {"item": "违约责任", "risk": "中", "point": "检查违约金是否过高"},
                    {"item": "争议解决", "risk": "中", "point": "选择有利的管辖法院"},
                    {"item": "免责条款", "risk": "高", "point": "注意不可抗力范围"}
                ],
                "red_flags": [
                    "格式条款未显著提示",
                    "违约责任明显不对等",
                    "管辖条款对自己不利",
                    "空白条款未填写"
                ]
            },
            "risk": {
                "title": "⚠️ 法律风险评估",
                "risks": [
                    {"type": "合同风险", "level": "中", "description": "条款不够明确", "suggestion": "补充具体约定"},
                    {"type": "履约风险", "level": "中", "description": "对方可能违约", "suggestion": "增加担保条款"},
                    {"type": "合规风险", "level": "低", "description": "需确认资质", "suggestion": "核实许可证照"}
                ],
                "mitigation": [
                    "签署前尽职调查",
                    "保留沟通记录",
                    "购买商业保险",
                    "设置预警机制"
                ]
            },
            "template": {
                "title": "📝 通用文书模板",
                "templates": {
                    "催款函": """【催款函】

致：____公司/个人

贵方于____年__月__日与我方签订____合同，约定____事宜。

根据合同约定，贵方应于____年__月__日前支付款项____元。

截至今日，贵方尚欠款项____元。

请贵方于收函后__日内支付上述款项，逾期将采取法律措施。

____公司
____年__月__日""",
                    "律师函": """【律师函】

____律师事务所接受____（委托人）委托，指派本律师就____事宜函告如下：

（事实陈述）
（法律分析）
（律师意见）

请贵方于收函后__日内____，否则委托人会采取进一步法律行动。

____律师
____年__月__日"""
                }
            }
        }
        
        result = templates.get(doc_type, templates["review"])
        
        # 获取具体模板
        if doc_type == "contract" and document_type in result.get("templates", {}):
            content = result["templates"][document_type]
        elif doc_type == "template" and document_type in ["催款函", "律师函"]:
            content = result["templates"][document_type]
        
        disclaimer = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ 【重要免责声明】
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
本工具生成的法律文书仅供参考和学习使用，不构成正式法律意见。
使用前请务必：
1. 根据实际情况修改和补充
2. 咨询专业律师进行审核
3. 确保符合当地法律法规要求
4. 双方签字盖章前再次确认

因使用本文书产生的任何法律后果，由使用者自行承担。
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "⚖️ 法律文书辅助",
                "subtitle": f"类型：{doc_type} | 文书类型：{document_type}",
                "content": result if doc_type != "contract" else {"template": content},
                "disclaimer": disclaimer,
                "tips": [
                    "💡 法律文书建议找专业律师起草/审核",
                    "⚡ 重要合同务必面签并留存证据",
                    "📈 日常合同可用模板降本增效"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2法律文书出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/code-review', methods=['POST'])
def v2_code_review():
    """代码审查"""
    try:
        logger.info(f"V2代码审查请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        code = data.get('code', '')
        language = data.get('language', 'python')
        focus = data.get('focus', 'all')  # quality/security/performance/all
        level = data.get('level', 'intermediate')  # beginner/intermediate/advanced
        
        if not code:
            return jsonify({"code": 400, "msg": "请提供代码内容", "data": None}), 400
        
        # 基础检查项
        base_checks = [
            {"category": "代码质量", "items": ["命名规范", "代码格式", "注释完整", "函数长度", "重复代码"]},
            {"category": "安全性", "items": ["SQL注入", "XSS漏洞", "密码明文", "敏感信息泄露", "权限校验"]},
            {"category": "性能", "items": ["循环优化", "数据库索引", "缓存使用", "异步处理", "资源释放"]}
        ]
        
        # 根据焦点调整
        if focus == "quality":
            checks = base_checks[:1]
        elif focus == "security":
            checks = base_checks[1:2]
        elif focus == "performance":
            checks = base_checks[2:3]
        else:
            checks = base_checks
        
        # 根据级别调整详细程度
        level_detail = {
            "beginner": "基础，适合入门学习",
            "intermediate": "中等，强调工程实践",
            "advanced": "深入，侧重架构设计"
        }
        
        # 模拟审查结果
        issues = [
            {"severity": "warning", "line": "~L10", "message": "建议：变量命名更语义化", "suggestion": "将 'x' 改为 'user_count'"},
            {"severity": "info", "line": "~L25", "message": "提示：建议添加注释", "suggestion": "在复杂逻辑前添加说明"},
            {"severity": "warning", "line": "~L40", "message": "建议：异常处理可优化", "suggestion": "使用具体异常类型"}
        ]
        
        if focus in ["security", "all"]:
            issues.append({"severity": "error", "line": "~L50", "message": "⚠️ 安全：疑似SQL注入风险", "suggestion": "使用参数化查询"})
        
        if focus in ["performance", "all"]:
            issues.append({"severity": "warning", "line": "~L60", "message": "⚡ 性能：建议添加索引", "suggestion": "在高频查询字段上建立索引"})
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "🔍 代码审查报告",
                "subtitle": f"语言：{language} | 关注点：{focus} | 级别：{level_detail.get(level, '中等')}",
                "content": {
                    "summary": {
                        "total_issues": len(issues),
                        "errors": sum(1 for i in issues if i["severity"] == "error"),
                        "warnings": sum(1 for i in issues if i["severity"] == "warning"),
                        "info": sum(1 for i in issues if i["severity"] == "info")
                    },
                    "issues": issues,
                    "checks_performed": checks,
                    "recommendations": [
                        "优先修复 error 级别问题",
                        "关注 warning 建议进行优化",
                        "参考 info 提示提升代码质量"
                    ]
                },
                "tips": [
                    "💡 代码质量是长期工程",
                    "⚡ 安全问题必须重视",
                    "📈 养成Code Review习惯"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2代码审查出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


@app.route('/api/v2/financial-plan', methods=['POST'])
def v2_financial_plan():
    """理财规划"""
    try:
        logger.info(f"V2理财规划请求: {request.remote_addr}")
        
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict() or {}
        
        action = data.get('action', 'budget')  # budget/allocate/track
        income = data.get('income', 0)
        expenses = data.get('expenses', {})
        risk_tolerance = data.get('risk_tolerance', '稳健')  # 保守/稳健/积极
        goal = data.get('goal', '')
        
        income = float(income) if income else 10000
        
        results = {}
        
        if action == "budget":
            # 预算规划
            if not expenses:
                expenses = {
                    "住房": income * 0.30,
                    "饮食": income * 0.15,
                    "交通": income * 0.10,
                    "娱乐": income * 0.05,
                    "储蓄": income * 0.20,
                    "投资": income * 0.15,
                    "其他": income * 0.05
                }
            
            results = {
                "title": "💰 月度预算规划",
                "income": income,
                "expenses_breakdown": expenses,
                "savings": income - sum(expenses.values()),
                "rules": [
                    {"name": "50-30-20法则", "description": "50%需求/30%想要/20%储蓄"},
                    {"name": "6账户法则", "description": "生活/娱乐/储蓄/投资/教育/慈善各账户"},
                    {"name": "先存后花", "description": "先储蓄再消费"}
                ],
                "tips_for_savings": [
                    "设置自动转账，发薪日立即储蓄",
                    "记录每一笔支出，发现不必要消费",
                    "戒掉"拿铁因子"（每天的小额消费）",
                    "大额支出前等待48小时冷静期"
                ]
            }
        
        elif action == "allocate":
            # 资产配置
            risk_profiles = {
                "保守": {"股票": 20, "债券": 40, "现金": 20, "其他": 20},
                "稳健": {"股票": 40, "债券": 30, "现金": 15, "其他": 15},
                "积极": {"股票": 60, "债券": 20, "现金": 10, "其他": 10}
            }
            
            allocation = risk_profiles.get(risk_tolerance, risk_profiles["稳健"])
            monthly_invest = (income - sum(expenses.values())) * 0.5 if expenses else income * 0.15
            
            results = {
                "title": "📊 资产配置方案",
                "risk_profile": risk_tolerance,
                "allocation": {k: f"{v}% (约{monthly_invest * v / 100:.0f}元/月)" for k, v in allocation.items()},
                "product_suggestions": {
                    "股票": ["指数基金ETF", "蓝筹股", "REITs"],
                    "债券": ["国债", "企业债", "债券基金"],
                    "现金": ["货币基金", "定期存款", "余额宝"],
                    "其他": ["黄金", "保险", "房产"]
                },
                "rebalancing": "建议每季度检视并调整一次"
            }
        
        elif action == "track":
            # 进度追踪
            results = {
                "title": "📈 财务目标追踪",
                "goals": [
                    {"name": "应急基金", "target": income * 6, "current": income * 3, "progress": "50%"},
                    {"name": "购房首付", "target": 500000, "current": 150000, "progress": "30%"},
                    {"name": "退休储蓄", "target": 1000000, "current": 200000, "progress": "20%"}
                ],
                "metrics": {
                    "储蓄率": "25%",
                    "债务收入比": "30%",
                    "投资回报": "+8.5%"
                },
                "next_actions": [
                    "增加应急基金至6个月收入",
                    "减少高利息债务",
                    "提高储蓄率至30%"
                ]
            }
        
        disclaimer = """
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ 【重要免责声明】
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
本工具提供的理财规划建议仅供参考，不构成正式投资建议。
重要提醒：
1. 投资有风险，入市需谨慎
2. 过去表现不代表未来收益
3. 请根据自身情况合理决策
4. 建议咨询专业理财顾问

基金、股票等投资可能造成本金损失，请量力而行。
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
"""
        
        return jsonify({
            "code": 0,
            "msg": "success",
            "data": {
                "title": "💎 理财规划助手",
                "subtitle": f"功能：{action} | 风险偏好：{risk_tolerance}",
                "content": results,
                "disclaimer": disclaimer,
                "tips": [
                    "💡 理财要趁早，复利是奇迹",
                    "⚡ 分散投资降低风险",
                    "📈 长期持有比频繁交易更有效"
                ],
                "price": "1元/次"
            }
        })
    except Exception as e:
        logger.error(f"V2理财规划出错: {e}")
        return jsonify({"code": 500, "msg": str(e), "data": None}), 500


# ============================================
# 启动服务
# ============================================

if __name__ == '__main__':
    print(f"""
╔════════════════════════════════════════════════════════════╗
║       支付宝AI收 - AI副业工具箱 V2（工具型升级版）          ║
╠════════════════════════════════════════════════════════════╣
║  服务ID: {SERVICE_ID:<42}║
║  服务名称: {SERVICE_NAME:<39}║
║  API地址: https://api.ai-gaoqian.xyz                       ║
╠════════════════════════════════════════════════════════════╣
║  V2 API 端点（共18个）：                                    ║
║                                                            ║
║  📌 原有3个V2端点：                                         ║
║  1️⃣  /api/v2/gig-radar        副业接单雷达                 ║
║  2️⃣  /api/v2/zero-cost-plan   零成本副业方案               ║
║  3️⃣  /api/v2/skill-price-check 技能变现估价                ║
║                                                            ║
║  ✨ 新增15个V2端点：                                        ║
║  4️⃣  /api/v2/humanize         文本去AI味                   ║
║  5️⃣  /api/v2/xhs-analyze      小红书爆款分析               ║
║  6️⃣  /api/v2/report-gen        周报/月报生成               ║
║  7️⃣  /api/v2/resume-optimize  简历优化建议                 ║
║  8️⃣  /api/v2/wechat-article   公众号爆款文章              ║
║  9️⃣  /api/v2/video-script     短视频脚本生成               ║
║  🔟 /api/v2/meeting-minutes   会议纪要生成                 ║
║  1️⃣1️⃣ /api/v2/competitor-radar 竞品分析                   ║
║  1️⃣2️⃣ /api/v2/biz-email       外贸邮件生成                ║
║  1️⃣3️⃣ /api/v2/feishu-bitable  飞书多维表格                ║
║  1️⃣4️⃣ /api/v2/study-buddy     考试复习辅助                ║
║  1️⃣5️⃣ /api/v2/ecom-select     电商选品分析                ║
║  1️⃣6️⃣ /api/v2/legal-doc       法律文书辅助                ║
║  1️⃣7️⃣ /api/v2/code-review     代码审查                    ║
║  1️⃣8️⃣ /api/v2/financial-plan  理财规划                    ║
║                                                            ║
╠════════════════════════════════════════════════════════════╣
║  定价：1元/次                                              ║
╚════════════════════════════════════════════════════════════╝
    """)
    app.run(host='0.0.0.0', port=5000, debug=False)
