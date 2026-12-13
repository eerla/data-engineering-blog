#!/usr/bin/env python3
"""
Import Medium articles into Jekyll _posts directory.
Usage: python import_medium.py "https://medium.com/@username/article-slug-xxxxx"
"""

import sys
import re
import os
from datetime import datetime
from pathlib import Path

import requests
from bs4 import BeautifulSoup
import trafilatura


def fetch_medium_article(url: str) -> dict:
    """Fetch and extract article content from Medium."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()
    
    # Try trafilatura first (best for article extraction)
    extracted = trafilatura.extract(
        response.text,
        include_comments=False,
        include_tables=True,
        include_formatting=True,
        output_format="markdown"
    )
    
    if not extracted:
        # Fallback: BeautifulSoup parsing
        soup = BeautifulSoup(response.text, "html.parser")
        article = soup.find("article") or soup.find("div", {"data-testid": "storyContent"})
        if article:
            extracted = trafilatura.extract(str(article), output_format="markdown")
    
    # Extract metadata
    soup = BeautifulSoup(response.text, "html.parser")
    
    title = ""
    title_tag = soup.find("h1") or soup.find("meta", property="og:title")
    if title_tag:
        title = title_tag.get("content") if title_tag.name == "meta" else title_tag.get_text(strip=True)
    
    author = ""
    author_tag = soup.find("meta", {"name": "author"}) or soup.find("meta", property="article:author")
    if author_tag:
        author = author_tag.get("content", "")
    
    published_date = ""
    date_tag = soup.find("meta", property="article:published_time") or soup.find("time")
    if date_tag:
        published_date = date_tag.get("content") or date_tag.get("datetime") or date_tag.get_text(strip=True)
    
    tags = []
    tag_tags = soup.find_all("meta", property="article:tag")
    for tag in tag_tags:
        content = tag.get("content", "")
        if content:
            tags.append(content)
    
    canonical_url = url
    canonical_tag = soup.find("link", rel="canonical")
    if canonical_tag:
        canonical_url = canonical_tag.get("href", url)
    
    return {
        "title": title,
        "author": author,
        "date": published_date,
        "tags": tags,
        "content": extracted or "",
        "canonical_url": canonical_url,
        "original_url": url
    }


def parse_date(date_str: str) -> str:
    """Parse various date formats to YYYY-MM-DD."""
    if not date_str:
        return datetime.now().strftime("%Y-%m-%d")
    
    formats = [
        "%Y-%m-%dT%H:%M:%S.%fZ",
        "%Y-%m-%dT%H:%M:%SZ",
        "%Y-%m-%dT%H:%M:%S%z",
        "%Y-%m-%d",
        "%B %d, %Y",
        "%b %d, %Y",
    ]
    
    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    
    return datetime.now().strftime("%Y-%m-%d")


def slugify(text: str) -> str:
    """Convert title to URL-friendly slug."""
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_-]+", "-", text)
    return text.strip("-")


def generate_front_matter(article: dict, date_str: str) -> str:
    """Generate Jekyll front matter."""
    title = article["title"] or "Untitled"
    tags = article["tags"]
    canonical_url = article["canonical_url"]
    original_url = article["original_url"]
    
    fm = f"""---
layout: post
title: "{title}"
date: {date_str}
categories: data-engineering
tags: {tags}
canonical_url: "{canonical_url}"
original_url: "{original_url}"
---

"""
    return fm


def convert_to_markdown(content: str) -> str:
    """Clean up and convert content to proper Markdown."""
    if not content:
        return ""
    
    # Clean up common Medium artifacts
    content = re.sub(r"!\[.*?\]\(https://miro\.medium\.com/.*?\)", "", content)
    content = re.sub(r"!\[.*?\]\(https://cdn-images-1\.medium\.com/.*?\)", "", content)
    
    # Fix code blocks
    content = re.sub(r"```(\w*)\n", r"```\1\n", content)
    
    # Remove empty lines at start/end
    content = content.strip()
    
    return content


def save_post(article: dict, posts_dir: Path) -> Path:
    """Save article as Jekyll post."""
    date_str = parse_date(article["date"])
    title = article["title"] or "untitled"
    slug = slugify(title)
    
    filename = f"{date_str}-{slug}.md"
    filepath = posts_dir / filename
    
    # Handle duplicate filenames
    counter = 1
    original_filepath = filepath
    while filepath.exists():
        filepath = original_filepath.with_stem(f"{original_filepath.stem}-{counter}")
        counter += 1
    
    front_matter = generate_front_matter(article, date_str)
    content = convert_to_markdown(article["content"])
    
    full_content = front_matter + content + "\n\n---\n\n*Originally published on [Medium]({original_url}).*\n".format(original_url=article["original_url"])
    
    filepath.write_text(full_content, encoding="utf-8")
    return filepath


def main():
    if len(sys.argv) < 2:
        print("Usage: python import_medium.py \"https://medium.com/@username/article-slug\"")
        print("       python import_medium.py --batch urls.txt")
        sys.exit(1)
    
    posts_dir = Path("_posts")
    posts_dir.mkdir(exist_ok=True)
    
    if sys.argv[1] == "--batch":
        if len(sys.argv) < 3:
            print("Usage: python import_medium.py --batch urls.txt")
            sys.exit(1)
        
        urls_file = Path(sys.argv[2])
        if not urls_file.exists():
            print(f"File not found: {urls_file}")
            sys.exit(1)
        
        urls = [line.strip() for line in urls_file.read_text().splitlines() if line.strip()]
        print(f"Importing {len(urls)} articles...")
        
        for i, url in enumerate(urls, 1):
            try:
                print(f"[{i}/{len(urls)}] Fetching: {url}")
                article = fetch_medium_article(url)
                filepath = save_post(article, posts_dir)
                print(f"  ✓ Saved: {filepath.name}")
            except Exception as e:
                print(f"  ✗ Failed: {e}")
        
        print("\nDone! Run `bundle exec jekyll build` to rebuild the site.")
    else:
        url = sys.argv[1]
        print(f"Fetching: {url}")
        article = fetch_medium_article(url)
        filepath = save_post(article, posts_dir)
        print(f"✓ Saved: {filepath}")
        print(f"\nRun `bundle exec jekyll build` to rebuild the site.")


if __name__ == "__main__":
    main()