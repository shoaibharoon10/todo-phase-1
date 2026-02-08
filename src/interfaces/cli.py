import typer
import shlex
from rich.console import Console
from rich.table import Table
from typing import Optional
from src.application.service import TodoService
from src.infrastructure.memory_repo import InMemoryTodoRepository

app = typer.Typer(help="Todo CLI App (In-Memory)")
console = Console()

# Singleton-like service for simplicity in Phase I CLI
# Note: In-memory means state is lost after each command if run as separate processes.
# For a real CLI with in-memory persistence, we'd need a daemon or a file-based cache.
# But for this assignment, we'll implement it as requested.
# To make it "testable" in one run, we could use a shell-like loop or just accept 
# that each execution starts fresh unless we use a file.
# The user asked for "In-memory", so we stick to it.

repository = InMemoryTodoRepository()
service = TodoService(repository)

@app.command()
def add(title: str, description: str):
    """Add a new task."""
    task = service.add_task(title, description)
    console.print(f"[green]✔[/green] Task added with ID: [bold]{task.id}[/bold]")

@app.command()
def list_tasks():
    """List all tasks."""
    tasks = service.list_tasks()
    if not tasks:
        console.print("[yellow]No tasks found.[/yellow]")
        return

    table = Table(title="Todo List")
    table.add_column("ID", justify="right", style="cyan", no_wrap=True)
    table.add_column("Title", style="magenta")
    table.add_column("Description", style="white")
    table.add_column("Status", justify="center")

    for task in tasks:
        status = "[green]Completed[/green]" if task.is_completed else "[red]Pending[/red]"
        table.add_row(str(task.id), task.title, task.description, status)

    console.print(table)

@app.command()
def update(task_id: int, title: Optional[str] = None, desc: Optional[str] = None):
    """Update a task."""
    success = service.update_task(task_id, title=title, description=desc)
    if success:
        console.print(f"[green]✔[/green] Task {task_id} updated.")
    else:
        console.print(f"[red]✘[/red] Task {task_id} not found.")

@app.command()
def delete(task_id: int):
    """Delete a task."""
    success = service.delete_task(task_id)
    if success:
        console.print(f"[green]✔[/green] Task {task_id} deleted.")
    else:
        console.print(f"[red]✘[/red] Task {task_id} not found.")

@app.command()
def complete(task_id: int):
    """Mark a task as complete."""
    success = service.mark_complete(task_id)
    if success:
        console.print(f"[green]✔[/green] Task {task_id} marked as complete.")
    else:
        console.print(f"[red]✘[/red] Task {task_id} not found.")

@app.command()
def shell():
    """Start an interactive shell for the Todo app."""
    console.print("[bold blue]Todo CLI Interactive Shell[/bold blue]")
    console.print("Type 'exit' or 'quit' to leave.")
    while True:
        try:
            cmd = console.input("[bold green]todo> [/bold green]").strip()
            if cmd.lower() in ["exit", "quit"]:
                break
            if not cmd:
                continue
            # Use shlex for proper quoted argument parsing
            parts = shlex.split(cmd)
            app(parts, standalone_mode=False)
        except Exception as e:
            console.print(f"[red]Error: {e}[/red]")

if __name__ == "__main__":
    app()
