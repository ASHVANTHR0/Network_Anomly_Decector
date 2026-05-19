from rich.theme import Theme
from rich.style import Style

# Tailwind-Inspired "Cyber" Premium Palette
# Colors derived from frontend/tailwind.config.js
CYBER_THEME = Theme({
    "info": "#00f2ff",       # cyber-blue
    "warning": "#fcee0a",    # cyber-yellow
    "error": "bold #ff003c", # cyber-red
    "success": "bold #00ff9d", # cyber-green
    "header": "bold #00f2ff",
    "footer": "dim #94949a", # cyber-gray
    "highlight": "bold #00f2ff",
    "accent": "#00f2ff",
    "table.header": "bold #00f2ff",
    "table.border": "#1f1f23", # cyber-border
    "panel.border": "#00f2ff",
    "status.ok": "#00ff9d",
    "status.warning": "#fcee0a",
    "status.critical": "#ff003c",
    "text.dim": "#94949a",
})

# Custom Styles for premium feel
STYLES = {
    "header": Style(color="#00f2ff", bold=True),
    "accent": Style(color="#00f2ff"),
    "dim": Style(color="#94949a", dim=True),
    "glow": Style(color="#00f2ff", bold=True, reverse=True),
}
