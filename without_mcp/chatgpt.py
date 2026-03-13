from openai import OpenAI
import json
import os
from dotenv import load_dotenv
from tool_executor import execute_tool

load_dotenv()

client = OpenAI(api_key=os.getenv("OpenAI_API_KEY"))
tools = [
    {
        "type":"function",
        "function": {
            "name": "read_users",
            "description": "Read all users from the database",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    },
    {
        "type":"function",
        "function": {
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
        }
    },
    {
        "type":"function",
        "function": {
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
        }
    },
    {
        "type":"function",
        "function": {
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
    }
]

def chat(prompt):
    messages = [{"role": "user", "content": prompt}]

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=messages,
        tools = tools
    )

    msg = response.choices[0].message

    if msg.tool_calls:
        tool_call = msg.tool_calls[0]
        name = tool_call.function.name
        args = json.loads(tool_call.arguments)

        result = execute_tool(name, args)

        print(f"Tool used: {name} with args {args} and result {result}")
    else:
        print(f"Response: {msg.content}")


if __name__ == "__main__":
    while True:
        prompt = input("\nEnter prompt (type 'exit' to quit): ")

        if prompt.lower() == "exit":
            print("Exiting...")
            break

        chat(prompt)