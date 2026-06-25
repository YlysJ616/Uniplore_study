import socket
import threading
from typing import List, Optional, Tuple

# 服务端常量定义
SERVER_HOST: str = "127.0.0.1"
SERVER_PORT: int = 12345
LISTEN_BACKLOG: int = 100
RECV_BUFFER_SIZE: int = 1024
ENCODING: str = "utf-8"

# 全局客户端连接与昵称列表
CLIENT_CONNECTIONS: List[socket.socket] = []
CLIENT_NICKNAMES: List[str] = []


def broadcast(message: str, sender_conn: Optional[socket.socket] = None) -> None:
    """
    向所有在线客户端广播消息，不发送给自己

    Args:
        message: 待广播的文本消息
        sender_conn: 发送消息的客户端套接字，不传则发给所有人
    """
    for client_sock in CLIENT_CONNECTIONS:
        if client_sock == sender_conn:
            continue
        try:
            send_bytes = message.encode(encoding=ENCODING)
            client_sock.send(send_bytes)
        except (ConnectionResetError, BrokenPipeError, OSError):
            # 客户端已断开，忽略发送失败
            continue


def clean_offline_client(conn: socket.socket, nickname: str, addr: Tuple[str, int]) -> None:
    """
    清理下线客户端连接与昵称缓存，并广播下线通知

    Args:
        conn: 下线客户端套接字
        nickname: 客户端昵称
        addr: 客户端(IP,端口)地址元组
    """
    if conn not in CLIENT_CONNECTIONS:
        return

    client_index = CLIENT_CONNECTIONS.index(conn)
    CLIENT_CONNECTIONS.pop(client_index)
    CLIENT_NICKNAMES.pop(client_index)
    conn.close()

    online_count = len(CLIENT_CONNECTIONS)
    print(f"[{addr}] {nickname} 离开了，剩余在线: {online_count}人")
    broadcast(f"[系统] {nickname} 离开了聊天室")


def handle_client(conn: socket.socket, addr: Tuple[str, int]) -> None:
    """
    单客户端连接处理逻辑：接收昵称、循环转发聊天消息、下线清理

    Args:
        conn: 客户端TCP套接字对象
        addr: 客户端(IP地址, 端口)元组
    """
    nickname: str
    try:
        raw_nick_data = conn.recv(RECV_BUFFER_SIZE)
        raw_nickname = raw_nick_data.decode(encoding=ENCODING).strip()
        nickname = raw_nickname if raw_nickname else f"用户{addr[1]}"
    except (UnicodeDecodeError, OSError, ConnectionResetError) as e:
        print(f"[{addr}] 接收昵称出错: {e}")
        nickname = f"用户{addr[1]}"

    # 缓存当前客户端信息
    CLIENT_NICKNAMES.append(nickname)
    CLIENT_CONNECTIONS.append(conn)

    online_user_count = len(CLIENT_CONNECTIONS)
    print(f"[{addr}] {nickname} 加入了聊天室，当前在线: {online_user_count}人")
    broadcast(f"[系统]{nickname} 加入了聊天室")

    # 持续接收客户端消息循环
    while True:
        try:
            recv_data = conn.recv(RECV_BUFFER_SIZE)
            # 空数据代表客户端主动关闭连接
            if not recv_data:
                break

            raw_msg = recv_data.decode(encoding=ENCODING).strip()
            if not raw_msg:
                continue

            print(f"[{nickname}] {raw_msg}")
            broadcast(f"{nickname}: {raw_msg}", sender_conn=conn)

        except (UnicodeDecodeError, ConnectionResetError, BrokenPipeError, OSError) as err:
            print(f"[{nickname}] 消息接收异常: {err}")
            break

    # 客户端断开，执行资源清理
    clean_offline_client(conn, nickname, addr)


def start_server() -> None:
    """启动TCP聊天室服务端，循环监听客户端接入并分配线程处理"""
    # 创建TCP套接字
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((SERVER_HOST, SERVER_PORT))
    server_socket.listen(LISTEN_BACKLOG)

    print("聊天室服务器已启动")
    print(f"地址: {SERVER_HOST}:{SERVER_PORT}")

    try:
        while True:
            conn, addr = server_socket.accept()
            print(f"\n[新连接] {addr}")

            # 创建守护线程处理客户端
            client_thread = threading.Thread(
                target=handle_client,
                args=(conn, addr),
                daemon=True
            )
            client_thread.start()
    except KeyboardInterrupt:
        print("\n检测到中断信号，即将退出")
    except OSError as err:
        print(f"服务端监听异常: {err}")
    finally:
        # 关闭所有在线客户端连接
        for client_sock in CLIENT_CONNECTIONS:
            try:
                client_sock.close()
            except OSError:
                continue
        server_socket.close()
        print("服务器资源全部释放完毕")


if __name__ == "__main__":
    start_server()