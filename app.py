# app.py - 综合应用程序
# 集成data_processor和calculator模块的功能

# 导入所需模块
from data_processor import process_numbers, calculate_average
from python_example.calculator import add, subtract, multiply, divide

def main():
    """主函数 - 演示数据处理和计算器功能的集成应用"""
    print("=" * 50)
    print("数据处理与计算器综合应用程序")
    print("=" * 50)
    
    # 示例数据
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    # 第一部分: 使用data_processor模块处理数据
    print("\n1. 数据处理演示:")
    processed_data = process_numbers(data)
    avg = calculate_average(processed_data)
    print(f"  原始数据: {data}")
    print(f"  处理后数据: {processed_data}")
    print(f"  处理后数据的平均值: {avg}")
    
    # 第二部分: 使用calculator模块进行计算
    print("\n2. 基本计算演示:")
    a, b = 10, 5
    print(f"  {a} + {b} = {add(a, b)}")
    print(f"  {a} - {b} = {subtract(a, b)}")
    print(f"  {a} * {b} = {multiply(a, b)}")
    print(f"  {a} / {b} = {divide(a, b)}")
    
    # 第三部分: 集成功能 - 对处理后的数据进行进一步计算
    print("\n3. 综合功能演示:")
    # 计算处理后数据的总和
    total = sum(processed_data)
    print(f"  处理后数据的总和: {total}")
    
    # 使用calculator对处理后的数据执行操作
    first_value = processed_data[0] if processed_data else 0
    last_value = processed_data[-1] if processed_data else 0
    
    print(f"  处理后数据的首末值之和: {add(first_value, last_value)}")
    print(f"  处理后数据的首末值之差: {subtract(last_value, first_value)}")
    print(f"  处理后数据的首末值之积: {multiply(first_value, last_value)}")
    
    if first_value != 0:
        print(f"  处理后数据的首末值之商: {divide(last_value, first_value)}")
    
    # 第四部分: 高级功能 - 数据分析
    print("\n4. 数据分析:")
    # 统计偶数和奇数的数量
    even_count = sum(1 for num in processed_data if num % 2 == 0)
    odd_count = len(processed_data) - even_count
    
    print(f"  处理后数据中偶数的数量: {even_count}")
    print(f"  处理后数据中奇数的数量: {odd_count}")
    
    # 计算最大值、最小值和范围
    if processed_data:
        min_value = min(processed_data)
        max_value = max(processed_data)
        value_range = subtract(max_value, min_value)
        
        print(f"  处理后数据的最小值: {min_value}")
        print(f"  处理后数据的最大值: {max_value}")
        print(f"  处理后数据的范围: {value_range}")
    
    print("\n" + "=" * 50)
    print("程序执行完毕")
    print("=" * 50)

if __name__ == "__main__":
    main()
