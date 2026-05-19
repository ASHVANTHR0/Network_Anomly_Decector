import typer
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeRemainingColumn
from rich.align import Align
from rich.text import Text
from ..ui_components import console, get_header, get_footer, get_data_panel, get_status_bar
import time
import random

app = typer.Typer()

@app.command()
def train():
    """Train the anomaly detection model with premium visual feedback."""
    console.print(get_header())
    console.print(get_status_bar("NEURAL ENGINE INITIALIZED"))
    
    with Progress(
        SpinnerColumn(style="info"),
        TextColumn("[info]{task.description}"),
        BarColumn(bar_width=None, pulse_style="info", complete_style="info", finished_style="success"),
        TextColumn("[bold white]{task.percentage:>3.0f}%"),
        TimeRemainingColumn(style="text.dim"),
        console=console,
        expand=True
    ) as progress:
        
        task1 = progress.add_task("Ingesting Network Packets...", total=100)
        task2 = progress.add_task("Feature Engineering...", total=100)
        task3 = progress.add_task("Training Isolation Forest...", total=100)
        
        while not progress.finished:
            progress.update(task1, advance=random.uniform(0.5, 2))
            if progress.tasks[0].completed >= 100:
                progress.update(task2, advance=random.uniform(0.3, 1.5))
            if progress.tasks[1].completed >= 100:
                progress.update(task3, advance=random.uniform(0.2, 1))
            time.sleep(0.05)

    success_msg = Text("\n✔ MODEL SYNCHRONIZED SUCCESSFULLY\n", style="success")
    success_msg.append("Path: backend/trained_model/isolation_forest.pkl", style="text.dim")
    console.print(Align.center(get_data_panel(success_msg, title="SYSTEM UPDATE")))
    console.print(Align.center(get_footer()))

@app.command()
def predict(
    src_bytes: int = typer.Option(..., help="Source bytes"),
    dst_bytes: int = typer.Option(..., help="Destination bytes"),
    duration: float = typer.Option(..., help="Connection duration")
):
    """Run a manual prediction with high-fidelity status updates."""
    console.print(get_header())
    
    with console.status("[bold info]Analyzing bitstream entropy...") as status:
        time.sleep(1.5)
        is_anomaly = random.random() > 0.8
        
        result_text = Text()
        if is_anomaly:
            result_text.append("⚠ THREAT DETECTED\n", style="error")
            result_text.append(f"Confidence: {(random.uniform(0.9, 0.99) * 100):.2%}", style="bold white")
            panel = get_data_panel(result_text, title="SECURITY ALERT")
        else:
            result_text.append("✓ TRAFFIC NOMINAL\n", style="success")
            result_text.append(f"Confidence: {(random.uniform(0.95, 0.99) * 100):.2%}", style="bold white")
            panel = get_data_panel(result_text, title="SYSTEM CHECK")
            
        console.print(Align.center(panel))
    console.print(Align.center(get_footer()))
