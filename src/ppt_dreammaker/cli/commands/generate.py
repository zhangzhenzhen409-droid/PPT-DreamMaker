"""dreammaker generate command."""

from __future__ import annotations

from pathlib import Path

import typer
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

from ppt_dreammaker.content.parser import parse_outline
from ppt_dreammaker.core.engine import generate

console = Console()


def generate_cmd(
    outline: str = typer.Option(
        None, "--outline", "-i", help="Path to markdown/JSON outline file",
    ),
    theme: str = typer.Option(
        "memphis", "--theme", "-t", help="Visual theme: memphis, handdrawn, apple_keynote",
    ),
    output: str = typer.Option(
        "output.pptx", "--output", "-o", help="Output PPTX file path",
    ),
    notes: str = typer.Option(
        None, "--notes", "-n", help="Output speaker notes markdown path",
    ),
    author: str = typer.Option(
        None, "--author", "-a", help="Author name",
    ),
    title: str = typer.Option(
        None, "--title", help="Presentation title (overrides outline)",
    ),
    date: str = typer.Option(
        None, "--date", "-d", help="Date string",
    ),
):
    """Generate a styled PowerPoint presentation from an outline."""
    if not outline:
        console.print("[red]Error:[/red] Please provide an outline file with --outline/-i")
        raise typer.Exit(1)

    outline_path = Path(outline)
    if not outline_path.exists():
        console.print(f"[red]Error:[/red] Outline file not found: {outline}")
        raise typer.Exit(1)

    console.print(Panel(
        f"[bold]PPT DreamMaker[/bold]\n"
        f"Outline: {outline_path.name}\n"
        f"Theme: {theme}\n"
        f"Output: {output}",
        title="Generating Presentation",
        border_style="cyan",
    ))

    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task("Parsing outline...", total=None)
        try:
            data = parse_outline(outline_path)
        except Exception as e:
            console.print(f"[red]Error parsing outline:[/red] {e}")
            raise typer.Exit(1)

        # Apply CLI overrides
        if title:
            data.config.title = title
        if author:
            data.config.author = author
        if date:
            data.config.date = date
        if theme:
            data.config.theme = theme

        progress.update(task, description=f"Rendering {len(data.slides)} slides with '{data.config.theme}' theme...")

        try:
            pptx_path, notes_path = generate(data, output, notes)
        except Exception as e:
            import traceback
            console.print(f"[red]Error generating PPTX:[/red] {e}")
            console.print(traceback.format_exc())
            raise typer.Exit(1)

    console.print()
    console.print(f"[green]Done![/green] Generated {len(data.slides)} slides")
    console.print(f"  PPTX: {pptx_path}")
    if notes_path:
        console.print(f"  Notes: {notes_path}")
    console.print()
