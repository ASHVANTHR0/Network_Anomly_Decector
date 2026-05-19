import typer
from rich.layout import Layout
from rich.panel import Panel
from rich.table import Table
from rich.live import Live
from rich.console import Group
from rich.align import Align
from ..ui_components import console, get_header, get_status_table, get_footer, get_data_panel, get_status_bar
import time
import random

app = typer.Typer()

def make_dashboard_layout() -> Layout:
    layout = Layout()
    layout.split_column(
        Layout(name="header", ratio=1),
        Layout(name="body", ratio=3),
        Layout(name="footer", size=3)
    )
    layout["body"].split_row(
        Layout(name="stats", ratio=1),
        Layout(name="alerts", ratio=2)
    )
    return layout

@app.command()
def status():
    """Display the live system dashboard with premium UI components."""
    layout = make_dashboard_layout()
    
    # Mock data for demonstration
    with Live(layout, refresh_per_second=4, screen=True):
        for _ in range(40):  # Run for ~10 seconds
            layout["header"].update(get_header())
            layout["footer"].update(Align.center(get_footer(), vertical="middle"))
            
            # Update Stats
            stats_table = get_status_table("")
            stats_table.add_column("Metric", style="info")
            stats_table.add_column("Value", style="bold white")
            stats_table.add_row("CPU Usage", f"{random.randint(20, 60)}%")
            stats_table.add_row("Memory", f"{random.randint(40, 80)}%")
            stats_table.add_row("Active Streams", str(random.randint(5, 25)))
            stats_table.add_row("Threat Level", "[success]LOW[/success]" if random.random() > 0.2 else "[warning]MODERATE[/warning]")
            
            layout["stats"].update(Align.center(get_data_panel(stats_table, title="SYSTEM HEALTH"), vertical="middle"))
            
            # Update Alerts
            alerts_table = get_status_table("")
            alerts_table.add_column("Timestamp", style="text.dim")
            alerts_table.add_column("Source IP", style="info")
            alerts_table.add_column("Type", style="error")
            alerts_table.add_row(f"12:{random.randint(10, 59)}:45", "192.168.1.104", "Port Scan")
            alerts_table.add_row(f"12:{random.randint(10, 59)}:12", "10.0.0.52", "DDoS Pattern")
            
            layout["alerts"].update(Align.center(get_data_panel(alerts_table, title="SECURITY ALERTS"), vertical="middle"))
            
            time.sleep(0.25)

@app.command()
def logs(limit: int = 10):
    """View recent anomaly logs with premium theme keys."""
    console.print(get_header())
    table = get_status_table(f"Last {limit} Anomaly Logs")
    table.add_column("ID", style="text.dim")
    table.add_column("Timestamp", style="info")
    table.add_column("Detection", style="error")
    table.add_column("Confidence", justify="right", style="bold white")

    for i in range(limit):
        table.add_row(
            str(1000 + i),
            f"2026-05-18 12:{30+i}:00",
            "Anomalous Traffic Detected",
            f"{random.uniform(0.85, 0.99):.2%}"
        )
    
    console.print(Align.center(get_data_panel(table, title="LOG INTERCEPT")))
    console.print(Align.center(get_footer()))
