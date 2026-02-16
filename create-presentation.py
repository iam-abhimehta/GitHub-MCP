#!/usr/bin/env python3
"""
Create a comprehensive PowerPoint presentation about MCP
Requires: pip install python-pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def add_title_slide(prs, title, subtitle):
    """Add a title slide"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(0, 102, 204)  # Blue
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2), Inches(9), Inches(1))
    title_frame = title_box.text_frame
    title_frame.word_wrap = True
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(54)
    p.font.bold = True
    p.font.color.rgb = RGBColor(255, 255, 255)
    
    # Add subtitle
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(3.5), Inches(9), Inches(2))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.word_wrap = True
    p = subtitle_frame.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(32)
    p.font.color.rgb = RGBColor(255, 255, 255)

def add_content_slide(prs, title, content_list):
    """Add a content slide with bullet points"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(245, 245, 245)  # Light gray
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 102, 204)
    
    # Add content
    content_box = slide.shapes.add_textbox(Inches(1), Inches(1.5), Inches(8.5), Inches(5))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    for i, item in enumerate(content_list):
        if i > 0:
            text_frame.add_paragraph()
        p = text_frame.paragraphs[i]
        p.text = item
        p.font.size = Pt(20)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_before = Pt(12)
        p.space_after = Pt(12)
        p.level = 0

def add_two_column_slide(prs, title, left_content, right_content):
    """Add a slide with two columns"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(245, 245, 245)
    
    # Add title
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    p = title_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.font.color.rgb = RGBColor(0, 102, 204)
    
    # Left column
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(4.25), Inches(5))
    left_frame = left_box.text_frame
    left_frame.word_wrap = True
    
    for i, item in enumerate(left_content):
        if i > 0:
            left_frame.add_paragraph()
        p = left_frame.paragraphs[i]
        p.text = item
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_before = Pt(8)
        p.space_after = Pt(8)
    
    # Right column
    right_box = slide.shapes.add_textbox(Inches(5.25), Inches(1.5), Inches(4.25), Inches(5))
    right_frame = right_box.text_frame
    right_frame.word_wrap = True
    
    for i, item in enumerate(right_content):
        if i > 0:
            right_frame.add_paragraph()
        p = right_frame.paragraphs[i]
        p.text = item
        p.font.size = Pt(18)
        p.font.color.rgb = RGBColor(50, 50, 50)
        p.space_before = Pt(8)
        p.space_after = Pt(8)

def create_mcp_presentation():
    """Create the MCP presentation"""
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Title
    add_title_slide(prs, "Model Context Protocol", "Building AI-Powered Tools & Integrations")
    
    # Slide 2: What is MCP?
    add_content_slide(prs, "What is MCP?", [
        "🔗 Model Context Protocol - A standardized protocol for connecting AI models to external tools and data sources",
        "📡 Developed by Anthropic to enable AI systems to interact with real-world applications",
        "🛠️ Works with ChatGPT, Claude, and other AI models",
        "🔐 Secure, authenticated access to APIs and services",
        "📊 Enables AI to read, write, and process data from various sources"
    ])
    
    # Slide 3: Key Benefits
    add_content_slide(prs, "Key Benefits of MCP", [
        "✨ Extended Capabilities - Give AI models access to real tools and data",
        "🔌 Easy Integration - Simple protocol for connecting systems",
        "⚡ Real-time Interaction - AI can execute actions and get instant feedback",
        "🎯 Domain-Specific Knowledge - Access industry-specific tools and APIs",
        "🚀 Faster Development - Build AI-powered applications quickly",
        "💡 Innovation - Create new use cases by combining AI with existing systems"
    ])
    
    # Slide 4: How MCP Works
    add_two_column_slide(prs, "How MCP Works", 
        [
            "Client Side:",
            "• AI Model/Chat Interface",
            "• Sends requests & queries",
            "• Receives tool definitions",
            "• Processes responses"
        ],
        [
            "Server Side:",
            "• MCP Server",
            "• Defines available tools",
            "• Executes tool calls",
            "• Returns results to client"
        ]
    )
    
    # Slide 5: Architecture
    add_content_slide(prs, "MCP Architecture", [
        "📦 Server - Implements the MCP protocol, exposes tools and resources",
        "🔄 Transport - Communication layer (stdio, HTTP, WebSocket)",
        "🛠️ Tools - Functions that perform specific actions (search, read, write, etc.)",
        "📚 Resources - Data sources and services accessed by tools",
        "🔐 Capabilities - Server declares what it can do; client requests what it needs"
    ])
    
    # Slide 6: Real-World Use Cases
    add_two_column_slide(prs, "Use Cases - What Can You Build?",
        [
            "Business & Productivity:",
            "• AI-powered customer support",
            "• Automated report generation",
            "• Smart scheduling & planning",
            "• Code review & debugging",
            "• Document analysis"
        ],
        [
            "Development & Data:",
            "• GitHub integration (issues, PRs)",
            "• Database query assistant",
            "• API data retrieval",
            "• File management & search",
            "• System monitoring"
        ]
    )
    
    # Slide 7: GitHub MCP Server Example
    add_content_slide(prs, "GitHub MCP Server - Our Example", [
        "🚀 Built with: TypeScript + Node.js + Octokit API",
        "🔧 Available Tools:",
        "   • Search GitHub Issues - Find issues by query across repos",
        "   • List Issues - View all open/closed issues in a repository",
        "   • Get Repository Info - Fetch repo statistics and metadata",
        "📍 Deployed on: GitHub (https://github.com/iam-abhimehta/GitHub-MCP)",
        "💻 CI/CD Pipeline: GitHub Actions with automated testing"
    ])
    
    # Slide 8: What You Can Achieve with GitHub MCP
    add_content_slide(prs, "With GitHub MCP Server, AI Can:", [
        "🔍 Search Issues - 'Find all open bugs related to authentication'",
        "📊 Analyze Repositories - 'Get statistics on my most-starred repos'",
        "📝 Generate Reports - 'Create a summary of issues assigned to me'",
        "🤖 Automate Tasks - 'List all PRs waiting for review'",
        "💬 Smart Responses - AI provides context-aware answers about repositories"
    ])
    
    # Slide 9: Common MCP Examples in Industry
    add_two_column_slide(prs, "Industry Examples",
        [
            "Popular MCP Servers:",
            "• GitHub Integration",
            "• Slack Messaging",
            "• Database Queries",
            "• File Systems",
            "• Web Scraping",
            "• Email Management"
        ],
        [
            "Integration Points:",
            "• ChatGPT Plugins",
            "• Claude AI",
            "• Custom AI Apps",
            "• Automation Tools",
            "• Analytics Platforms",
            "• Monitoring Systems"
        ]
    )
    
    # Slide 10: Getting Started
    add_content_slide(prs, "Getting Started with MCP", [
        "📚 Step 1: Learn the Protocol - Visit modelcontextprotocol.io",
        "🛠️ Step 2: Choose Your Framework - TypeScript SDK recommended",
        "🔌 Step 3: Define Your Tools - What should your AI interact with?",
        "✅ Step 4: Implement & Test - Build and validate your server",
        "🚀 Step 5: Deploy - Host your MCP server and connect to AI clients"
    ])
    
    # Slide 11: Implementation Example
    add_content_slide(prs, "Building Your First MCP Server", [
        "1. Install SDK: npm install @modelcontextprotocol/sdk @octokit/rest",
        "2. Create Tools: Define what your server can do (search, read, write)",
        "3. Add Transport: Choose communication method (stdio, HTTP)",
        "4. Implement Handlers: Add logic to execute tool calls",
        "5. Deploy: Run server and connect to AI model or application"
    ])
    
    # Slide 12: Advanced Features
    add_content_slide(prs, "Advanced MCP Capabilities", [
        "🔐 Authentication & Authorization - Secure access to sensitive operations",
        "📈 Scalability - Handle multiple concurrent requests",
        "🔄 Async Operations - Long-running tasks and background processing",
        "📊 Resource Management - Efficiently handle large datasets",
        "🎯 Error Handling - Graceful degradation and recovery"
    ])
    
    # Slide 13: Future of MCP
    add_content_slide(prs, "Future Possibilities", [
        "🌐 Multi-Modal Integration - Connect images, audio, video to AI",
        "🔗 Interoperable Networks - MCP servers communicating with each other",
        "🚀 Edge Computing - Run MCP servers locally on edge devices",
        "🤖 Autonomous Agents - AI agents with persistent memory and learning",
        "💼 Enterprise Solutions - Mission-critical MCP deployments at scale"
    ])
    
    # Slide 14: Best Practices
    add_two_column_slide(prs, "Best Practices",
        [
            "Do's:",
            "✅ Validate all inputs",
            "✅ Implement error handling",
            "✅ Use authentication",
            "✅ Test thoroughly",
            "✅ Document everything"
        ],
        [
            "Don'ts:",
            "❌ Expose secrets in code",
            "❌ Skip error handling",
            "❌ Make blocking calls",
            "❌ Ignore rate limits",
            "❌ Deploy without testing"
        ]
    )
    
    # Slide 15: Resources & Learning
    add_content_slide(prs, "Resources for Learning More", [
        "📖 Official Documentation: modelcontextprotocol.io",
        "🎓 TypeScript SDK: github.com/modelcontextprotocol/typescript-sdk",
        "💻 Example Servers: github.com/modelcontextprotocol/servers",
        "🤖 AI Models Supporting MCP: Claude (Anthropic), ChatGPT (OpenAI)",
        "🔗 Our GitHub MCP: github.com/iam-abhimehta/GitHub-MCP"
    ])
    
    # Slide 16: Conclusion
    add_title_slide(prs, "Start Building Tomorrow", "MCP: The Future of AI Integration")
    
    # Save presentation
    output_file = "MCP_Presentation.pptx"
    prs.save(output_file)
    print(f"✅ Presentation created: {output_file}")
    return output_file

if __name__ == "__main__":
    create_mcp_presentation()
