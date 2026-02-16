# GitHub Repository Setup Guide

This guide will help you push your GitHub MCP Server to a GitHub repository.

## Prerequisites

- Git installed on your system
- GitHub account
- GitHub CLI (optional, but recommended)

## Step 1: Create Repository on GitHub

### Using GitHub Web UI

1. Go to https://github.com/new
2. **Repository name:** `GitHub-MCP` (or your preferred name)
3. **Description:** `A Model Context Protocol server for GitHub integration`
4. **Visibility:** Choose Public or Private
5. **Initialize repository:** Do NOT check "Initialize this repository"
6. Click **Create repository**

### Using GitHub CLI

```bash
gh repo create GitHub-MCP `
  --description "A Model Context Protocol server for GitHub integration" `
  --public `
  --source=. `
  --remote=origin `
  --push
```

## Step 2: Add Remote and Push

Once you have your GitHub repository URL (e.g., https://github.com/YOUR_USERNAME/GitHub-MCP.git):

```bash
# Configure git user (if not already done)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Add the remote repository
git remote add origin https://github.com/YOUR_USERNAME/GitHub-MCP.git

# Rename branch to main if needed
git branch -M main

# Stage all files
git add .

# Create initial commit
git commit -m "Initial commit: GitHub MCP Server with full documentation and deployment support"

# Push to GitHub
git push -u origin main
```

## Step 3: Verify Upload

Check your GitHub repository to verify all files are present:
- ✓ src/ directory with TypeScript files
- ✓ dist/ directory with compiled JavaScript
- ✓ Documentation files (README.md, etc.)
- ✓ Configuration files (.vscode/, .github/workflows/)
- ✓ Docker files (Dockerfile, docker-compose.yml)
- ✓ Helper scripts (start-server.ps1, etc.)

## Step 4: GitHub Actions Setup

Your GitHub Actions workflow is already configured in `.github/workflows/ci.yml`.

It will automatically:
- Run on every push to main/develop
- Build and test the project
- Run security audits
- Build Docker image on main branch

## Step 5: Set GitHub Secrets

For CI/CD to work with GitHub API, add this secret:

1. Go to Settings → Secrets and variables → Actions
2. Click **New repository secret**
3. **Name:** `GITHUB_TOKEN`
4. **Value:** Your GitHub personal access token (from https://github.com/settings/tokens)
5. Click **Add secret**

## Step 6: Repository Settings

Recommended settings to configure:

### General
- [ ] Enable "Discussions" for user support
- [ ] Enable "Issues" for bug tracking
- [ ] Enable "Projects" for planning

### Branches
- [ ] Set main as default branch
- [ ] Enable branch protection for main
- [ ] Require status checks before merge

### Actions
- [ ] Ensure Actions are enabled
- [ ] Review workflow permissions

## Step 7: Add Topics/Labels

Make your repo discoverable by adding topics:
1. Go to Settings → General
2. Under "Topics", add:
   - `mcp` - Model Context Protocol
   - `github-api` - GitHub integration
   - `typescript` - Implementation language
   - `ai` - AI/LLM integration
   - `chatgpt` - ChatGPT integration
   - `claude` - Claude integration

## Updating Your Repository

### Workflow

```bash
# Create feature branch
git checkout -b feature/your-feature

# Make changes
# ... edit files ...

# Stage changes
git add .

# Commit changes
git commit -m "feat: describe your changes"

# Push to GitHub
git push origin feature/your-feature

# Create Pull Request on GitHub
# Go to https://github.com/YOUR_USERNAME/GitHub-MCP/pulls
```

### Commit Message Format

Use conventional commits for clarity:

```
feat: add new feature
fix: fix a bug
docs: update documentation
refactor: reorganize code
test: add or update tests
chore: update dependencies
```

### Pushing Updates

```bash
# Pull latest changes
git pull origin main

# Make changes
# ...

# Commit and push
git add .
git commit -m "Your message"
git push origin main
```

## File Structure for GitHub

Your repository should have:

```
GitHub-MCP/
├── src/                          # Source code
├── dist/                         # Compiled output (in .gitignore)
├── .github/
│   ├── workflows/               # GitHub Actions
│   └── copilot-instructions.md
├── .vscode/                     # VS Code config
├── Dockerfile                   # Docker config
├── docker-compose.yml
├── package.json
├── tsconfig.json
├── README.md                    # Important!
├── LICENSE                      # MIT License
├── CONTRIBUTING.md              # Contribution guide
├── CHANGELOG.md                 # Version history
├── .gitignore
└── [Other documentation files]
```

## .gitignore Configuration

Your `.gitignore` already includes:
```
node_modules/
dist/
*.log
.DS_Store
.env
.env.local
.vscode/settings.json
```

## Making Your Repo Public (Optional)

If you started with a private repo and want to make it public:

1. Go to Settings → General
2. Scroll to "Danger Zone"
3. Click "Change visibility"
4. Select "Public"
5. Click "Make public"

## Helpful GitHub Features

### Releases
Create releases for version tags:
```bash
git tag -a v1.0.0 -m "Initial release"
git push origin v1.0.0
```

### Discussions
Enable discussions for community Q&A in Settings → Features

### Issues
Use GitHub Issues for:
- Bug reports
- Feature requests
- Documentation improvements

### Projects
Use Projects board to track:
- Development tasks
- Roadmap items
- Release planning

## Verification Checklist

- [ ] Repository created on GitHub
- [ ] All files pushed successfully
- [ ] README.md displays correctly
- [ ] GitHub Actions workflow runs
- [ ] Security secrets configured
- [ ] Topics added to repository
- [ ] Discussions/Issues enabled
- [ ] License visible
- [ ] CONTRIBUTING.md viewable

## Next Steps

1. Add GitHub badge to README (optional)
2. Share repository link
3. Set up branch protection rules
4. Configure deployment (if needed)
5. Invite collaborators
6. Announce your project

## Useful GitHub URLs

Once your repo is created:

- **Repository:** https://github.com/YOUR_USERNAME/GitHub-MCP
- **Issues:** https://github.com/YOUR_USERNAME/GitHub-MCP/issues
- **Pull Requests:** https://github.com/YOUR_USERNAME/GitHub-MCP/pulls
- **Settings:** https://github.com/YOUR_USERNAME/GitHub-MCP/settings
- **Secrets:** https://github.com/YOUR_USERNAME/GitHub-MCP/settings/secrets/actions
- **Actions:** https://github.com/YOUR_USERNAME/GitHub-MCP/actions

---

**Next:** Read CONTRIBUTING.md for contribution guidelines.
