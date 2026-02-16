<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

## GitHub MCP Server Project

This is a Model Context Protocol (MCP) server project that integrates GitHub functionality with full API support.

### Project Setup Checklist

- [x] Verify that the copilot-instructions.md file in the .github directory is created.
- [x] Scaffold the Project
- [x] Customize the Project with GitHub API integration
- [x] Install Required Extensions (TypeScript)
- [x] Compile the Project
- [x] Create and Run Task
- [x] Documentation Complete

### Getting Started

1. Install dependencies:
   ```bash
   npm install
   ```

2. Build the project:
   ```bash
   npm run build
   ```

3. Get a GitHub token at: https://github.com/settings/tokens
   - Select scopes: `repo`, `read:issues`

4. Run the server:
   ```bash
   $env:GITHUB_TOKEN = "your_token"
   npm start
   ```

5. Test the tools:
   ```bash
   $env:GITHUB_TOKEN = "your_token"
   npm test
   ```

### Available Tools

The server provides 3 main GitHub tools:

1. **search_issues** - Search GitHub issues in a repository
   - Parameters: `query`, `owner`, `repo`

2. **get_repo_info** - Get repository statistics
   - Parameters: `owner`, `repo`
   - Returns: stars, forks, issues, language, etc.

3. **list_issues** - List repository issues
   - Parameters: `owner`, `repo`, `state` (optional: open/closed/all)

### Architecture

- **src/index.ts** - Main MCP server with tool handlers
- **src/test-tools.ts** - Test script for tool validation
- **dist/** - Compiled JavaScript output
- **.vscode/mcp.json** - MCP server configuration for VS Code

### Development

```bash
npm run build    # Compile TypeScript
npm start        # Run the server
npm run watch    # Watch for changes
npm test         # Run tool tests
npm run dev      # Build and run
```

### Configuration

Edit `.vscode/mcp.json` to configure how the server connects:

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

### References

- MCP Protocol: https://modelcontextprotocol.io/
- MCP TypeScript SDK: https://github.com/modelcontextprotocol/typescript-sdk
- GitHub API: https://docs.github.com/en/rest
- Octokit.js: https://octokit.github.io/rest.js/

### Status

- ✅ Server implementation complete
- ✅ GitHub API integration ready
- ✅ Tools tested and working
- ✅ Ready for production use
