#!/usr/bin/env python3
"""
Fully automated Medium to Jekyll importer with git push.
Uses Playwright with persistent profile for paywalled content access.
"""

import asyncio
import json
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import trafilatura
from playwright.async_api import async_playwright


class MediumImporter:
    def __init__(self, repo_path: Path, profile_dir: Path = None):
        self.repo_path = repo_path
        self.posts_dir = repo_path / "_posts"
        self.posts_dir.mkdir(exist_ok=True)
        
        # Persistent browser profile (stays logged in)
        self.profile_dir = profile_dir or (Path.home() / ".medium-importer-profile")
        self.profile_dir.mkdir(exist_ok=True)
        
        self.imported_file = self.repo_path / ".imported_urls.json"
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
        formats = [
            "%Y-%m-%dT%H:%M:%S.%fZ",
            "%Y-%m-%dT%H:%M:%SZ",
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
        
        # Handle duplicates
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
    
    async def _extract_article(self, page, url: str) -> dict:
        """Extract full article content from Medium article page."""
        await page.goto(url, wait_until="networkidle", timeout=60000)
        
        # Wait for article content - try multiple selectors
        for selector in ["article", "[data-testid='storyContent']", ".postArticle-content", "div.postArticle"]:
            try:
                await page.wait_for_selector(selector, timeout=5000)
                break
            except:
                continue
        
        # Get rendered HTML
        html = await page.content()
        
        # Extract with trafilatura
        content = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=True,
            include_formatting=True,
            output_format="markdown"
        )
        
        # Get metadata from page
        title = await page.eval_on_selector("h1", "el => el.textContent") if await page.query_selector("h1") else ""
        
        # Try to get date
        published_date = ""
        time_el = await page.query_selector("time")
        if time_el:
            published_date = await time_el.get_attribute("datetime") or await time_el.text_content()
        
        # Try to get tags
        tags = []
        tag_elements = await page.query_selector_all('a[href*="/tag/"]')
        for tag_el in tag_elements:
            tag_text = await tag_el.text_content()
            if tag_text:
                tags.append(tag_text.strip())
        
        return {
            "url": url,
            "title": title.strip() if title else "",
            "published_date": published_date.strip() if published_date else "",
            "tags": tags,
            "content": content or "",
            "canonical_url": url
        }
    
    async def _get_profile_articles(self, page, profile_url: str) -> list:
        """Get all article URLs from a Medium profile."""
        await page.goto(profile_url, wait_until="networkidle", timeout=60000)
        await page.wait_for_timeout(3000)
        
        # Scroll to load all articles - Medium uses infinite scroll
        last_count = 0
        for _ in range(20):  # Max 20 scrolls
            # Scroll down
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            await asyncio.sleep(2)
            
            # Check current article links count
            links = await page.eval_on_selector_all(
                'a[href*="/@"]',
                "elements => elements.map(el => el.href).filter(href => href.includes('medium.com/@') && href.split('/').length >= 5)"
            )
            current_count = len(links)
            if current_count == last_count:
                # No new links after scroll, might be at end
                break
            last_count = current_count
        
        # Final extraction
        links = await page.eval_on_selector_all(
            'a[href*="/@"]',
            "elements => elements.map(el => el.href).filter(href => href.includes('medium.com/@') && href.split('/').length >= 5)"
        )
        
        # Deduplicate
        seen = set()
        unique = []
        for link in links:
            # Normalize URL (remove query params)
            parsed = urlparse(link)
            clean = f"{parsed.scheme}://{parsed.netloc}{parsed.path}"
            if clean not in seen:
                seen.add(clean)
                unique.append(clean)
        
        return unique
    
    async def run(self, profile_url: str = None, article_urls: list = None):
        """Main entry point."""
        async with async_playwright() as p:
            # Launch with persistent profile (keeps login session)
            context = await p.chromium.launch_persistent_context(
                user_data_dir=str(self.profile_dir),
                headless=True,  # Set False for first run to login
                args=["--disable-blink-features=AutomationControlled"]
            )
            
            page = await context.new_page()
            
            # Navigate to Medium to verify login
            await page.goto("https://medium.com", wait_until="networkidle")
            
            # Check if logged in
            if await page.query_selector('button:has-text("Sign in")'):
                print("[WARN]  Not logged in. Run with headless=False first to login:")
                print("   python import_medium_auto.py --login")
                await context.close()
                return
            
            urls_to_import = []
            
            if profile_url:
                print(f"[SCRAPING] Scraping profile: {profile_url}")
                all_urls = await self._get_profile_articles(page, profile_url)
                print(f"   Found {len(all_urls)} articles")
                urls_to_import = [u for u in all_urls if u not in self.imported_urls]
                print(f"   {len(urls_to_import)} new articles to import")
            
            if article_urls:
                urls_to_import.extend([u for u in article_urls if u not in self.imported_urls])
            
            if not urls_to_import:
                print("[OK] No new articles to import")
                await context.close()
                return
            
            print(f"\n[IMPORTING] Importing {len(urls_to_import)} articles...")
            
            for i, url in enumerate(urls_to_import, 1):
                try:
                    print(f"  [{i}/{len(urls_to_import)}] {url}")
                    article = await self._extract_article(page, url)
                    filepath = self._save_post(article)
                    self.imported_urls.add(url)
                    print(f"    [OK] {filepath.name}")
                except Exception as e:
                    print(f"    [FAIL] Failed: {e}")
            
            self._save_imported()
            await context.close()
        
        # Auto commit and push
        await self._git_commit_push(len(urls_to_import))
    
    async def _git_commit_push(self, count: int):
        """Commit and push changes."""
        try:
            # Check for changes
            result = subprocess.run(
                ["git", "status", "--porcelain"],
                cwd=self.repo_path,
                capture_output=True,
                text=True
            )
            
            if not result.stdout.strip():
                print("[NO CHANGES] No changes to commit")
                return
            
            print("\n[PUSHING] Committing and pushing...")
            
            subprocess.run(["git", "add", "_posts/", ".imported_urls.json"], cwd=self.repo_path, check=True)
            subprocess.run(
                ["git", "commit", "-m", f"Import {count} Medium article(s)"],
                cwd=self.repo_path,
                check=True
            )
            subprocess.run(["git", "push"], cwd=self.repo_path, check=True)
            
            print("[OK] Pushed to GitHub! GitHub Pages will rebuild automatically.")
            
        except subprocess.CalledProcessError as e:
            print(f"[WARN]  Git push failed: {e}")
            print("   Run manually: git add _posts/ .imported_urls.json && git commit -m 'Import Medium articles' && git push")


async def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Automated Medium to Jekyll importer")
    parser.add_argument("--profile", help="Medium profile URL (e.g., https://medium.com/@username)")
    parser.add_argument("--urls", nargs="+", help="Specific article URLs to import")
    parser.add_argument("--urls-file", help="File with article URLs (one per line)")
    parser.add_argument("--login", action="store_true", help="Run in headed mode to login first")
    parser.add_argument("--repo", default=".", help="Path to Jekyll repo")
    
    args = parser.parse_args()
    
    repo_path = Path(args.repo).resolve()
    
    importer = MediumImporter(repo_path)
    
    if args.login:
        # Run headed for initial login
        async with async_playwright() as p:
            context = await p.chromium.launch_persistent_context(
                user_data_dir=str(importer.profile_dir),
                headless=False,
                args=["--disable-blink-features=AutomationControlled"]
            )
            page = await context.new_page()
            await page.goto("https://medium.com", wait_until="networkidle")
            print("[LOGIN] Please log in to Medium in the browser window.")
            print("   After login, close the browser to save the session.")
            await context.close()
            print("[OK] Session saved. You can now run without --login")
        return
    
    article_urls = []
    if args.urls:
        article_urls.extend(args.urls)
    if args.urls_file:
        urls = Path(args.urls_file).read_text().splitlines()
        article_urls.extend([u.strip() for u in urls if u.strip()])
    
    await importer.run(profile_url=args.profile, article_urls=article_urls)


if __name__ == "__main__":
    asyncio.run(main())