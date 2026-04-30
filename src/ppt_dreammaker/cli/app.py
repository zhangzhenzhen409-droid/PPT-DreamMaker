"""PPT DreamMaker CLI - main entry point."""

from __future__ import annotations

import typer
from rich.console import Console

app = typer.Typer(
    name="dreammaker",
    help="PPT DreamMaker - Generate styled PowerPoint presentations",
    no_args_is_help=True,
)
console = Console()

from .commands.generate import generate_cmd  # noqa: E402
from .commands.themes import app as themes_app  # noqa: E402
from .commands.templates import app as templates_app  # noqa: E402

app.command("generate")(generate_cmd)
app.add_typer(themes_app, name="themes")
app.add_typer(templates_app, name="templates")


if __name__ == "__main__":
    app()
