from mcp.server.fastmcp import FastMCP
from db_tools import read_users, insert_user, update_user, delete_user

mcp = FastMCP("mysql-mcp")

@mcp.tool()
def read_users_tool():
    return read_users()

@mcp.tool()
def insert_user_tool(name, email, mobile):
    return insert_user(name, email, mobile)

@mcp.tool()
def update_user_tool(id, name, email, mobile):
    return update_user(id, name, email, mobile)

@mcp.tool()
def delete_user_tool(id):
    return delete_user(id)


if __name__ == "__main__":
    mcp.run()
    print("MCP Server is Running...")