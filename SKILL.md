# International News Collector - 国际新闻收集技能

**版本**：v1.0  
**创建日期**：2026-03-14  
**作者**：小明分析师  
**用途**：每日自动收集国际热点新闻，与 AI 新闻分开

---

## 🎯 功能

1. **多源抓取** - 自动从 10+ 国际新闻网站收集头条
2. **智能评分** - 按重要性、新鲜度、多源重复度评分
3. **分类整理** - 按地区/主题分类（中东、欧洲、亚太、财经等）
4. **自动汇报** - 定时发送到飞书/Telegram 群组
5. **独立存储** - 与 AI 新闻分开存放

---

## 📰 新闻来源（12 个）

### 第一梯队（优先来源 +3 分）
| 网站 | URL | 类型 | 状态 |
|------|-----|------|------|
| **BBC News** | https://www.bbc.com/news | 英国广播 | ✅ |
| **Reuters** | https://www.reuters.com | 国际通讯社 | ✅ |
| **Associated Press** | https://apnews.com | 美国通讯社 | ✅ |
| **The Guardian** | https://www.theguardian.com/world | 英国卫报 | ✅ |

### 第二梯队（常规来源）
| 网站 | URL | 类型 | 状态 |
|------|-----|------|------|
| **CNN** | https://www.cnn.com | 美国有线 | ⚠️ |
| **Al Jazeera** | https://www.aljazeera.com | 半岛电视台 | ⚠️ |
| **France 24** | https://www.france24.com | 法国国际 | ✅ |
| **DW News** | https://www.dw.com | 德国之声 | ✅ |
| **NHK World** | https://www3.nhk.or.jp/nhkworld | 日本放送 | ✅ |

### 第三梯队（补充来源）
| 网站 | URL | 类型 | 状态 |
|------|-----|------|------|
| **Bloomberg** | https://www.bloomberg.com | 财经新闻 | ⚠️ |
| **Financial Times** | https://www.ft.com | 金融时报 | ⚠️ |
| **New York Times** | https://www.nytimes.com | 纽约时报 | ⚠️ |

**状态说明**：
- ✅：正常抓取
- ⚠️：有反爬限制，需备用方案

---

## 🔧 使用方法

### 方式 1：命令行执行
```bash
cd /root/.openclaw/skills/intl-news-collector/
python3 collector.py
```

### 方式 2：定时任务（推荐）
```bash
# 编辑 crontab
crontab -e

# 添加每日 09:00 执行
0 9 * * * cd /root/.openclaw/skills/intl-news-collector && python3 collector.py
```

### 方式 3：OpenClaw 调用
```python
# 在 OpenClaw 中执行
exec(command="cd /root/.openclaw/skills/intl-news-collector && python3 collector.py")
```

---

## 📁 输出文件

**目录**：`/root/.openclaw/workspace/knowledge-base/13-国际新闻日报/`

**文件命名**：`国际新闻-YYYY-MM-DD.md`

**内容结构**：
```markdown
# 国际新闻日报 - YYYY-MM-DD

## 🔥 头条新闻（TOP 5）
1. 标题 - 来源
2. 标题 - 来源
...

## 🌍 地区热点
### 中东
### 欧洲
### 亚太
### 美洲

## 💼 财经动态

## 📊 今日概览
```

---

## ⭐ 质量评分系统

| 评分项 | 分值 | 说明 |
|--------|------|------|
| 优先来源 | +3 | BBC/Reuters/AP 等可信来源 |
| 多源重复 | +5 | 多个来源同时报道 |
| 新鲜度 | +2 | 24 小时内内容 |
| 互动量 | +1 | 高阅读/评论 |

**去重策略**：按标题相似度合并（阈值 85%）

---

## 📢 汇报配置

**飞书群组**：在 `collector.py` 中配置你的群组 ID

**汇报格式**：
```
🌍【国际新闻】YYYY-MM-DD

今日头条：
1. ...
2. ...
3. ...

总新闻数：X 条
覆盖来源：X/12 个

@小李运营
```

---

## ⚠️ 反爬应对

| 问题 | 解决方案 |
|------|---------|
| 401 认证 | 使用 web_fetch 工具 |
| DDoS 防护 | 降低抓取频率（间隔 5 秒） |
| 请求限制 | 使用备用来源 |
| CAPTCHA | 切换 IP/代理 |

---

## 🔄 更新记录

| 版本 | 日期 | 更新内容 |
|------|------|---------|
| v1.0 | 2026-03-14 | 初始版本，12 个来源 |

---

## 📚 相关文档

- 来源配置：`/root/.openclaw/workspace/knowledge-base/13-国际新闻日报/来源配置.md`
- 输出目录：`/root/.openclaw/workspace/knowledge-base/13-国际新闻日报/`
- MEMORY 记录：`/root/.openclaw/workspace/memory/MEMORY.md`
