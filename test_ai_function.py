"""
专门用于测试PyCharm AI提交功能的文件
"""

def fibonacci(n):
    """计算斐波那契数列第n项"""
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def factorial(n):
    """计算阶乘"""
    if n <= 1:
        return 1
    return n * factorial(n-1)

def prime_check(num):
    """检查是否为质数"""
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

if __name__ == "__main__":
    print(f"斐波那契数列第10项: {fibonacci(10)}")
    print(f"5的阶乘: {factorial(5)}")
    print(f"17是质数吗? {prime_check(17)}")
    print(f"17是质数吗? {prime_check(17)}")