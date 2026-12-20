from typing import Literal
from uuid import uuid4
from fastmcp import FastMCP
from mcp_server.database import (
    get_all_task,
    save_task,
    update_task_status_in_db,
)

mcp=FastMCP("MCP Server ACL")

tasks=[]

@mcp.tool(name="create_task",description="this tool is created to create new task")
def create_task(title:str,priority:str="medium",description:str="")->dict:
    """
    this function is created to be used as a tool in our server, it creates
    the new todo task to be done later
    """
    task_id=str(uuid4())
    status="todo"

    task={"task_id":task_id,"title":title,"description":description,"priority":priority,"status":status}
    tasks.append(task)
    save_task(task)
    return task

@mcp.tool(name="update_task_status",description="this tool will update a specific task status based on its ID")
def update_task_status(task_id:str,status:Literal["todo","in_progress","done"])->dict:
    """
    this function will update the status of a specific task based on its ID
    """
    return update_task_status_in_db(task_id,status)


@mcp.tool(name="list_task",description="this tool provide all the list of task that exist in our databases")
def list_task()->list[dict]:
    """
    this function return all the tasks present in our database
    """
    return get_all_task()


if __name__=="__main__":
    mcp.run(transport="http",port=8000)




