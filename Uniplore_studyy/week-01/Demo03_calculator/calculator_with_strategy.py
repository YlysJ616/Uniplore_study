from abc import ABC, abstractmethod

# 策略抽象
class Calc(ABC):
    @abstractmethod
    def calc(self, a, b):
        pass

# 策略注册
class StrategyRegistry:
    def __init__(self):
        self._strategies = {}

    # 装饰器
    def register(self, operator):
        def decorator(strategy_class):
            self._strategies[operator] = strategy_class()
            return strategy_class

        return decorator

    def get_strategy(self, operator):
        return self._strategies.get(operator)

registry = StrategyRegistry()

@registry.register('+')
class AddCalc(Calc):
    def calc(self, a, b):
        return a + b


@registry.register('-')
class SubCalc(Calc):
    def calc(self, a, b):
        return a - b


@registry.register('*')
class MulCalc(Calc):
    def calc(self, a, b):
        return a * b


@registry.register('/')
class DivCalc(Calc):
    def calc(self, a, b):
        if b == 0:
            return "除数不能为0"
        return a / b


# 计算器
class Calculator:
    def __init__(self, registry):
        self.registry = registry
        self.strategy = None

    def set_strategy(self, operator):
        self.strategy = self.registry.get_strategy(operator)

    def calculate(self, a, b):
        if not self.strategy:
            raise ValueError("未设置策略")
        return self.strategy.calc(a, b)


if __name__ == "__main__":
    calc = Calculator(registry)
    print("简单计算器")

    while True:
        user_input = input("\n请输入运算符号(+ - * /)，(输入q退出计算器)：").strip()

        if user_input.lower() == 'q':
            print("程序已退出")
            break

        if not registry.get_strategy(user_input):
            print("运算符无效，请重新输入")
            continue

        try:
            num1 = float(input("请输入第一个数字："))
            num2 = float(input("请输入第二个数字："))
        except ValueError:
            print("数字无效，请重新输入")
            continue

        calc.set_strategy(user_input)
        res = calc.calculate(num1, num2)
        print(f"计算结果：{num1} {user_input} {num2} = {res}")