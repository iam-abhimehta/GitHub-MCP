#!/usr/bin/env pwsh
<#
.SYNOPSIS
    Verify GitHub MCP Server installation and configuration
.DESCRIPTION
    This script checks all components of the GitHub MCP Server setup
    and provides diagnostic information.
.EXAMPLE
    .\verify-setup.ps1
#>

Write-Host "[INFO] GitHub MCP Server - Setup Verification" -ForegroundColor Cyan
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""

$passed = 0
$failed = 0

# Check Node.js
Write-Host "Checking Node.js..." -ForegroundColor Yellow
if (Get-Command node -ErrorAction SilentlyContinue) {
    $nodeVersion = node --version
    Write-Host "[OK] Node.js installed: $nodeVersion" -ForegroundColor Green
    $passed++
} else {
    Write-Host "[FAIL] Node.js not found" -ForegroundColor Red
    $failed++
}

# Check npm
Write-Host "Checking npm..." -ForegroundColor Yellow
if (Get-Command npm -ErrorAction SilentlyContinue) {
    $npmVersion = npm --version
    Write-Host "[OK] npm installed: $npmVersion" -ForegroundColor Green
    $passed++
} else {
    Write-Host "[FAIL] npm not found" -ForegroundColor Red
    $failed++
}

# Check node_modules
Write-Host "Checking dependencies..." -ForegroundColor Yellow
if (Test-Path "node_modules") {
    $packageCount = @(Get-ChildItem node_modules -Directory -ErrorAction SilentlyContinue).Count
    Write-Host "[OK] Dependencies installed: $packageCount packages" -ForegroundColor Green
    $passed++
} else {
    Write-Host "[FAIL] Dependencies not installed (run: npm install)" -ForegroundColor Red
    $failed++
}

# Check TypeScript
Write-Host "Checking TypeScript..." -ForegroundColor Yellow
if (Test-Path "node_modules/typescript") {
    Write-Host "[OK] TypeScript installed" -ForegroundColor Green
    $passed++
} else {
    Write-Host "[FAIL] TypeScript not installed" -ForegroundColor Red
    $failed++
}

# Check build output
Write-Host "Checking compiled output..." -ForegroundColor Yellow
if (Test-Path "dist/index.js") {
    $fileSize = (Get-Item "dist/index.js").Length
    Write-Host "[OK] Server compiled: $fileSize bytes" -ForegroundColor Green
    $passed++
} else {
    Write-Host "[FAIL] Server not compiled (run: npm run build)" -ForegroundColor Red
    $failed++
}

# Check GitHub token
Write-Host "Checking GitHub token..." -ForegroundColor Yellow
if ($env:GITHUB_TOKEN) {
    $tokenLength = $env:GITHUB_TOKEN.Length
    $tokenStart = $env:GITHUB_TOKEN.Substring(0, [Math]::Min(15, $tokenLength))
    Write-Host "[OK] GitHub token set: $tokenStart..." -ForegroundColor Green
    $passed++
} else {
    Write-Host "[WARN] GitHub token not set (get one at: https://github.com/settings/tokens)" -ForegroundColor Yellow
    $failed++
}

# Check configuration files
Write-Host "Checking configuration files..." -ForegroundColor Yellow
$configFiles = @("package.json", "tsconfig.json", ".vscode/mcp.json", "README.md")
$missing = @()
foreach ($file in $configFiles) {
    if (-not (Test-Path $file)) {
        $missing += $file
    }
}

if ($missing.Count -eq 0) {
    Write-Host "[OK] All configuration files present" -ForegroundColor Green
    $passed++
} else {
    Write-Host "[FAIL] Missing files: $($missing -join ', ')" -ForegroundColor Red
    $failed++
}

# Summary
Write-Host ""
Write-Host "Summary:" -ForegroundColor Cyan
Write-Host "========" -ForegroundColor Cyan
Write-Host "[PASS] Passed: $passed" -ForegroundColor Green
Write-Host "[FAIL] Failed: $failed" -ForegroundColor Red
Write-Host ""

if ($failed -eq 0) {
    Write-Host "SUCCESS: Setup is complete and ready!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Yellow
    Write-Host "  1. Get GitHub token: https://github.com/settings/tokens" -ForegroundColor White
    Write-Host "  2. Start server: npm start" -ForegroundColor White
    Write-Host "  3. Test tools: npm test" -ForegroundColor White
    exit 0
} else {
    Write-Host "WARNING: Please fix the issues above before running the server" -ForegroundColor Yellow
    exit 1
}
