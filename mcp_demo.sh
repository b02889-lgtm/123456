#!/bin/bash
# MCP服务调用示例脚本

echo "=== MCP服务调用演示 ==="

# 1. 检查MCP服务器是否可用
echo "1. 检查context7 MCP服务器:"
npx -y @upstash/context7-mcp --version 2>&1 | head -5

# 2. 运行sequentialthinking服务器
echo -e "
2. 运行sequentialthinking服务器:"
npx -y @modelcontextprotocol/server-sequential-thinking --help 2>&1 | head -10

# 3. 运行puppeteer服务器
echo -e "
3. 运行puppeteer服务器:"
npx -y @modelcontextprotocol/server-puppeteer --help 2>&1 | head -10

echo -e "
=== 演示完成 ==="
