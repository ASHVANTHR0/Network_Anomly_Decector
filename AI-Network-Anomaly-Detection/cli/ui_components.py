from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich.console import Console
from rich.align import Align
from rich.rule import Rule
from .theme import CYBER_THEME

console = Console(theme=CYBER_THEME)

def get_header() -> Panel:
    """Returns a high-fidelity header panel with ASCII art and glow effect."""
    ascii_art = (
        r"   _____ ______ _   _ _______ _____ _   _ ______ _      " + "\n"
        r"  / ____|  ____| \ | |__   __|_   _| \ | |  ____| |     " + "\n"
        r" | (___ | |__  |  \| |  | |    | | |  \| | |__  | |     " + "\n"
        r"  \___ \|  __| | . ` |  | |    | | | . ` |  __| | |     " + "\n"
        r"  ____) | |____| |\  |  | |   _| |_| |\  | |____| |____ " + "\n"
        r" |_____/|______|_| \_|  |_|  |_____|_| \_|______|______|"
    )
    header_text = Text(ascii_art, style="header")
    header_text.append("\n\n[ AI NETWORK ANOMALY DETECTION SYSTEM ]", style="accent")
    
    return Panel(
        Align.center(header_text),
        border_style="panel.border",
        padding=(1, 2),
        subtitle="[bold #00f2ff]v1.0.0[/bold #00f2ff]",
        subtitle_align="right",
        box=None  # Cleaner look
    )

def get_status_bar(title: str) -> Rule:
    """Returns a horizontal rule with a centered title and glow style."""
    return Rule(Text(f" {title} ", style="glow"), style="#00f2ff")

def get_data_panel(content: any, title: str = "") -> Panel:
    """A card-like panel for data, similar to a Tailwind card."""
    return Panel(
        content,
        title=f"[bold #00f2ff]{title}[/bold #00f2ff]",
        border_style="#1f1f23", # Darker border like a web card
        padding=(1, 2)
    )

def get_status_table(title: str) -> Table:
    """Returns a pre-styled table for data display."""
    table = Table(
        title=title,
        border_style="table.border",
        header_style="table.header",
        expand=True,
        box=None # Modern, borderless table look
    )
    return table

def get_footer() -> Text:
    """Returns a clean footer text."""
    footer = Text(" Sentinel CLI | System Active | Security Mode: High", style="footer")
    return footer
