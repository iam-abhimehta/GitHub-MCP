# Contributing to GitHub MCP Server

Thank you for your interest in contributing to the GitHub MCP Server! This document provides guidelines for contributing.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/GitHub-MCP.git`
3. Create a feature branch: `git checkout -b feature/your-feature-name`
4. Install dependencies: `npm install`
5. Build the project: `npm run build`

## Development Workflow

### Running Tests
```bash
npm test
```

### Building
```bash
npm run build
```

### Watching for Changes
```bash
npm run watch
```

### Code Style

- Use TypeScript for all new code
- Follow existing code patterns
- Add comments for complex logic
- Update documentation when needed

## Adding New Tools

1. Define the tool schema in `src/index.ts`
2. Implement the handler in `CallToolRequestSchema`
3. Add tests in `src/test-tools.ts`
4. Update documentation in `README.md`
5. Submit a pull request

## Bug Reports

When reporting bugs, please include:
- Description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Your environment (Node.js version, OS, etc.)

## Feature Requests

We welcome feature requests! Please describe:
- The feature you'd like to see
- Why it would be useful
- How it should work

## Pull Request Process

1. Update documentation as needed
2. Add tests for new features
3. Ensure all tests pass: `npm test`
4. Update CHANGELOG.md
5. Submit PR with clear description

## Code of Conduct

- Be respectful and inclusive
- No harassment or discrimination
- Help each other learn
- Report issues to maintainers

## Questions?

Feel free to open an issue or start a discussion!

---

**Thank you for contributing!**
