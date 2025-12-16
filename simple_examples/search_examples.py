#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
搜索和索引功能示例
演示各种搜索算法和索引技术
"""

import re
from collections import defaultdict

from pkg_resources import require


def linear_search(arr, target):
    """线性搜索"""
    for i, item in enumerate(arr):
        if item == target:
            return i
    return -1

def binary_search(arr, target):
    """二分搜索（要求数组已排序）"""
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def create_inverted_index(documents):
    """创建倒排索引"""
    index = defaultdict(list)
    
    for doc_id, doc in enumerate(documents):
        words = doc.lower().split()
        for word in set(words):  # 使用set避免重复索引
            index[word].append(doc_id)
    
    return index

def search_with_index(index, query):
    """使用倒排索引进行搜索"""
    query_words = query.lower().split()
    
    if not query_words:
        return []
    
    # 获取第一个词的文档
    result_docs = set(index.get(query_words[0], []))
    
    # 与其他词的文档取交集
    for word in query_words[1:]:
        result_docs &= set(index.get(word, []))
    
    return list(result_docs)

def regex_search(text, pattern):
    """正则表达式搜索"""
    matches = re.finditer(pattern, text, re.IGNORECASE)
    results = []
    
    for match in matches:
        results.append({
            'text': match.group(),
            'start': match.start(),
            'end': match.end()
        })
    
    return results

def fuzzy_search(text, query, max_distance=2):
    """模糊搜索（简单的编辑距离实现）"""
    def edit_distance(s1, s2):
        m, n = len(s1), len(s2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if s1[i-1] == s2[j-1]:
                    dp[i][j] = dp[i-1][j-1]
                else:
                    dp[i][j] = min(
                        dp[i-1][j] + 1,    # 删除
                        dp[i][j-1] + 1,    # 插入
                        dp[i-1][j-1] + 1   # 替换
                    )
        
        return dp[m][n]
    
    words = text.split()
    results = []
    
    for i, word in enumerate(words):
        distance = edit_distance(word.lower(), query.lower())
        if distance <= max_distance:
            results.append({
                'word': word,
                'position': i,
                'distance': distance
            })
    
    return results

def main():
    print("=== 搜索和索引功能示例 ===\n")
    
    # 1. 基本搜索算法
    print("1. 基本搜索算法:")
    numbers = [3, 7, 1, 9, 2, 8, 5, 4, 6]
    target = 8
    
    print(f"数组: {numbers}")
    print(f"查找目标: {target}")
    
    # 线性搜索
    linear_result = linear_search(numbers, target)
    print(f"线性搜索结果: 索引 {linear_result}")
    
    # 二分搜索（需要先排序）
    sorted_numbers = sorted(numbers)
    binary_result = binary_search(sorted_numbers, target)
    print(f"二分搜索结果: 索引 {binary_result} (在排序数组中)")
    
    # 2. 倒排索引
    print("\n2. 倒排索引:")
    documents = [
        "Python是一种编程语言",
        "JavaScript用于网页开发",
        "Python和JavaScript都很流行",
        "编程语言有很多种",
        "学习Python很有趣"
    ]
    
    print("文档集合:")
    for i, doc in enumerate(documents):
        print(f"  {i}: {doc}")
    
    # 创建倒排索引
    inverted_index = create_inverted_index(documents)
    print(f"\n倒排索引:")
    for word, docs in sorted(inverted_index.items()):
        print(f"  '{word}': {docs}")
    
    # 使用索引搜索
    queries = ["Python", "编程", "JavaScript"]
    for query in queries:
        results = search_with_index(inverted_index, query)
        print(f"\n搜索 '{query}': 找到文档 {results}")
        for doc_id in results:
            print(f"  {doc_id}: {documents[doc_id]}")
    
    # 3. 正则表达式搜索
    print("\n3. 正则表达式搜索:")
    text = "联系电话：138-1234-5678，邮箱：user@example.com，网址：www.example.com"
    print(f"文本: {text}")
    
    patterns = [
        (r'\d{3}-\d{4}-\d{4}', "电话号码"),
        (r'\w+@\w+\.\w+', "邮箱地址"),
        (r'www\.\w+\.\w+', "网址")
    ]
    
    for pattern, description in patterns:
        matches = regex_search(text, pattern)
        print(f"\n{description} ({pattern}):")
        for match in matches:
            print(f"  找到: '{match['text']}' 位置: {match['start']}-{match['end']}")
    
    # 4. 模糊搜索
    print("\n4. 模糊搜索:")
    text = "hello world python programming java javascript"
    print(f"文本: {text}")
    
    fuzzy_queries = ["helo", "pythn", "javascrpt", "programing"]
    
    for query in fuzzy_queries:
        results = fuzzy_search(text, query, max_distance=2)
        print(f"\n模糊搜索 '{query}':")
        for result in results:
            print(f"  找到: '{result['word']}' 位置: {result['position']} 距离: {result['distance']}")
    
    # 5. 多条件搜索
    print("\n5. 多条件搜索:")
    data = [
        {"name": "张三", "age": 25, "city": "北京", "score": 85},
        {"name": "李四", "age": 30, "city": "上海", "score": 92},
        {"name": "王五", "age": 28, "city": "北京", "score": 78},
        {"name": "赵六", "age": 35, "city": "广州", "score": 96},
        {"name": "钱七", "age": 27, "city": "上海", "score": 88}
    ]
    
    print("人员数据:")
    for person in data:
        print(f"  {person}")
    
    # 搜索条件
    print("\n搜索结果:")
    
    # 年龄大于25且在北京的人
    result1 = [i for i, p in enumerate(data) if p['age'] > 25 and p['city'] == '北京']
    print(f"年龄>25且在北京: 索引 {result1}")
    for i in result1:
        print(f"  {data[i]}")
    
    # 分数大于85的人
    result2 = [i for i, p in enumerate(data) if p['score'] > 85]
    print(f"\n分数>85: 索引 {result2}")
    for i in result2:
        print(f"  {data[i]}")
    
    print("\n=== 搜索功能演示完成 ===")

if __name__ == "__main__":
    main()
if  __name__ == "__main__":
    main()
requires = ['requests', 'bs4', 'lxml']
def main():
    print("=== 爬虫功能演示开始 ===")
    # 1. 搜索功能
    search()
    # 2. 搜索结果排序
    sort()
    # 3. 搜索结果过滤
    filter()
    # 4. 搜索结果提取
    extract()
    print("=== 爬虫功能演示完成 ===")

if __name__ == "__main__":
    main()