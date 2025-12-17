"""
测试功能模块
用于演示VSCode AI提交信息生成功能
"""

def greet(name):
    """问候函数"""
    return f"你好，{name}！"

def calculate_area(length, width):
    """计算矩形面积"""
    return length * width

def is_even(number):
    """判断是否为偶数"""
    return number % 2 == 0

if __name__ == "__main__":
    print(greet("世界"))
    print(f"面积: {calculate_area(5, 3)}")
    print(f"10是偶数吗? {is_even(10)}")