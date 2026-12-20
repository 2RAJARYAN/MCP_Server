import asyncio
from fastmcp import Client
from fastmcp.exceptions import ToolError

client=Client("http://127.0.0.1:8000/mcp")

async def get_tools_from_server():
    async with client:
        tools=await client.list_tools()

        for tool in tools:
            print(tool.name)
    return tools

async def create_task_using_mcp():
    async with client:
        result=await client.call_tool(
            "create_task",
            {
                "title":"Using client side ",
                "priority":"medium",
                "description":"this task is made using mcp"
            }
        )
        print(result.data)

    return result.data


async def list_tasks_using_mcp():
    async with client:
        result=await client.call_tool(
            "list_task"
        )
        print("these are all the tasks:")
        print(result.data)

        return result.data

async def update_task_status_from_mcp(task:str,status:str):
    async with client:
        print("updating..")
        result=await client.call_tool(
            "update_task_status",
            {
                "task_id":task,
                "status":status

            }
        )
        print(result.data)
    return result.data

if __name__=="__main__":
    # asyncio.run(get_tools_from_server())
    # asyncio.run(list_tasks_using_mcp())
    # asyncio.run(create_task_using_mcp())
    asyncio.run(update_task_status_from_mcp("1","in_progress"))


