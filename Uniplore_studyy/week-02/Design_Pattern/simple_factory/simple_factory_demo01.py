"""
手机产品工厂
"""

from abc import ABC, abstractmethod

class Phone(ABC):
    """
    手机抽象父类
    定义所有手机产品的基本接口。
    """

    @abstractmethod
    def call(self) -> None:
        """
    拨打电话的抽象方法
    所有子类必须实现此方法。
    """
        pass


class IPhone(Phone):
    """苹果手机类"""

    def call(self) -> None:
        """实现苹果手机的拨打电话功能"""
        print("苹果手机打电话")


class MiPhone(Phone):
    """小米手机类"""

    def call(self) -> None:
        """实现小米手机的拨打电话功能"""
        print("小米手机打电话")


class PhoneFactory:
    """
    手机工厂类
    负责创建不同类型的手机实例。
    """

    # 支持的手机品牌常量
    APPLE = "苹果"
    XIAOMI = "小米"

    @staticmethod
    def create_phone(brand: str) -> Phone:
        """
        根据品牌创建对应的手机实例

        Args:
            brand: 手机品牌名称

        Returns:
            Phone: 手机实例对象

        Raises:
            ValueError: 当传入不支持的品牌时抛出异常
        """
        if brand == PhoneFactory.APPLE:
            return IPhone()
        elif brand == PhoneFactory.XIAOMI:
            return MiPhone()
        else:
            raise ValueError(f"不支持该手机品牌: {brand}")


def main() -> None:
    """
    主函数，演示工厂模式的使用
    """
    # 创建苹果手机
    iphone = PhoneFactory.create_phone(PhoneFactory.APPLE)
    iphone.call()

    # 创建小米手机
    xiaomi = PhoneFactory.create_phone(PhoneFactory.XIAOMI)
    xiaomi.call()


if __name__ == "__main__":
    main()