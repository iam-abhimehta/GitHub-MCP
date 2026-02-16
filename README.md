# 🚀 GitHub MCP Server - Complete Setup

**Status:** ✅ **PRODUCTION READY**

A fully functional Model Context Protocol (MCP) server that provides LLM applications with seamless GitHub integration through the MCP protocol.

## Quick Links

- 📖 [QUICKSTART.md](QUICKSTART.md) - Get started in 5 minutes
- 🔧 [DEVELOPMENT.md](DEVELOPMENT.md) - Development guide
- ✅ [SETUP_STATUS.md](SETUP_STATUS.md) - Complete setup details

## What's Included

### ✨ Features

- **3 GitHub Tools** - Ready to use immediately
  - `search_issues` - Search GitHub issues in any repository
  - `get_repo_info` - Get repository metadata and statistics
  - `list_issues` - List issues with filtering options

- **Full GitHub API Access** - Via Octokit
  - Real-time data from GitHub
  - Error handling and validation
  - Support for pagination

- **Production Ready** - Complete setup with:
  - TypeScript support
  - Source maps for debugging
  - Type definitions
  - Comprehensive error handling

## Installation & Setup

### Prerequisites
- Node.js 18+ (✅ v25.6.1 installed)
- GitHub account with token access

### Quick Start (5 minutes)

1. **Get GitHub Token:**
   ```
   https://github.com/settings/tokens
   → Generate new token
   → Scopes: repo, read:issues
   → Copy token
   ```

2. **Start the Server:**
   ```powershell
   $env:GITHUB_TOKEN = "ghp_..."
   npm start
   ```

3. **Connect with MCP Client:**
   - Use VS Code with MCP extension
   - Configure `.vscode/mcp.json`
   - Start using GitHub tools immediately

## Usage Examples

### Search for Issues
```json
{
  "tool": "search_issues",
  "arguments": {
    "owner": "nodejs",
    "repo": "node",
    "query": "memory leak"
  }
}
```

### Get Repository Info
```json
{
  "tool": "get_repo_info",
  "arguments": {
    "owner": "torvalds",
    "repo": "linux"
  }
}
```

### List Open Issues
```json
{
  "tool": "list_issues",
  "arguments": {
    "owner": "microsoft",
    "repo": "vscode",
    "state": "open"
  }
}
```

## Project Structure

```
GitHub-MCP/
├── src/
│   ├── index.ts              (MCP server implementation)
│   └── test-tools.ts         (Tool testing script)
├── dist/                     (Compiled output)
├── .vscode/
│   ├── mcp.json             (Server configuration)
│   └── tasks.json           (Build/run tasks)
├── .github/
│   └── copilot-instructions.md
├── package.json             (Dependencies)
├── tsconfig.json            (TypeScript config)
├── README.md                (This file)
├── QUICKSTART.md            (Quick start guide)
├── SETUP_STATUS.md          (Setup checklist)
└── DEVELOPMENT.md           (Development guide)
```

## Available Commands

```bash
# Build the project
npm run build

# Start the MCP server
npm start

# Watch for changes and rebuild
npm run watch

# Run in development mode (build + start)
npm run dev

# Test the tools with real GitHub data
npm test
```

## Configuration

### Environment Variables

- **GITHUB_TOKEN** (required) - GitHub Personal Access Token
  ```powershell
  $env:GITHUB_TOKEN = "ghp_xxxxxxxxxxxxxxxxxxxx"
  ```

### MCP Configuration

Edit `.vscode/mcp.json`:
```json
{
  "servers": {
    "github-mcp": {
      "type": "stdio",
      "command": "node",
      "args": ["dist/index.js"],
      "env": {
        "GITHUB_TOKEN": "your_token"
      }
    }
  }
}
```

## Available Tools

### search_issues
Search for issues in a GitHub repository.

**Parameters:**
- `query` (string): The search query
- `owner` (string): Repository owner
- `repo` (string): Repository name

**Example:** Search for "bug" issues in facebook/react

### get_repo_info
Get information about a GitHub repository.

**Parameters:**
- `owner` (string): Repository owner
- `repo` (string): Repository name

**Example:** Get info about microsoft/vscode

### list_issues
List issues in a GitHub repository.

**Parameters:**
- `owner` (string): Repository owner
- `repo` (string): Repository name
- `state` (string, optional): Filter by state (open, closed, all) - defaults to "open"

**Example:** List open issues in torvalds/linux

## Testing

### Run Tool Tests

```powershell
$env:GITHUB_TOKEN = "your_token"
npm test
```

This will:
1. Get repository information
2. List open issues
3. Search for specific issues
4. Validate error handling

### Manual Testing

Use the MCP Inspector tool in VS Code to:
- List available tools
- Call tools with test parameters
- View responses
- Check error handling

## Development

See [DEVELOPMENT.md](DEVELOPMENT.md) for:
- Adding new tools
- Debugging guide
- Best practices
- Architecture details
- Troubleshooting

## Performance & Security

✅ **Best Practices Implemented:**
- Token validation before API calls
- No sensitive data in logs
- Error messages don't leak internal details
- Input parameter validation
- HTTPS for all GitHub API calls

⚠️ **Recommendations:**
- Use token with minimal required scopes
- Rotate tokens regularly
- Keep tokens in environment variables (not files)
- Use different tokens for different environments

## Troubleshooting

### "GITHUB_TOKEN not set"
```powershell
$env:GITHUB_TOKEN = "ghp_..."
npm start
```

### "Server does not support tools"
- Ensure server has `capabilities: { tools: {} }`
- Check that request handlers are registered
- Rebuild with `npm run build`

## Resources

- **MCP Documentation:** https://modelcontextprotocol.io/
- **GitHub API Docs:** https://docs.github.com/en/rest
- **Octokit.js:** https://octokit.github.io/rest.js/
- **TypeScript Docs:** https://www.typescriptlang.org/docs/

## License

MIT

---

**Version:** 1.0.0  
**Last Updated:** February 15, 2026  
**Status:** ✅ Production Ready  
**Node.js:** v25.6.1  
**npm:** 11.9.0  
**TypeScript:** 5.x
