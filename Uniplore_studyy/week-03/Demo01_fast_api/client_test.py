"""
REST API 测试客户端
使用requests调用GET/POST接口
"""
import requests
from typing import Dict, Any

# 服务地址常量
BASE_URL = "http://127.0.0.1:8000/api/user"


def test_post_create_user() -> Dict[str, Any]:
    """
    调用POST接口创建新用户并打印返回信息

    Returns:
        dict: 接口返回的原始JSON数据
    """
    print("开始执行POST创建用户测试")
    payload = {
        "username": "bob",
        "age": 25
    }
    resp = requests.post(url=BASE_URL, json=payload, timeout=5)
    print(f"HTTP状态码: {resp.status_code}")
    print(f"响应数据: {resp.json()}\n")
    return resp.json()


def test_get_query_user(user_id: int) -> Dict[str, Any]:
    """
    调用GET接口根据用户ID查询用户信息

    Args:
        user_id: 需要查询的目标用户ID

    Returns:
        dict: JSON响应数据
    """
    print(f"开始执行GET查询用户 id={user_id} 测试")
    url = f"{BASE_URL}/{user_id}"
    resp = requests.get(url=url, timeout=5)
    print(f"HTTP状态码: {resp.status_code}")
    print(f"响应数据: {resp.json()}\n")
    return resp.json()


if __name__ == "__main__":
    # POST创建用户
    new_user = test_post_create_user()
    new_uid = new_user["user_id"]

    # 查询初始用户id=1
    test_get_query_user(user_id=1)

    # 查询新建用户
    test_get_query_user(user_id=new_uid)

    # 查询不存在用户，测试404返回
    test_get_query_user(user_id=9999)