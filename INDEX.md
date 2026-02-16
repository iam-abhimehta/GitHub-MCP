# GitHub MCP Server Index

Welcome to the GitHub MCP Server! This file serves as your central guide to all project resources.

## 📚 Quick Navigation

### Getting Started (Choose One)
- **[QUICKSTART.md](QUICKSTART.md)** - 5-minute quick start guide
- **[STARTERS.md](STARTERS.md)** - Helper scripts and starter configuration
- **[SETUP_STATUS.md](SETUP_STATUS.md)** - Complete setup status report

### Documentation
- **[README.md](README.md)** - Full project documentation with features and usage examples
- **[DEVELOPMENT.md](DEVELOPMENT.md)** - Development guide, architecture, and extending the server
- **[.github/copilot-instructions.md](.github/copilot-instructions.md)** - Development checklist

### Key Files
- **[package.json](package.json)** - Project dependencies and scripts
- **[tsconfig.json](tsconfig.json)** - TypeScript configuration
- **[.vscode/mcp.json](.vscode/mcp.json)** - MCP server configuration
- **[.vscode/tasks.json](.vscode/tasks.json)** - VS Code build/run tasks

### Source Code
- **[src/index.ts](src/index.ts)** - Main MCP server implementation
- **[src/test-tools.ts](src/test-tools.ts)** - Tool testing script
- **[dist/](dist/)** - Compiled JavaScript output

## 🚀 Quick Start (30 seconds)

### Option 1: Using Helper Script (Windows/PowerShell)
```powershell
.\verify-setup.ps1        # Check your setup
.\start-server.ps1        # Start with guided token setup
```

### Option 2: Using npm Commands
```bash
npm install               # Install dependencies
npm run build            # Compile TypeScript
npm test                 # Test with real GitHub data
npm start                # Start the server
```

## 🔑 Setup Requirements

### 1. Get GitHub Token
```
https://github.com/settings/tokens
→ Generate new token
→ Scopes: repo, read:issues
→ Copy token
```

### 2. Set Environment Variable
```powershell
# PowerShell (Windows)
$env:GITHUB_TOKEN = "ghp_..."

# Bash (Linux/Mac)
export GITHUB_TOKEN="ghp_..."
```

### 3. Start Server
```bash
npm start
```

## 📋 Available Tools

The server provides 3 ready-to-use GitHub tools:

### 1. search_issues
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

### 2. get_repo_info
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

### 3. list_issues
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

## 🛠️ Common Commands

```bash
# Build and compile
npm run build

# Start server
npm start

# Watch for changes (development)
npm run watch

# Build and run together
npm run dev

# Test tools with real GitHub data
npm test
```

## ✅ Setup Verification

Run this to verify your setup is complete:
```powershell
.\verify-setup.ps1
```

Expected output:
- [OK] Node.js installed
- [OK] npm installed
- [OK] Dependencies installed
- [OK] TypeScript installed
- [OK] Server compiled
- [WARN] GitHub token not set (this is OK for initial setup)
- [OK] All configuration files present

## 📊 Project Status

- ✅ Server fully implemented and compiled
- ✅ 3 GitHub tools ready to use
- ✅ Full TypeScript support
- ✅ Error handling and validation
- ✅ Documentation complete
- ✅ Ready for production use

## 🔗 Resources

- **MCP Protocol**: https://modelcontextprotocol.io/
- **GitHub API**: https://docs.github.com/en/rest
- **Octokit.js**: https://octokit.github.io/rest.js/
- **TypeScript**: https://www.typescriptlang.org/docs/

## 📞 Help & Troubleshooting

### "Node.js not found"
Install from: https://nodejs.org/

### "Dependencies missing"
Run: `npm install`

### "Server not compiling"
Run: `npm run build`

### "GitHub API not working"
1. Check token is set: `$env:GITHUB_TOKEN`
2. Verify token scopes: `repo`, `read:issues`
3. Token may have expired - generate a new one

See [DEVELOPMENT.md](DEVELOPMENT.md) for more troubleshooting.

## 🎯 Next Steps

1. ✅ Verify setup with `.\verify-setup.ps1`
2. 🔑 Get GitHub token from https://github.com/settings/tokens
3. ▶️ Start server with `.\start-server.ps1`
4. 🧪 Test tools with `npm test`
5. 🔌 Connect MCP clients and start building!

## 📝 File Organization

```
GitHub-MCP/
├── src/                          # TypeScript source
│   ├── index.ts                 # Server implementation
│   └── test-tools.ts            # Tool tests
├── dist/                        # Compiled JavaScript
├── .vscode/                     # VS Code configuration
│   ├── mcp.json                # MCP server config
│   └── tasks.json              # Build/run tasks
├── .github/                     # GitHub configuration
│   └── copilot-instructions.md # Development guide
├── Configuration Files
│   ├── package.json            # Dependencies
│   ├── tsconfig.json          # TypeScript config
│   └── .gitignore             # Git ignore rules
├── Helper Scripts (PowerShell)
│   ├── start-server.ps1       # Start with token setup
│   └── verify-setup.ps1       # Verify installation
└── Documentation
    ├── INDEX.md               # This file
    ├── README.md              # Full documentation
    ├── QUICKSTART.md          # 5-minute guide
    ├── DEVELOPMENT.md         # Development guide
    ├── SETUP_STATUS.md        # Setup checklist
    └── STARTERS.md            # Starter guide
```

## 🎉 You're All Set!

Your GitHub MCP Server is ready to use. Start with the Quick Start section above, or dive into the documentation for more details.

Happy coding! 🚀

---

**Version**: 1.0.0  
**Status**: Production Ready  
**Last Updated**: February 15, 2026  
**Node.js**: v25.6.1  
**TypeScript**: 5.x
