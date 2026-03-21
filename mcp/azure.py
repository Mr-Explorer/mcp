import os
import json
import asyncio
from dotenv import load_dotenv
from openai import AzureOpenAI
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp import ClientSession

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")


async def main():

    server = StdioServerParameters(
        command="python",
        args=["mcp_server.py"]
    )

    async with stdio_client(server) as (r, w):
        async with ClientSession(r, w) as session:

            await session.initialize()

            mcp_tools = await session.list_tools()
            print(f"MCP Tools Available: {mcp_tools.tools}")

            tools = [
                {
                    "type": "function",
                    "function": {
                        "name": t.name,
                        "description": t.description or "MCP tool",
                        "parameters": t.inputSchema
                    }
                }
                for t in mcp_tools.tools
            ]

            while True:

                prompt = input("\nEnter prompt (type 'exit' to quit): ")

                if prompt.lower() == "exit":
                    print("Exiting...")
                    break

                messages = [
                    {
                        "role": "system",
                        "content": "You are an AI assistant that manages users in a MySQL database using tools."
                    },
                    {"role": "user", "content": prompt}
                ]

                response = client.chat.completions.create(
                    model=deployment,
                    messages=messages,
                    tools=tools
                )

                msg = response.choices[0].message

                if msg.tool_calls:

                    tool_call = msg.tool_calls[0]

                    tool_name = tool_call.function.name
                    args = json.loads(tool_call.function.arguments)

                    print(f"\nExecuting MCP Tool: {tool_name}")
                    print(f"Arguments: {args}")

                    result = await session.call_tool(tool_name, args)

                    print(f"Tool Result: {result}")

                    tool_output = ""

                    if result.content:
                        tool_output = "\n".join([c.text for c in result.content if hasattr(c, "text")])

                    messages.append(msg)

                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": tool_output
                    })

                    second_response = client.chat.completions.create(
                        model=deployment,
                        messages=messages
                    )

                    final_msg = second_response.choices[0].message.content

                    print("\nAI Response:")
                    print(final_msg)

                else:
                    print("\nAI Response:")
                    print(msg.content)

asyncio.run(main())