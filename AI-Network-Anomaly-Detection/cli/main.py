import typer
from rich.align import Align
from .ui_components import console, get_header, get_footer
from .commands import monitor, model

app = typer.Typer(
    name="sentinel",
    help="Sentinel: AI-Powered Network Anomaly Detection CLI",
    add_completion=False,
)

# Add command groups
app.add_typer(monitor.app, name="monitor", help="Monitor network traffic and anomalies")
app.add_typer(model.app, name="model", help="Manage and train the ML model")

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """
    Sentinel CLI Entry Point.
    """
    if ctx.invoked_subcommand is None:
        console.print(get_header())
        console.print("\n[bold info]Welcome to Sentinel.[/bold info] Use [warning]--help[/warning] to see available commands.")
        console.print("\n", Align.center(get_footer()))

if __name__ == "__main__":
    app()
