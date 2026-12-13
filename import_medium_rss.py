#!/usr/bin/env python3
"""
Import Medium articles via RSS feed - no browser needed, works with paywalled content.
Usage: python import_medium_rss.py "https://medium.com/@think-data"
"""

import sys
import re
import json
import subprocess
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import requests
import feedparser
import trafilatura


class RSSMediumImporter:
    def __init__(self, repo_path: Path):
        self.repo_path = repo_path
        self.posts_dir = repo_path / "_posts"
        self.posts_dir.mkdir(exist_ok=True)
        
        self.imported_file = repo_path / ".imported_urls.json"
        self.imported_urls = self._load_imported()
    
    def _load_imported(self) -> set:
        if self.imported_file.exists():
            return set(json.loads(self.imported_file.read_text()))
        return set()
    
    def _save_imported(self):
        self.imported_file.write_text(json.dumps(list(self.imported_urls)))
    
    def _slugify(self, text: str) -> str:
        text = text.lower()
        text = re.sub(r"[^\w\s-]", "", text)
        text = re.sub(r"[\s_-]+", "-", text)
        return text.strip("-")
    
    def _parse_date(self, date_str: str) -> str:
        if not date_str:
            return datetime.now().strftime("%Y-%m-%d")
        
        # feedparser returns parsed dates as time.struct_time
        if hasattr(date_str, 'tm_year'):
            return datetime(*date_str[:6]).strftime("%Y-%m-%d")
        
        formats = [
            "%Y-%m-%dT%H:%M:%S.%fZ",
            "%Y-%m-%dT%H:%M:%SZ",
            "%Y-%m-%d",
            "%a, %d %b %Y %H:%M:%S %Z",
            "%a, %d %b %Y %H:%M:%S %z",
        ]
        for fmt in formats:
            try:
                return datetime.strptime(date_str, fmt).strftime("%Y-%m-%d")
            except ValueError:
                continue
        return datetime.now().strftime("%Y-%m-%d")
    
    def _generate_front_matter(self, article: dict, date_str: str) -> str:
        title = article["title"] or "Untitled"
        tags = article.get("tags", [])
        canonical = article.get("canonical_url", article["url"])
        
        fm = f"""---
layout: post
title: "{title}"
date: {date_str}
categories: data-engineering
tags: {tags}
canonical_url: "{canonical}"
original_url: "{article['url']}"
---

"""
        return fm
    
    def _clean_content(self, content: str) -> str:
        if not content:
            return ""
        content = re.sub(r"!\[.*?\]\(https://miro\.medium\.com/.*?\)", "", content)
        content = re.sub(r"!\[.*?\]\(https://cdn-images-1\.medium\.com/.*?\)", "", content)
        return content.strip()
    
    def _save_post(self, article: dict) -> Path:
        date_str = self._parse_date(article.get("published_date", ""))
        title = article["title"] or "untitled"
        slug = self._slugify(title)
        filename = f"{date_str}-{slug}.md"
        filepath = self.posts_dir / filename
        
        counter = 1
        original = filepath
        while filepath.exists():
            filepath = original.with_stem(f"{original.stem}-{counter}")
            counter += 1
        
        fm = self._generate_front_matter(article, date_str)
        content = self._clean_content(article.get("content", ""))
        
        full = fm + content + f"\n\n---\n\n*Originally published on [Medium]({article['url']}).*\n"
        filepath.write_text(full, encoding="utf-8")
        return filepath
    
    def fetch_via_rss(self, profile_url: str) -> list:
        """Fetch article URLs from Medium RSS feed."""
        # Extract username from profile URL
        parsed = urlparse(profile_url)
        username = parsed.path.strip("/").replace("@", "")
        
        rss_url = f"https://medium.com/feed/@{username}"
        print(f"[RSS] Fetching: {rss_url}")
        
        feed = feedparser.parse(rss_url)
        
        if feed.bozo:
            print(f"[WARN] RSS parse warning: {feed.bozo_exception}")
        
        articles = []
        for entry in feed.entries:
            url = entry.get("link", "")
            if url and url not in self.imported_urls:
                articles.append({
                    "url": url,
                    "title": entry.get("title", ""),
                    "published_date": entry.get("published_parsed", ""),
                    "tags": [tag.term for tag in entry.get("tags", [])],
                    "content": "",  # Will fetch full content below
                    "canonical_url": url
                })
        
        print(f"[RSS] Found {len(articles)} new articles")
        return articles
    
    def fetch_full_content(self, article: dict) -> dict:
        """Fetch full article content from URL."""
        print(f"  [FETCH] {article['url']}")
        
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        
        try:
            resp = requests.get(article["url"], headers=headers, timeout=30)
            resp.raise_for_status()
            
            # Extract with trafilatura
            content = trafilatura.extract(
                resp.text,
                include_comments=False,
                include_tables=True,
                include_formatting=True,
                output_format="markdown"
            )
            
            article["content"] = content or ""
            
            # If content is empty or blocked, try to get from RSS summary
            if not article["content"] or "blocked" in article["content"].lower():
                summary = article.get("summary", "")
                if summary:
                    article["content"] = trafilatura.extract(
                        summary, output_format="markdown"
                    ) or summary
            
        except Exception as e:
            print(f"    [WARN] Fetch failed: {e}")
        
        return article
    
    def run(self, profile_url: str = None, article_urls: list = None):
        """Main entry point."""
        articles = []
        
        if profile_url:
            articles = self.fetch_via_rss(profile_url)
        
        if article_urls:
            for url in article_urls:
                if url not in self.imported_urls:
                    articles.append({
                        "url": url,
                        "title": "",
                        "published_date": "",
                        "tags": [],
                        "content": "",
                        "canonical_url": url
                    })
        
        if not articles:
            print("[OK] No new articles to import")
            return
        
        print(f"[IMPORTING] Importing {len(articles)} articles...")
        
        for i, article in enumerate(articles, 1):
            try:
                article = self.fetch_full_content(article)
                filepath = self._save_post(article)
                self.imported_urls.add(article["url"])
                print(f"    [OK] {filepath.name}")
            except Exception as e:
                print(f"    [FAIL] {e}")
        
        self._save_imported()
        self._git_commit_push(len(articles))
    
    def _git_commit_push(self, count: int):
        """Commit and push changes."""
        try:
            result = subprocess.run(
                ["git", "status", "--porcelain"],
                cwd=self.repo_path,
                capture_output=True,
                text=True
            )
            
            if not result.stdout.strip():
                print("[NO CHANGES] No changes to commit")
                return
            
            print("[PUSHING] Committing and pushing...")
            
            subprocess.run(["git", "add", "_posts/", ".imported_urls.json"], cwd=self.repo_path, check=True)
            subprocess.run(
                ["git", "commit", "-m", f"Import {count} Medium article(s) via RSS"],
                cwd=self.repo_path,
                check=True
            )
            subprocess.run(["git", "push"], cwd=self.repo_path, check=True)
            
            print("[OK] Pushed to GitHub! GitHub Pages will rebuild automatically.")
            
        except subprocess.CalledProcessError as e:
            print(f"[WARN] Git push failed: {e}")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Medium RSS to Jekyll importer")
    parser.add_argument("--profile", help="Medium profile URL (e.g., https://medium.com/@username)")
    parser.add_argument("--urls", nargs="+", help="Specific article URLs to import")
    parser.add_argument("--repo", default=".", help="Path to Jekyll repo")
    
    args = parser.parse_args()
    
    repo_path = Path(args.repo).resolve()
    importer = RSSMediumImporter(repo_path)
    
    article_urls = args.urls or []
    importer.run(profile_url=args.profile, article_urls=article_urls)


if __name__ == "__main__":
    main()