# Integration Guide - GitHub MCP Server

This guide shows how to integrate the GitHub MCP server with various MCP clients and tools.

## Table of Contents

1. [VS Code Integration](#vs-code-integration)
2. [Claude Desktop Integration](#claude-desktop-integration)
3. [Docker Deployment](#docker-deployment)
4. [Kubernetes Deployment](#kubernetes-deployment)
5. [Programmatic Integration](#programmatic-integration)
6. [Environment Variables](#environment-variables)

## VS Code Integration

### Setup

1. **Configure MCP Server**

   Edit `.vscode/mcp.json`:
   ```json
   {
     "servers": {
       "github-mcp": {
         "type": "stdio",
         "command": "node",
         "args": ["dist/index.js"],
         "env": {
           "GITHUB_TOKEN": "your_token_here"
         }
       }
     }
   }
   ```

2. **Start the Server**
   ```bash
   npm start
   ```

3. **Use in VS Code**
   - Open MCP Inspector
   - Select "github-mcp" server
   - Call tools from the inspector

### Example Workflow

```
VS Code → MCP Inspector → github-mcp Server → GitHub API → Results
```

## Claude Desktop Integration

### Setup

1. **Get Your GitHub Token**
   - Visit: https://github.com/settings/tokens
   - Create token with: `repo`, `read:issues`
   - Copy token

2. **Configure Claude**

   On macOS (`~/Library/Application Support/Claude/claude_desktop_config.json`):
   ```json
   {
     "mcpServers": {
       "github": {
         "command": "node",
         "args": ["/path/to/GitHub-MCP/dist/index.js"],
         "env": {
           "GITHUB_TOKEN": "your_token"
         }
       }
     }
   }
   ```

   On Windows (`%APPDATA%\Claude\claude_desktop_config.json`):
   ```json
   {
     "mcpServers": {
       "github": {
         "command": "node",
         "args": ["C:\\GitHub-MCP\\dist\\index.js"],
         "env": {
           "GITHUB_TOKEN": "your_token"
         }
       }
     }
   }
   ```

3. **Restart Claude**
   - Close and reopen Claude Desktop
   - Look for GitHub icon in tool panel

4. **Start Using**
   - Ask Claude: "Search for open issues in microsoft/vscode"
   - Or: "What are the stats for nodejs/node?"

## Docker Deployment

### Quick Start

1. **Build Docker Image**
   ```bash
   docker build -t github-mcp-server:latest .
   ```

2. **Run Container**
   ```bash
   docker run -e GITHUB_TOKEN=your_token \
     --name github-mcp \
     -p 3000:3000 \
     github-mcp-server:latest
   ```

3. **Using Docker Compose**
   ```bash
   GITHUB_TOKEN=your_token docker-compose up -d
   ```

### Production Dockerfile

For production deployments with optimizations:

```dockerfile
FROM node:25-alpine AS builder
WORKDIR /app
COPY package*.json ./
COPY tsconfig.json ./
COPY src ./src
RUN npm ci && npm run build

FROM node:25-alpine
WORKDIR /app
COPY package*.json ./
COPY --from=builder /app/dist ./dist
RUN npm ci --only=production
ENV NODE_ENV=production
ENV GITHUB_TOKEN=""
EXPOSE 3000
CMD ["node", "dist/index.js"]
```

## Kubernetes Deployment

### Create ConfigMap

```bash
kubectl create configmap github-mcp-config \
  --from-file=.vscode/mcp.json
```

### Create Secret

```bash
kubectl create secret generic github-token \
  --from-literal=GITHUB_TOKEN=your_token
```

### Deployment YAML

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: github-mcp-server
spec:
  replicas: 2
  selector:
    matchLabels:
      app: github-mcp
  template:
    metadata:
      labels:
        app: github-mcp
    spec:
      containers:
      - name: server
        image: github-mcp-server:latest
        imagePullPolicy: Always
        ports:
        - containerPort: 3000
        env:
        - name: GITHUB_TOKEN
          valueFrom:
            secretKeyRef:
              name: github-token
              key: GITHUB_TOKEN
        - name: NODE_ENV
          value: "production"
        resources:
          requests:
            memory: "128Mi"
            cpu: "100m"
          limits:
            memory: "512Mi"
            cpu: "500m"
        livenessProbe:
          exec:
            command:
            - node
            - -e
            - "require('http').get('http://localhost:3000/health', (r) => {if (r.statusCode !== 200) process.exit(1)})"
          initialDelaySeconds: 30
          periodSeconds: 10
```

## Programmatic Integration

### Node.js Example

```javascript
import { spawn } from 'child_process';

// Start MCP server
const server = spawn('node', ['dist/index.js'], {
  env: {
    ...process.env,
    GITHUB_TOKEN: 'your_token'
  }
});

// Handle server output
server.stdout.on('data', (data) => {
  console.log(`[Server] ${data}`);
});

server.stderr.on('data', (data) => {
  console.log(`[Error] ${data}`);
});

// Send tool requests to server
function callTool(name, args) {
  // Implementation depends on MCP client library
}

// Example usage
callTool('search_issues', {
  owner: 'nodejs',
  repo: 'node',
  query: 'memory leak'
});
```

### Python Example

```python
import subprocess
import json
import os

# Start server
env = os.environ.copy()
env['GITHUB_TOKEN'] = 'your_token'

server = subprocess.Popen(
    ['node', 'dist/index.js'],
    env=env,
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE
)

# Send tool request (depends on MCP protocol implementation)
request = {
    'method': 'tools/call',
    'params': {
        'name': 'search_issues',
        'arguments': {
            'owner': 'nodejs',
            'repo': 'node',
            'query': 'memory leak'
        }
    }
}

# Send JSON request to server
server.stdin.write(json.dumps(request).encode() + b'\n')
server.stdin.flush()

# Read response
response = server.stdout.readline().decode()
print(json.loads(response))
```

## Environment Variables

### Required

- **GITHUB_TOKEN** - GitHub Personal Access Token
  - Scopes: `repo`, `read:issues`
  - Source: https://github.com/settings/tokens

### Optional

- **NODE_ENV** - Set to `production` for production deployments
- **LOG_LEVEL** - Logging level (debug, info, warn, error)
- **REQUEST_TIMEOUT** - API request timeout in milliseconds (default: 30000)
- **RATE_LIMIT** - API rate limit in requests per minute
- **CACHE_TTL** - Cache time-to-live in seconds (for future caching)

### Setting Environment Variables

**PowerShell (Windows)**
```powershell
$env:GITHUB_TOKEN = "your_token"
$env:NODE_ENV = "production"
```

**Bash (Linux/Mac)**
```bash
export GITHUB_TOKEN="your_token"
export NODE_ENV="production"
```

**Docker**
```bash
docker run -e GITHUB_TOKEN=your_token -e NODE_ENV=production ...
```

**.env File**
```
GITHUB_TOKEN=your_token
NODE_ENV=production
```

Then load with:
```bash
# PowerShell
Get-Content .env | ForEach-Object { 
  $name, $value = $_.split('=')
  Set-Item -Path Env:$name -Value $value
}

# Bash
set -a
source .env
set +a
```

## Troubleshooting

### Server Won't Start
1. Check Node.js is installed: `node --version`
2. Check dependencies: `npm install`
3. Check compilation: `npm run build`
4. Check token is set: `$env:GITHUB_TOKEN`

### API Calls Failing
1. Verify token validity
2. Check token scopes: `repo`, `read:issues`
3. Check rate limits haven't been exceeded
4. Verify network connectivity

### Docker Issues
1. Check image built: `docker images`
2. Check container running: `docker ps`
3. View logs: `docker logs github-mcp`
4. Test token: `docker exec github-mcp env | grep GITHUB`

## Next Steps

1. Choose your integration method
2. Follow the setup steps for your platform
3. Test with the `npm test` command
4. Integrate with your LLM application
5. Start building!

## Support

- Documentation: [INDEX.md](../INDEX.md)
- Development: [DEVELOPMENT.md](../DEVELOPMENT.md)
- Examples: [examples.js](../examples.js)

---

**Last Updated:** February 15, 2026
