const { Server } = require('@modelcontextprotocol/sdk/server');
const { StdioServerTransport } = require('@modelcontextprotocol/sdk/server/stdio');
const {
  CallToolRequestSchema,
  ListToolsRequestSchema,
} = require('@modelcontextprotocol/sdk/types');
const fs = require('fs');
const path = require('path');

async function main() {
  const server = new Server(
    {
      name: 'chroma-file-server',
      version: '0.1.0',
    },
    {
      capabilities: {
        tools: {},
      },
    }
  );

  server.setRequestHandler(ListToolsRequestSchema, async () => ({
    tools: [
      {
        name: 'list_files',
        description: '列出指定目录中的文件',
        inputSchema: {
          type: 'object',
          properties: {
            directory: {
              type: 'string',
              description: '要列出文件的目录路径',
            },
            recursive: {
              type: 'boolean',
              description: '是否递归列出子目录中的文件',
              default: false,
            },
          },
          required: ['directory'],
        },
      },
      {
        name: 'read_file',
        description: '读取文件内容',
        inputSchema: {
          type: 'object',
          properties: {
            file_path: {
              type: 'string',
              description: '要读取的文件路径',
            },
          },
          required: ['file_path'],
        },
      },
      {
        name: 'hello_world',
        description: '向世界问好',
        inputSchema: {
          type: 'object',
          properties: {
            name: {
              type: 'string',
              description: '你的名字',
            },
          },
        },
      },
    ],
  }));

  server.setRequestHandler(CallToolRequestSchema, async (request) => {
    try {
      switch (request.params.name) {
        case 'list_files': {
          const { directory, recursive = false } = request.params.arguments;
          
          const getFiles = (dir, rec = false, baseDir = dir) => {
            try {
              const files = fs.readdirSync(dir);
              let result = [];
              
              files.forEach(file => {
                const filePath = path.join(dir, file);
                const stat = fs.statSync(filePath);
                const relativePath = path.relative(baseDir, filePath);
                
                if (stat.isDirectory()) {
                  result.push(`${relativePath}/`);
                  if (rec) {
                    result = result.concat(getFiles(filePath, rec, baseDir));
                  }
                } else {
                  result.push(relativePath);
                }
              });
              
              return result;
            } catch (error) {
              return [`Error reading directory: ${error.message}`];
            }
          };
          
          const fileList = getFiles(directory, recursive);
          
          return {
            content: [
              {
                type: 'text',
                text: JSON.stringify({ files: fileList }, null, 2),
              },
            ],
          };
        }
        
        case 'read_file': {
          const { file_path } = request.params.arguments;
          
          try {
            const content = fs.readFileSync(file_path, 'utf8');
            
            return {
              content: [
                {
                  type: 'text',
                  text: content,
                },
              ],
            };
          } catch (error) {
            return {
              content: [
                {
                  type: 'text',
                  text: `Error reading file: ${error.message}`,
                },
              ],
              isError: true,
            };
          }
        }
        
        case 'hello_world': {
          const name = request.params.arguments?.name || 'World';
          
          return {
            content: [
              {
                type: 'text',
                text: `你好，${name}！`,
              },
            ],
          };
        }
        
        default:
          return {
            content: [
              {
                type: 'text',
                text: '未知工具',
              },
            ],
            isError: true,
          };
      }
    } catch (error) {
      return {
        content: [
          {
            type: 'text',
            text: `Error: ${error.message}`,
          },
        ],
        isError: true,
      };
    }
  });

  const transport = new StdioServerTransport();
  await server.connect(transport);

  console.error('Chroma File MCP server running on stdio');
}

main().catch(console.error);
