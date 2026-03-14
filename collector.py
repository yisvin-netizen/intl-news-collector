#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
International News Collector - 国际新闻收集脚本
版本：v1.0
用途：每日自动收集国际热点新闻
"""

import os
import sys
import json
import hashlib
from datetime import datetime
from pathlib import Path

# 输出目录
OUTPUT_DIR = Path("/root/.openclaw/workspace/knowledge-base/13-国际新闻日报")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 新闻来源配置
NEWS_SOURCES = {
    "tier1": [
        {"name": "BBC News", "url": "https://www.bbc.com/news", "priority": 3},
        {"name": "Reuters", "url": "https://www.reuters.com", "priority": 3},
        {"name": "Associated Press", "url": "https://apnews.com", "priority": 3},
        {"name": "The Guardian", "url": "https://www.theguardian.com/world", "priority": 3},
    ],
    "tier2": [
        {"name": "France 24", "url": "https://www.france24.com", "priority": 2},
        {"name": "DW News", "url": "https://www.dw.com", "priority": 2},
        {"name": "NHK World", "url": "https://www3.nhk.or.jp/nhkworld", "priority": 2},
    ],
    "tier3": [
        {"name": "CNN", "url": "https://www.cnn.com", "priority": 1},
        {"name": "Al Jazeera", "url": "https://www.aljazeera.com", "priority": 1},
        {"name": "Bloomberg", "url": "https://www.bloomberg.com", "priority": 1},
    ]
}

# 地区分类关键词
REGION_KEYWORDS = {
    "中东": ["iran", "israel", "palestine", "syria", "iraq", "saudi", "yemen", "lebanon", "中东", "伊朗", "以色列"],
    "欧洲": ["ukraine", "russia", "germany", "france", "uk", "britain", "eu", "europe", "欧洲", "乌克兰", "俄罗斯"],
    "亚太": ["china", "japan", "korea", "india", "australia", "asean", "asia", "亚太", "中国", "日本", "印度"],
    "美洲": ["usa", "america", "canada", "mexico", "brazil", "latin", "america", "美洲", "美国", "加拿大"],
    "非洲": ["africa", "egypt", "nigeria", "kenya", "south africa", "非洲"],
}

# 主题分类关键词
TOPIC_KEYWORDS = {
    "政治": ["election", "government", "policy", "president", "prime minister", "政治", "选举", "政府"],
    "财经": ["economy", "market", "stock", "finance", "trade", "gdp", "财经", "经济", "股市"],
    "科技": ["tech", "ai", "software", "hardware", "digital", "科技", "人工智能"],
    "军事": ["military", "war", "defense", "army", "navy", "air force", "军事", "战争", "国防"],
    "社会": ["society", "culture", "education", "health", "climate", "社会", "文化", "教育", "气候"],
}


def fetch_news_with_jina(url: str) -> str:
    """使用 Jina Reader 抓取网页内容"""
    import subprocess
    try:
        jina_url = f"https://r.jina.ai/{url}"
        result = subprocess.run(
            ["curl", "-s", jina_url],
            capture_output=True,
            text=True,
            timeout=15
        )
        return result.stdout[:10000]  # 限制长度
    except Exception as e:
        return f"Error: {str(e)}"


def fetch_news_with_webfetch(url: str) -> str:
    """使用 OpenClaw web_fetch 工具（需要调用 tool）"""
    # 这个函数在实际使用时通过 OpenClaw 工具调用
    # 这里仅作为占位符
    return ""


def extract_headlines(content: str, source_name: str) -> list:
    """从抓取内容中提取头条新闻"""
    headlines = []
    lines = content.split('\n')
    
    for i, line in enumerate(lines):
        line = line.strip()
        # 跳过空行和导航链接
        if not line or len(line) < 20:
            continue
        if line.startswith('http') or line.startswith('Skip to'):
            continue
        if 'Live' in line or 'Watch' in line:
            continue
        
        # 提取可能的新闻标题
        if any(c.isalpha() for c in line) and len(line) < 200:
            headlines.append({
                "title": line,
                "source": source_name,
                "timestamp": datetime.now().isoformat(),
            })
    
    return headlines[:10]  # 每个来源最多 10 条


def calculate_score(headline: dict, all_headlines: list) -> int:
    """计算新闻评分"""
    score = 0
    
    # 来源优先级
    source_priority = {
        "BBC News": 3, "Reuters": 3, "Associated Press": 3, "The Guardian": 3,
        "France 24": 2, "DW News": 2, "NHK World": 2,
        "CNN": 1, "Al Jazeera": 1, "Bloomberg": 1,
    }
    score += source_priority.get(headline["source"], 0)
    
    # 多源重复检测（简化版）
    title_hash = hashlib.md5(headline["title"].encode()).hexdigest()[:8]
    similar_count = sum(1 for h in all_headlines if hashlib.md5(h["title"].encode()).hexdigest()[:8] == title_hash)
    if similar_count > 1:
        score += 5  # 多源报道加分
    
    # 新鲜度（默认 24 小时内 +2）
    score += 2
    
    return score


def categorize_news(title: str) -> dict:
    """分类新闻（地区 + 主题）"""
    title_lower = title.lower()
    
    region = "其他"
    for r, keywords in REGION_KEYWORDS.items():
        if any(kw.lower() in title_lower for kw in keywords):
            region = r
            break
    
    topic = "其他"
    for t, keywords in TOPIC_KEYWORDS.items():
        if any(kw.lower() in title_lower for kw in keywords):
            topic = t
            break
    
    return {"region": region, "topic": topic}


def generate_report(headlines: list, date: str) -> str:
    """生成日报 Markdown"""
    # 按评分排序
    headlines.sort(key=lambda x: x.get("score", 0), reverse=True)
    
    # 分类统计
    by_region = {}
    for h in headlines:
        cat = categorize_news(h["title"])
        region = cat["region"]
        if region not in by_region:
            by_region[region] = []
        by_region[region].append(h)
    
    # 生成报告
    report = f"""# 国际新闻日报 - {date}

**收集时间**：{datetime.now().strftime('%Y-%m-%d %H:%M')}  
**来源**：BBC + Reuters + AP + Guardian + France 24 + DW + NHK + CNN + Al Jazeera + Bloomberg  
**总新闻数**：{len(headlines)} 条

---

## 🔥 头条新闻（TOP 5）

"""
    
    for i, h in enumerate(headlines[:5], 1):
        report += f"{i}. **{h['title']}** - {h['source']}\n"
    
    report += "\n---\n\n## 🌍 地区热点\n"
    
    for region in ["中东", "欧洲", "亚太", "美洲", "非洲", "其他"]:
        if region in by_region and by_region[region]:
            report += f"\n### {region}\n"
            for h in by_region[region][:5]:
                report += f"- {h['title']} ({h['source']})\n"
    
    report += f"""
---

## 📊 今日概览

| 指标 | 数据 |
|------|------|
| 总新闻数 | {len(headlines)} 条 |
| 覆盖来源 | {len(set(h['source'] for h in headlines))} 个 |
| 重点地区 | {max(by_region.keys(), key=lambda r: len(by_region[r])) if by_region else 'N/A'} |

---

*备注：国际新闻与 AI 新闻分开收集，独立汇报*
"""
    
    return report


def main():
    """主函数"""
    print("🌍 国际新闻收集开始...")
    date = datetime.now().strftime("%Y-%m-%d")
    
    all_headlines = []
    
    # 抓取各来源
    for tier_name, sources in NEWS_SOURCES.items():
        print(f"\n📰 抓取第{tier_name}梯队来源...")
        for source in sources:
            print(f"  - {source['name']}...")
            try:
                content = fetch_news_with_jina(source["url"])
                if content and "Error" not in content:
                    headlines = extract_headlines(content, source["name"])
                    for h in headlines:
                        h["score"] = calculate_score(h, all_headlines)
                    all_headlines.extend(headlines)
                    print(f"    ✅ 抓取 {len(headlines)} 条")
                else:
                    print(f"    ⚠️ 抓取失败")
            except Exception as e:
                print(f"    ❌ 错误：{str(e)}")
    
    print(f"\n📊 共收集 {len(all_headlines)} 条新闻")
    
    # 生成报告
    report = generate_report(all_headlines, date)
    
    # 保存文件
    output_file = OUTPUT_DIR / f"国际新闻-{date}.md"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(report)
    
    print(f"\n✅ 报告已保存：{output_file}")
    
    # 飞书汇报（可选）- 配置你的群组 ID
    # FEISHU_CHAT_ID = "chat:YOUR_CHAT_ID"
    # message(action="send", channel="feishu", target=FEISHU_CHAT_ID, message=...)
    
    print("\n📢 提示：配置飞书汇报请在 collector.py 中设置 FEISHU_CHAT_ID")
    
    return output_file


if __name__ == "__main__":
    main()
