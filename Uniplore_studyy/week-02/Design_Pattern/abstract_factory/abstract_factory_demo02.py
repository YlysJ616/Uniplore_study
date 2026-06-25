"""
外设产品抽象工厂模块

"""

from abc import ABC, abstractmethod


class Keyboard(ABC):
    """
    键盘抽象类

    """

    @abstractmethod
    def type_word(self) -> None:
        """
        打字的抽象方法

        """
        pass


class Mouse(ABC):
    """
    鼠标抽象类

    """

    @abstractmethod
    def click(self) -> None:
        """
        点击的抽象方法

        """
        pass


class WiredKeyboard(Keyboard):
    """有线键盘产品类"""

    def type_word(self) -> None:
        """实现有线键盘的打字功能"""
        print("有线机械键盘打字")


class WiredMouse(Mouse):
    """有线鼠标产品类"""

    def click(self) -> None:
        """实现有线鼠标的点击功能"""
        print("有线鼠标点击")


class WirelessKeyboard(Keyboard):
    """无线键盘产品类"""

    def type_word(self) -> None:
        """实现无线键盘的打字功能"""
        print("无线蓝牙键盘打字")


class WirelessMouse(Mouse):
    """无线鼠标产品类"""

    def click(self) -> None:
        """实现无线鼠标的点击功能"""
        print("无线鼠标点击")


class PeripheralFactory(ABC):
    """
    外设抽象工厂类

    """

    @abstractmethod
    def create_keyboard(self) -> Keyboard:
        """
        创建键盘产品

        Returns:
            Keyboard: 键盘实例对象
        """
        pass

    @abstractmethod
    def create_mouse(self) -> Mouse:
        """
        创建鼠标产品

        Returns:
            Mouse: 鼠标实例对象
        """
        pass


class WiredFactory(PeripheralFactory):
    """
    有线外设工厂类

    """

    def create_keyboard(self) -> Keyboard:
        """创建有线键盘"""
        return WiredKeyboard()

    def create_mouse(self) -> Mouse:
        """创建有线鼠标"""
        return WiredMouse()


class WirelessFactory(PeripheralFactory):
    """
    无线外设工厂类

    """

    def create_keyboard(self) -> Keyboard:
        """创建无线键盘"""
        return WirelessKeyboard()

    def create_mouse(self) -> Mouse:
        """创建无线鼠标"""
        return WirelessMouse()


class ConnectionType:
    """连接类型常量类"""
    WIRED = "wired"
    WIRELESS = "wireless"


class PeripheralFactorySelector:
    """
    外设工厂选择器

    根据连接类型返回对应的工厂实例。
    """

    @staticmethod
    def get_factory(connection_type: str) -> PeripheralFactory:
        """
        根据连接类型获取对应的工厂实例

        Args:
            connection_type: 连接类型（wired/wireless）

        Returns:
            PeripheralFactory: 对应的工厂实例

        Raises:
            ValueError: 当传入不支持的连接类型时抛出异常
        """
        if connection_type == ConnectionType.WIRED:
            return WiredFactory()
        elif connection_type == ConnectionType.WIRELESS:
            return WirelessFactory()
        else:
            raise ValueError(
                f"不支持的连接类型: {connection_type}，"
                f"支持的类型: {ConnectionType.WIRED}, {ConnectionType.WIRELESS}"
            )


class PeripheralSet:
    """
    外设套装管理类

    """

    def __init__(self, factory: PeripheralFactory) -> None:
        """
        初始化外设套装

        Args:
            factory: 外设工厂实例
        """
        self._factory = factory
        self._keyboard = factory.create_keyboard()
        self._mouse = factory.create_mouse()

    @property
    def keyboard(self) -> Keyboard:
        """获取键盘实例"""
        return self._keyboard

    @property
    def mouse(self) -> Mouse:
        """获取鼠标实例"""
        return self.mouse

    def use(self) -> None:
        """使用外设套装（打字和点击）"""
        self._keyboard.type_word()
        self._mouse.click()

    def __str__(self) -> str:
        return f"PeripheralSet({type(self._keyboard).__name__}, {type(self._mouse).__name__})"

# 客户端测试
def test_wired_peripherals() -> None:
    """
    测试有线外设
    """
    print("有线外设套装测试")

    # 直接使用工厂
    factory = WiredFactory()
    keyboard = factory.create_keyboard()
    mouse = factory.create_mouse()
    keyboard.type_word()
    mouse.click()


def test_wireless_peripherals() -> None:
    """
    测试无线外设
    """
    print("无线外设套装测试")

    # 直接使用工厂
    factory = WirelessFactory()
    keyboard = factory.create_keyboard()
    mouse = factory.create_mouse()
    keyboard.type_word()
    mouse.click()


def test_factory_selector() -> None:
    """
    测试工厂选择器
    """
    print("工厂选择器测试")

    # 使用选择器获取有线工厂
    print("\n通过选择器创建有线外设:")
    factory = PeripheralFactorySelector.get_factory(ConnectionType.WIRED)
    keyboard = factory.create_keyboard()
    mouse = factory.create_mouse()
    keyboard.type_word()
    mouse.click()

    # 使用选择器获取无线工厂
    print("\n通过选择器创建无线外设:")
    factory = PeripheralFactorySelector.get_factory(ConnectionType.WIRELESS)
    keyboard = factory.create_keyboard()
    mouse = factory.create_mouse()
    keyboard.type_word()
    mouse.click()

    # 测试异常情况
    print("\n测试不支持的连接类型:")
    try:
        PeripheralFactorySelector.get_factory("bluetooth")
    except ValueError as e:
        print(f"捕获到异常: {e}")


def test_peripheral_set() -> None:
    """
    测试外设套装管理类
    """
    print("外设套装管理类测试")

    # 创建有线套装
    print("\n有线外设套装:")
    wired_set = PeripheralSet(WiredFactory())
    wired_set.use()

    # 创建无线套装
    print("\n无线外设套装:")
    wireless_set = PeripheralSet(WirelessFactory())
    wireless_set.use()


def main() -> None:
    """
    主函数，执行所有测试
    """
    # 测试有线外设
    test_wired_peripherals()

    print("\n")

    # 测试无线外设
    test_wireless_peripherals()

    print("\n")

    # 测试工厂选择器
    test_factory_selector()

    print("\n")

    # 测试外设套装管理类
    test_peripheral_set()


if __name__ == "__main__":
    main()