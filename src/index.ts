#!/usr/bin/env node

import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import {
  CallToolRequestSchema,
  ListToolsRequestSchema,
  TextContent,
} from "@modelcontextprotocol/sdk/types.js";
import { Octokit } from "@octokit/rest";

// Initialize GitHub API client
const octokit = new Octokit({
  auth: process.env.GITHUB_TOKEN,
});

// Create the MCP server
const server = new Server({
  name: "github-mcp-server",
  version: "1.0.0",
}, {
  capabilities: {
    tools: {},
  },
});

// Define GitHub tools
const tools = [
  {
    name: "search_issues",
    description: "Search for GitHub issues using a query",
    inputSchema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "The search query for GitHub issues",
        },
        owner: {
          type: "string",
          description: "Repository owner",
        },
        repo: {
          type: "string",
          description: "Repository name",
        },
      },
      required: ["query", "owner", "repo"],
    },
  },
  {
    name: "get_repo_info",
    description: "Get information about a GitHub repository",
    inputSchema: {
      type: "object",
      properties: {
        owner: {
          type: "string",
          description: "Repository owner",
        },
        repo: {
          type: "string",
          description: "Repository name",
        },
      },
      required: ["owner", "repo"],
    },
  },
  {
    name: "list_issues",
    description: "List issues in a GitHub repository",
    inputSchema: {
      type: "object",
      properties: {
        owner: {
          type: "string",
          description: "Repository owner",
        },
        repo: {
          type: "string",
          description: "Repository name",
        },
        state: {
          type: "string",
          description: "Filter by state (open, closed, all)",
          enum: ["open", "closed", "all"],
        },
      },
      required: ["owner", "repo"],
    },
  },
];

// Handle list tools request
server.setRequestHandler(ListToolsRequestSchema, async () => {
  return { tools };
});

// Handle call tool request
server.setRequestHandler(CallToolRequestSchema, async (request) => {
  const { params } = request;
  const { name, arguments: args } = params;

  try {
    if (name === "search_issues") {
      const { query, owner, repo } = args as {
        query: string;
        owner: string;
        repo: string;
      };

      if (!process.env.GITHUB_TOKEN) {
        return {
          content: [
            {
              type: "text" as const,
              text: "Error: GITHUB_TOKEN environment variable not set. Please set it to use GitHub API features.",
            },
          ],
          isError: true,
        };
      }

      const response = await octokit.search.issuesAndPullRequests({
        q: `${query} repo:${owner}/${repo}`,
        per_page: 10,
      });

      const issues = response.data.items.map((item: any) => ({
        number: item.number,
        title: item.title,
        state: item.state,
        url: item.html_url,
      }));

      return {
        content: [
          {
            type: "text" as const,
            text: `Found ${issues.length} issues:\n\n${issues
              .map((i: any) => `#${i.number}: ${i.title} (${i.state})\n${i.url}`)
              .join("\n\n")}`,
          },
        ],
      };
    }

    if (name === "get_repo_info") {
      const { owner, repo } = args as { owner: string; repo: string };

      if (!process.env.GITHUB_TOKEN) {
        return {
          content: [
            {
              type: "text" as const,
              text: "Error: GITHUB_TOKEN environment variable not set. Please set it to use GitHub API features.",
            },
          ],
          isError: true,
        };
      }

      const response = await octokit.repos.get({
        owner,
        repo,
      });

      const repoInfo = {
        name: response.data.name,
        description: response.data.description,
        url: response.data.html_url,
        stars: response.data.stargazers_count,
        forks: response.data.forks_count,
        open_issues: response.data.open_issues_count,
        language: response.data.language,
      };

      return {
        content: [
          {
            type: "text" as const,
            text: `Repository: ${repoInfo.name}\n\nDescription: ${repoInfo.description || "N/A"}\n\nStats:\n- Stars: ${repoInfo.stars}\n- Forks: ${repoInfo.forks}\n- Open Issues: ${repoInfo.open_issues}\n- Language: ${repoInfo.language || "N/A"}\n\nURL: ${repoInfo.url}`,
          },
        ],
      };
    }

    if (name === "list_issues") {
      const { owner, repo, state = "open" } = args as {
        owner: string;
        repo: string;
        state?: string;
      };

      if (!process.env.GITHUB_TOKEN) {
        return {
          content: [
            {
              type: "text" as const,
              text: "Error: GITHUB_TOKEN environment variable not set. Please set it to use GitHub API features.",
            },
          ],
          isError: true,
        };
      }

      const response = await octokit.issues.listForRepo({
        owner,
        repo,
        state: state as "open" | "closed" | "all",
        per_page: 10,
      });

      const issues = response.data.map((issue: any) => ({
        number: issue.number,
        title: issue.title,
        state: issue.state,
        url: issue.html_url,
      }));

      return {
        content: [
          {
            type: "text" as const,
            text: `Found ${issues.length} ${state} issues:\n\n${issues
              .map((i: any) => `#${i.number}: ${i.title} (${i.state})\n${i.url}`)
              .join("\n\n")}`,
          },
        ],
      };
    }

    return {
      content: [
        {
          type: "text" as const,
          text: `Unknown tool: ${name}`,
        },
      ],
      isError: true,
    };
  } catch (error) {
    const errorMessage = error instanceof Error ? error.message : String(error);
    return {
      content: [
        {
          type: "text" as const,
          text: `Error executing tool ${name}: ${errorMessage}`,
        },
      ],
      isError: true,
    };
  }
});

// Start the server
async function main() {
  const transport = new StdioServerTransport();
  await server.connect(transport);
  console.error("GitHub MCP Server started");
}

main().catch(console.error);
