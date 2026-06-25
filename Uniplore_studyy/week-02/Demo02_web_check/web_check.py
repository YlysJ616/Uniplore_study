# -*- coding: utf-8 -*-
"""
异步并发网站可用性检测工具
"""
import asyncio
import httpx
from typing import List


# 全局请求配置常量
REQUEST_HEADERS = {
     "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
}
REQUEST_TIMEOUT = 5
MAX_CONCURRENT_LIMIT = 30

# 待检测网址集合
DETECT_URL_LIST: List[str] = [
    "https://www.baidu.com",
    "https://bilibili.com",
    "https://github.com",
    "https://ylysj-616-jiade.com",
    "https://httpstat.us/404",
    "https://httpstat.us/500",
    "https://www.qq.com",
    "https://zhihu.com",
    "https://csdn.net"
]


async def check_url(semaphore: asyncio.Semaphore, url: str) -> str:
    """
    单个网址异步检测逻辑

    Args:
        semaphore: 并发控制信号量，限制同时请求数量
        url: 待检测网站地址

    Returns:
        str: 网站检测结果
    """
    async with semaphore:
        try:
            async with httpx.AsyncClient() as client:
                resp = await client.get(url, headers=REQUEST_HEADERS, timeout=REQUEST_TIMEOUT)
                status_code = resp.status_code
                if 200 <= status_code < 400:
                    desc = "网站正常"
                else:
                    desc = "网站异常"
                return f"{url:<50} 状态码:{status_code:<4} {desc}"
        except httpx.TimeoutException:
            return f"{url:<50} 请求超时"
        except httpx.ConnectError:
            return f"{url:<50} 域名无法连接"
        except Exception as e:
            return f"{url:<50} 错误:{str(e)}"


async def main() -> None:
    """
    程序主异步入口，批量创建检测任务并输出结果
    """
    print(f"异步并发网页检测器 | 并发上限:{MAX_CONCURRENT_LIMIT} | 待检测{len(DETECT_URL_LIST)}个网站")
    sem = asyncio.Semaphore(MAX_CONCURRENT_LIMIT)
    task_list = [check_url(sem, url) for url in DETECT_URL_LIST]
    result_list = await asyncio.gather(*task_list)

    for result in result_list:
        print(result)
    print("全部检测完毕")


if __name__ == "__main__":
    asyncio.run(main())