import sqlite3
from pathlib import Path

project_root=Path(__file__).resolve().parent.parent
data_dir=project_root/"data"
db_path=data_dir/"task.db"

def init_db()->None:
    data_dir.mkdir(parents=True,exist_ok=True)
    con=sqlite3.connect(db_path)

    try:
        con.execute("""
        CREATE TABLE IF NOT EXISTS task(
            task_id text primary key,
            title text not null,
            description text not null,
            priority text not null default 'medium',
            status text not null default 'todo'        
        )
        """)
        con.commit()
    finally:
        con.close()


def save_task(task:dict)->None:
    con=sqlite3.connect(db_path)
    try:
        con.execute(
            """
            insert into task(
                task_id,title,description,priority,status
            )
            values(?,?,?,?,?)
            """,
            (
                task["task_id"],
                task["title"],
                task["description"],
                task["priority"],
                task["status"],
            )
        )
        con.commit()
    finally:
        con.close()


def get_all_task()->list[dict]:
    con=sqlite3.connect(db_path)
    con.row_factory=sqlite3.Row

    cur=con.cursor()
    try:
        cur.execute('select * from task;')
        rows=cur.fetchall()
    finally:
        con.close()
    return [dict(row) for row in rows]


def update_task_status_in_db(task_id:str,status:str)->dict:
    con=sqlite3.connect(db_path)
    con.row_factory=sqlite3.Row

    try:
        con.execute(
            """
            update task
            set status=?
            where task_id=?
            """,
            (status,task_id)
        )
        con.commit()
        record=con.execute(
            """
            select * from task
            where task_id=?
            """,
            (task_id,)
        ).fetchone()
    finally:
        con.close()
    if record is None:
        return{"error":f"the task_if {task_id} does not exist"}
    return dict(record)


if __name__=="__main__":
    # init_db()

    # save_task({"task_id":"1",
    #            "title":"first task",
    #            "description":"this is first task that created.",
    #            "priority":"low",
    #            "status":"todo"})

    # print(update_task_status_in_db(
    #     task_id="1",
    #     status="done"
    # ))
    
    # print(get_all_task())
