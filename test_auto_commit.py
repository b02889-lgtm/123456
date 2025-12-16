#!/usr/bin/env python3
"""
测试JetBrains自动提交消息生成功能
这个文件用于测试自动提交消息生成
"""

def hello_world():
    """打印Hello World"""
    print("Hello, World! This is a test for auto commit message generation.")
    
def calculate_sum(a, b):
    """计算两个数的和"""
    return a + b

def main():
    """主函数"""
    hello_world()
    result = calculate_sum(10, 20)
    print(f"10 + 20 = {result}")
    
if __name__ == "__main__":
    main()