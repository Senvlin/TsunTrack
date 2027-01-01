import asyncio
import random


# 模拟真实爬虫的网络请求层
async def fetch_html(url):
    await asyncio.sleep(random.uniform(0.1, 0.5))

    if "error" in url:
        raise ConnectionError(f"无法连接到服务器: {url} (DNS解析失败)")

    if "timeout" in url:
        raise TimeoutError(f"请求 {url} 超时（超过了设定的 5 秒）")

    return f"<html><body><div class='item'>{url}</div></body></html>"


async def parse_html(url, html):
    await asyncio.sleep(0.1)
    if "empty" in url:
        raise AttributeError(f"在 {url} 中未找到目标 CSS 选择器 '.item-price'")
    return f"{url} -> 成功提取到商品价格: $100"


# 并发处理任务
async def process_url(url):
    html = await fetch_html(url)
    result = await parse_html(url, html)
    print(result)
    return result


async def main_crawl():
    urls = [
        "https://shop.com/page1",
        "https://shop.com/error",
        "https://shop.com/empty",
        "https://shop.com/page2",
        "https://shop.com/timeout",
    ]

    print("开始使用 asyncio 并发模拟真实爬虫...\n")

    tasks = [
        asyncio.create_task(
            process_url(url),
        )
        for url in urls
    ]

    await asyncio.gather(*tasks)

    print("所有爬取任务完成")


if __name__ == "__main__":
    asyncio.run(main_crawl())
