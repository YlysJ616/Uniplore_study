"""
单例模式(双重检查锁)

"""

import threading
from typing import Optional


class SafeSingleton:
    """
    单例模式(双重检查锁)

    """
    _instance: Optional['SafeSingleton'] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls, *args, **kwargs) -> 'SafeSingleton':
        """
        重写__new__方法，实现单例模式的实例创建控制

        Returns:
            SafeSingleton: 单例实例对象
        """
        # 双重检查锁
        if cls._instance is None:
            # 加锁
            with cls._lock:
                # 防止等待锁的线程重复创建
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, num: int) -> None:
        """
        初始化单例实例

        Args:
            num: 要初始化的数值
        """
        self._num = num

    @property
    def num(self) -> int:
        """
        获取属性的getter方法

        Returns:
            int: 当前存储的数值
        """
        return self._num

    @num.setter
    def num(self, value: int) -> None:
        """
        设置属性的setter方法

        Args:
            value: 要设置的新数值
        """
        self._num = value

    def print_num(self) -> None:
        """
        打印对象的内存地址和当前存储的数值

        """
        print(f"对象地址: {id(self)}, 数字: {self._num}")

    @classmethod
    def get_instance(cls) -> 'SafeSingleton':
        """
        获取单例实例

        Returns:
            SafeSingleton: 单例实例对象
        """
        return cls()


def create_singleton_instance() -> None:
    """
    创建单例实例的线程

    """
    instance = SafeSingleton(666)
    instance.print_num()


def test_singleton_in_multithread() -> None:
    """
    多线程测试单例模式

    """
    print("多线程测试开始")

    # 创建并启动10个线程
    threads = []
    for i in range(5):
        thread = threading.Thread(
            target=create_singleton_instance,
            name=f"Thread-{i + 1}"
        )
        threads.append(thread)
        thread.start()

    # 等待所有线程完成
    for thread in threads:
        thread.join()

    print("多线程测试结束\n")


def test_singleton_consistency() -> None:
    """
    测试单例的一致性

    """
    print("测试单例一致性")

    # 创建两个实例
    instance1 = SafeSingleton(10)
    instance2 = SafeSingleton(20)

    # 验证是否为同一个实例
    is_same = instance1 is instance2
    print(f"实例1地址: {id(instance1)}, 值: {instance1.num}")
    print(f"实例2地址: {id(instance2)}, 值: {instance2.num}")
    print(f"两个实例是否相同: {is_same}")

    # 验证属性共享
    instance1.num = 100
    print(f"修改实例1的值为100后，实例2的值: {instance2.num}")


def main() -> None:
    """
    主函数，执行所有测试用例

    """
    # 测试多线程下的单例模式
    test_singleton_in_multithread()

    # 测试单例是否一致 属性是否共享
    test_singleton_consistency()


if __name__ == "__main__":
    main()