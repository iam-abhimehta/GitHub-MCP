# Development Guide - GitHub MCP Server

## Project Overview

The GitHub MCP Server is a Model Context Protocol server that provides LLM applications with tools to interact with GitHub repositories, issues, and other resources through a standardized interface.

## Architecture

### Server Structure
```
MCP Server (index.ts)
    ├── ListToolsRequestHandler
    │   └── Returns available tools
    ├── CallToolRequestHandler
    │   ├── search_issues → Octokit.search.issuesAndPullRequests
    │   ├── get_repo_info → Octokit.repos.get
    │   └── list_issues → Octokit.issues.listForRepo
    └── StdioServerTransport
        └── Communicates with MCP clients
```

### Key Components

1. **Server Initialization**
   - Declares `tools` capability
   - Sets up request handlers for tool listing and execution

2. **Tool Handlers**
   - Parse request parameters
   - Call appropriate Octokit methods
   - Return formatted responses

3. **Error Handling**
   - Token validation
   - API error catching
   - User-friendly error messages

## Adding New Tools

### Step 1: Define the Tool Schema

```typescript
const tools = [
  {
    name: "create_issue",
    description: "Create a new GitHub issue",
    inputSchema: {
      type: "object",
      properties: {
        owner: { type: "string", description: "Repository owner" },
        repo: { type: "string", description: "Repository name" },
        title: { type: "string", description: "Issue title" },
        body: { type: "string", description: "Issue body" },
      },
      required: ["owner", "repo", "title"],
    },
  },
];
```

### Step 2: Implement the Handler

```typescript
if (name === "create_issue") {
  const { owner, repo, title, body } = args;
  
  const response = await octokit.issues.create({
    owner,
    repo,
    title,
    body: body || "",
  });
  
  return {
    content: [
      {
        type: "text" as const,
        text: `Created issue #${response.data.number}: ${response.data.title}`,
      },
    ],
  };
}
```

### Step 3: Test the Tool

```bash
npm run test
```

## Environment Variables

### Required
- `GITHUB_TOKEN` - GitHub Personal Access Token with appropriate scopes

### Optional (for MCP clients)
- Can be passed in `.vscode/mcp.json` configuration

## Testing

### Unit Testing the Tools

The `test-tools.ts` script demonstrates:
1. Repository info retrieval
2. Listing issues
3. Searching for issues
4. Error handling

Run tests:
```bash
npm test
```

### Manual Testing

1. Start the server:
   ```bash
   $env:GITHUB_TOKEN = "your_token"
   npm start
   ```

2. Use MCP Inspector or client:
   - Call `list_issues` with owner="torvalds" repo="linux"
   - Verify returned issues

## Debugging

### VS Code Debugging
1. Set breakpoints in `src/index.ts`
2. Run with watch mode:
   ```bash
   npm run watch
   ```
3. Start server in another terminal:
   ```bash
   npm start
   ```

### Logging
- Server logs appear on stderr (line 305 in index.ts)
- API errors are caught and returned to client

## Best Practices

### Error Handling
- Always check for `GITHUB_TOKEN` before API calls
- Catch and format API errors
- Return `isError: true` for failed operations

### Performance
- Implement pagination for large result sets
- Cache frequently accessed data if needed
- Limit results to reasonable sizes (e.g., 10 items)

### Security
- Never log sensitive information
- Validate all input parameters
- Use token with minimal required scopes

## Common Tasks

### Add a New Tool

1. Add to `tools` array
2. Add handler in `CallToolRequestSchema`
3. Add test case in `test-tools.ts`
4. Run `npm test`
5. Commit and push

### Update Dependencies

```bash
npm update
npm run build
npm test
```

### Publish to npm (if needed)

```bash
npm version patch
npm publish
```

## Troubleshooting

### "GITHUB_TOKEN not set"
- Ensure token is exported: `$env:GITHUB_TOKEN = "token"`
- Verify token has required scopes in GitHub settings

### "Server does not support tools"
- Check that server declares `capabilities: { tools: {} }`
- Verify `ListToolsRequestSchema` handler is registered

### API Rate Limiting
- GitHub API has rate limits (60 unauthenticated, 5000 authenticated per hour)
- Implement caching or request throttling for high-volume usage

## Future Enhancements

- [ ] Add authentication with SSH keys
- [ ] Implement caching layer
- [ ] Add PR management tools
- [ ] Add workflow automation support
- [ ] Add webhook support
- [ ] Add batch operations
- [ ] Add GraphQL support

## References

- [MCP Specification](https://modelcontextprotocol.io/specification/latest)
- [GitHub REST API v3](https://docs.github.com/en/rest)
- [Octokit.js Documentation](https://octokit.github.io/rest.js/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
