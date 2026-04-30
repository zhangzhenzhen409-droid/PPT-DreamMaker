"""dreammaker themes command."""

from __future__ import annotations

import typer
from rich.console import Console
from rich.table import Table

app = typer.Typer(help="Manage and preview themes")
console = Console()


def _ensure_themes_loaded():
    from ppt_dreammaker.themes import memphis, handdrawn, apple_keynote  # noqa: F401
    from ppt_dreammaker.themes import registry  # noqa: F401


@app.command("list")
def list_themes():
    """List all available themes."""
    _ensure_themes_loaded()
    from ppt_dreammaker.themes.registry import list_themes as _list

    themes = _list()
    if not themes:
        console.print("[yellow]No themes found.[/yellow]")
        return

    table = Table(title="Available Themes")
    table.add_column("Name", style="cyan")
    table.add_column("Display Name", style="green")
    table.add_column("Description")

    for t in themes:
        table.add_row(t["name"], t["display_name"], t["description"])

    console.print(table)


@app.command("preview")
def preview_theme(
    name: str = typer.Argument(help="Theme name to preview"),
    output: str = typer.Option("preview.pptx", "--output", "-o"),
):
    """Generate a single-page preview of a theme."""
    _ensure_themes_loaded()
    from ppt_dreammaker.core.models import LayoutType, PresentationConfig, PresentationData, SlideData
    from ppt_dreammaker.core.engine import generate_pptx

    data = PresentationData(
        config=PresentationConfig(title="Preview", theme=name),
        slides=[
            SlideData(page_num=1, layout_type=LayoutType.COVER,
                      title="PPT DreamMaker", subtitle="Theme Preview",
                      body_lines=["This is a sample preview slide"],
                      quote="PPT DreamMaker"),
        ],
    )
    try:
        path = generate_pptx(data, output)
        console.print(f"[green]Preview saved:[/green] {path}")
    except Exception as e:
        console.print(f"[red]Error:[/red] {e}")
        raise typer.Exit(1)
