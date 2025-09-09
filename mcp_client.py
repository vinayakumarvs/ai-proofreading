#!/usr/bin/env python3
"""
Simple MCP Client for testing the AI Proofreading server.
"""

import asyncio
import json
import subprocess
import sys
from typing import Any, Dict

async def test_mcp_server():
    """
    Test the MCP server by sending a proofreading request.
    """
    try:
        # Start the MCP server process
        process = await asyncio.create_subprocess_exec(
            sys.executable, "mcp_server.py",
            stdin=asyncio.subprocess.PIPE,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        
        # Test text
        test_text = "Its a beautiful day and there going to the park. You're going to have a great time!"
        
        # Create MCP request
        request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": "proofread_text",
                "arguments": {
                    "text": test_text
                }
            }
        }
        
        # Send request
        request_json = json.dumps(request) + "\n"
        process.stdin.write(request_json.encode())
        await process.stdin.drain()
        
        # Read response
        response_line = await process.stdout.readline()
        if response_line:
            response = json.loads(response_line.decode().strip())
            print("Original text:", test_text)
            print("Corrected text:", response.get("result", {}).get("content", [{}])[0].get("text", "No response"))
        
        # Clean up
        process.stdin.close()
        await process.wait()
        
    except Exception as e:
        print(f"Error testing MCP server: {e}")

if __name__ == "__main__":
    asyncio.run(test_mcp_server())
