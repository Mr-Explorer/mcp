from openai import OpenAI
import json
import os
from dotenv import load_dotenv
import asyncio
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp import ClientSession

load_dotenv()

client = OpenAI(api_key=os.getenv("OpenAI_API_KEY"))

async def main():
    server = StdioServerParameters(
        command="Python",
        args=["mcp_server.py"]
    )

    async with stdio_client(server) as (r,w):
        async with ClientSession(r,w) as session:
            await session.initialize()

            mcp_tools = await session.list_tools()

            tools = [{
                "type":"function",
                "function": {
                    "name": t.name,
                    "description": t.description or "MCP tool",
                    "parameters": t.inputSchema
                    }
                } 
                for t in mcp_tools.tools]
            
            messages = [{"role": "user", "content": "Insert a new user with name 'John Doe', email 'john.doe@example.com', and mobile '123-456-7890'"}]

            response = client.chat.completions.create(
                model="gpt-4.1-mini",
                messages=messages,
                tools = tools
            )

            msg = response.choices[0].message

            if msg.tool_calls:
                tool_call = msg.tool_calls[0]
                print("Executing MCP tool:", tool_call.function.name)

                result = await session.call_tool(tool_call.function.name, json.loads(tool_call.arguments))
                print("Tool result:", result)
            else:
                print(f"Response: {msg.content}")



asyncio.run(main())
