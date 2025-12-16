@echo off
chcp 65001 > nul
echo ================================================
echo MCP服务命令行调用演示 (Windows批处理)
echo ================================================

echo.
echo 1. 显示MCP配置
type .kilocode\mcp.json

echo.
echo 2. 测试context7服务器
echo 运行: npx -y @upstash/context7-mcp --help
npx -y @upstash/context7-mcp --help

echo.
echo 3. 测试sequentialthinking服务器
echo 运行: npx -y @modelcontextprotocol/server-sequential-thinking --help
npx -y @modelcontextprotocol/server-sequential-thinking --help

echo.
echo 4. 测试puppeteer服务器
echo 运行: npx -y @modelcontextprotocol/server-puppeteer --help
npx -y @modelcontextprotocol/server-puppeteer --help

echo.
echo ================================================
echo 使用示例:
echo 1. 启动context7服务器: npx -y @upstash/context7-mcp
echo 2. 启动HTTP模式: npx -y @upstash/context7-mcp --transport http --port 3000
echo 3. 启动sequentialthinking: npx -y @modelcontextprotocol/server-sequential-thinking
echo 4. 启动puppeteer: npx -y @modelcontextprotocol/server-puppeteer
echo ================================================

pause