#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
高级索引操作示例
演示Python中各种索引和搜索技巧
"""

def main():
    print("=== 高级索引操作示例 ===\n")
    
    # 1. 列表索引操作
    print("1. 列表索引操作:")
    fruits = ["苹果", "香蕉", "橙子", "葡萄", "西瓜", "草莓"]
    print(f"原始列表: {fruits}")
    
    # 基本索引
    print(f"第一个元素: {fruits[0]}")
    print(f"最后一个元素: {fruits[-1]}")
    print(f"第三个元素: {fruits[2]}")
    
    # 切片索引
    print(f"前3个元素: {fruits[:3]}")
    print(f"后3个元素: {fruits[-3:]}")
    print(f"中间3个元素: {fruits[1:4]}")
    
    # 步长索引
    print(f"每隔一个元素: {fruits[::2]}")
    print(f"反向列表: {fruits[::-1]}")
    
    # 2. 查找元素索引
    print("\n2. 查找元素索引:")
    target = "橙子"
    if target in fruits:
        index = fruits.index(target)
        print(f"'{target}' 的索引位置: {index}")
    else:
        print(f"'{target}' 不在列表中")
    
    # 查找所有匹配元素的索引
    fruits_with_duplicates = ["苹果", "香蕉", "苹果", "橙子", "苹果"]
    print(f"带重复的列表: {fruits_with_duplicates}")
    
    target = "苹果"
    indices = [i for i, fruit in enumerate(fruits_with_duplicates) if fruit == target]
    print(f"'{target}' 的所有索引位置: {indices}")
    
    # 3. 字符串索引操作
    print("\n3. 字符串索引操作:")
    text = "Hello, Python索引操作!"
    print(f"原始字符串: '{text}'")
    print(f"前5个字符: '{text[:5]}'")
    print(f"后6个字符: '{text[-6:]}'")
    print(f"第7-12个字符: '{text[6:12]}'")
    
    # 查找子字符串位置
    substring = "Python"
    if substring in text:
        pos = text.find(substring)
        print(f"'{substring}' 的起始位置: {pos}")
    
    # 4. 字典键值索引
    print("\n4. 字典键值索引:")
    student_scores = {
        "张三": 85,
        "李四": 92,
        "王五": 78,
        "赵六": 96
    }
    
    print(f"学生成绩: {student_scores}")
    print(f"张三的成绩: {student_scores['张三']}")
    
    # 安全访问字典键
    print(f"钱七的成绩: {student_scores.get('钱七', '未找到')}")
    
    # 查找最高分学生
    max_score_student = max(student_scores, key=student_scores.get)
    print(f"最高分学生: {max_score_student} ({student_scores[max_score_student]}分)")
    
    # 5. 二维数组索引
    print("\n5. 二维数组索引:")
    matrix = [
        [1, 2, 3, 4],
        [5, 6, 7, 8],
        [9, 10, 11, 12]
    ]
    
    print("二维矩阵:")
    for row in matrix:
        print(row)
    
    print(f"第2行第3列: {matrix[1][2]}")
    print(f"第1行: {matrix[0]}")
    print(f"第3列: {[row[2] for row in matrix]}")
    
    # 6. 条件索引和过滤
    print("\n6. 条件索引和过滤:")
    numbers = [1, 5, 8, 12, 15, 20, 25, 30]
    print(f"数字列表: {numbers}")
    
    # 找出偶数及其索引
    even_indices = [(i, num) for i, num in enumerate(numbers) if num % 2 == 0]
    print(f"偶数及其索引: {even_indices}")
    
    # 找出大于10的数字
    large_numbers = [(i, num) for i, num in enumerate(numbers) if num > 10]
    print(f"大于10的数字及其索引: {large_numbers}")
    
    # 7. 使用enumerate进行索引遍历
    print("\n7. 使用enumerate进行索引遍历:")
    colors = ["红色", "绿色", "蓝色", "黄色"]
    print("颜色列表:")
    for index, color in enumerate(colors):
        print(f"  索引 {index}: {color}")
    
    # 8. 列表推导式与索引
    print("\n8. 列表推导式与索引:")
    words = ["apple", "banana", "cherry", "date"]
    print(f"单词列表: {words}")
    
    # 创建带索引的元组列表
    indexed_words = [(i, word) for i, word in enumerate(words)]
    print(f"带索引的单词: {indexed_words}")
    
    # 根据单词长度排序并保持索引
    sorted_by_length = sorted(enumerate(words), key=lambda x: len(x[1]))
    print(f"按长度排序: {sorted_by_length}")
    
    print("\n=== 索引操作完成 ===")

if __name__ == "__main__":
    main()