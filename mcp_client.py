#!/usr/bin/env python3
"""
Simple MCP client using streaming HTTP transport to list available tools/functions.
"""

import asyncio
import json
import uuid
import httpx


def parse_sse_message(sse_text):
    """Parse a Server-Sent Events message."""
    lines = sse_text.strip().split('\n')
    data = None
    for line in lines:
        if line.startswith('data: '):
            data = line[6:]  # Remove 'data: ' prefix
    return json.loads(data) if data else None


async def main():
    """Connect to MCP server and list available tools."""
    
    url = "http://localhost:8000/mcp"
    session_id = str(uuid.uuid4())
    
    print(f"Connecting to MCP server at {url}...")
    print(f"Session ID: {session_id}\n")
    
    try:
        async with httpx.AsyncClient() as client:
            # Headers without session ID for init
            init_headers = {
                "Accept": "application/json, text/event-stream"
            }
            
            # First, initialize the connection
            init_payload = {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {
                        "name": "simple-mcp-client",
                        "version": "1.0.0"
                    }
                }
            }
            
            print("Initializing connection...")
            response = await client.post(url, json=init_payload, headers=init_headers)
            print(f"Init Status: {response.status_code}")
            
            if response.status_code == 200:
                init_data = parse_sse_message(response.text)
                print(f"Init Response: {json.dumps(init_data, indent=2)}")
                print(f"Response headers: {dict(response.headers)}\n")
                
                # Extract session ID from headers for subsequent requests
                if "mcp-session-id" in response.headers:
                    session_id = response.headers["mcp-session-id"]
                    print(f"Got session ID from headers: {session_id}\n")
            else:
                print(f"Init Response: {response.text}")
                return
            
            # Now list tools with session ID
            tools_headers = {
                "Accept": "application/json, text/event-stream",
                "mcp-session-id": session_id
            }
            tools_payload = {
                "jsonrpc": "2.0",
                "id": 2,
                "method": "tools/list",
                "params": {}
            }
            
            print("Querying available tools...\n")
            response = await client.post(url, json=tools_payload, headers=tools_headers)
            print(f"Status: {response.status_code}\n")
            
            if response.status_code == 200:
                data = parse_sse_message(response.text)
                print("="*80)
                print("AVAILABLE TOOLS/FUNCTIONS:")
                print("="*80 + "\n")
                
                if "result" in data and "tools" in data["result"]:
                    tools = data["result"]["tools"]
                    for i, tool in enumerate(tools, 1):
                        print(f"{i:2}. {tool['name']}")
                        if 'description' in tool:
                            print(f"    {tool['description']}")
                        print()
                    print(f"\nTotal: {len(tools)} tools available")
                else:
                    print(json.dumps(data, indent=2))
            else:
                print(f"Status: {response.status_code}")
                print(f"Response: {response.text}")
                    
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    asyncio.run(main())
