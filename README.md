# International News Collector

每日自动收集国际热点新闻的 OpenClaw Skill。

## 快速开始

### 1. 安装
```bash
# 技能已位于
/root/.openclaw/skills/intl-news-collector/
```

### 2. 运行
```bash
cd /root/.openclaw/skills/intl-news-collector/
python3 collector.py
```

### 3. 定时任务（推荐）
```bash
# 编辑 crontab
crontab -e

# 添加每日 09:00 执行
0 9 * * * cd /root/.openclaw/skills/intl-news-collector && python3 collector.py >> /tmp/intl-news.log 2>&1
```

## 输出

**目录**：`/root/.openclaw/workspace/knowledge-base/13-国际新闻日报/`

**文件**：`国际新闻-YYYY-MM-DD.md`

## 新闻来源（12 个）

### 第一梯队（优先）
- BBC News
- Reuters
- Associated Press
- The Guardian

### 第二梯队（常规）
- France 24
- DW News
- NHK World

### 第三梯队（补充）
- CNN
- Al Jazeera
- Bloomberg

## 配置

编辑 `collector.py` 中的 `NEWS_SOURCES` 配置：

```python
NEWS_SOURCES = {
    "tier1": [
        {"name": "BBC News", "url": "https://www.bbc.com/news", "priority": 3},
        # 添加更多来源...
    ],
    # ...
}
```

## 飞书汇报

使用 OpenClaw message 工具发送：

```python
message(
    action="send",
    channel="feishu",
    target="chat:oc_e65c19205a4b726459b192ebe3653860",
    message="🌍【国际新闻】YYYY-MM-DD\n\n今日头条：\n1. ...\n2. ...\n\n@小李运营"
)
```

## 依赖

- Python 3.8+
- curl（用于 Jina Reader）
- OpenClaw（用于 message 工具）

## 许可证

MIT
