"""
图形工厂模块

"""

from abc import ABC, abstractmethod
from typing import Union


class Shape(ABC):
    """
    图形抽象父类
    定义所有图形的基本接口，子类必须实现draw方法。
    """

    @abstractmethod
    def draw(self) -> None:
        """
        绘制图形的抽象方法

        """
        pass


class Circle(Shape):
    """圆形类"""

    def __init__(self, radius: float) -> None:
        """
        初始化圆形

        Args:
            radius: 圆的半径
        """
        self.radius = radius

    @property
    def radius(self) -> float:
        """获取圆的半径"""
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        """设置圆的半径"""
        if value <= 0:
            raise ValueError(f"半径必须大于0，当前值: {value}")
        self._radius = value

    def draw(self) -> None:
        """绘制圆形"""
        print(f"绘制圆形，半径为: {self._radius}")


class Rectangle(Shape):
    """矩形类"""

    def __init__(self, width: float, height: float) -> None:
        """
        初始化矩形

        Args:
            width: 矩形的宽度
            height: 矩形的高度
        """
        self._width = width
        self._height = height

    @property
    def width(self) -> float:
        """获取矩形的宽度"""
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        """设置矩形的宽度"""
        if value <= 0:
            raise ValueError(f"宽度必须大于0，当前值: {value}")
        self._width = value

    @property
    def height(self) -> float:
        """获取矩形的高度"""
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        """设置矩形的高度"""
        if value <= 0:
            raise ValueError(f"高度必须大于0，当前值: {value}")
        self._height = value

    @property
    def area(self) -> float:
        """计算矩形面积"""
        return self._width * self._height

    def draw(self) -> None:
        """绘制矩形"""
        print(f"绘制矩形，宽: {self._width}，高: {self._height}")


class Triangle(Shape):
    """三角形类"""

    def __init__(self, side: float) -> None:
        """
        初始化三角形

        Args:
            side: 三角形的边长
        """
        self.side = side

    @property
    def side(self) -> float:
        """获取三角形的边长"""
        return self.side

    @side.setter
    def side(self, value: float) -> None:
        """设置三角形的边长"""
        if value <= 0:
            raise ValueError(f"边长必须大于0，当前值: {value}")
        self._side = value

    def draw(self) -> None:
        """绘制三角形"""
        print(f"绘制三角形，边长: {self._side}")


class ShapeFactory:
    """
    图形工厂类

    """

    # 支持的图形类型常量
    TYPE_CIRCLE = "circle"
    TYPE_RECTANGLE = "rectangle"
    TYPE_TRIANGLE = "triangle"

    @staticmethod
    def create_shape(shape_type: str, *args: Union[float, int]) -> Shape:
        """
        根据类型创建对应的图形实例

        Args:
            shape_type: 图形类型（circle/rectangle/triangle）
            *args: 图形参数（可变参数）
                - circle: 需要1个参数（半径）
                - rectangle: 需要2个参数（宽度，高度）
                - triangle: 需要1个参数（边长）

        Returns:
            Shape: 图形实例对象

        Raises:
            ValueError: 当传入不支持的图形类型或参数数量错误时抛出
        """
        if shape_type == ShapeFactory.TYPE_CIRCLE:
            if len(args) != 1:
                raise ValueError(f"圆形需要1个参数（半径），当前参数数量: {len(args)}")
            return Circle(float(args[0]))

        elif shape_type == ShapeFactory.TYPE_RECTANGLE:
            if len(args) != 2:
                raise ValueError(f"矩形需要2个参数（宽度，高度），当前参数数量: {len(args)}")
            return Rectangle(float(args[0]), float(args[1]))

        elif shape_type == ShapeFactory.TYPE_TRIANGLE:
            if len(args) != 1:
                raise ValueError(f"三角形需要1个参数（边长），当前参数数量: {len(args)}")
            return Triangle(float(args[0]))

        else:
            raise ValueError(
                f"不支持的图形类型: {shape_type}，支持的类型: {ShapeFactory.TYPE_CIRCLE}, {ShapeFactory.TYPE_RECTANGLE}, {ShapeFactory.TYPE_TRIANGLE}")


def test_shape_creation() -> None:
    """
    测试图形创建功能
    """
    print("图形工厂测试")

    # 创建圆形
    print("\n创建圆形:")
    circle = ShapeFactory.create_shape(ShapeFactory.TYPE_CIRCLE, 10)
    circle.draw()

    # 创建矩形
    print("\n创建矩形:")
    rectangle = ShapeFactory.create_shape(ShapeFactory.TYPE_RECTANGLE, 10, 5)
    rectangle.draw()

    # 创建三角形
    print("\n创建三角形:")
    triangle = ShapeFactory.create_shape(ShapeFactory.TYPE_TRIANGLE, 5)
    triangle.draw()


def test_error_handling() -> None:
    """
    测试异常处理
    """
    print("\n异常处理测试")

    # 测试不支持的图形类型
    print("\n1. 测试不支持的图形类型:")
    try:
        ShapeFactory.create_shape("square", 10)
    except ValueError as e:
        print(f"捕获到异常: {e}")

    # 测试参数数量错误
    print("\n2. 测试参数数量错误:")
    try:
        ShapeFactory.create_shape(ShapeFactory.TYPE_CIRCLE, 10, 20)
    except ValueError as e:
        print(f"捕获到异常: {e}")

    # 测试参数值错误
    print("\n3. 测试参数值错误（负数）:")
    try:
        circle = ShapeFactory.create_shape(ShapeFactory.TYPE_CIRCLE, -5)
        circle.draw()
    except ValueError as e:
        print(f"捕获到异常: {e}")


def main() -> None:
    """
    主函数，执行所有测试
    """
    # 测试基本功能
    test_shape_creation()

    # 测试异常处理
    test_error_handling()


if __name__ == "__main__":
    main()