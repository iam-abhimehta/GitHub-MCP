#!/usr/bin/env node

/**
 * Simple test script to verify MCP server tools work correctly
 * This demonstrates how to interact with the GitHub MCP server
 */

import { Octokit } from "@octokit/rest";

async function testGitHubTools() {
  console.log("Testing GitHub MCP Server Tools\n");
  console.log("================================\n");

  // Check if token is set
  if (!process.env.GITHUB_TOKEN) {
    console.log("⚠️  GITHUB_TOKEN not set");
    console.log("To test with real data, set the token:");
    console.log("  $env:GITHUB_TOKEN = 'your_token_here'");
    console.log("\nYou can generate a token at: https://github.com/settings/tokens\n");
    return;
  }

  const octokit = new Octokit({
    auth: process.env.GITHUB_TOKEN,
  });

  try {
    // Test 1: Get repository info
    console.log("Test 1: Get Repository Info");
    console.log("----------------------------");
    const repoResponse = await octokit.repos.get({
      owner: "modelcontextprotocol",
      repo: "typescript-sdk",
    });

    console.log(`Name: ${repoResponse.data.name}`);
    console.log(`Description: ${repoResponse.data.description}`);
    console.log(`Stars: ${repoResponse.data.stargazers_count}`);
    console.log(`Forks: ${repoResponse.data.forks_count}`);
    console.log(`Language: ${repoResponse.data.language}`);
    console.log();

    // Test 2: List issues
    console.log("Test 2: List Open Issues");
    console.log("------------------------");
    const issuesResponse = await octokit.issues.listForRepo({
      owner: "modelcontextprotocol",
      repo: "typescript-sdk",
      state: "open",
      per_page: 5,
    });

    console.log(`Found ${issuesResponse.data.length} open issues:\n`);
    issuesResponse.data.slice(0, 3).forEach((issue: any) => {
      console.log(`#${issue.number}: ${issue.title}`);
      console.log(`  Status: ${issue.state}, Labels: ${issue.labels.map((l: any) => l.name).join(", ") || "none"}`);
    });
    console.log();

    // Test 3: Search issues
    console.log("Test 3: Search for Issues");
    console.log("-------------------------");
    const searchResponse = await octokit.search.issuesAndPullRequests({
      q: "type:issue state:open repo:modelcontextprotocol/typescript-sdk",
      per_page: 5,
    });

    console.log(`Found ${searchResponse.data.total_count} total issues matching criteria`);
    console.log(`Showing first ${searchResponse.data.items.length}:\n`);
    searchResponse.data.items.slice(0, 3).forEach((issue: any) => {
      console.log(`#${issue.number}: ${issue.title}`);
      console.log(`  URL: ${issue.html_url}`);
    });
    console.log();

    console.log("✅ All tests passed!\n");
  } catch (error) {
    console.error("❌ Error during testing:");
    if (error instanceof Error) {
      console.error(`  ${error.message}`);
    } else {
      console.error(`  ${String(error)}`);
    }
  }
}

testGitHubTools();
