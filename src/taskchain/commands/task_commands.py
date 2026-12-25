
import typer

from rich.table import Table

from taskchain.cli.tasks import (
    add_task,
    complete_task,
    delete_task,
    edit_task,
    list_tasks,
    uncomplete_task,
)

from taskchain.cli.ui import console, bunny_table, success

app = typer.Typer()


def find_task(task_id: str):
    matches = [t for t in list_tasks() if t["id"].startswith(task_id)]

    if len(matches) != 1:
        raise typer.BadParameter("task not found or ID is ambiguous")

    return matches[0]


@app.command()
def add(title: str, description: str = "", priority: str = "medium"):
    if priority not in {"low", "medium", "high"}:
        raise typer.BadParameter("Priority must be low, medium or high")

    console.print(f"[success]♡ Task created:[/success] {add_task(title, description, priority)}")


@app.command("list")
def show_tasks():
    table = bunny_table(
        "Your little tasks",
        ["ID", "Title", "Priority", "Status"],
    )

    for t in list_tasks():
        status = "♡ Completed" if t["completed"] else "○ Pending"

        table.add_row(
            t["id"][:8],
            t["title"],
            t["priority"],
            status,
        )

    console.print(table)


@app.command()
def complete(task_id: str):
    complete_task(find_task(task_id)["id"])
    success("Task completed! Good job ♡")


@app.command()
def reopen(task_id: str):
    uncomplete_task(find_task(task_id)["id"])
    success("Task reopened ♡")


@app.command()
def delete(task_id: str):
    delete_task(find_task(task_id)["id"])
    success("Task deleted ♡")


@app.command()
def edit(task_id: str, title: str, description: str = "", priority: str = "medium"):
    if priority not in {"low", "medium", "high"}:
        raise typer.BadParameter("priority must be low, medium or high")

    edit_task(find_task(task_id)["id"], title, description, priority)
    success("Task updated ♡")
