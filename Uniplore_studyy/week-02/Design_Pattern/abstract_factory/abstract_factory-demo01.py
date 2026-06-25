"""
数字产品抽象工厂模块

"""

from abc import ABC, abstractmethod


class Phone(ABC):
    """
    手机抽象类

    """

    @abstractmethod
    def call(self) -> None:
        """
        拨打电话

        """
        pass


class Headset(ABC):
    """
    耳机抽象类

    """

    @abstractmethod
    def listen(self) -> None:
        """
        听音乐的抽象方法

        """
        pass


class Pad(ABC):
    """
    平板抽象类

    """

    @abstractmethod
    def watch_video(self) -> None:
        """
        观看视频的抽象方法

        """
        pass


class IPhone(Phone):
    """苹果手机产品类"""

    def call(self) -> None:
        """实现苹果手机的拨打电话功能"""
        print("苹果手机打电话")


class AirPods(Headset):
    """AirPods耳机产品类"""

    def listen(self) -> None:
        """实现AirPods的听音乐功能"""
        print("AirPods耳机听歌")


class Ipad(Pad):
    """iPad平板产品类"""

    def watch_video(self) -> None:
        """实现iPad的观看视频功能"""
        print("iPad追剧")


class MiPhone(Phone):
    """小米手机产品类"""

    def call(self) -> None:
        """实现小米手机的拨打电话功能"""
        print("小米手机打电话")


class MiHeadset(Headset):
    """小米耳机产品类"""

    def listen(self) -> None:
        """实现小米耳机的听音乐功能"""
        print("小米耳机听歌")


class MiPad(Pad):
    """小米平板产品类"""

    def watch_video(self) -> None:
        """实现小米平板的观看视频功能"""
        print("小米平板追剧")


class DigitalFactory(ABC):
    """
    数字产品抽象工厂类

    """

    @abstractmethod
    def create_phone(self) -> Phone:
        """
        创建手机产品

        Returns:
            Phone: 手机实例对象
        """
        pass

    @abstractmethod
    def create_headset(self) -> Headset:
        """
        创建耳机产品

        Returns:
            Headset: 耳机实例对象
        """
        pass

    @abstractmethod
    def create_pad(self) -> Pad:
        """
        创建平板产品

        Returns:
            Pad: 平板实例对象
        """
        pass


class AppleFactory(DigitalFactory):
    """
    苹果产品工厂类

    """

    def create_phone(self) -> Phone:
        """创建苹果手机"""
        return IPhone()

    def create_headset(self) -> Headset:
        """创建AirPods耳机"""
        return AirPods()

    def create_pad(self) -> Pad:
        """创建iPad平板"""
        return Ipad()


class MiFactory(DigitalFactory):
    """
    小米产品工厂类

    """

    def create_phone(self) -> Phone:
        """创建小米手机"""
        return MiPhone()

    def create_headset(self) -> Headset:
        """创建小米耳机"""
        return MiHeadset()

    def create_pad(self) -> Pad:
        """创建小米平板"""
        return MiPad()


class FactoryType:
    """工厂类型常量类"""
    APPLE = "apple"
    XIAOMI = "xiaomi"


class FactorySelector:
    """
    工厂选择器

    根据品牌名称返回对应的工厂实例
    """

    @staticmethod
    def get_factory(brand: str) -> DigitalFactory:
        """
        根据品牌获取对应的工厂实例

        Args:
            brand: 品牌名称

        Returns:
            DigitalFactory: 对应的工厂实例

        Raises:
            ValueError: 当传入不支持的品牌时抛出异常
        """
        if brand == FactoryType.APPLE:
            return AppleFactory()
        elif brand == FactoryType.XIAOMI:
            return MiFactory()
        else:
            raise ValueError(f"不支持的品牌: {brand}，支持的品牌: {FactoryType.APPLE}, {FactoryType.XIAOMI}")


def test_apple_products() -> None:
    """
    测试苹果产品线
    """
    print("苹果工厂测试")

    factory = AppleFactory()
    phone = factory.create_phone()
    headset = factory.create_headset()
    pad = factory.create_pad()

    phone.call()
    headset.listen()
    pad.watch_video()


def test_xiaomi_products() -> None:
    """
    测试小米产品线
    """
    print("小米工厂测试")

    factory = MiFactory()
    phone = factory.create_phone()
    headset = factory.create_headset()
    pad = factory.create_pad()

    phone.call()
    headset.listen()
    pad.watch_video()


def test_factory_selector() -> None:
    """
    测试工厂选择器
    """
    print("工厂选择器测试")

    # 使用选择器获取苹果工厂
    print("\n通过选择器创建苹果设备:")
    factory = FactorySelector.get_factory(FactoryType.APPLE)
    phone = factory.create_phone()
    phone.call()

    # 使用选择器获取小米工厂
    print("\n通过选择器创建小米设备:")
    factory = FactorySelector.get_factory(FactoryType.XIAOMI)
    phone = factory.create_phone()
    phone.call()

    # 测试异常情况
    print("\n测试不支持的品牌:")
    try:
        FactorySelector.get_factory("huawei")
    except ValueError as e:
        print(f"捕获到异常: {e}")


def main() -> None:
    """
    主函数，执行所有测试
    """
    # 测试苹果产品线
    test_apple_products()

    print("\n")

    # 测试小米产品线
    test_xiaomi_products()

    print("\n")

    # 测试工厂选择器
    test_factory_selector()


if __name__ == "__main__":
    main()