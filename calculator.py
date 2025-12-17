def add(a, b):
    """加法运算"""
    return a + b

def subtract(a, b):
    """减法运算"""
    return a - b

def multiply(a, b):
    """乘法运算"""
    return a * b

def divide(a, b):
    """除法运算"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a / b

def power(a, b):
    """幂运算 - 新增功能"""
    return a ** b

def modulo(a, b):
    """取模运算 - 新增功能"""
    if b == 0:
        raise ValueError("除数不能为零")
    return a % b

if __name__ == "__main__":
    print("计算器功能测试")
    print(f"10 + 5 = {add(10, 5)}")
    print(f"10 - 5 = {subtract(10, 5)}")
    print(f"10 * 5 = {multiply(10, 5)}")
    print(f"10 / 5 = {divide(10, 5)}")
    print(f"2 ^ 3 = {power(2, 3)}")
    print(f"10 % 3 = {modulo(10, 3)}")
