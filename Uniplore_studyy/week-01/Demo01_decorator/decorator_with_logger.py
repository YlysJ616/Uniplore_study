from functools import wraps
from datetime import datetime

def decorator(func):
    @wraps(func)
    def inner(*args, **kwargs):
        now_time = datetime.now()
        func_name = func.__name__
        args_str = f"位置参数: {args}"
        kwargs_str = f"关键字参数: {kwargs}"

        # 打印日志
        log_info = f"[{now_time}] 调用函数[{func_name}] | {args_str} | {kwargs_str}"
        print(log_info)

        try:
            result = func(*args, **kwargs)
            return_log = f"[{now_time}] 函数[{func_name}]执行完成，返回值: {result}"
            print(return_log)
        except Exception as e:
            # 记录异常
            error_log = f"[{now_time}] 函数[{func_name}]执行异常: {str(e)}"
            print(error_log)
            raise e

        # 写入文件
        with open("log.txt", "a", encoding="utf-8") as f:
            f.write(log_info + "\n")
            if 'result' in locals():
                f.write(return_log + "\n")
            else:
                f.write(error_log + "\n")

        return result
    return inner

@decorator
def add(x, y):
    return x + y

@decorator
def info(name, age, gender="男"):
    print(f"姓名:{name}, 年龄:{age}, 性别:{gender}")

@decorator
def hello():
    print("Hello World")

@decorator
def read_file(file_path,encoding = "utf-8"):
    with open(file_path,"r", encoding="utf-8") as f:
        for line in f:
            yield line.strip()

class ReadFile:
    def __init__(self,file_path,encoding = "utf-8"):
        self.file_path = file_path
        self.encoding = encoding
        self.file = None

    def __enter__(self):
        if self.file is None:
            self.file = open(self.file_path, "r", encoding=self.encoding)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file is not None:
            self.file.close()
            self.file = None

    def __iter__(self):
        return self

    def __next__(self):
        line = self.file.readline()
        if not line:
            raise StopIteration
        return line.strip()


if __name__ == "__main__":
    add(10, 20)
    info("张三", 20, gender="男")
    hello()

    print("文件逐行读取")
    for line in read_file("log.txt"):
        print(line)

    print("类生成器文件读取")
    with ReadFile("log.txt") as reader:
        for line in reader:
            print(line)