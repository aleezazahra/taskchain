import typer
from rich.console import Console
from rich.table import Table
from taskchain.cli.tasks import add_task, complete_task, delete_task, edit_task, list_tasks, uncomplete_task

app = typer.Typer(); console = Console()

def find_task(task_id: str):
    matches = [t for t in list_tasks() if t["id"].startswith(task_id)]
    if len(matches) != 1: raise typer.BadParameter("task not found or ID is ambiguous")
    return matches[0]

@app.command()
def add(title: str, description: str = "", priority: str = "medium"):
    if priority not in {"low", "medium", "high"}: raise typer.BadParameter("Priority must be low, medium or high")
    console.print(f"Task created: {add_task(title, description, priority)}")

@app.command("list")
def show_tasks():
    table = Table(title="Taskchain Tasks")
    for col in ("ID", "Title", "Priority", "Status"): table.add_column(col)
    for t in list_tasks(): table.add_row(t["id"][:8], t["title"], t["priority"], "Completed" if t["completed"] else "Pending")
    console.print(table)

@app.command()
def complete(task_id: str): complete_task(find_task(task_id)["id"]); console.print("Task completed")
@app.command()
def reopen(task_id: str): uncomplete_task(find_task(task_id)["id"]); console.print("Task reopened")
@app.command()
def delete(task_id: str): delete_task(find_task(task_id)["id"]); console.print("Task deleted")
@app.command()
def edit(task_id: str, title: str, description: str = "", priority: str = "medium"):
    if priority not in {"low", "medium", "high"}: raise typer.BadParameter("Priority must be low, medium or high")
    edit_task(find_task(task_id)["id"], title, description, priority); console.print("Task updated")
