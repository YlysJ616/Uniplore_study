"""
电脑建造者模块

"""

from abc import ABC, abstractmethod

# 电脑抽象类
class Computer:
    """
    电脑产品类

    """

    def __init__(self) -> None:
        """初始化电脑产品，默认为空"""
        self._cpu: str = ""
        self._gpu: str = ""
        self._memory: str = ""

    @property
    def cpu(self) -> str:
        """获取CPU配置"""
        return self._cpu

    @cpu.setter
    def cpu(self, value: str) -> None:
        """设置CPU配置"""
        if not value:
            raise ValueError("CPU配置不能为空")
        self._cpu = value

    @property
    def gpu(self) -> str:
        """获取显卡配置"""
        return self._gpu

    @gpu.setter
    def gpu(self, value: str) -> None:
        """设置显卡配置"""
        if not value:
            raise ValueError("显卡配置不能为空")
        self._gpu = value

    @property
    def memory(self) -> str:
        """获取内存配置"""
        return self._memory

    @memory.setter
    def memory(self, value: str) -> None:
        """设置内存配置"""
        if not value:
            raise ValueError("内存配置不能为空")
        self._memory = value

    def show_info(self) -> None:
        """显示电脑配置信息"""
        print(f"电脑配置：CPU:{self._cpu} 显卡:{self._gpu} 内存:{self._memory}")

    def __str__(self) -> str:
        """返回电脑配置的字符串表示"""
        return f"Computer(cpu={self._cpu}, gpu={self._gpu}, memory={self._memory})"

# 抽象建造者
class ComputerBuilder(ABC):
    """
    电脑建造者抽象类

    """

    @abstractmethod
    def build_cpu(self) -> None:
        """
        构建CPU
        """
        pass

    @abstractmethod
    def build_gpu(self) -> None:
        """
        构建显卡
        """
        pass

    @abstractmethod
    def build_memory(self) -> None:
        """
        构建内存
        """
        pass

    @abstractmethod
    def get_computer(self) -> Computer:
        """
        获取组装完成的电脑

        Returns:
            Computer: 组装好的电脑实例
        """
        pass


# 具体建造者
class GameComputerBuilder(ComputerBuilder):
    """
    游戏电脑建造者

    """

    def __init__(self) -> None:
        """初始化建造者，创建电脑实例"""
        self._computer = Computer()

    def build_cpu(self) -> None:
        """高性能CPU"""
        self._computer.cpu = "i9-14900K"

    def build_gpu(self) -> None:
        """高端显卡"""
        self._computer.gpu = "RTX4090"

    def build_memory(self) -> None:
        """高速内存"""
        self._computer.memory = "64G DDR5"

    def get_computer(self) -> Computer:
        """
        获取组装完成的游戏电脑

        Returns:
            Computer: 游戏电脑实例
        """
        return self._computer


class OfficeComputerBuilder(ComputerBuilder):
    """
    办公电脑建造者

    """

    def __init__(self) -> None:
        """初始化建造者，创建电脑实例"""
        self._computer = Computer()

    def build_cpu(self) -> None:
        """经济型CPU"""
        self._computer.cpu = "i3-12100"

    def build_gpu(self) -> None:
        """集成显卡"""
        self._computer.gpu = "核显UHD730"

    def build_memory(self) -> None:
        """标准内存"""
        self._computer.memory = "16G DDR4"

    def get_computer(self) -> Computer:
        """
        获取组装完成的办公电脑

        Returns:
            Computer: 办公电脑实例
        """
        return self._computer


# 指挥者
class Director:
    """
    指挥者类

    """

    def construct(self, builder: ComputerBuilder) -> Computer:
        """
        执行组装流程
        按照固定的顺序组装电脑：
        1. 安装CPU
        2. 安装显卡
        3. 安装内存

        Args:
            builder: 具体的建造者实例

        Returns:
            Computer: 组装完成的电脑实例
        """
        builder.build_cpu()
        builder.build_gpu()
        builder.build_memory()
        return builder.get_computer()

    def construct_with_check(self, builder: ComputerBuilder) -> Computer:
        """
        执行组装流程
        在组装完成后验证电脑配置是否完整。

        Args:
            builder: 具体的建造者实例

        Returns:
            Computer: 组装完成的电脑实例

        Raises:
            ValueError: 当电脑配置不完整时抛出异常
        """
        computer = self.construct(builder)
        self._validate_computer(computer)
        return computer

    @staticmethod
    def _validate_computer(computer: Computer) -> None:
        """
        验证电脑配置是否完整

        Args:
            computer: 电脑实例

        Raises:
            ValueError: 当配置不完整时抛出异常
        """
        if not computer.cpu or not computer.gpu or not computer.memory:
            raise ValueError("电脑配置不完整，请检查所有配件是否已安装")


# 建造者工厂
class ComputerType:
    """电脑类型常量类"""
    GAME = "game"
    OFFICE = "office"


class ComputerBuilderFactory:
    """
    电脑建造者工厂类
    根据类型创建对应的建造者实例。
    """

    @staticmethod
    def create_builder(computer_type: str) -> ComputerBuilder:
        """
        根据类型创建建造者实例

        Args:
            computer_type: 电脑类型（game/office）

        Returns:
            ComputerBuilder: 对应的建造者实例

        Raises:
            ValueError: 当传入不支持的电脑类型时抛出异常
        """
        if computer_type == ComputerType.GAME:
            return GameComputerBuilder()
        elif computer_type == ComputerType.OFFICE:
            return OfficeComputerBuilder()
        else:
            raise ValueError(
                f"不支持的电脑类型: {computer_type}，"
                f"支持的类型: {ComputerType.GAME}, {ComputerType.OFFICE}"
            )


# 客户端测试
def test_game_computer() -> None:
    """
    测试游戏电脑组装
    """
    print("游戏电脑组装测试")

    director = Director()
    builder = GameComputerBuilder()
    computer = director.construct(builder)

    print("游戏主机：")
    computer.show_info()


def test_office_computer() -> None:
    """
    测试办公电脑组装
    """
    print("办公电脑组装测试")

    director = Director()
    builder = OfficeComputerBuilder()
    computer = director.construct(builder)

    print("办公主机：")
    computer.show_info()


def test_builder_factory() -> None:
    """
    测试建造者工厂
    """
    print("建造者工厂测试")

    director = Director()

    # 通过工厂创建游戏电脑建造者
    print("\n通过工厂创建游戏电脑:")
    builder = ComputerBuilderFactory.create_builder(ComputerType.GAME)
    computer = director.construct(builder)
    computer.show_info()

    # 通过工厂创建办公电脑建造者
    print("\n通过工厂创建办公电脑:")
    builder = ComputerBuilderFactory.create_builder(ComputerType.OFFICE)
    computer = director.construct(builder)
    computer.show_info()

    # 测试异常情况
    print("\n测试不支持的电脑类型:")
    try:
        ComputerBuilderFactory.create_builder("server")
    except ValueError as e:
        print(f"捕获到异常: {e}")


def test_construct_with_check() -> None:
    """
    测试带验证的组装流程
    """
    print("测试组装流程")

    director = Director()

    # 正常组装
    print("\n正常组装游戏电脑:")
    builder = GameComputerBuilder()
    computer = director.construct_with_check(builder)
    computer.show_info()
    print("配置验证通过")

    # 模拟配置不完整的情况
    print("\n测试配置不完整的情况:")
    try:
        # 创建一个没有CPU的电脑
        builder = GameComputerBuilder()
        builder._computer.cpu = ""  # 直接修改私有属性，模拟不完整配置
        director.construct_with_check(builder)
    except ValueError as e:
        print(f"捕获到异常: {e}")


def main() -> None:
    """
    主函数，执行所有测试
    """
    # 测试游戏电脑
    test_game_computer()

    print("\n")

    # 测试办公电脑
    test_office_computer()

    print("\n")

    # 测试建造者工厂
    test_builder_factory()

    print("\n")

    # 测试带验证的组装流程
    test_construct_with_check()


if __name__ == "__main__":
    main()