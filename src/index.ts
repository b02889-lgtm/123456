#!/usr/bin/env node
import { Server } from '@modelcontextprotocol/sdk/server/index.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import {
  CallToolRequestSchema,
  ErrorCode,
  ListToolsRequestSchema,
  McpError,
} from '@modelcontextprotocol/sdk/types.js';

// Import the chromadb client
import { ChromaClient } from 'chromadb';

class ChromaMcpServer {
  private server: Server;
  private chromaClient: ChromaClient;

  constructor() {
    this.server = new Server(
      {
        name: 'chroma-mcp-server',
        version: '1.0.0',
      },
      {
        capabilities: {
          tools: {},
        },
      }
    );

    // Initialize the Chroma client
    // By default, this connects to an in-memory instance
    // For a deployed version, you might want to connect to a specific URL
    this.chromaClient = new ChromaClient();

    this.setupToolHandlers();
    
    // Error handling
    this.server.onerror = (error) => console.error('[MCP Error]', error);
    process.on('SIGINT', async () => {
      await this.server.close();
      process.exit(0);
    });
  }

  private setupToolHandlers() {
    this.server.setRequestHandler(ListToolsRequestSchema, async () => ({
      tools: [
        {
          name: 'create_collection',
          description: 'Create a new collection in Chroma',
          inputSchema: {
            type: 'object',
            properties: {
              name: {
                type: 'string',
                description: 'Name of the collection',
              },
            },
            required: ['name'],
          },
        },
        {
          name: 'list_collections',
          description: 'List all collections in Chroma',
          inputSchema: {
            type: 'object',
            properties: {},
          },
        },
        {
          name: 'add_documents',
          description: 'Add documents to a collection',
          inputSchema: {
            type: 'object',
            properties: {
              collection_name: {
                type: 'string',
                description: 'Name of the collection',
              },
              documents: {
                type: 'array',
                description: 'Array of documents to add',
                items: {
                  type: 'string',
                },
              },
              metadatas: {
                type: 'array',
                description: 'Array of metadata objects for each document',
                items: {
                  type: 'object',
                },
              },
              ids: {
                type: 'array',
                description: 'Array of unique IDs for each document',
                items: {
                  type: 'string',
                },
              },
            },
            required: ['collection_name', 'documents', 'ids'],
          },
        },
        {
          name: 'query_collection',
          description: 'Query a collection for similar documents',
          inputSchema: {
            type: 'object',
            properties: {
              collection_name: {
                type: 'string',
                description: 'Name of the collection',
              },
              query_texts: {
                type: 'array',
                description: 'Array of query texts',
                items: {
                  type: 'string',
                },
              },
              n_results: {
                type: 'number',
                description: 'Number of results to return',
                default: 10,
              },
              where: {
                type: 'object',
                description: 'Optional filter on metadata',
              },
              where_document: {
                type: 'object',
                description: 'Optional filter on document content',
              },
            },
            required: ['collection_name', 'query_texts'],
          },
        },
        {
          name: 'get_collection',
          description: 'Get a collection by name',
          inputSchema: {
            type: 'object',
            properties: {
              name: {
                type: 'string',
                description: 'Name of the collection',
              },
            },
            required: ['name'],
          },
        },
        {
          name: 'delete_collection',
          description: 'Delete a collection by name',
          inputSchema: {
            type: 'object',
            properties: {
              name: {
                type: 'string',
                description: 'Name of the collection',
              },
            },
            required: ['name'],
          },
        },
      ],
    }));

    this.server.setRequestHandler(CallToolRequestSchema, async (request) => {
      try {
        switch (request.params.name) {
          case 'create_collection': {
            const { name } = request.params.arguments as { name: string };
            const collection = await this.chromaClient.createCollection({ name });
            return {
              content: [
                {
                  type: 'text',
                  text: JSON.stringify({
                    message: `Collection '${name}' created successfully`,
                    collection: {
                      name: collection.name,
                      count: await collection.count(),
                    }
                  }, null, 2),
                },
              ],
            };
          }
          case 'list_collections': {
            const collections = await this.chromaClient.listCollections();
            return {
              content: [
                {
                  type: 'text',
                  text: JSON.stringify({
                    collections: collections,
                  }, null, 2),
                },
              ],
            };
          }
          case 'add_documents': {
            const { collection_name, documents, metadatas, ids } = request.params.arguments as {
              collection_name: string;
              documents: string[];
              metadatas?: Record<string, any>[];
              ids: string[];
            };
            
            const collection = await this.chromaClient.getCollection({ name: collection_name });
            const result = await collection.add({
              documents,
              metadatas,
              ids,
            });
            
            return {
              content: [
                {
                  type: 'text',
                  text: JSON.stringify({
                    message: `Added ${documents.length} documents to collection '${collection_name}'`,
                    result,
                  }, null, 2),
                },
              ],
            };
          }
          case 'query_collection': {
            const { collection_name, query_texts, n_results, where, where_document } = request.params.arguments as {
              collection_name: string;
              query_texts: string[];
              n_results?: number;
              where?: Record<string, any>;
              where_document?: Record<string, any>;
            };
            
            const collection = await this.chromaClient.getCollection({ name: collection_name });
            const queryResult = await collection.query({
              queryTexts: query_texts,
              nResults: n_results || 10,
              where,
              whereDocument: where_document,
            });
            
            return {
              content: [
                {
                  type: 'text',
                  text: JSON.stringify(queryResult, null, 2),
                },
              ],
            };
          }
          case 'get_collection': {
            const { name } = request.params.arguments as { name: string };
            const collection = await this.chromaClient.getCollection({ name });
            const count = await collection.count();
            
            return {
              content: [
                {
                  type: 'text',
                  text: JSON.stringify({
                    name: collection.name,
                    count,
                  }, null, 2),
                },
              ],
            };
          }
          case 'delete_collection': {
            const { name } = request.params.arguments as { name: string };
            await this.chromaClient.deleteCollection({ name });
            
            return {
              content: [
                {
                  type: 'text',
                  text: JSON.stringify({
                    message: `Collection '${name}' deleted successfully`,
                  }, null, 2),
                },
              ],
            };
          }
          default:
            throw new McpError(
              ErrorCode.MethodNotFound,
              `Unknown tool: ${request.params.name}`
            );
        }
      } catch (error) {
        console.error('Error executing tool:', error);
        return {
          content: [
            {
              type: 'text',
              text: `Error: ${error instanceof Error ? error.message : String(error)}`,
            },
          ],
          isError: true,
        };
      }
    });
  }

  async run() {
    const transport = new StdioServerTransport();
    await this.server.connect(transport);
    console.error('Chroma MCP server running on stdio');
  }
}

const server = new ChromaMcpServer();
server.run().catch(console.error);
