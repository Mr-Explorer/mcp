from db_tools import read_users, insert_user, update_user, delete_user

def execute_tool(name, args):
    if name == "read_users":
        return read_users()
    elif name == "insert_user":
        return insert_user(*args)
    elif name == "update_user":
        return update_user(*args)
    elif name == "delete_user":
        return delete_user(*args)
    else:
        return {"status":"error", "message": "Invalid tool name"}