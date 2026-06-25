"""
单例模式实现模块
"""

class Singleton:
    """
    单例模式实现类
    确保一个类只有一个实例，并提供一个全局访问点
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        """
        重写__new__方法控制实例创建

        Returns:
            Singleton: 单例对象实例
        """
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """初始化实例"""
        # 初始化属性
        self._name = None

    @property
    def name(self) -> str:
        """
        获取name属性

        Returns:
            str: name属性的值
        """
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """
        设置name属性

        Args:
            value: 属性值
        """
        self._name = value

    def show_memory_address(self) -> None:
        """
        打印当前对象的内存地址
        """
        print(f"当前对象内存地址: {id(self)}")


def main() -> None:
    """
    主函数，演示单例模式
    """
    # 创建两个实例
    singleton_instance1 = Singleton()
    singleton_instance2 = Singleton()

    # 验证是否为同一个实例
    singleton_instance1.show_memory_address()
    singleton_instance2.show_memory_address()

    # 测试属性共享
    singleton_instance1.name = "AA"
    print(f"从第二个实例获取的name属性值: {singleton_instance2.name}")

    # 验证两个实例是否相同
    is_same_instance = singleton_instance1 is singleton_instance2
    print(f"两个实例是否相同: {is_same_instance}")


if __name__ == "__main__":
    main()