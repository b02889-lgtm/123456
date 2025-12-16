#!/usr/bin/env python3
"""
演示如何通过命令行调用MCP服务
"""

import subprocess
import json
import sys

def run_mcp_server_directly():
    """直接运行MCP服务器"""
    print("=== 直接运行MCP服务器 ===")
    
    # 尝试运行context7 MCP服务器
    try:
        print("1. 运行context7 MCP服务器:")
        cmd = ["npx", "-y", "@upstash/context7-mcp", "--help"]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=10)
        print(f"命令: {' '.join(cmd)}")
        print(f"输出: {result.stdout[:200]}...")
        print(f"返回码: {result.returncode}")
    except Exception as e:
        print(f"错误: {e}")

def run_mcp_via_stdin():
    """通过标准输入与MCP服务器交互"""
    print("\n=== 通过标准输入与MCP服务器交互 ===")
    
    # 创建一个简单的JSON-RPC请求
    request = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/list",
        "params": {}
    }
    
    print(f"示例JSON-RPC请求: {json.dumps(request, indent=2)}")
    print("\n注意: 实际调用需要启动MCP服务器进程并通过stdin/stdout通信")

def create_bash_script():
    """创建Bash脚本示例"""
    bash_script = '''#!/bin/bash
# MCP服务调用示例脚本

echo "=== MCP服务调用演示 ==="

# 1. 检查MCP服务器是否可用
echo "1. 检查context7 MCP服务器:"
npx -y @upstash/context7-mcp --version 2>&1 | head -5

# 2. 运行sequentialthinking服务器
echo -e "\n2. 运行sequentialthinking服务器:"
npx -y @modelcontextprotocol/server-sequential-thinking --help 2>&1 | head -10

# 3. 运行puppeteer服务器
echo -e "\n3. 运行puppeteer服务器:"
npx -y @modelcontextprotocol/server-puppeteer --help 2>&1 | head -10

echo -e "\n=== 演示完成 ==="
'''
    
    with open('mcp_demo.sh', 'w') as f:
        f.write(bash_script)
    
    print("已创建Bash脚本: mcp_demo.sh")
    print("运行命令: chmod +x mcp_demo.sh && ./mcp_demo.sh")

def main():
    print("MCP服务命令行调用演示")
    print("=" * 50)
    
    # 显示当前MCP配置
    try:
        with open('.kilocode/mcp.json', 'r') as f:
            mcp_config = json.load(f)
        print("当前MCP配置:")
        for server_name in mcp_config.get('mcpServers', {}):
            print(f"  - {server_name}")
    except Exception as e:
        print(f"读取MCP配置失败: {e}")
    
    # 运行演示
    run_mcp_server_directly()
    run_mcp_via_stdin()
    create_bash_script()
    
    print("\n=== 使用说明 ===")
    print("1. 直接运行MCP服务器: npx -y @upstash/context7-mcp")
    print("2. 使用MCP客户端工具与服务器通信")
    print("3. 查看MCP协议文档: https://spec.modelcontextprotocol.io")

if __name__ == "__main__":
    main()