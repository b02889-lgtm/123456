#!/usr/bin/env node
/**
 * MCP客户端演示 - 通过stdio与MCP服务器通信
 */

const { spawn } = require('child_process');
const readline = require('readline');

// 启动context7 MCP服务器
function startContext7Server() {
  console.log('=== 启动context7 MCP服务器 ===');
  
  const server = spawn('npx', ['-y', '@upstash/context7-mcp'], {
    stdio: ['pipe', 'pipe', 'pipe']
  });
  
  // 监听服务器输出
  const rl = readline.createInterface({
    input: server.stdout,
    terminal: false
  });
  
  rl.on('line', (line) => {
    console.log(`服务器输出: ${line}`);
  });
  
  server.stderr.on('data', (data) => {
    console.error(`服务器错误: ${data}`);
  });
  
  server.on('close', (code) => {
    console.log(`服务器退出，代码: ${code}`);
  });
  
  return server;
}

// 发送JSON-RPC请求
function sendJsonRpcRequest(server, method, params = {}) {
  const request = {
    jsonrpc: '2.0',
    id: Date.now(),
    method,
    params
  };
  
  const requestStr = JSON.stringify(request) + '\n';
  console.log(`发送请求: ${requestStr.trim()}`);
  server.stdin.write(requestStr);
}

// 演示MCP客户端
function demoMcpClient() {
  console.log('=== MCP客户端演示 ===');
  
  // 在实际应用中，你需要：
  // 1. 启动MCP服务器进程
  // 2. 通过stdin发送JSON-RPC请求
  // 3. 通过stdout接收JSON-RPC响应
  // 4. 处理响应并关闭连接
  
  console.log('\n示例JSON-RPC请求:');
  console.log(JSON.stringify({
    jsonrpc: '2.0',
    id: 1,
    method: 'tools/list',
    params: {}
  }, null, 2));
  
  console.log('\n示例JSON-RPC响应:');
  console.log(JSON.stringify({
    jsonrpc: '2.0',
    id: 1,
    result: {
      tools: [
        {
          name: 'resolve-library-id',
          description: 'Resolves a package/product name to a Context7-compatible library ID'
        },
        {
          name: 'get-library-docs',
          description: 'Fetches up-to-date documentation for a library'
        }
      ]
    }
  }, null, 2));
}

// 主函数
function main() {
  console.log('MCP命令行调用演示');
  console.log('='.repeat(50));
  
  // 显示可用的MCP服务器
  console.log('可用的MCP服务器:');
  console.log('1. context7 - 文档和代码示例服务');
  console.log('2. sequentialthinking - 逐步思考服务');
  console.log('3. puppeteer - 浏览器自动化服务');
  
  console.log('\n=== 命令行调用示例 ===');
  console.log('1. 直接运行服务器:');
  console.log('   npx -y @upstash/context7-mcp');
  console.log('   npx -y @modelcontextprotocol/server-sequential-thinking');
  console.log('   npx -y @modelcontextprotocol/server-puppeteer');
  
  console.log('\n2. 使用HTTP传输:');
  console.log('   npx -y @upstash/context7-mcp --transport http --port 3000');
  
  console.log('\n3. 查看帮助:');
  console.log('   npx -y @upstash/context7-mcp --help');
  
  // 演示客户端
  demoMcpClient();
  
  console.log('\n=== 注意事项 ===');
  console.log('• MCP服务器使用stdio或HTTP传输');
  console.log('• 通信协议为JSON-RPC 2.0');
  console.log('• 需要正确处理请求/响应生命周期');
  console.log('• 实际集成时建议使用MCP客户端库');
}

if (require.main === module) {
  main();
}

module.exports = { startContext7Server, sendJsonRpcRequest };