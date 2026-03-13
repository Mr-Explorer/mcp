from google import genai
from tool_executor import execute_tool
import os
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("Gemini_API_KEY"))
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