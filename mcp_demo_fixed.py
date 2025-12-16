#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MCP服务命令行调用演示 - 修复编码问题
"""

import subprocess
import json
import sys

def run_command_with_encoding(cmd):
    """运行命令并处理编码问题"""
    try:
        # 在Windows上使用正确的编码
        result = subprocess.run(
            cmd, 
            capture_output=True, 
            text=True, 
            encoding='utf-8',
            errors='replace',
            timeout=10
        )
        return result
    except Exception as e:
        print(f"错误: {e}")
        return None

def demo_mcp_servers():
    """演示MCP服务器调用"""
    print("=== MCP服务命令行调用演示 ===")
    print("=" * 50)
    
    # 显示MCP配置
    try:
        with open('.kilocode/mcp.json', 'r', encoding='utf-8') as f:
            mcp_config = json.load(f)
        print("当前MCP配置:")
        for server_name, config in mcp_config.get('mcpServers', {}).items():
            command = config.get('command', '')
            args = ' '.join(config.get('args', []))
            print(f"  - {server_name}: {command} {args}")
    except Exception as e:
        print(f"读取MCP配置失败: {e}")
    
    print("\n=== 测试MCP服务器 ===")
    
    # 测试context7
    print("\n1. 测试context7服务器:")
    cmd = ["npx", "-y", "@upstash/context7-mcp", "--help"]
    result = run_command_with_encoding(cmd)
    if result:
        print(f"命令: {' '.join(cmd)}")
        if result.stdout:
            # 只显示前几行避免过多输出
            lines = result.stdout.split('\n')[:5]
            for line in lines:
                print(f"  {line}")
        print(f"返回码: {result.returncode}")
    
    # 测试sequentialthinking
    print("\n2. 测试sequentialthinking服务器:")
    cmd = ["npx", "-y", "@modelcontextprotocol/server-sequential-thinking", "--help"]
    result = run_command_with_encoding(cmd)
    if result:
        print(f"命令: {' '.join(cmd)}")
        if result.stdout:
            print(f"输出: {result.stdout.strip()}")
        print(f"返回码: {result.returncode}")
    
    # 测试puppeteer
    print("\n3. 测试puppeteer服务器:")
    cmd = ["npx", "-y", "@modelcontextprotocol/server-puppeteer", "--help"]
    result = run_command_with_encoding(cmd)
    if result:
        print(f"命令: {' '.join(cmd)}")
        if result.stdout:
            print(f"输出: {result.stdout.strip() or '(无输出)'}")
        print(f"返回码: {result.returncode}")

def show_usage_examples():
    """显示使用示例"""
    print("\n=== 使用示例 ===")
    
    examples = [
        {
            "name": "启动context7服务器 (stdio模式)",
            "command": "npx -y @upstash/context7-mcp"
        },
        {
            "name": "启动context7服务器 (HTTP模式)",
            "command": "npx -y @upstash/context7-mcp --transport http --port 3000"
        },
        {
            "name": "查看context7帮助",
            "command": "npx -y @upstash/context7-mcp --help"
        },
        {
            "name": "启动sequentialthinking服务器",
            "command": "npx -y @modelcontextprotocol/server-sequential-thinking"
        },
        {
            "name": "启动puppeteer服务器",
            "command": "npx -y @modelcontextprotocol/server-puppeteer"
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"{i}. {example['name']}:")
        print(f"   {example['command']}")
    
    print("\n=== JSON-RPC通信示例 ===")
    request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {}
    }
    print("请求:")
    print(json.dumps(request, indent=2, ensure_ascii=False))
    
    response = {
        "jsonrpc": "2.0",
        "id": 1,
        "result": {
            "tools": [
                {
                    "name": "resolve-library-id",
                    "description": "解析包/产品名称为Context7兼容的库ID"
                },
                {
                    "name": "get-library-docs", 
                    "description": "获取库的最新文档"
                }
            ]
        }
    }
    print("\n响应:")
    print(json.dumps(response, indent=2, ensure_ascii=False))

def main():
    """主函数"""
    # 设置控制台编码
    if sys.platform == "win32":
        import os
        os.system('chcp 65001 > nul')  # 设置为UTF-8
    
    demo_mcp_servers()
    show_usage_examples()
    
    print("\n=== 完成 ===")
    print("MCP服务命令行调用演示完成。")
    print("你可以直接运行上述命令来调用MCP服务。")

if __name__ == "__main__":
    main()