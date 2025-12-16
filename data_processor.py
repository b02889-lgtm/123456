# 这是一个简单的数据处理示例程序
# 它展示了Python的一些基本功能

def process_numbers(numbers):
    """处理一个数字列表，返回处理后的结果"""
    result = []
    for num in numbers:
        if num % 2 == 0:
            result.append(num * 2)
        else:
            result.append(num + 1)
    return result

def calculate_average(numbers):
    """计算一个数字列表的平均值"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

# 演示函数使用的示例代码
if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    processed_data = process_numbers(data)
    avg = calculate_average(processed_data)
    print(f"原始数据: {data}")
    print(f"处理后数据: {processed_data}")
    print(f"处理后数据的平均值: {avg}")
