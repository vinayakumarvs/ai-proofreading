#!/usr/bin/env python3
"""
MCP Server for AI Proofreading
Provides proofreading tools based on grammar and style rules.
"""

import asyncio
import json
import sys
from typing import Any, Dict, List, Optional
from mcp.server import Server
from mcp.server.models import InitializationOptions
from mcp.server.stdio import stdio_server
from mcp.types import (
    CallToolRequest,
    CallToolResult,
    ListToolsRequest,
    ListToolsResult,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
    LoggingLevel
)

# Import our proofreading rules
from rules import apply_all_rules, correct_a_an, correct_its_it_is, correct_there_their_theyre, correct_youre_your, correct_double_spaces, correct_apostrophes, correct_common_mistakes

# Create server instance
server = Server("ai-proofreading")

@server.list_tools()
async def handle_list_tools() -> ListToolsResult:
    """
    List available proofreading tools.
    """
    return ListToolsResult(
        tools=[
            Tool(
                name="proofread_text",
                description="Apply all proofreading rules to correct grammar, spelling, and style issues in text",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "The text to proofread and correct"
                        }
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="correct_a_an",
                description="Correct the use of 'a' and 'an' articles based on vowel/consonant sounds",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "The text to correct for a/an usage"
                        }
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="correct_its_it_is",
                description="Correct the use of 'its' vs 'it's' (possessive vs contraction)",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "The text to correct for its/it's usage"
                        }
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="correct_there_their_theyre",
                description="Correct the use of 'there', 'their', and 'they're'",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "The text to correct for there/their/they're usage"
                        }
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="correct_youre_your",
                description="Correct the use of 'you're' vs 'your' (contraction vs possessive)",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "The text to correct for you're/your usage"
                        }
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="correct_double_spaces",
                description="Remove double spaces and normalize whitespace",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "The text to normalize whitespace in"
                        }
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="correct_apostrophes",
                description="Correct common apostrophe mistakes in contractions",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "The text to correct apostrophes in"
                        }
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="correct_common_mistakes",
                description="Correct common spelling and grammar mistakes",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "text": {
                            "type": "string",
                            "description": "The text to correct common mistakes in"
                        }
                    },
                    "required": ["text"]
                }
            ),
            Tool(
                name="get_changes",
                description="Get detailed information about changes made during proofreading",
                inputSchema={
                    "type": "object",
                    "properties": {
                        "original_text": {
                            "type": "string",
                            "description": "The original text before proofreading"
                        },
                        "corrected_text": {
                            "type": "string",
                            "description": "The corrected text after proofreading"
                        }
                    },
                    "required": ["original_text", "corrected_text"]
                }
            )
        ]
    )

@server.call_tool()
async def handle_call_tool(name: str, arguments: Dict[str, Any]) -> CallToolResult:
    """
    Handle tool calls for proofreading operations.
    """
    try:
        if name == "proofread_text":
            text = arguments.get("text", "")
            corrected_text = apply_all_rules(text)
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Corrected text:\n\n{corrected_text}"
                    )
                ]
            )
        
        elif name == "correct_a_an":
            text = arguments.get("text", "")
            corrected_text = correct_a_an(text)
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Corrected a/an usage:\n\n{corrected_text}"
                    )
                ]
            )
        
        elif name == "correct_its_it_is":
            text = arguments.get("text", "")
            corrected_text = correct_its_it_is(text)
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Corrected its/it's usage:\n\n{corrected_text}"
                    )
                ]
            )
        
        elif name == "correct_there_their_theyre":
            text = arguments.get("text", "")
            corrected_text = correct_there_their_theyre(text)
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Corrected there/their/they're usage:\n\n{corrected_text}"
                    )
                ]
            )
        
        elif name == "correct_youre_your":
            text = arguments.get("text", "")
            corrected_text = correct_youre_your(text)
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Corrected you're/your usage:\n\n{corrected_text}"
                    )
                ]
            )
        
        elif name == "correct_double_spaces":
            text = arguments.get("text", "")
            corrected_text = correct_double_spaces(text)
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Normalized whitespace:\n\n{corrected_text}"
                    )
                ]
            )
        
        elif name == "correct_apostrophes":
            text = arguments.get("text", "")
            corrected_text = correct_apostrophes(text)
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Corrected apostrophes:\n\n{corrected_text}"
                    )
                ]
            )
        
        elif name == "correct_common_mistakes":
            text = arguments.get("text", "")
            corrected_text = correct_common_mistakes(text)
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Corrected common mistakes:\n\n{corrected_text}"
                    )
                ]
            )
        
        elif name == "get_changes":
            original_text = arguments.get("original_text", "")
            corrected_text = arguments.get("corrected_text", "")
            
            # Simple diff-like analysis
            changes = []
            if original_text != corrected_text:
                changes.append("Text has been corrected")
                # You could implement more sophisticated diff analysis here
            
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Changes detected: {len(changes)} correction(s) made"
                    )
                ]
            )
        
        else:
            return CallToolResult(
                content=[
                    TextContent(
                        type="text",
                        text=f"Unknown tool: {name}"
                    )
                ],
                isError=True
            )
    
    except Exception as e:
        return CallToolResult(
            content=[
                TextContent(
                    type="text",
                    text=f"Error processing {name}: {str(e)}"
                )
            ],
            isError=True
        )

async def main():
    """
    Main entry point for the MCP server.
    """
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="ai-proofreading",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=None,
                    experimental_capabilities={}
                )
            )
        )

if __name__ == "__main__":
    asyncio.run(main())
