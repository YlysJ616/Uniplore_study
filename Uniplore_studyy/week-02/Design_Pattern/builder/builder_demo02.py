"""
奶茶建造者模块

"""

from abc import ABC, abstractmethod



# 奶茶产品
class MilkTea:
    """
    奶茶产品类
    包含基底、小料、甜度、冰度等属性。
    """

    def __init__(self) -> None:
        """初始化奶茶产品，设置默认属性"""
        self._base: str = ""
        self._topping: str = ""
        self._sugar: str = ""
        self._ice: str = ""

    @property
    def base(self) -> str:
        """获取奶茶基底"""
        return self._base

    @base.setter
    def base(self, value: str) -> None:
        """设置奶茶基底"""
        if not value:
            raise ValueError("奶茶基底不能为空")
        self._base = value

    @property
    def topping(self) -> str:
        """获取小料"""
        return self._topping

    @topping.setter
    def topping(self, value: str) -> None:
        """设置小料"""
        if not value:
            raise ValueError("小料不能为空")
        self._topping = value

    @property
    def sugar(self) -> str:
        """获取甜度"""
        return self._sugar

    @sugar.setter
    def sugar(self, value: str) -> None:
        """设置甜度"""
        if not value:
            raise ValueError("甜度不能为空")
        self._sugar = value

    @property
    def ice(self) -> str:
        """获取冰度"""
        return self._ice

    @ice.setter
    def ice(self, value: str) -> None:
        """设置冰度"""
        if not value:
            raise ValueError("冰度不能为空")
        self._ice = value

    def show_detail(self) -> None:
        """显示奶茶详情"""
        print(f"奶茶详情：基底={self._base}，小料={self._topping}，甜度={self._sugar}，冰度={self._ice}")

    def __str__(self) -> str:
        """返回奶茶的字符串表示"""
        return f"MilkTea(base={self._base}, topping={self._topping}, sugar={self._sugar}, ice={self._ice})"


# 抽象建造者
class MilkTeaBuilder(ABC):
    """
    奶茶建造者抽象类

    """

    @abstractmethod
    def build_base(self) -> None:
        """
        奶茶基底
        """
        pass

    @abstractmethod
    def build_topping(self) -> None:
        """
        添加小料
        """
        pass

    @abstractmethod
    def build_sugar(self) -> None:
        """
        设置甜度
        """
        pass

    @abstractmethod
    def build_ice(self) -> None:
        """
        设置冰度
        """
        pass

    @abstractmethod
    def get_tea(self) -> MilkTea:
        """
        获取制作完成的奶茶

        Returns:
            MilkTea: 制作好的奶茶实例
        """
        pass


# 具体建造者
class FruitTeaBuilder(MilkTeaBuilder):
    """
    水果茶建造者

    """

    def __init__(self) -> None:
        """初始化建造者，创建奶茶实例"""
        self._tea = MilkTea()

    def build_base(self) -> None:
        """构建绿茶基底"""
        self._tea.base = "绿茶基底"

    def build_topping(self) -> None:
        """添加椰果小料"""
        self._tea.topping = "椰果"

    def build_sugar(self) -> None:
        """设置半糖"""
        self._tea.sugar = "半糖"

    def build_ice(self) -> None:
        """设置正常冰"""
        self._tea.ice = "正常冰"

    def get_tea(self) -> MilkTea:
        """
        获取制作完成的水果茶

        Returns:
            MilkTea: 水果茶实例
        """
        return self._tea


class OriginalMilkBuilder(MilkTeaBuilder):
    """
    原味奶茶建造者

    """

    def __init__(self) -> None:
        """初始化建造者，创建奶茶实例"""
        self._tea = MilkTea()

    def build_base(self) -> None:
        """构建红茶鲜奶基底"""
        self._tea.base = "红茶鲜奶基底"

    def build_topping(self) -> None:
        """添加黑珍珠小料"""
        self._tea.topping = "黑珍珠"

    def build_sugar(self) -> None:
        """设置无糖"""
        self._tea.sugar = "无糖"

    def build_ice(self) -> None:
        """设置去冰"""
        self._tea.ice = "去冰"

    def get_tea(self) -> MilkTea:
        """
        获取制作完成的原味奶茶

        Returns:
            MilkTea: 原味奶茶实例
        """
        return self._tea


# 指挥者
class TeaDirector:
    """
    奶茶指挥者类

    """

    def make_tea(self, builder: MilkTeaBuilder) -> MilkTea:
        """
        执行奶茶制作流程
        按照固定的顺序制作奶茶：
        1. 加基底
        2. 加小料
        3. 调甜度
        4. 加冰

        Args:
            builder: 具体的建造者实例

        Returns:
            MilkTea: 制作完成的奶茶实例
        """
        builder.build_base()
        builder.build_topping()
        builder.build_sugar()
        builder.build_ice()
        return builder.get_tea()

    def make_tea_with_check(self, builder: MilkTeaBuilder) -> MilkTea:
        """
        执行奶茶制作
        在制作完成后验证奶茶属性是否完整。

        Args:
            builder: 具体的建造者实例

        Returns:
            MilkTea: 制作完成的奶茶实例

        Raises:
            ValueError: 当奶茶属性不完整时抛出异常
        """
        tea = self.make_tea(builder)
        self._validate_tea(tea)
        return tea

    @staticmethod
    def _validate_tea(tea: MilkTea) -> None:
        """
        验证奶茶属性是否完整

        Args:
            tea: 奶茶实例

        Raises:
            ValueError: 当属性不完整时抛出异常
        """
        if not tea.base or not tea.topping or not tea.sugar or not tea.ice:
            raise ValueError("奶茶配置不完整，请检查所有步骤是否已执行")


# 奶茶类型常量
class TeaType:
    """奶茶类型常量类"""
    FRUIT = "fruit"
    ORIGINAL = "original"


class MilkTeaBuilderFactory:
    """
    奶茶建造者工厂类
    根据类型创建对应的建造者实例。
    """

    @staticmethod
    def create_builder(tea_type: str) -> MilkTeaBuilder:
        """
        根据类型创建建造者实例

        Args:
            tea_type: 奶茶类型（fruit/original）

        Returns:
            MilkTeaBuilder: 对应的建造者实例

        Raises:
            ValueError: 当传入不支持的奶茶类型时抛出异常
        """
        if tea_type == TeaType.FRUIT:
            return FruitTeaBuilder()
        elif tea_type == TeaType.ORIGINAL:
            return OriginalMilkBuilder()
        else:
            raise ValueError(
                f"不支持的奶茶类型: {tea_type}，"
                f"支持的类型: {TeaType.FRUIT}, {TeaType.ORIGINAL}"
            )


# 客户端测试
def test_fruit_tea() -> None:
    """
    测试水果茶制作
    """
    print("水果茶制作测试")

    director = TeaDirector()
    builder = FruitTeaBuilder()
    tea = director.make_tea(builder)

    print("---制作水果茶---")
    tea.show_detail()


def test_original_milk_tea() -> None:
    """
    测试原味奶茶制作
    """
    print("原味奶茶制作测试")

    director = TeaDirector()
    builder = OriginalMilkBuilder()
    tea = director.make_tea(builder)

    print("---制作原味奶茶---")
    tea.show_detail()


def test_builder_factory() -> None:
    """
    测试建造者工厂
    """
    print("建造者工厂测试")

    director = TeaDirector()

    # 通过工厂创建水果茶建造者
    print("\n通过工厂制作水果茶:")
    builder = MilkTeaBuilderFactory.create_builder(TeaType.FRUIT)
    tea = director.make_tea(builder)
    tea.show_detail()

    # 通过工厂创建原味奶茶建造者
    print("\n通过工厂制作原味奶茶:")
    builder = MilkTeaBuilderFactory.create_builder(TeaType.ORIGINAL)
    tea = director.make_tea(builder)
    tea.show_detail()

    # 测试异常情况
    print("\n测试不支持的奶茶类型:")
    try:
        MilkTeaBuilderFactory.create_builder("milk")
    except ValueError as e:
        print(f"捕获到异常: {e}")


def test_make_tea_with_check() -> None:
    """
    测试带验证的制作流程
    """
    print("带验证的制作流程测试")
    director = TeaDirector()

    # 正常制作
    print("\n正常制作水果茶:")
    builder = FruitTeaBuilder()
    tea = director.make_tea_with_check(builder)
    tea.show_detail()
    print("配置验证通过")

    # 模拟配置不完整的情况
    print("\n测试配置不完整的情况:")
    try:
        builder = FruitTeaBuilder()
        builder._tea.base = ""  # 直接修改私有属性，模拟不完整配置
        director.make_tea_with_check(builder)
    except ValueError as e:
        print(f"捕获到异常: {e}")


def main() -> None:
    """
    主函数，执行所有测试
    """
    # 测试水果茶
    test_fruit_tea()

    print("\n")

    # 测试原味奶茶
    test_original_milk_tea()

    print("\n")

    # 测试建造者工厂
    test_builder_factory()

    print("\n")

    # 测试带验证的制作流程
    test_make_tea_with_check()


if __name__ == "__main__":
    main()