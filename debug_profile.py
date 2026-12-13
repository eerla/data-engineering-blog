import asyncio
import re
from playwright.async_api import async_playwright

async def test():
    async with async_playwright() as p:
        context = await p.chromium.launch_persistent_context(
            user_data_dir='~/.medium-importer-profile',
            headless=False,
        )
        page = await context.new_page()
        await page.goto('https://medium.com/@think-data', wait_until='networkidle')
        await page.wait_for_timeout(3000)
        
        # Scroll a few times
        for i in range(5):
            await page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
            await asyncio.sleep(2)
        
        # Get page content
        content = await page.content()
        # Save to file for inspection
        with open('debug_profile.html', 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Saved to debug_profile.html, length: {len(content)}')
        
        # Check for specific patterns
        article_urls = re.findall(r'https://medium\.com/@think-data/[^"\'>\s]+', content)
        print(f'Article URLs found in HTML: {len(article_urls)}')
        for url in article_urls[:10]:
            print(url)
        
        await context.close()

asyncio.run(test())