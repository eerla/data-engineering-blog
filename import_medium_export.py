#!/usr/bin/env python3
"""
Convert Medium export HTML files to Jekyll posts.
Run from the Jekyll repo root.
"""

import os
import re
import json
import hashlib
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup
import trafilatura


EXPORT_DIR = Path(r"C:\Users\gurub\Downloads\medium-export\posts")
REPO_DIR = Path(__file__).parent
POSTS_DIR = REPO_DIR / "_posts"
IMAGES_DIR = REPO_DIR / "assets" / "images" / "blog"
IMPORTED_FILE = REPO_DIR / ".imported_medium.json"

POSTS_DIR.mkdir(exist_ok=True)
IMAGES_DIR.mkdir(parents=True, exist_ok=True)


def load_imported():
    if IMPORTED_FILE.exists():
        return set(json.loads(IMPORTED_FILE.read_text()))
    return set()


def save_imported(urls):
    IMPORTED_FILE.write_text(json.dumps(list(urls)))


def slugify(text):
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_-]+", "-", text)
    return text.strip("-")


def parse_date(date_str):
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


def download_image(url, post_slug):
    """Download image and return local path."""
    try:
        parsed = urlparse(url)
        ext = Path(parsed.path).suffix or ".jpg"
        # Create hash for unique filename
        url_hash = hashlib.md5(url.encode()).hexdigest()[:8]
        filename = f"{post_slug}-{url_hash}{ext}"
        filepath = IMAGES_DIR / filename
        
        if filepath.exists():
            return f"/assets/images/blog/{filename}"
        
        headers = {"User-Agent": "Mozilla/5.0"}
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
        
        filepath.write_bytes(resp.content)
        print(f"    [IMG] Downloaded: {filename}")
        return f"/assets/images/blog/{filename}"
    except Exception as e:
        print(f"    [WARN] Failed to download {url}: {e}")
        return url


def html_to_markdown(html, post_slug):
    """Convert Medium HTML to clean markdown."""
    soup = BeautifulSoup(html, "html.parser")
    
    # Remove style/script tags
    for tag in soup(["style", "script", "header", "footer"]):
        tag.decompose()
    
    # Get the main content
    body_section = soup.find("section", {"data-field": "body"})
    if not body_section:
        body_section = soup.find("article")
    
    if not body_section:
        return ""
    
    # Process images
    for img in body_section.find_all("img"):
        src = img.get("src") or img.get("data-src")
        if src and src.startswith("http"):
            local_path = download_image(src, post_slug)
            img["src"] = local_path
            # Remove medium-specific attributes
            for attr in ["data-image-id", "data-width", "data-height", "data-is-featured", "class"]:
                del img[attr]
    
    # Convert to markdown using trafilatura
    markdown = trafilatura.extract(
        str(body_section),
        include_comments=False,
        include_tables=True,
        include_formatting=True,
        output_format="markdown"
    )
    
    # Clean up
    if markdown:
        markdown = re.sub(r"!\[.*?\]\(https://miro\.medium\.com/.*?\)", "", markdown)
        markdown = re.sub(r"!\[.*?\]\(https://cdn-images-1\.medium\.com/.*?\)", "", markdown)
        markdown = markdown.strip()
    
    return markdown


def extract_metadata(soup):
    """Extract title, date, canonical_url, tags from HTML."""
    title = ""
    title_tag = soup.find("h1", class_="p-name") or soup.find("title")
    if title_tag:
        title = title_tag.get_text(strip=True)
    
    published_date = ""
    time_tag = soup.find("time", class_="dt-published")
    if time_tag:
        published_date = time_tag.get("datetime", "") or time_tag.get_text(strip=True)
    
    canonical_url = ""
    canonical_tag = soup.find("a", class_="p-canonical")
    if canonical_tag:
        canonical_url = canonical_tag.get("href", "")
    
    # Try to extract tags from URL or content
    tags = []
    
    return {
        "title": title,
        "published_date": published_date,
        "canonical_url": canonical_url,
        "tags": tags
    }


def generate_front_matter(meta, date_str):
    title = meta["title"] or "Untitled"
    tags = meta["tags"]
    canonical = meta["canonical_url"]
    
    fm = f"""---
layout: post
title: "{title}"
date: {date_str}
categories: data-engineering
tags: {tags}
canonical_url: "{canonical}"
original_url: "{canonical}"
---

"""
    return fm


def process_file(html_file, imported_urls):
    """Process a single Medium export HTML file."""
    # Parse filename for date and slug hint
    filename = html_file.name
    # Format: 2023-07-22_Title-Hash.html
    match = re.match(r"(\d{4}-\d{2}-\d{2})_(.+)\.html$", filename)
    if match:
        file_date = match.group(1)
        file_slug_hint = match.group(2)
    else:
        file_date = ""
        file_slug_hint = filename.replace(".html", "")
    
    html = html_file.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    
    meta = extract_metadata(soup)
    
    # Use date from HTML or filename
    date_str = parse_date(meta["published_date"]) or file_date
    if not re.match(r"\d{4}-\d{2}-\d{2}", date_str):
        date_str = datetime.now().strftime("%Y-%m-%d")
    
    # Use title for slug
    slug = slugify(meta["title"] or file_slug_hint)
    
    # Check for duplicate by canonical URL
    canonical = meta["canonical_url"]
    if canonical and canonical in imported_urls:
        print(f"  [SKIP] Already imported: {canonical}")
        return None
    
    # Check for duplicate by filename
    output_file = POSTS_DIR / f"{date_str}-{slug}.md"
    counter = 1
    original = output_file
    while output_file.exists():
        output_file = original.with_stem(f"{original.stem}-{counter}")
        counter += 1
    
    # Convert content
    content = html_to_markdown(html, slug)
    
    if not content:
        content = ""
        print(f"  [WARN] Content may be paywalled/empty: {meta['title']}")
    
    # Generate front matter
    fm = generate_front_matter(meta, date_str)
    
    # Add attribution
    attribution = f"\n\n---\n\n*Originally published on [Medium]({canonical}).*"
    
    full_content = fm + content + attribution + "\n"
    
    output_file.write_text(full_content, encoding="utf-8")
    print(f"  [OK] Created: {output_file.name}")
    
    return canonical


def main():
    print(f"Scanning: {EXPORT_DIR}")
    
    if not EXPORT_DIR.exists():
        print(f"Export directory not found: {EXPORT_DIR}")
        return
    
    html_files = list(EXPORT_DIR.glob("*.html"))
    print(f"Found {len(html_files)} HTML files")
    
    imported_urls = load_imported()
    print(f"Already imported: {len(imported_urls)} URLs")
    
    new_imports = 0
    skipped = 0
    
    for html_file in sorted(html_files):
        print(f"Processing: {html_file.name}")
        canonical = process_file(html_file, imported_urls)
        if canonical:
            imported_urls.add(canonical)
            new_imports += 1
        else:
            skipped += 1
    
    save_imported(imported_urls)
    
    print(f"\n[DONE] Imported: {new_imports}, Skipped: {skipped}")
    
    if new_imports > 0:
        print("\nRun these commands to publish:")
        print("  git add _posts/ assets/images/blog/ .imported_medium.json")
        print("  git commit -m 'Import Medium export posts'")
        print("  git push")


if __name__ == "__main__":
    main()