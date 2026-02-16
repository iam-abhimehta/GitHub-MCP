#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Start GitHub MCP Server with automatic token setup
.DESCRIPTION
    This script starts the GitHub MCP server and handles GitHub token setup.
    Prompts for token if GITHUB_TOKEN is not set.
.EXAMPLE
    .\start-server.ps1
    .\start-server.ps1 -Token "ghp_xxxx"
#>

param(
    [string]$Token = $env:GITHUB_TOKEN,
    [switch]$NoPrompt = $false
)

Write-Host "[INFO] GitHub MCP Server Launcher" -ForegroundColor Green
Write-Host "==================================" -ForegroundColor Green
Write-Host ""

# Check if token is provided
if (-not $Token -and -not $NoPrompt) {
    Write-Host "[WARN] No GitHub token found." -ForegroundColor Yellow
    Write-Host "Get a token at: https://github.com/settings/tokens" -ForegroundColor Cyan
    Write-Host ""
    $Token = Read-Host "Enter your GitHub token (or press Enter to skip)"
    Write-Host ""
}

# Set token if provided
if ($Token) {
    $env:GITHUB_TOKEN = $Token
    Write-Host "[OK] GitHub token set" -ForegroundColor Green
} else {
    Write-Host "[WARN] No token provided - server will run but GitHub API calls will fail" -ForegroundColor Yellow
    Write-Host "      Set GITHUB_TOKEN environment variable to use GitHub features" -ForegroundColor Yellow
    Write-Host ""
}

# Check if Node.js is available
if (-not (Get-Command node -ErrorAction SilentlyContinue)) {
    Write-Host "[FAIL] Node.js is not installed or not in PATH" -ForegroundColor Red
    Write-Host "       Download from: https://nodejs.org/" -ForegroundColor Cyan
    exit 1
}

Write-Host "[INFO] Environment:" -ForegroundColor Cyan
Write-Host "       Node.js: $(node --version)" 
Write-Host "       npm: $(npm --version)"
Write-Host ""

# Check if dependencies are installed
if (-not (Test-Path "node_modules")) {
    Write-Host "[INFO] Installing dependencies..." -ForegroundColor Yellow
    npm install
    Write-Host ""
}

# Check if project is built
if (-not (Test-Path "dist/index.js")) {
    Write-Host "[INFO] Building project..." -ForegroundColor Yellow
    npm run build
    Write-Host ""
}

# Start the server
Write-Host "[INFO] Starting GitHub MCP Server..." -ForegroundColor Green
Write-Host ""
npm start
