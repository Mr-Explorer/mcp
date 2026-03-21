from google import genai
import os
from dotenv import load_dotenv
import asyncio
from mcp.client.stdio import stdio_client, StdioServerParameters
from mcp import ClientSession

load_dotenv()

client = genai.Client(api_key=os.getenv("Gemini_API_KEY"))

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
                "function_declarations": [
                    {"name": t.name,
                     "description": t.description or "MCP tool",
                     "parameters": t.inputSchema
                    } for t in mcp_tools.tools
                ]
            }]

            response = client.models.generate_content(
                model="gemini-2.0-flash",
                contents = "List the users in the database",
                config={"tools": tools}
            )

            candidate = response.candidates[0]
            part = candidate.content.parts[0]

            if hasattr(part, "function_call"):
                print("Executing MCP tool:", part.function_call.name)

                result = await session.call_tool(part.function_call.name, part.function_call.args)
                print("Tool result:", result)


asyncio.run(main())








































tools = [
    {
        "function_declarations": [
            {
                "name": "read_users",
                "description": "Read all users from the database",
                "parameters": {
                    "type": "object",
                    "properties": {}
                }   
            },
            {
                "name": "insert_user",
                "description": "Insert a new user into the database",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "email": {"type": "string"},
                        "mobile": {"type": "string"}
                    },
                    "required": ["name", "email", "mobile"]
                }   
            },
            {
                "name": "update_user",
                "description": "Update an existing user in the database",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer"},
                        "name": {"type": "string"},
                        "email": {"type": "string"},
                        "mobile": {"type": "string"}
                    },
                    "required": ["id", "name", "email", "mobile"]
                }   
            },
            {
                "name": "delete_user",
                "description": "Delete a user from the database",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "integer"}
                    },
                    "required": ["id"]
                }   
            }
        ]
    }
]

def chat(prompt):
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents = prompt,
        config={
            "tools": tools,
        }
    )

    candidate = response.candidates[0]
    part = candidate.content.parts[0]

    if hasattr(part, "function_call"):
        name = part.function_call.name
        args = part.function_call.args

        result = execute_tool(name, args)

        print(f"Tool used: {name} with args {args} and result {result}")
    else:
        print(f"Response: {response.text}")


if __name__ == "__main__":
    while True:
        prompt = input("\nEnter prompt (type 'exit' to quit): ")

        if prompt.lower() == "exit":
            print("Exiting...")
            break

        chat(prompt)