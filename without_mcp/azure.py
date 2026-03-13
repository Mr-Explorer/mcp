import os
from openai import AzureOpenAI
from dotenv import load_dotenv
from tool_executor import execute_tool
import json

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")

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

        name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)

        result = execute_tool(name, args)

        print(f"\nTool Used: {name}")
        print(f"Arguments: {args}")
        print(f"Result: {result}")

        messages.append(msg)
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result)
        })

        # Ask AI again with tool result
        second_response = client.chat.completions.create(
            model=deployment,
            messages=messages
        )

        final_msg = second_response.choices[0].message.content

        print("\nAI Response:")
        print(final_msg)

    else:
        print(msg.content)

if __name__ == "__main__":
    while True:
        prompt = input("\nEnter prompt (type 'exit' to quit): ")

        if prompt.lower() == "exit":
            print("Exiting...")
            break

        chat(prompt)