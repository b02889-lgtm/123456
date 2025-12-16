#!/usr/bin/env node
const { Server } = require('@modelcontextprotocol/sdk/server/index.js');
const { StdioServerTransport } = require('@modelcontextprotocol/sdk/server/stdio.js');
const {
  CallToolRequestSchema,
  ErrorCode,
  ListToolsRequestSchema,
  McpError,
} = require('@modelcontextprotocol/sdk/types.js');

// Import the chromadb client (assuming it's installed)
// For now, let's create a simple mock since we're just demonstrating
class ChromaClientMock {
  constructor() {
    this.collections = {};
  }

  async createCollection({ name }) {
    console.error(`Creating collection: ${name}`);
    this.collections[name] = {
      name,
      documents: [],
      metadatas: [],
      ids: [],
    };
    return {
      name,
      count: async () => 0,
    };
  }

  async listCollections() {
    return Object.keys(this.collections).map(name => ({ name }));
  }

  async getCollection({ name }) {
    if (!this.collections[name]) {
      throw new Error(`Collection not found: ${name}`);
    }

    return {
      name,
      count: async () => this.collections[name].documents.length,
      add: async ({ documents, metadatas, ids }) => {
        const collection = this.collections[name];
        for (let i = 0; i < documents.length; i++) {
          collection.documents.push(documents[i]);
          collection.metadatas.push(metadatas ? metadatas[i] : {});
          collection.ids.push(ids[i]);
        }
        return { success: true };
      },
      query: async ({ queryTexts, nResults, where, whereDocument }) => {
        const collection = this.collections[name];
        // Simple implementation: just return all documents
        return {
          ids: collection.ids.slice(0, nResults || 10),
          documents: collection.documents.slice(0, nResults || 10),
          metadatas: collection.metadatas.slice(0, nResults || 10),
          distances: Array(Math.min(collection.documents.length, nResults || 10)).fill(0.5),
        };
      },
    };
  }

  async deleteCollection({ name }) {
    delete this.collections[name];
    return { success: true };
  }
}

class ChromaMcpServer {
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

    // Initialize the Chroma client mock
    this.chromaClient = new ChromaClientMock();

    this.setupToolHandlers();
    
    // Error handling
    this.server.onerror = (error) => console.error('[MCP Error]', error);
    process.on('SIGINT', async () => {
      await this.server.close();
      process.exit(0);
    });
  }

  setupToolHandlers() {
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
            const { name } = request.params.arguments;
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
            const { collection_name, documents, metadatas, ids } = request.params.arguments;
            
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
            const { collection_name, query_texts, n_results, where, where_document } = request.params.arguments;
            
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
            const { name } = request.params.arguments;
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
            const { name } = request.params.arguments;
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
              text: `Error: ${error.message || String(error)}`,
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
