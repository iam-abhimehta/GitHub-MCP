# GitHub MCP Server - Starter Configuration

This directory contains starter configuration and helper scripts for the GitHub MCP Server.

## Quick Start

### Using PowerShell (Windows)

```powershell
# Verify your setup
.\verify-setup.ps1

# Start the server with guided token setup
.\start-server.ps1

# Or start with a token
.\start-server.ps1 -Token "ghp_xxxxxxxxxxxx"
```

### Using Command Line

```bash
# Build and run
npm run build
npm start

# Test with real GitHub data
npm test
```

## Environment Setup

### Option 1: PowerShell (Windows)

```powershell
# Set token
$env:GITHUB_TOKEN = "ghp_xxxxxxxxxxxx"

# Start server
npm start
```

### Option 2: Command Prompt (Windows)

```cmd
# Set token
set GITHUB_TOKEN=ghp_xxxxxxxxxxxx

# Start server
npm start
```

### Option 3: Bash (Linux/Mac)

```bash
# Set token
export GITHUB_TOKEN="ghp_xxxxxxxxxxxx"

# Start server
npm start
```

## Getting a GitHub Token

1. Go to https://github.com/settings/tokens
2. Click "Generate new token"
3. Select scopes:
   - `repo` - Full control of private repositories
   - `read:issues` - Read issues and pull requests
4. Copy the token (you won't see it again!)
5. Use the token to start the server

## Verification

Run the verification script to check your setup:

```powershell
.\verify-setup.ps1
```

This will check:
- ✅ Node.js installation
- ✅ npm installation
- ✅ Dependencies installed
- ✅ TypeScript available
- ✅ Server compiled
- ✅ GitHub token set
- ✅ Configuration files

## Troubleshooting

### "Node.js not found"
- Install from https://nodejs.org/
- Restart PowerShell/terminal after installation

### "Dependencies not installed"
```powershell
npm install
```

### "Server not compiled"
```powershell
npm run build
```

### "GitHub token not working"
- Check token has correct scopes: `repo`, `read:issues`
- Token may have expired - generate a new one
- Verify token is set: `$env:GITHUB_TOKEN` (PowerShell)

## What's Included

```
├── start-server.ps1      ← Start server with token setup
├── verify-setup.ps1      ← Verify your installation
├── STARTERS.md           ← This file
└── ../
    ├── src/              ← TypeScript source code
    ├── dist/             ← Compiled JavaScript
    ├── package.json      ← Dependencies
    └── README.md         ← Full documentation
```

## Available Tools

Once the server is running, these tools are available:

### search_issues
Search for issues in a repository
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

### get_repo_info
Get repository statistics
```json
{
  "tool": "get_repo_info",
  "arguments": {
    "owner": "microsoft",
    "repo": "vscode"
  }
}
```

### list_issues
List repository issues
```json
{
  "tool": "list_issues",
  "arguments": {
    "owner": "torvalds",
    "repo": "linux",
    "state": "open"
  }
}
```

## Next Steps

1. ✅ Verify setup: `.\verify-setup.ps1`
2. 🔑 Get GitHub token from https://github.com/settings/tokens
3. ▶️ Start server: `.\start-server.ps1`
4. 🧪 Test tools: `npm test`
5. 🔌 Connect MCP clients to http://localhost:3000 (or configured port)

## Support

- Docs: [README.md](../README.md)
- Development: [DEVELOPMENT.md](../DEVELOPMENT.md)
- Setup: [SETUP_STATUS.md](../SETUP_STATUS.md)

---
Last Updated: February 15, 2026
