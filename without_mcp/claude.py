import anthropic
from tool_executor import execute_tool
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("Claude_API_KEY"))
tools = [
    {
        "name": "read_users",
        "description": "Read all users from the database",
        "input_schema": {
            "type": "object",
            "properties": {}
        }
    },
    {
        "name": "insert_user",
        "description": "Insert a new user into the database",
        "input_schema": {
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
        "input_schema": {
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
        "input_schema": {
            "type": "object",
            "properties": {
                "id": {"type": "integer"}
            },
            "required": ["id"]
        }
    }
]

def chat(prompt):
    messages = [{"role": "user", "content": prompt}]

    response = client.messages.create(
        model="claude-sonnet-4-0",
        max_tokens=300,
        messages=messages,
        tools = tools
    )

    tool_used = False

    for block in response.content:
        if block.type == "tool_use":
            tool_used = True
            name = block.name
            args = block.input

            result = execute_tool(name, args)
            print(f"Tool used: {name} with args {args} and result {result}")

    if not tool_used:
        print("No tool used. Response:", response.content[0].text)


if __name__ == "__main__":
    while True:
        prompt = input("\nEnter prompt (type 'exit' to quit): ")

        if prompt.lower() == "exit":
            print("Exiting...")
            break

        chat(prompt)