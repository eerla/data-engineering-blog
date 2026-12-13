#!/usr/bin/env python3
"""
Add series front matter to posts based on tags/title patterns.
"""

import re
from pathlib import Path

POSTS_DIR = Path("_posts")

SERIES_RULES = [
    # (pattern, series_name)
    (r"pyspark|spark", "PySpark Deep Dive"),
    (r"airflow", "Airflow in Practice"),
    (r"delta.lake", "Delta Lake Internals"),
    (r"data.lake|data.warehouse|data.mesh|data.swamp", "Data Architecture"),
    (r"kafka|streaming|batch", "Streaming vs Batch"),
    (r"interview|career|job|lead|senior|salary", "Career Growth"),
    (r"ai|ml|llm|rag|agentic|vibe.coding", "AI Engineering"),
    (r"sql|database|oltp|olap", "SQL & Databases"),
    (r"kubernetes|docker|container|deploy", "Platform Engineering"),
    (r"pipeline|etl|data.quality|observability", "Data Pipelines"),
    (r"myth|overkill|dont.need|stop.using|avoid|misconception", "Data Engineering Myths"),
    (r"system.design|architecture|scal|performance|load", "System Design"),
    (r"feature.store|feast|tecton", "MLOps & Feature Stores"),
    (r"memory|shuffle|optimization|predicate.pushdown|partition", "Performance Tuning"),
]

def get_series_for_post(filepath):
    content = filepath.read_text(encoding="utf-8")
    
    # Extract front matter
    match = re.match(r"^---\n(.*?)\n---", content, re.DOTALL)
    if not match:
        return None
    
    fm = match.group(1)
    
    # Check if already has series
    if "series:" in fm:
        return None
    
    # Extract tags and title
    tags_match = re.search(r"tags:\s*\[(.*?)\]", fm, re.DOTALL)
    tags = tags_match.group(1).lower() if tags_match else ""
    
    title_match = re.search(r'title:\s*"([^"]+)"', fm)
    title = title_match.group(1).lower() if title_match else ""
    
    search_text = tags + " " + title
    
    for pattern, series_name in SERIES_RULES:
        if re.search(pattern, search_text, re.IGNORECASE):
            return series_name
    
    return None


def add_series_to_post(filepath, series_name):
    content = filepath.read_text(encoding="utf-8")
    
    # Add series after tags in front matter
    new_content = re.sub(
        r"(tags:\s*\[.*?\])",
        r"\1\nseries: \"" + series_name + "\"",
        content,
        flags=re.DOTALL
    )
    
    if new_content != content:
        filepath.write_text(new_content, encoding="utf-8")
        return True
    return False


def main():
    posts = list(POSTS_DIR.glob("*.md"))
    updated = 0
    
    for post in posts:
        series = get_series_for_post(post)
        if series:
            if add_series_to_post(post, series):
                print(f"[OK] {post.name} -> {series}")
                updated += 1
            else:
                print(f"[SKIP] {post.name} (already has series)")
    
    print(f"\nUpdated {updated} posts")


if __name__ == "__main__":
    main()