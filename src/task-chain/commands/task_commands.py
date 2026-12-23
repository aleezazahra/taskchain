import typer
from rich.console import Console
from rich.console import Table


from core.tasks import{
    add_task,
    list_tasks,
    get_task,
    edit_task,
    complete_task,
    uncomplete_task,
    delete_task,
}

app=typer.Typer()
console=Console()

@app.command()
def add(
    title:str,
    description:str="",
    priority:str="medium"
)

if priority not in ["low","medium","high"]:
    raise typer.BadParameter(
        "Priority must be low, medium or high"
    )

    task_id=add_task(title,description,priority)
    console.print(f"task created: {task_id}")

@app.command("list")
def show_tasks():
    tasks=list_tasks()
    table=Table(title="Taskchain Tasks")

    table.add_column("ID")
    table.add_column("Title")
    table.add_column("Priority")
    table.add_column("Status")

    for task in tasks:
        table.add_row(
            task["id"][:8],
            task["title"],
            task["priority"],
            "Completed" if task["completed"] else "Pending"

        )
        console.print(table)

        @app.command()

        def complete(task_id:str):
            task=find_task(task_id)
            completed_task(task["id"])

            console.print("Task completed")

@app.command
def reopen(task_id:str):
    task=find_task(task_id)
    uncomplete_task(task["id"])
    console.print("task reopened")

@app.command()
def delete(task_id:str):
    task=find_task(task_id)

    delete_task(task["id"])
    console.print("task deleted")

@app.command
def edit(
    task_id:str,
    title:str,
    description:str="",
    priority:str="medium",

):
    if priority not in["low","medium","high"]:
        raise typer.BadParameter(
            "Priority must be low , medium or high"
        )

    task=find_task(task_id)

    edit_task(
        task["id"],
        title,
        description,
        priority
    )

    console.print("task updated")

    def find_task(task_id):
        tasks=list_tasks()

        matches=[
            task for task in tasks
            if task["id"].startswith(task_id)
        ]

        if len(mathces)!=1:
            raise typer.BadParameter(
                "task not found or ID is ambigious"
            )

        return matches[0]