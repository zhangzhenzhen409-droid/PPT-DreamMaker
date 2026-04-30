"""dreammaker templates command."""

from __future__ import annotations

import typer
from rich.console import Console

app = typer.Typer(help="Manage outline templates")
console = Console()


@app.command("list")
def list_templates():
    """List available outline templates."""
    from ...content.templates import get_templates

    templates = get_templates()
    if not templates:
        console.print("[yellow]No templates found.[/yellow]")
        return

    console.print("[bold]Available Templates:[/bold]\n")
    for name, desc in templates:
        console.print(f"  [cyan]{name}[/cyan] - {desc}")
    console.print()


@app.command("show")
def show_template(
    name: str = typer.Argument(help="Template name"),
):
    """Print a template's outline markdown."""
    from ...content.templates import get_template_content

    content = get_template_content(name)
    if content is None:
        console.print(f"[red]Template '{name}' not found.[/red]")
        raise typer.Exit(1)
    console.print(content)
