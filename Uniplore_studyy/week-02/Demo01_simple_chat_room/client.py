import socket
import threading
from typing import Tuple

# 客户端静常量定义
SERVER_HOST: str = "127.0.0.1"
SERVER_PORT: int = 12345
RECV_BUFFER_SIZE: int = 1024
ENCODING: str = "utf-8"
QUIT_CMD: str = "/quit"


def receive_messages(client_sock: socket.socket) -> None:
    """
    子线程函数：持续接收服务端推送消息并打印

    Args:
        client_sock: 客户端TCP套接字连接对象
    """
    while True:
        try:
            recv_data = client_sock.recv(RECV_BUFFER_SIZE)
            if not recv_data:
                print("\n与服务器断开连接")
                break

            msg = recv_data.decode(encoding=ENCODING)
            print(f"\n{msg}")
            print("> ", end="", flush=True)
        except (ConnectionResetError, BrokenPipeError, OSError, UnicodeDecodeError) as err:
            print(f"\n接收消息出错: {err}")
            break


def get_valid_nickname() -> str:
    """
    循环读取控制台输入，校验非空昵称并返回

    Returns:
        str: 去除首尾空白后的有效昵称
    """
    while True:
        nickname_input = input("请输入你的昵称: ").strip()
        if nickname_input:
            return nickname_input
        print("昵称不能为空，请重新输入")


def start_client() -> None:
    """聊天室客户端入口逻辑：建立连接、登录昵称、收发消息主循环"""
    client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # 建立服务端连接
    try:
        server_addr: Tuple[str, int] = (SERVER_HOST, SERVER_PORT)
        client_sock.connect(server_addr)
        print("已连接到服务器")
    except OSError as err:
        print(f"连接失败: {err}")
        return

    # 获取并发送昵称
    valid_nickname = get_valid_nickname()
    try:
        client_sock.send(valid_nickname.encode(encoding=ENCODING))
    except (ConnectionResetError, BrokenPipeError, OSError) as err:
        print(f"发送昵称失败: {err}")
        client_sock.close()
        return

    # 启动后台接收线程
    recv_thread = threading.Thread(
        target=receive_messages,
        args=(client_sock,),
        daemon=True
    )
    recv_thread.start()

    # 客户端功能提示
    print("\n已加入聊天室")
    print("直接输入文字即可发送消息")
    print(f"输入 {QUIT_CMD} 退出聊天室")

    # 主线程：读取输入并发送消息
    while True:
        try:
            input_msg = input("> ")
            if input_msg == QUIT_CMD:
                print("正在退出...")
                break

            clean_msg = input_msg.strip()
            if clean_msg:
                client_sock.send(clean_msg.encode(encoding=ENCODING))
        except KeyboardInterrupt:
            print("\n正在退出...")
            break
        except (ConnectionResetError, BrokenPipeError, OSError) as err:
            print(f"发送失败: {err}")
            break

    # 释放套接字资源
    client_sock.close()
    print("已退出聊天室")


if __name__ == "__main__":
    start_client()