"""
REST API
提供用户信息GET/POST接口
"""
import logging
from typing import Dict, Any, Optional
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# 日志配置
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("rest-demo-api")

# 内存模拟数据库
USER_STORE: Dict[int, Dict[str, Any]] = {
    1: {"user_id": 1, "username": "alice", "age": 22}
}
NEXT_USER_ID = 2

# 请求响应模型
class UserCreateReq(BaseModel):
    """
    创建用户POST请求体模型
    """
    username: str = Field(min_length=2, max_length=32, description="用户名")
    age: Optional[int] = Field(None, ge=0, le=150, description="年龄")


class UserResp(BaseModel):
    """
    用户信息统一返回模型
    """
    user_id: int
    username: str
    age: Optional[int]


app = FastAPI()


@app.get("/api/user/{user_id}", response_model=UserResp, summary="根据ID获取用户信息")
def get_user(user_id: int) -> UserResp:
    """
    GET方式查询单个用户信息

    Args:
        user_id: 用户唯一数字ID

    Returns:
        UserResp: 用户结构化数据模型

    Raises:
        HTTPException: 用户不存在时抛出404状态码异常
    """
    logger.info("收到请求:GET, user_id=%s", user_id)
    user_info = USER_STORE.get(user_id)
    if not user_info:
        logger.warning("未找到用户, user_id=%s", user_id)
        raise HTTPException(status_code=404, detail="用户不存在")
    return UserResp(**user_info)


@app.post("/api/user", response_model=UserResp, summary="创建新用户")
def create_user(req: UserCreateReq) -> UserResp:
    """
    POST 创建新用户，自动分配自增用户ID

    Args:
        req: UserCreateReq 请求实体，包含用户名、年龄字段

    Returns:
        UserResp: 完整用户信息实体
    """
    global NEXT_USER_ID
    logger.info("收到请求:POST, username=%s", req.username)

    new_user = {
        "user_id": NEXT_USER_ID,
        "username": req.username,
        "age": req.age
    }
    USER_STORE[NEXT_USER_ID] = new_user
    resp_model = UserResp(**new_user)
    NEXT_USER_ID += 1
    logger.info("创建用户成功 , new user_id=%s", resp_model.user_id)
    return resp_model


# 程序入口
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app="main:app", host="127.0.0.1", port=8000, reload=False)