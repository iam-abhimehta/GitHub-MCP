#!/usr/bin/env node

/**
 * Example: Using GitHub MCP Server with Claude/ChatGPT
 * 
 * This demonstrates how to use the GitHub MCP server tools
 * with language models like Claude or ChatGPT.
 */

// Example tool invocations that would come from an MCP client:

const examples = {
  // Example 1: Search for issues
  search_issues: {
    tool: "search_issues",
    arguments: {
      owner: "nodejs",
      repo: "node",
      query: "memory leak"
    },
    description: "Search for 'memory leak' issues in Node.js repository"
  },

  // Example 2: Get repository info
  get_repo_info: {
    tool: "get_repo_info",
    arguments: {
      owner: "microsoft",
      repo: "vscode"
    },
    description: "Get statistics about the VS Code repository"
  },

  // Example 3: List open issues
  list_issues_open: {
    tool: "list_issues",
    arguments: {
      owner: "torvalds",
      repo: "linux",
      state: "open"
    },
    description: "List open issues in the Linux kernel repository"
  },

  // Example 4: List closed issues
  list_issues_closed: {
    tool: "list_issues",
    arguments: {
      owner: "python",
      repo: "cpython",
      state: "closed"
    },
    description: "List closed issues in the Python repository"
  },

  // Example 5: List all issues
  list_issues_all: {
    tool: "list_issues",
    arguments: {
      owner: "modelcontextprotocol",
      repo: "typescript-sdk",
      state: "all"
    },
    description: "List all issues in the MCP TypeScript SDK"
  }
};

// Display examples
console.log("GitHub MCP Server - Tool Usage Examples\n");
console.log("========================================\n");

Object.entries(examples).forEach(([key, example]) => {
  console.log(`Example: ${key}`);
  console.log(`Description: ${example.description}`);
  console.log(`Tool: ${example.tool}`);
  console.log(`Arguments:`);
  Object.entries(example.arguments).forEach(([arg, value]) => {
    console.log(`  - ${arg}: ${value}`);
  });
  console.log("");
});

console.log("How to Use:");
console.log("-----------");
console.log("1. Start the GitHub MCP server: npm start");
console.log("2. Connect with an MCP client");
console.log("3. Call tools with the same structure as the examples above");
console.log("4. Server returns GitHub data to your LLM application");
console.log("");
console.log("For more information, see README.md or INDEX.md");
